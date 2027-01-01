# -*- coding: utf-8 -*-
"""Repair D36-225 blocks that have no Chinese text using aligned corpus + MT fallback."""
import json, glob, re, collections, sys, time
sys.path.insert(0, 'tools/translations')
import d36_225_engine as E
import d36_225_titles as T
from concurrent.futures import ThreadPoolExecutor

BOOK = 'college-physics-ap-courses'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = open('/tmp/slugs225.txt', encoding='utf8').read().split()
QSLUGS = set(SLUGS)

def norm(s):
    return re.sub(r'\s+', ' ', s.replace('&nbsp;', ' ')).strip()

def clean(h): return E.clean(h)

block_map = collections.defaultdict(list)
for f in glob.glob('data/books/*/pages/*.json'):
    parts = f.split('/')
    book, slug = parts[2], parts[-1][:-5]
    if book == BOOK and slug in QSLUGS: continue
    try: d = json.load(open(f, encoding='utf8'))
    except Exception: continue
    if d.get('status') != 'translated': continue
    for b in d.get('blocks', []):
        en = b.get('text_en', '').strip(); zh = b.get('text_zh', '').strip()
        if en and zh and re.search(r'[\u4e00-\u9fff]', zh):
            block_map[norm(en)].append(zh)

def best(options):
    return max(options, key=lambda x: len(re.findall(r'[\u4e00-\u9fff]', x)))

def translate_node(text):
    t = norm(text)
    if not re.search(r'[A-Za-z]{2,}', t): return text
    if t in block_map: return best(block_map[t])
    for attempt in range(4):
        z = E.mt(t[:480])
        if re.search(r'[\u4e00-\u9fff]', z): return E.polish(z)
        time.sleep(0.2)
    return text

def translate_html(en_html):
    s, prot = E.stash_protect(en_html)
    parts = re.split(r'(<[^>]+>)', s)
    out = []
    for p in parts:
        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
            out.append(p)
        else:
            out.append(translate_node(p))
    return E.polish(E.restore_protect(''.join(out), prot))

def main():
    todo = []
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        for b in page['blocks']:
            if not re.search(r'[\u4e00-\u9fff]', clean(b['zh'])):
                todo.append((slug, b['id'], b['en'], b['text_en']))
    print('blocks needing repair:', len(todo), flush=True)
    def run_one(item):
        slug, bid, en, ten = item
        e = norm(clean(en))
        if e in block_map:
            zh = best(block_map[e])
        else:
            zh = translate_html(en)
        if not re.search(r'[\u4e00-\u9fff]', clean(zh)):
            zh = translate_html(ten)
        return slug, bid, E.polish(zh)
    results = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        for r in ex.map(run_one, todo): results.append(r)
    fixed = 0
    for slug, bid, zh in results:
        if not re.search(r'[\u4e00-\u9fff]', clean(zh)): continue
        pp = f'{PDIR}/{slug}.json'; trp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8')); tr = json.load(open(trp, encoding='utf8'))
        for b in page['blocks']:
            if b['id'] == bid:
                b['zh'] = zh; b['text_zh'] = clean(zh)
        tr['blocks'][bid] = zh
        json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        fixed += 1
    E.save_cache()
    rem = []
    for slug in SLUGS:
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        for b in page['blocks']:
            if not re.search(r'[\u4e00-\u9fff]', clean(b['zh'])):
                rem.append((slug, b['id'], clean(b['en'])[:120]))
    print('fixed', fixed, 'remaining', len(rem))
    for x in rem: print('  ', x)

if __name__ == '__main__':
    main()
