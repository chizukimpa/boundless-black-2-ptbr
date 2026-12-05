"""Gen 5 (B2W2) message codec - decode/encode text banks.

File format:
  u16 numSections
  u16 numEntries
  u32 sectionSize[0]
  u32 sectionOffset[numSections]        (at 0x0C)
  section[0] at sectionOffset[0]:
      u32 sectionSize
      per entry: u32 offset (rel section), u16 charCount, u16 unknown
      char data (u16 each)
Strings are XOR-obfuscated (rolling key derived from last char).
Optional per-string compression when first char == 0xF100.
"""
import struct

ROL = lambda k, n: ((k << n) | (k >> (16 - n))) & 0xFFFF
ROR = lambda k, n: ((k >> n) | (k << (16 - n))) & 0xFFFF


def first_key(chars):
    if not chars:
        return 0
    key = chars[-1] ^ 0xFFFF
    for _ in range(len(chars) - 1):
        key = ROR(key, 3)
    return key


def decode_string(chars):
    if not chars:
        return []
    key = chars[-1] ^ 0xFFFF
    out = list(chars)
    for i in range(len(out) - 1, -1, -1):
        out[i] ^= key
        key = ROR(key, 3)
    if out and out[0] == 0xF100:
        out = _decompress(out)
    return out


def _decompress(chars):
    uncomp = []
    j = 1
    shift1 = 0
    trans = 0
    n = len(chars)
    while True:
        if j >= n:
            break
        tmp = chars[j]
        tmp = tmp >> shift1
        tmp1 = tmp
        if shift1 >= 0x10:
            shift1 -= 0x10
            if shift1 > 0:
                tmp1 = (trans | ((chars[j] << (9 - shift1)) & 0x1FF))
                if (tmp1 & 0xFF) == 0xFF:
                    break
                if tmp1 != 0 and tmp1 != 1:
                    uncomp.append(tmp1)
        else:
            tmp1 = ((chars[j] >> shift1) & 0x1FF)
            if (tmp1 & 0xFF) == 0xFF:
                break
            if tmp1 != 0 and tmp1 != 1:
                uncomp.append(tmp1)
            shift1 += 9
            if shift1 < 0x10:
                trans = (chars[j] >> shift1) & 0x1FF
                shift1 += 9
            j += 1
    return uncomp


def encode_string(chars, key=0, pad_to_even=False):
    """chars: list of ints INCLUDING trailing 0xFFFF. Encodes with rolling key."""
    out = list(chars)
    k = key
    for i in range(len(out)):
        out[i] = (out[i] ^ k) & 0xFFFF
        k = ROL(k, 3)
    return out


def parse_file(data):
    """Returns dict with entries (list of u16 lists, terminator included),
    keys (per entry, original), unknowns, num_sections, section_offsets, tail."""
    num_sections, num_entries = struct.unpack_from('<HH', data, 0)
    size0 = struct.unpack_from('<I', data, 4)[0]
    section_offsets = list(struct.unpack_from('<%dI' % num_sections, data, 12))
    sec = section_offsets[0]
    sec_size = struct.unpack_from('<I', data, sec)[0]
    entries = []
    keys = []
    unknowns = []
    pos = sec + 4
    for i in range(num_entries):
        off, cnt, unk = struct.unpack_from('<IHH', data, pos)
        pos += 8
        raw = list(struct.unpack_from('<%dH' % cnt, data, sec + off))
        entries.append(decode_string(raw))
        keys.append(first_key(raw))
        unknowns.append(unk)
    tail = b''
    if num_sections > 1:
        tail = data[section_offsets[1]:]
    return dict(entries=entries, keys=keys, unknowns=unknowns,
                num_sections=num_sections, section_offsets=section_offsets,
                tail=tail, size0=size0, sec_size=sec_size,
                total_size=len(data))


def build_file(info, entries, unknowns=None, keys=None):
    """Rebuild a text file. entries: list of u16 lists (terminator 0xFFFF).
    Uses key=0 (plaintext) unless keys given."""
    n = len(entries)
    if unknowns is None:
        unknowns = info['unknowns'][:n] + [0] * max(0, n - len(info['unknowns']))
    if keys is None:
        keys = list(info.get('keys', []))
    if len(keys) < n:
        keys = keys + [0] * (n - len(keys))
    # section layout: 4 + 8*n header, then data, padded to 4
    padded = []
    for e in entries:
        e = list(e)
        if not e or e[-1] != 0xFFFF:
            e.append(0xFFFF)
        padded.append(e)
    off = 4 + 8 * n
    offsets = []
    blob = bytearray()
    for i, e in enumerate(padded):
        offsets.append(off + len(blob))
        enc = encode_string(e, keys[i])
        blob += struct.pack('<%dH' % len(enc), *enc)
    while (len(blob) + off) % 4:
        blob += b'\x00\x00'
    sec_size = off + len(blob)
    sec = bytearray()
    sec += struct.pack('<I', sec_size)
    for i, e in enumerate(padded):
        sec += struct.pack('<IHH', offsets[i], len(e), unknowns[i] if i < len(unknowns) else 0)
    sec += blob
    # header
    num_sections = info['num_sections']
    hdr = bytearray()
    hdr += struct.pack('<HHI', num_sections, n, sec_size)
    hdr += struct.pack('<I', 0)  # unknown at 0x08
    hdr += struct.pack('<I', 12 + 4 * num_sections)  # section 0 offset
    if num_sections > 1:
        hdr += struct.pack('<%dI' % (num_sections - 1), *([0] * (num_sections - 1)))
    out = bytes(hdr) + bytes(sec) + info.get('tail', b'')
    if num_sections > 1:
        base = 12 + 4 * num_sections + sec_size
        out = bytearray(out)
        struct.pack_into('<I', out, 12 + 4, base)
        out = bytes(out)
    return out


def decode_text(chars):
    """Convert decoded u16 list to a python string, using game escapes."""
    out = []
    i = 0
    while i < len(chars):
        c = chars[i]
        if c == 0xFFFF:
            break
        if c == 0xFFFE:
            # special: \vXXXX then count then codes
            out.append('[N]')
            i += 1
            continue
        if 0x20 < c <= 0xFFF0 and c != 0xF000:
            out.append(chr(c))
        else:
            out.append('[%04X]' % c)
        i += 1
    return ''.join(out)


def encode_text(s):
    """Inverse of decode_text for simple [XXXX] escapes and [N]."""
    out = []
    i = 0
    while i < len(s):
        if s[i] == '[':
            j = s.find(']', i)
            if j != -1:
                tok = s[i + 1:j]
                if tok == 'N':
                    out.append(0xFFFE); i = j + 1; continue
                if len(tok) == 4:
                    try:
                        out.append(int(tok, 16)); i = j + 1; continue
                    except ValueError:
                        pass
        out.append(ord(s[i]))
        i += 1
    out.append(0xFFFF)
    return out


if __name__ == '__main__':
    import sys
    p = sys.argv[1]
    data = open(p, 'rb').read()
    info = parse_file(data)
    print('sections', info['num_sections'], 'entries', len(info['entries']),
          'size', len(data), 'tail', len(info['tail']))
    for i, e in enumerate(info['entries'][:10]):
        print(i, len(e), repr(decode_text(e))[:300])
