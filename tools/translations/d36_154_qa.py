# -*- coding: utf-8 -*-
"""D36-154: vocabulary completion pass on Chinese html translations."""
import glob, json, re, sys
from collections import Counter
sys.path.insert(0, 'tools/translations')
import d36_154_engine as eng

BOOK = 'calculus-volume-3'
SLUGS = set('''6-key-terms 6-key-equations 6-key-concepts 6-review-exercises 7-introduction
7-1-second-order-linear-equations 7-2-nonhomogeneous-linear-equations 7-3-applications
7-4-series-solutions-of-differential-equations 7-chapter-review 7-key-terms 7-key-equations
7-key-concepts 7-review-exercises a-table-of-integrals b-table-of-derivatives
c-review-of-pre-calculus answer-key chapter-1 chapter-2 chapter-3 chapter-4 chapter-5
chapter-6 chapter-7 index preface 1-introduction 1-1-parametric-equations
1-2-calculus-of-parametric-curves 1-3-polar-coordinates
1-4-area-and-arc-length-in-polar-coordinates 1-5-conic-sections 1-chapter-review
1-key-terms 1-key-equations'''.split())

def collect_chinese_words():
    c = Counter()
    for p in glob.glob(f'data/books/{BOOK}/pages/*.json'):
        slug = p.rsplit('/', 1)[-1][:-5]
        if slug not in SLUGS: continue
        d = json.load(open(p, encoding='utf-8'))
        for b in d['blocks']:
            t = eng.PROTECT.sub(' ', b['en'])
            t = re.sub(r'<[^>]+>', ' ', t)
            for w in re.findall(r'[A-Za-z][A-Za-z’\'-]{2,}', t):
                c[w.lower()] += 1
    return c

if __name__ == '__main__':
    c = collect_chinese_words()
    missing = Counter({w: n for w, n in c.items() if w not in eng.LEX.WORD and w not in eng.KEEP_LOWER and w not in eng.KEEP_PROPER_LOWER})
    print('unique', len(c), 'missing', len(missing), 'tokens', sum(missing.values()))
    for w, n in missing.most_common(250):
        print(f'{n:5d} {w}')
