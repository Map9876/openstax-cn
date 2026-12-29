# -*- coding: utf-8 -*-
"""D36-169 QA: alignment, language coverage and structural integrity."""
import json, os, re, sys, collections, html
sys.path.insert(0, 'tools/translations')
import d36_169_titles as T

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = list(T.TITLES.keys())

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'\x01\d+\x02', ' ', h)))).strip()

all_lat = collections.Counter()
rows = []
for s in SLUGS:
    P = json.load(open(f'{PDIR}/{s}.json'))
    Tr = json.load(open(f'{TDIR}/{s}.json'))
    ids = [b['id'] for b in P['blocks']]
    assert ids == list(Tr['blocks'].keys()), s
    assert P['title']['zh'] == Tr['title_zh'], s
    assert P['status'] == 'translated', s
    for b in P['blocks']:
        z = Tr['blocks'][b['id']]
        assert b['zh'] == z and b['text_zh'] == clean(z), (s, b['id'])
        if 'data-type="answer-content"' not in z:
            assert re.search(r'[\u4e00-\u9fff]', z), (s, b['id'], 'no Chinese', z[:120])
        all_lat.update(w.lower() for w in re.findall(r'[A-Za-z]{3,}', clean(z)))
    lat = sum(len(re.findall(r'[A-Za-z]{4,}', clean(z))) for z in Tr['blocks'].values())
    rows.append((s, len(ids), lat))
print('PAGES', len(rows), 'BLOCKS', sum(r[1] for r in rows), 'RESIDUAL', sum(r[2] for r in rows))
for s, n, l in rows:
    print(f'{s:58s} {n:3d} {l:4d}')
print('TOP RESIDUAL:', all_lat.most_common(120))
