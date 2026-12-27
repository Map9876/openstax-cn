# -*- coding: utf-8 -*-
"""D36-109 装配：写入 biology-ap-courses 页面层与译文层，并同步 registry/toc 的 translated_pages。"""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_109_engine as E
import d36_109_post as P
import d36_109_polish as Q
import d36_109_fix_grammar as G
from d36_109_headings import HEADINGS

BOOK = 'biology-ap-courses'
SLUGS = [l.strip() for l in open('/tmp/d36_109_slugs.txt') if l.strip()]
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
REG = json.load(open('data/registry/books.json'))

def title_zh(slug):
    meta = TOC['by_slug'][slug]
    title = meta['title'].replace('\xa0', ' ').replace('&nbsp;', ' ').strip()
    if title == 'Introduction': return '引言'
    if title == 'Key Terms': return '关键术语'
    if title == 'Chapter Summary': return '本章小结'
    if title == 'Review Questions': return '复习题'
    if title == 'Critical Thinking Questions': return '批判性思考题'
    if title == 'Science Practice Challenge Questions': return '科学实践挑战题'
    if title.startswith('Test Prep for AP'): return 'AP® 课程备考'
    return HEADINGS.get(title, E.tr_heading(title))

def translate_block(b, tz):
    en = b['en']
    zh = E.translate_block(b, tz)
    en_flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', en)).replace('\xa0', ' ').strip()
    for k, v in P.SENTENCES:
        if k in en_flat:
            zk = E.tr_html(k)
            zk_plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', zk)).strip()
            zh = zh.replace(zk, v).replace(zk_plain, v).replace(E.tr_text(k), v)
    zh = P.cleanup(zh)
    zh = Q.polish(zh)
    zh = G.polish(zh)
    zh = re.sub(r'([，。；：、！？）])\1+', r'\1', zh)
    zh = zh.replace('AP®®', 'AP®').replace('AP ®', 'AP®')
    return zh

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
            zh = translate_block(b, tz)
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
    pages_dir = f'data/books/{BOOK}/pages'
    translated = sum(1 for f in os.listdir(pages_dir) if f.endswith('.json')
                     and json.load(open(os.path.join(pages_dir, f))).get('status') == 'translated')
    TOC['translated_pages'] = translated
    for b in REG['books']:
        if b['slug'] == BOOK: b['translated_pages'] = translated
    if write:
        json.dump(TOC, open(f'data/books/{BOOK}/toc.json', 'w'), ensure_ascii=False, indent=2)
        json.dump(REG, open('data/registry/books.json', 'w'), ensure_ascii=False, indent=2)
    print(f'translated_pages={translated}')

if __name__ == '__main__':
    run('--check' not in sys.argv)
