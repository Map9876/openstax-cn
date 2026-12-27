# -*- coding: utf-8 -*-
"""D36-101 装配：写入 biology 页面层与译文层，并同步 registry/toc 的 translated_pages。"""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_101_engine as E
from d36_101_headings import HEADINGS

BOOK = 'biology'
SLUGS = [l.strip() for l in open('/tmp/d36_101_slugs.txt') if l.strip()]
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))

def title_zh(slug):
    meta = TOC['by_slug'][slug]
    ch = slug.split('-')[0]
    title = meta['title']
    if slug.endswith('-introduction'): return '引言'
    if slug.endswith('-key-terms'): return '关键术语'
    if slug.endswith('-chapter-summary'): return '本章小结'
    if slug.endswith('-visual-connection-questions'): return '视觉关联题'
    if slug.endswith('-review-questions'): return '复习题'
    if slug.endswith('-critical-thinking-questions'): return '批判性思考题'
    rest = re.sub(r'^\d+(?:\.\d+)?\s*', '', title)
    name = HEADINGS.get(rest) or HEADINGS.get(title) or E.tr_text(rest)
    if re.match(r'^\d+\.\d+\s', title):
        sec = title.split(' ', 1)[0]
        return sec + ' ' + name
    return name

def run():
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
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        total += len(d['blocks'])
        print(f'✓ {slug}: {len(d["blocks"])} blocks')
    print(f'TOTAL {total} blocks across {len(SLUGS)} pages')

if __name__ == '__main__':
    run()
