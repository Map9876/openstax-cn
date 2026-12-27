# -*- coding: utf-8 -*-
"""D36-104 装配：写入 biology-ap-courses 页面层与译文层，并同步 registry/toc 的 translated_pages。"""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_104_engine as E
from d36_104_phrases import SENTENCES
from d36_104_post import FULL
from d36_104_headings import HEADINGS

BOOK = 'biology-ap-courses'
SLUGS = [l.strip() for l in open('/tmp/d36_104_slugs.txt') if l.strip()]
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))

def title_zh(slug):
    meta = TOC['by_slug'][slug]
    title = meta['title'].replace('\xa0', ' ').strip()
    if title == 'Introduction': return '引言'
    if title == 'Key Terms': return '关键术语'
    if title == 'Chapter Summary': return '本章小结'
    if title == 'Review Questions': return '复习题'
    if title == 'Critical Thinking Questions': return '批判性思考题'
    if title == 'Science Practice Challenge Questions': return '科学实践挑战题'
    if title.startswith('Test Prep for AP'): return 'AP® 课程备考'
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
            en_flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip()
            for k, v in SENTENCES:
                if k in en_flat:
                    zh = zh.replace(E.tr_html(k), v).replace(E.tr_text(k), v)
            for k, v in FULL:
                if k in en_flat:
                    zh = zh.replace(E.tr_text(k), v)
                    zz = E.tr_html(k)
                    if zz in zh: zh = zh.replace(zz, v)
                    zplain = re.sub(r'<[^>]+>', ' ', zz)
                    zplain = re.sub(r'\s+', ' ', zplain).strip()
                    if zplain and zplain in zh: zh = zh.replace(zplain, v)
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
