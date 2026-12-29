# -*- coding: utf-8 -*-
"""D36-183: verified English sentence -> Chinese sentence pairs from math corpus."""
import re, glob, os, json, collections, html

def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

def zh_ok(a, b):
    w = set(re.findall(r'[A-Za-z]{4,}', a.lower()))
    if not w or len(re.findall(r'[A-Za-z]{4,}', b)) > 8: return False
    return len(w & set(re.findall(r'[A-Za-z]{4,}', b.lower()))) >= min(2, len(w))

SENT_RE = re.compile(r'(?<=[.!?])\s+(?=[A-Z(])')
_c = collections.defaultdict(collections.Counter)
for _bk in ['college-algebra', 'college-algebra-2e', 'algebra-and-trigonometry',
            'algebra-and-trigonometry-2e', 'calculus-volume-1', 'contemporary-mathematics']:
    for _p in glob.glob(f'data/translations/{_bk}/*.json'):
        _slug = os.path.basename(_p)[:-5]
        _fp = f'data/books/{_bk}/pages/{_slug}.json'
        if not os.path.exists(_fp): continue
        try:
            _d = json.load(open(_p, encoding='utf-8'))
            _pg = json.load(open(_fp, encoding='utf-8'))
        except Exception: continue
        _by = {b['id']: b['en'] for b in _pg['blocks']}
        for _k, _v in _d['blocks'].items():
            if _k not in _by or not isinstance(_v, str): continue
            _pe, _pz = SENT_RE.split(norm(_by[_k])), SENT_RE.split(norm(_v))
            if 2 <= len(_pe) <= 25 and len(_pe) == len(_pz):
                for _a, _b in zip(_pe, _pz):
                    if 18 <= len(_a) <= 300 and 5 <= len(_b) <= 350 and zh_ok(_a, _b):
                        _c[_a.strip().lower()][_b.strip()] += 1
SENTENCES = {k: c.most_common(1)[0][0] for k, c in _c.items()}
