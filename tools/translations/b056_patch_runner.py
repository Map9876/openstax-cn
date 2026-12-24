# -*- coding: utf-8 -*-
"""把 b056_patch.py 中 PATCH 的逐句译文应用到已有章节页面。"""
import sys, re
sys.path.insert(0, 'tools/translations')
from b056_core import load_page, tr, finish, title_block, kicker
from b056_patch import PATCH
from b056_helper import GLOBAL

for ch, ov in PATCH.items():
    slug = f'chapter-{ch}'
    d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
    zh = {'title-' + slug: title_block(slug, '21', f'第 {ch} 章'), 'blk-00001': kicker(f'第 {ch} 章')}
    for bid, en in by.items():
        if bid.startswith('title-') or bid == 'blk-00001': continue
        z = tr(en, list(GLOBAL) + ov.get(bid, []))
        m = re.search(r'aria-label="Go to (\d+)"', z)
        if m: z = z.replace(m.group(0), f'aria-label="前往第 {m.group(1)} 题"')
        zh[bid] = z
    finish(slug, f'第 {ch} 章', zh)
