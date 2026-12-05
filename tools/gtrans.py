"""Google Translate helper (free web endpoint + deep-translator fallback)."""
import time, requests, re

class Translator:
    HTTP_URL = "https://clients5.google.com/translate_a/t"
    def __init__(self, source='en', target='pt', retries=4):
        self.source = source; self.target = target; self.retries = retries
    def _http(self, text):
        r = requests.get(self.HTTP_URL, params=[('client','dict-chrome-ex'),('sl',self.source),('tl',self.target),('q',text)],
                         timeout=90, headers={'User-Agent':'Mozilla/5.0'})
        if r.status_code != 200:
            raise RuntimeError(f'HTTP {r.status_code}')
        data = r.json()
        if isinstance(data, str): return data
        if isinstance(data, list):
            if data and isinstance(data[0], list):
                return ''.join(str(seg[0]) for seg in data if seg)
            return ''.join(str(x) for x in data)
        if isinstance(data, dict):
            for k in ('sentences','translation','result'):
                if k in data: return self._flatten(data[k])
        raise RuntimeError('shape')
    def _deep(self, text):
        from deep_translator import GoogleTranslator
        out = GoogleTranslator(source=self.source, target=self.target).translate(text)
        if out is None: raise RuntimeError('empty')
        return out
    @staticmethod
    def _flatten(d):
        if isinstance(d, str): return d
        if isinstance(d, list): return ''.join(Translator._flatten(x) for x in d)
        if isinstance(d, dict): return Translator._flatten(d.get('trans',''))
        return str(d)
    def translate(self, text):
        if not text.strip(): return text
        errs = []
        for fn in (self._http, self._deep):
            for attempt in range(self.retries):
                try:
                    out = fn(text)
                    if out and out.strip(): return out
                    raise RuntimeError('empty')
                except Exception as e:
                    errs.append(f'{fn.__name__}: {e}')
                    if attempt < self.retries - 1: time.sleep(min(2**attempt, 8))
        raise RuntimeError('translation failed: ' + ' | '.join(errs[-3:]))
