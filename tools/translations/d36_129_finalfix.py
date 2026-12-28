# -*- coding: utf-8 -*-
"""Final polish: intro outlines, figure labels/term captions, leftover attrs."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, BOOK
from d36_129_short import TITLES
from d36_129_intros import OUTLINE

def build():
    out = {}
    # 1) chapter outlines
    for slug, zhs in OUTLINE.items():
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        m = {b['id']: b['zh'] for b in d['blocks']}
        for b in d['blocks']:
            if b['id'] == 'blk-00003':
                z = b['en']
                it = iter(zhs)
                z = re.sub(r'(<span data-type="" itemprop="" class="os-text">)[^<]*(</span>)',
                           lambda mm: mm.group(1) + next(it) + mm.group(2), z)
                z = re.sub(r'aria-label="Go to Section [^"]*"',
                           lambda mm: 'aria-label="前往' + next(iter(zhs)) + '"', z)
                # order-matched aria-labels
                it2 = iter(zhs)
                z = re.sub(r'aria-label="前往[^"]*"', lambda mm: 'aria-label="前往' + next(it2) + '"', z)
                m[b['id']] = z
        out[slug] = m

    # 2) figure caption labels + ⟦...⟧ placeholders & aria-label localization
    for slug in ['9-4-ethical-issues-in-the-provision-of-health-care',
                 '10-1-more-telecommuting-or-less',
                 '10-4-robotics-artificial-intelligence-and-the-workplace-of-the-future',
                 '11-3-becoming-an-ethical-professional']:
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        m = out.setdefault(slug, {b['id']: b['zh'] for b in d['blocks']})
        for b in d['blocks']:
            if 'os-figure' in b['en']:
                z = b['zh']
                z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
                z = z.replace('<span class="os-title-label">Figure</span>', '<span class="os-title-label">图 </span>')
                z = z.replace('⟦福布斯⟧', '《福布斯》')
                z = z.replace('⟦远程工作⟧', '远程工作').replace('⟦人工智能⟧', '人工智能')
                z = z.replace('⟦自动化⟧', '自动化').replace('⟦机器人技术⟧', '机器人技术')
                z = re.sub(r'aria-label="Click to enlarge image of [^"]*"', 'aria-label="点击放大图片"', z)
                m[b['id']] = z
    return out

if __name__ == '__main__':
    apply(build(), TITLES)
