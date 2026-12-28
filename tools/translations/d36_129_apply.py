# -*- coding: utf-8 -*-
"""D36-129: business-ethics 36 pages batch writer."""
import json, os, re

BOOK = 'business-ethics'
SLUGS = [l.strip() for l in open('/tmp/d36_129_slugs.txt') if l.strip()]
CLEAN = lambda h: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h.replace('\xa0', ' '))).strip()

def apply(zh_map, title_map):
    """zh_map: {slug: {block_id: zh_html}}; title_map: {slug: zh_title}"""
    n = 0
    for slug, blocks in zh_map.items():
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        d = json.load(open(pp))
        tz = title_map.get(slug) or d['title']['zh']
        assert tz, f'missing title_zh for {slug}'
        d['title']['zh'] = tz
        tr = {'title_zh': tz, 'blocks': {}}
        for b in d['blocks']:
            z = blocks.get(b['id'])
            if not z or not str(z).strip():
                raise RuntimeError(f'missing zh: {slug}/{b["id"]} ({b["tag"]}) {b["text_en"][:90]}')
            b['zh'] = z
            b['text_zh'] = CLEAN(z)
            tr['blocks'][b['id']] = z
        d['status'] = 'translated'
        with open(pp, 'w') as f: json.dump(d, f, ensure_ascii=False, indent=2)
        with open(tp, 'w') as f: json.dump(tr, f, ensure_ascii=False, indent=2)
        n += len(d['blocks'])
    print(f'D36-129 applied: {len(zh_map)} pages, {n} blocks')
    # sync translated_pages
    pdir = f'data/books/{BOOK}/pages'
    translated = sum(1 for f in os.listdir(pdir) if f.endswith('.json')
                     and json.load(open(os.path.join(pdir, f))).get('status') == 'translated')
    toc = json.load(open(f'data/books/{BOOK}/toc.json'))
    toc['translated_pages'] = translated
    with open(f'data/books/{BOOK}/toc.json', 'w') as f: json.dump(toc, f, ensure_ascii=False, indent=2)
    reg = json.load(open('data/registry/books.json'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = translated
    with open('data/registry/books.json', 'w') as f: json.dump(reg, f, ensure_ascii=False, indent=2)
    print('translated_pages =', translated)
