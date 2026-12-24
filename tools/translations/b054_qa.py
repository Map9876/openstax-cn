# -*- coding: utf-8 -*-
"""对已生成译文做文本节点级英文残留修补；输入 (slug, bid, pairs) 列表。"""
import sys, re, json
sys.path.insert(0,'tools/translations')
from b054_core import tr, load_page, save

def patch(items):
    by_slug = {}
    for slug, bid, pairs in items:
        if slug not in by_slug:
            d = load_page(slug)
            by_slug[slug] = (d, {b['id']: b for b in d['blocks']})
        d, by = by_slug[slug]
        src = by[bid]['zh']
        out = tr(src, pairs)
        if out == src:
            print('NOCHANGE', slug, bid)
        by[bid]['zh'] = out
        by[bid]['text_zh'] = re.sub(r'\s+',' ', re.sub('<[^>]+>',' ',out)).strip()
        d['status'] = 'translated'
    for slug, (d, by) in by_slug.items():
        trp = f'data/translations/{d["book"]}/{slug}.json'
        t = json.load(open(trp))
        t['blocks'] = {b['id']: b['zh'] for b in d['blocks']}
        json.dump(t, open(trp,'w'), ensure_ascii=False, indent=2)
        json.dump(d, open(f'data/books/{d["book"]}/pages/{slug}.json','w'), ensure_ascii=False, indent=2)
        print('PATCHED', slug)
