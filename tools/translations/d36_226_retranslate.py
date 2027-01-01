# -*- coding: utf-8 -*-
"""Rebuild D36-226 translations from the verified MT cache."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_226_engine as E
import d36_226_run as R
import d36_226_titles as T

BOOK = R.BOOK; PDIR = R.PDIR; TDIR = R.TDIR; SLUGS = R.SLUGS

def rebuild_sentence(s):
    if s in E.CACHE: return E.CACHE[s]
    for part in E.split_sentences(s):
        if part not in E.CACHE:
            z = E.mt(part)
            if re.search(r'[\u4e00-\u9fff]', z): E.CACHE[part] = z
    return ''.join(E.CACHE.get(part, part) for part in E.split_sentences(s))

def rebuild_text(t):
    return t if t in E.CACHE else ''.join(rebuild_sentence(s) for s in E.split_sentences(t))

missing = set()
for slug in SLUGS:
    page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
    for blk in page['blocks']:
        for seg in E.collect_segments(blk):
            for s in E.split_sentences(seg):
                if s not in E.CACHE or not re.search(r'[\u4e00-\u9fff]', E.CACHE[s]):
                    missing.add(s)
        en = blk['en']
        m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
        if m:
            for s in E.split_sentences(re.sub(r'\s+',' ',m.group(2)).strip()):
                if s not in E.CACHE or not re.search(r'[\u4e00-\u9fff]', E.CACHE[s]): missing.add(s)
        for attr in ('data-alt','alt','aria-label'):
            for v in re.findall(r'\b'+attr+r'="([^"]*)"', en):
                if re.search(r'[A-Za-z]{3,}', v) and not v.startswith('http'):
                    for s in E.split_sentences(v):
                        if s not in E.CACHE or not re.search(r'[\u4e00-\u9fff]', E.CACHE[s]): missing.add(s)
print('missing sentences:', len(missing), flush=True)
if missing:
    with ThreadPoolExecutor(max_workers=10) as ex:
        list(ex.map(E.mt, sorted(missing)))
    E.save_cache()

stats = []
for slug in SLUGS:
    title_zh = T.TITLES[slug]
    pp = f'{PDIR}/{slug}.json'
    page = json.load(open(pp, encoding='utf8'))
    page['title']['zh'] = title_zh
    attr_map = {}
    for blk in page['blocks']:
        for attr in ('data-alt', 'alt', 'aria-label'):
            for v in re.findall(r'\b' + attr + r'="([^"]*)"', blk['en']):
                if v not in attr_map and re.search(r'[A-Za-z]{3,}', v) and not v.startswith('http'):
                    z = rebuild_text(v)
                    if v.startswith('Click to enlarge image of '): z = '点击放大：' + z[len('Click to enlarge image of '):]
                    elif v.startswith('Go to '): z = '转至' + z[len('Go to '):]
                    elif v.startswith('View '): z = '查看' + z[len('View '):]
                    attr_map[v] = z
    # temporarily point translate_chunk at cache-backed rebuild
    orig_chunk = E.translate_chunk
    def cache_chunk(text):
        out = []
        prose = []
        for x in re.split(r'(<[^>]+>)', text):
            if x.startswith('<') or not re.search(r'[A-Za-z]{2,}', x):
                out.append(x)
            else:
                prose.append(x)
                out.append(None)
        trs = [rebuild_text(p) for p in prose]
        it = iter(trs)
        return ''.join(next(it) if v is None else v for v in out)
    E.translate_chunk = cache_chunk
    try:
        blocks = {}
        for blk in page['blocks']:
            zh = E.translate_block(blk, title_zh)
            zh = E.localize_attrs(zh, attr_map)
            zh = E.translate_caption(zh, blk['en'])
            zh = R.polish_final(zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = E.clean(zh)
    finally:
        E.translate_chunk = orig_chunk
    page['status'] = 'translated'
    json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    json.dump({'title_zh': title_zh, 'blocks': blocks}, open(f'{TDIR}/{slug}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    all_zh = ' '.join(E.clean(z) for z in blocks.values())
    noch = sum(1 for z in blocks.values() if not re.search(r'[\u4e00-\u9fff]', E.clean(z)))
    stats.append((slug, len(blocks), E.latin4(all_zh), noch))
    print(f'{slug:72s} {len(blocks):4d} blocks, Latin4 {E.latin4(all_zh):4d}, no-Chinese {noch:3d}', flush=True)
E.save_cache()
print('TOTAL', sum(x[1] for x in stats), 'blocks,', sum(x[2] for x in stats), 'residual Latin4', flush=True)

n = len([f for f in os.listdir(PDIR) if f.endswith('.json')])
for p, key in [('data/registry/books.json', None), (f'data/books/{BOOK}/toc.json', 'toc')]:
    d = json.load(open(p, encoding='utf8'))
    if key == 'toc': d['translated_pages'] = n
    else:
        for b in d['books']:
            if b['slug'] == BOOK: b['translated_pages'] = n
    json.dump(d, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('translated_pages synced to', n, flush=True)
