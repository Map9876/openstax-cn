# -*- coding: utf-8 -*-
"""Rebuild exercise pages from per-paragraph Chinese translations.
Q maps: problem number -> list of Chinese paragraph strings.
Use [M0], [M1] ... as placeholders for <span class="os-math-in-para"><math>...</math></span> in order.
Any non-Chinese English text outside tags/math in a paragraph triggers an assertion.
"""
import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page

def align(slug, Q, title_zh='习题'):
    d=load_page(slug)
    zh={}
    num_to_id={}
    for b in d['blocks'][2:]:
        m=re.search(r'os-number[^>]*>(\d+)<',b['en'])
        assert m, b['id']
        num_to_id[int(m.group(1))]=b['id']
    assert set(Q)==set(num_to_id), (set(num_to_id)-set(Q), set(Q)-set(num_to_id))
    prefix=slug.split('-')[0]
    zh['title-'+slug]=f'<h2 data-type="document-title"><span class="os-number">{prefix}</span> <span class="os-text">{title_zh}</span></h2>'
    zh['blk-00001']='<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">'+title_zh+'</span></h2>'
    for num,bid in num_to_id.items():
        en=d['blocks'][[x['id'] for x in d['blocks']].index(bid)]['en']
        maths=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',en)
        paras=Q[num]
        pids=re.findall(r'<p id="([^"]+)">',en)
        assert len(pids)==len(paras), (slug,num,len(pids),len(paras))
        out=[]
        for p in paras:
            def sub(m):
                i=int(m.group(1))
                assert i<len(maths), (slug,num,i,len(maths))
                return maths[i]
            out.append(re.sub(r'\[M(\d+)\]',sub,p))
        head=en[:en.index('<div class="os-problem-container">')]
        head=re.sub(r'aria-label="Go to (\d+)"',r'aria-label="转到 \1"',head)
        zh[bid]=head+'<div class="os-problem-container">\n'+'\n'.join(f'<p id="{pid}">{txt}</p>' for pid,txt in zip(pids,out))+'\n</div></div>'
    save(slug,title_zh,zh)
