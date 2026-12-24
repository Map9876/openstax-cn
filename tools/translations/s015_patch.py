# -*- coding: utf-8 -*-
"""S015 polish patch: section title pages, figure captions, missed paragraphs."""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from s015_core import *
S015P = P
from s015_headings import H2, H34

PATCH = {
'7-chapter-review': {
 'blk-00003': H34(B_R := load('7-chapter-review')['blocks'][0]['en'], '计数乘法法则') if False else None,
},
}
def patch(slug, updates):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p))
    B = {b['id']: b['en'] for b in d['blocks']}
    tr = json.load(open(f'data/translations/{BOOK}/{slug}.json'))
    for bid, fn in updates.items():
        assert bid in B, (slug, bid)
        z = fn(B[bid]) if callable(fn) else fn
        tr['blocks'][bid] = z
    for b in d['blocks']:
        if b['id'] in updates:
            b['zh'] = tr['blocks'][b['id']]
            b['text_zh'] = clean(b['zh'])
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('patched', slug, len(updates))

def h34(en, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + zh + m.group(3), en, count=1)

# 7-chapter-review h4
patch('7-chapter-review', {'blk-00003': lambda en: h34(en, '计数乘法法则')})

# section title pages that contain <span class="os-text"> plus <span class="os-number">
SEC = {
 '8-1-gathering-and-organizing-data': '8.1 收集与整理数据',
 '8-2-visualizing-data': '8.2 数据可视化',
 '8-3-mean-median-and-mode': '8.3 平均数、中位数与众数',
 '8-4-range-and-standard-deviation': '8.4 极差与标准差',
 '8-5-percentiles': '8.5 百分位数',
 '8-6-the-normal-distribution': '8.6 正态分布',
 '8-7-applications-of-the-normal-distribution': '8.7 正态分布的应用',
}
for slug, zh in SEC.items():
    d = load(slug)
    bid = [b['id'] for b in d['blocks'] if b['tag']=='h2' and b['id'].startswith('page_')][0]
    patch(slug, {bid: lambda en, z=zh: re.sub(r'(<span[^>]*class="os-text"[^>]*>)[^<]*(</span>)', lambda m: m.group(1) + z + m.group(2), en)})

# 8-introduction: fix duplicated figure label
patch('8-introduction', {'fig-00001': lambda en: fig(en, '统计学可用于决定体育明星的公平薪酬。（来源：“Jasmine Powell goes up for a shot in a game against Jacksonville”，作者 Lorie Shaull/Flickr，CC BY 2.0）')})

# 8-introduction section title
patch('8-introduction', {'page_d910e115-713d-469c-b349-2ffb572c6cf2_titlecreatedbycookbook': lambda en: en.replace('Introduction', '导言')})

# 8-6 missed paragraph
s = '8-6-the-normal-distribution'
patch(s, {'para-00007': S015P(load(s)['blocks'][0]['en'] if False else {b['id']:b['en'] for b in load(s)['blocks']}['para-00007'],
    '我们仍然看出 70 是一次非常不寻常的观测，尽管另一次试验很接近（那次有 68 次正面）。现在，分布的轮廓更加清晰了：它呈对称的钟形，中间高、两侧低，极端结果越来越少见。')})
