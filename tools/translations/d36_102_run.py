# -*- coding: utf-8 -*-
"""D36-102 装配：写入 biology 页面层与译文层，并同步 registry/toc 的 translated_pages。"""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_102_engine as E
from d36_102_headings import HEADINGS

BOOK = 'biology'
SLUGS = [l.strip() for l in open('/tmp/d36_102_slugs.txt') if l.strip()]
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))

def title_zh(slug):
    meta = TOC['by_slug'][slug]
    title = meta['title']
    if slug == 'index': return '索引'
    if slug == 'preface': return '前言'
    if slug.endswith('-introduction'): return '引言'
    if slug.endswith('-key-terms'): return '关键术语'
    if slug.endswith('-chapter-summary'): return '本章小结'
    if slug.endswith('-visual-connection-questions'): return '视觉关联题'
    if slug.endswith('-review-questions'): return '复习题'
    if slug.endswith('-critical-thinking-questions'): return '批判性思考题'
    return HEADINGS.get(title, E.tr_heading(title))

def run(write=True):
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    total = 0
    for slug in SLUGS:
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        d = json.load(open(pp))
        tz = title_zh(slug)
        d['title']['zh'] = tz
        tr = {'title_zh': tz, 'blocks': {}}
        for b in d['blocks']:
            zh = E.translate_block(b, tz)
            zh = re.sub(r'([，。；：、！？）])\1+', r'\1', zh)
            b['zh'] = zh
            b['text_zh'] = E.clean(zh)
            tr['blocks'][b['id']] = zh
        if write:
            d['status'] = 'translated'
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        total += len(d['blocks'])
        print(f'{"✓" if write else "·"} {slug}: {len(d["blocks"])} blocks -> {tz}')
    print(f'TOTAL {total} blocks across {len(SLUGS)} pages')

if __name__ == '__main__':
    run('--check' not in sys.argv)
