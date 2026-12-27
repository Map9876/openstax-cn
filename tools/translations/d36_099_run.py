# -*- coding: utf-8 -*-
"""D36-099 装配：把中英逐块对齐结果写入 biology 页面层与译文层。"""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_099_engine as E
from d36_099_dict import HEADINGS

BOOK = 'biology'
SLUGS = [l.strip() for l in open('/tmp/d36_099_slugs.txt') if l.strip()]

TITLES = {}
for s in SLUGS:
    toc = json.load(open(f'data/books/{BOOK}/toc.json'))
    ch, title = toc['by_slug'][s]['chapter'], toc['by_slug'][s]['title']
    if s.endswith('-introduction'):
        TITLES[s] = '引言'
    elif s.endswith('-key-terms'):
        TITLES[s] = '关键术语'
    elif s.endswith('-chapter-summary'):
        TITLES[s] = '本章小结'
    elif s.endswith('-visual-connection-questions'):
        TITLES[s] = '视觉关联题'
    elif s.endswith('-review-questions'):
        TITLES[s] = '复习题'
    elif s.endswith('-critical-thinking-questions'):
        TITLES[s] = '批判性思考题'
    else:
        chnum = s.split('-')[0]
        TITLES[s] = chnum + '.' + HEADINGS.get(re.sub(r'^\d+\.\d+\s*', '', title), E.tr_heading(title))

def run():
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    total = 0
    for slug in SLUGS:
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            print('MISSING', slug)
            continue
        d = json.load(open(pp))
        title_zh = TITLES[slug]
        if slug[:2].isdigit():
            m = re.match(r'^\d+\.(?:\d+\.)?\s*(.*)$', title_zh)
            if m:
                title_zh = slug.split('-')[0] + '.' + m.group(1)
        d['title']['zh'] = title_zh
        tr = {'title_zh': title_zh, 'blocks': {}}
        for b in d['blocks']:
            zh = E.translate_block(b, title_zh)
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
