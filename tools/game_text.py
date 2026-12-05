"""Gen 5 text tokenizer, placeholder rendering and reflow.

Token forms:
  ('t', ch)        printable character
  ('nl',)          line break (0xFFFE)
  ('page', words)  page break command (F000 BE01 0000)
  ('cmd', words)   any other F000 command (3 or 4 words)
  ('x', value)     stray control word
  ('end',)
"""
import re

CMD3 = {0xBE00, 0xBE01, 0xBE04, 0xBE07}
PAGE_CMD = 0xBE01

def tokenize(raw):
    toks = []
    i = 0
    n = len(raw)
    while i < n:
        c = raw[i]
        if c == 0xFFFF:
            toks.append(('end',))
            break
        if c == 0xFFFE:
            toks.append(('nl',)); i += 1; continue
        if c == 0xF000 and i + 2 < n:
            cmd = raw[i + 1]
            if cmd in CMD3:
                ln = 3
            elif cmd in (0xBD01, 0xBD02, 0xBD03) and i + 3 < n:
                w = raw[i + 3]
                ln = 4 if (0x20 <= w <= 0xFFF0 and w != 0xF000) else 3
            else:
                ln = 4
            if i + ln <= n:
                words = tuple(raw[i:i+ln])
                toks.append(('page' if cmd == PAGE_CMD else 'cmd', words))
                i += ln
                continue
        if 0x20 <= c <= 0xFFF0 and c != 0xF000:
            toks.append(('t', chr(c))); i += 1; continue
        toks.append(('x', c)); i += 1
    return toks

def split_pages(toks):
    pages = []
    cur = []
    for t in toks:
        if t[0] == 'end':
            break
        if t[0] == 'page':
            pages.append((t[1], cur))
            cur = []
        else:
            cur.append(t)
    pages.append((None, cur))
    return pages

def render_page(toks):
    """Return (text_with_placeholders, cmds, xs)"""
    out = []
    cmds = []
    xs = []
    for t in toks:
        if t[0] == 't':
            out.append(t[1])
        elif t[0] == 'nl':
            out.append(' ')
        elif t[0] == 'cmd':
            out.append(f'__C{len(cmds)}__')
            cmds.append(t[1])
        elif t[0] == 'x':
            out.append(f'__X{len(xs)}__')
            xs.append(t[1])
    text = ''.join(out)
    text = re.sub(r'[ \t]+', ' ', text).strip()
    return text, cmds, xs

PLACE_RE = re.compile(r'_{0,3}\s*([CX])\s*(\d+)\s*_{0,3}', re.IGNORECASE)

def restore_page(text, cmds, xs):
    # normalize placeholder spellings such as _C0__, ____C0__, __ C0 __
    text = re.sub(r'_{1,}\s*([CXN])\s*(\d+)\s*_{1,}', r'__\1\2__', text, flags=re.IGNORECASE)
    toks = []
    pos = 0
    for m in PLACE_RE.finditer(text):
        for ch in text[pos:m.start()]:
            if ch == '\n':
                toks.append(('nl',))
            else:
                toks.append(('t', ch))
        kind, idx = m.group(1).upper(), int(m.group(2))
        if kind == 'C' and idx < len(cmds):
            toks.append(('cmd', cmds[idx]))
        elif kind == 'X' and idx < len(xs):
            toks.append(('x', xs[idx]))
        else:
            for ch in m.group(0):
                toks.append(('t', ch))
        pos = m.end()
    for ch in text[pos:]:
        if ch == '\n':
            toks.append(('nl',))
        else:
            toks.append(('t', ch))
    # normalize spaces
    clean = []
    prev_space = False
    for t in toks:
        if t[0] == 't' and t[1] == ' ':
            if prev_space:
                continue
            prev_space = True
            clean.append(t)
        else:
            if t[0] in ('t', 'cmd', 'x'):
                prev_space = False
            clean.append(t)
    while clean and clean[0][0] == 't' and clean[0][1] == ' ':
        clean.pop(0)
    while clean and clean[-1][0] == 't' and clean[-1][1] == ' ':
        clean.pop()
    return clean

# --- reflow -------------------------------------------------------------
def char_w(ch):
    if ch == ' ': return 3
    if ch in "ilI.,:;'!|": return 2
    if ch in 'ftr': return 4
    if ch in 'mwMW@': return 9
    if ch.isupper(): return 7
    if ch.isdigit(): return 6
    return 5

def text_w(toks):
    return sum(char_w(t[1]) for t in toks if t[0] == 't')

def _split_words(toks):
    """Split into word groups. A group is a list of tokens, with spaces as separators."""
    words = []
    cur = []
    for t in toks:
        if t[0] == 'nl' or (t[0] == 't' and t[1] == ' '):
            if cur:
                words.append(cur); cur = []
        else:
            cur.append(t)
    if cur:
        words.append(cur)
    return words

def reflow(toks, max_width=205, max_lines=2, allow_pages=True, page_cmd=(0xF000, 0xBE01, 0x0000)):
    """Return tokens with new NL/page commands. Commands stay with adjacent words."""
    toks = [t for t in toks if t[0] != 'nl']
    words = _split_words(toks)
    if not words:
        return []
    lines = []
    cur = []
    cur_w = 0
    for w in words:
        ww = text_w(w)
        space = 3 if cur else 0
        if cur and cur_w + space + ww > max_width:
            lines.append(cur)
            cur = list(w)
            cur_w = ww
        else:
            if cur:
                cur.append(('t', ' '))
                cur_w += space
            cur.extend(w)
            cur_w += ww
    if cur:
        lines.append(cur)
    out = []
    # If too many lines and pages allowed, split into chunks of max_lines
    if allow_pages and len(lines) > max_lines:
        chunks = [lines[i:i+max_lines] for i in range(0, len(lines), max_lines)]
    else:
        chunks = [lines]
    for ci, chunk in enumerate(chunks):
        if ci > 0:
            out.append(('page', page_cmd))
        for li, line in enumerate(chunk):
            if li > 0:
                out.append(('nl',))
            out.extend(line)
    return out

def tokens_to_raw(toks):
    raw = []
    for t in toks:
        if t[0] in ('t',):
            raw.append(ord(t[1]))
        elif t[0] == 'nl':
            raw.append(0xFFFE)
        elif t[0] in ('cmd', 'page'):
            raw.extend(t[1])
        elif t[0] == 'x':
            raw.append(t[1])
    raw.append(0xFFFF)
    return raw

def raw_to_text(raw):
    """Debug render, preserving control codes in a readable form."""
    out = []
    for t in tokenize(raw):
        if t[0] == 't': out.append(t[1])
        elif t[0] == 'nl': out.append('[N]')
        elif t[0] == 'page': out.append('[P]')
        elif t[0] == 'cmd': out.append('[' + ':'.join(f'{w:04X}' for w in t[1]) + ']')
        elif t[0] == 'x': out.append(f'[{t[1]:04X}]')
    return ''.join(out)
