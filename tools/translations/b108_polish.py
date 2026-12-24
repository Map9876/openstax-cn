# -*- coding: utf-8 -*-
"""Localize figure aria-label prefix and empty wrapping spans in B108 translations."""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from b108_core import load, clean, fix_attrs, save

SLUGS = [
 ('13-3-protists', '13.3 原生生物'),
 ('13-4-fungi', '13.4 真菌'),
 ('13-key-terms', '关键术语'),
 ('13-chapter-summary', '章节小结'),
 ('13-visual-connection-questions', '图文关联题'),
 ('13-review-questions', '复习题'),
 ('13-critical-thinking-questions', '批判性思维题'),
 ('14-introduction', '导言'),
 ('14-1-the-plant-kingdom', '14.1 植物界'),
 ('14-2-seedless-plants', '14.2 无种子植物'),
 ('14-3-seed-plants-gymnosperms', '14.3 种子植物：裸子植物'),
 ('14-4-seed-plants-angiosperms', '14.4 种子植物：被子植物'),
]
def polish(h):
    z = fix_attrs(h)
    z = z.replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
    z = re.sub(r'<(?!br\b|img\b|hr\b)([a-zA-Z0-9-]+)\b[^>]*>\s*</\1>', '', z)
    return z
for slug, title in SLUGS:
    d = load(slug)
    for b in d['blocks']:
        b['zh'] = polish(b['zh'])
        b['text_zh'] = clean(b['zh'])
    json.dump(d, open(f'data/books/concepts-biology/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    tr = {'title_zh': title, 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    json.dump(tr, open(f'data/translations/concepts-biology/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('polished', slug)
