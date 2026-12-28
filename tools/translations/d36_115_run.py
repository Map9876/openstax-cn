# -*- coding: utf-8 -*-
"""D36-115 batch translator: Biology for AP® Courses 2e (36 pages)."""
import json, os, re, sys
import html as H
sys.path.insert(0, 'tools/translations')
import d36_115_manual as M
import d36_114_core as C
import d36_114_patch as P
import d36_114_qa as Q

E = C.E
BOOK = 'biology-ap-courses-2e'
BASE = 'biology-ap-courses'
SLUGS = [l.strip() for l in open('/tmp/d36_115_slugs.txt') if l.strip()]

# Load reviewed section titles from 1e translated title blocks
for p in json.load(open(f'data/books/{BASE}/toc.json'))['pages']:
    if not re.match(r'^\d+\.\d+\s', p['title']):
        continue
    d = json.load(open(f'data/books/{BASE}/pages/{p["slug"]}.json'))
    en = re.search(r'class="os-text"[^>]*>([^<]+)</span>', d['blocks'][0]['en'])
    zh = re.search(r'class="os-text"[^>]*>([^<]+)</span>', d['blocks'][0]['zh'])
    if en and zh:
        k = re.sub(r'^\d+\.\d+\s*', '', en.group(1).replace('\xa0', ' ').strip())
        v = re.sub(r'^\d+\.\d+\s*', '', zh.group(1).strip())
        if not re.search(r'[A-Za-z]{4}', v):
            M.SECTION_ZH[k] = v

REG = json.load(open('data/registry/books.json'))
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))

BY1 = {}
OLDTR = {}
for slug in SLUGS:
    if os.path.exists(f'data/books/{BASE}/pages/{slug}.json'):
        BY1[slug] = {x['id']: x for x in json.load(open(f'data/books/{BASE}/pages/{slug}.json'))['blocks']}
        if os.path.exists(f'data/translations/{BASE}/{slug}.json'):
            OLDTR[slug] = json.load(open(f'data/translations/{BASE}/{slug}.json'))['blocks']

def title_zh(slug):
    return M.TITLES.get(slug) or E.tr_heading(TOC['by_slug'][slug]['title'])

def normalize(en, tag):
    if tag == 'div' and 'os-figure' in en:
        z = en
        z = re.sub(r'<figure([^>]*)>', lambda m: '<figure' + re.sub(r'\s+class="[^"]*"', '', m.group(1)) + '>', z, count=1)
        return z
    if tag == 'table':
        return re.sub(r'(<(?:table|tr|td|th)\b[^>]*) class="ost-tag-[^"]*"', r'\1', en)
    return en

def translate_block(b, slug, tz):
    key = (slug, b['id'])
    if key in M.BLOCKS:
        return M.BLOCKS[key]
    fig = M.translate_figure(key, b['en'])
    if fig:
        return fig
    # Reuse reviewed 1e Chinese when the source English is identical
    b1 = BY1[slug].get(b['id']) if os.path.exists(f'data/books/{BASE}/pages/{slug}.json') else None
    if b1 is not None and normalize(b1['en'], b1['tag']).replace('\xa0', ' ').strip() == normalize(b['en'], b['tag']).replace('\xa0', ' ').strip():
        if b['id'].startswith('title-'):
            return E.text_node(b['en'], tz)
        if b['id'].startswith('page_') and b['id'].endswith('_titlecreatedbycookbook'):
            return re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                          lambda x: x.group(1) + (tz.split(' ', 1)[1] if ' ' in tz else tz) + x.group(3), b['en'])
        zhold = OLDTR[slug][b['id']]
        if b['tag'] == 'div' and 'os-figure' in b['en']:
            zhold = re.sub(r'(<figure[^>]*)\s+class="ost-tag-[^"]*"', r'\1', zhold)
        elif b['tag'] == 'table':
            zhold = re.sub(r'(<(?:table|tr|td|th)\b[^>]*) class="ost-tag-[^"]*"', r'\1', zhold)
        return zhold
    if key == ('3-science-practice-challenge-questions', 'fs-id1166171684972') or (slug == '3-science-practice-challenge-questions' and b['id'] == 'fs-id1166171684972'):
        base_zh = json.load(open(f'data/translations/{BASE}/{slug}.json'))['blocks'][b['id']]
        # Remove the paragraph dropped in 2e and apply the edited B question
        base_zh = re.sub(r'<p id="fs-id1166168141929">[\s\S]*?</p>\s*', '', base_zh)
        return base_zh.replace('以及课程框架中承认「复制并不完美」', '以及「复制并非完美」这一认识')
    if b['id'] in ('blk-00005', 'blk-00043') and b['tag'] == 'table':
        return M.translate_standard_table(b['en'])
    if b['tag'] == 'table' and 'ost-reading-discard' in b['en']:
        return M.translate_standard_table(b['en'])
    # Fallback: apply the D36-114 engine + postprocessing
    return P.post(Q.apply(E.translate_block(b, tz)))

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
            key = (slug, b['id'])
            manual = key in M.BLOCKS or M.translate_figure(key, b['en']) or b['id'] == 'fs-id1166171684972' and slug == '3-science-practice-challenge-questions'
            b1 = BY1[slug].get(b['id'])
            same = (b1 is not None and normalize(b1['en'], b1['tag']).replace('\xa0', ' ').strip() == normalize(b['en'], b['tag']).replace('\xa0', ' ').strip())
            if manual or same or (b['tag'] == 'table' and 'ost-reading-discard' in b['en']):
                zh = translate_block(b, slug, tz)
            else:
                zh = P.post(Q.apply(E.translate_block(b, tz)))
            if not zh or not zh.strip():
                raise RuntimeError(f'empty zh for {slug}/{b["id"]}')
            b['zh'] = zh
            b['text_zh'] = E.clean(zh)
            tr['blocks'][b['id']] = zh
        if write:
            d['status'] = 'translated'
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        total += len(d['blocks'])
        print(f'{"✓" if write else "·"} {slug}: {len(d["blocks"])} blocks -> {tz}')
    print('TOTAL', total, 'blocks across', len(SLUGS), 'pages')
    pages_dir = f'data/books/{BOOK}/pages'
    translated = sum(1 for f in os.listdir(pages_dir) if f.endswith('.json')
                     and json.load(open(os.path.join(pages_dir, f))).get('status') == 'translated')
    TOC['translated_pages'] = translated
    for b in REG['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = translated
    if write:
        json.dump(TOC, open(f'data/books/{BOOK}/toc.json', 'w'), ensure_ascii=False, indent=2)
        json.dump(REG, open('data/registry/books.json', 'w'), ensure_ascii=False, indent=2)
    print('translated_pages=', translated)

if __name__ == '__main__':
    run('--check' not in sys.argv)
