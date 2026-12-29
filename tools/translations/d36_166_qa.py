# -*- coding: utf-8 -*-
"""D36-166 QA: inspect alignment, language coverage and structural integrity."""
import json, os, re, sys, collections, html
sys.path.insert(0, 'tools/translations')
import d36_166_titles as T

BOOK='clinical-nursing-skills'; PDIR=f'data/books/{BOOK}/pages'; TDIR=f'data/translations/{BOOK}'
SLUGS=list(T.TITLES.keys())

def clean(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'\x01\d+\x02',' ',html.unescape(h)))).strip()

def main():
    all_lat=collections.Counter(); rows=[]
    bad_tag=[]
    for s in SLUGS:
        P=json.load(open(f'{PDIR}/{s}.json')); Tr=json.load(open(f'{TDIR}/{s}.json'))
        ids=[b['id'] for b in P['blocks']]
        assert ids == list(Tr['blocks'].keys()), s
        assert P['title']['zh'] == Tr['title_zh'], s
        assert P['status']=='translated', s
        for b in P['blocks']:
            z=Tr['blocks'][b['id']]
            assert b['zh']==z and b['text_zh']==clean(z), (s,b['id'])
            assert re.search(r'[\u4e00-\u9fff]', z), (s,b['id'],'no Chinese',z[:120])
            all_lat.update(w.lower() for w in re.findall(r'[A-Za-z]{4,}', clean(z)))
        lat=sum(len(re.findall(r'[A-Za-z]{4,}',clean(z))) for z in Tr['blocks'].values())
        rows.append((s,len(ids),lat))
    print('PAGES',len(rows),'BLOCKS',sum(r[1] for r in rows),'RESIDUAL',sum(r[2] for r in rows))
    for s,n,l in rows: print(f'{s:58s} {n:3d} {l:4d}')
    print('TOP RESIDUAL:',all_lat.most_common(80))
if __name__=='__main__': main()
