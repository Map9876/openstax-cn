# -*- coding: utf-8 -*-
"""对 B052 已译页面做残留英文质检并补齐跨标签未译句。"""
import json, re, sys
sys.path.insert(0,'tools/translations')
from helpers import save, load_page

IGNORE={'Flickr','Wikimedia','Midnightcomm','osseous','Clorox','Freons','CFCs','pH','NaOH','NaCl','NaHSO',
'CaCO','HClO','HBrO','HOCl','HOBr','NaNO','MgSO','HNO','KClO','NaOCl','Mark','limelight','Epsom','Commons',
'Sahar','Atwa','Jarek','Zok','VLSI','Hutcheson','Intel','Murayama','Naotake','Don','Ott','Appendix',
'Teflon','PVC','Arvind','Govindaraj','Daniel','Julie','James','John','Stephanie','Clifford','Terry','Wallace',
'Tums','NaHCO','CsHCO','Louisa','Howard','reynermedia','CaCl','BeCl','HgCl','PbCl','MgCl','TeCl','SbCl',
'ClNO','XeOF','NaIO','KICl','CsIBr','CsBrCl','BrCl','CHCl','AgCl','PbCl'}

def check(slug):
    zh=dict(json.load(open(f'data/translations/chemistry-2e/{slug}.json'))['blocks'])
    bad=[]
    for k,v in zh.items():
        txt=re.sub(r'<[^>]+>',' ',v)
        w=[x for x in re.findall(r'[A-Za-z]{4,}',txt) if x not in IGNORE]
        if w: bad.append((k,' '.join(w)))
    return zh,bad

def patch(slug, fixes):
    zh,bad=check(slug)
    for bid, pairs in fixes.items():
        s=zh[bid]
        for a,b in pairs:
            assert a in s, (slug,bid,a[:100])
            s=s.replace(a,b)
        zh[bid]=s
    save(slug, json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))['title']['zh'], zh)
    _,left=check(slug)
    print(slug[:14], 'left', len(left))
    for k,w in left: print('  ',k,w[:100])

if __name__=='__main__':
    for slug in ['18-6-occurrence-preparation-and-properties-of-carbonates','18-7-occurrence-preparation-and-properties-of-nitrogen','18-8-occurrence-preparation-and-properties-of-phosphorus','18-10-occurrence-preparation-and-properties-of-sulfur','18-12-occurrence-preparation-and-properties-of-the-noble-gases','19-introduction']:
        _,bad=check(slug)
        print('===',slug, len(bad))
        for k,w in bad: print(' ',k,w[:120])
