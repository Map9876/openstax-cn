# -*- coding: utf-8 -*-
"""Repair D36-226 untranslated blocks and residual label/title issues."""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_226_engine as E
import d36_226_run as R
import d36_226_titles as T

BOOK = R.BOOK; PDIR = R.PDIR; TDIR = R.TDIR; SLUGS = R.SLUGS
CJK = re.compile(r'[\u4e00-\u9fff]')

def set_zh(slug, bid, zh):
    pp = f'{PDIR}/{slug}.json'; trp = f'{TDIR}/{slug}.json'
    page = json.load(open(pp, encoding='utf8')); tr = json.load(open(trp, encoding='utf8'))
    for blk in page['blocks']:
        if blk['id'] == bid:
            blk['zh'] = zh; blk['text_zh'] = E.clean(zh)
            tr['blocks'][bid] = zh
            json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            return True
    return False

def rebuild_text(t):
    if t in E.CACHE and CJK.search(E.CACHE[t]): return E.CACHE[t]
    out = []
    for s in E.split_sentences(t):
        if s not in E.CACHE or not CJK.search(E.CACHE[s]):
            z = E.mt(s)
            if CJK.search(z): E.CACHE[s] = z
        out.append(E.CACHE.get(s, s))
    return ''.join(out)

def translate_html(en):
    s, prot = E.stash_protect(en)
    parts = re.split(r'(<[^>]+>)', s)
    out = []
    for p in parts:
        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
            out.append(p)
        else:
            out.append(rebuild_text(re.sub(r'\s+', ' ', p).strip()))
    return E.polish(E.restore_protect(''.join(out), prot))

def fix_one(item):
    slug, bid, en, tag = item
    plain = E.clean(en)
    if tag in ('h2','h3','h4') and plain in E.LABELS:
        return slug, bid, E.apply_title(en, E.LABELS[plain])
    if bid.startswith('page_') and 'titlecreatedbycookbook' in bid:
        return slug, bid, E.apply_title(en, T.TITLES[slug].split(' ', 1)[-1])
    s, prot = E.stash_protect(en)
    parts = re.split(r'(<[^>]+>)', s)
    out = []
    for p in parts:
        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
            out.append(p)
        else:
            out.append(rebuild_text(re.sub(r'\s+', ' ', p).strip()))
    zh = E.polish(E.restore_protect(''.join(out), prot))
    m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
    if m:
        cap = rebuild_text(re.sub(r'\s+', ' ', m.group(2)).strip())
        zh = re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)',
                    lambda x: x.group(1) + cap + x.group(3), zh, count=1, flags=re.S)
    return slug, bid, zh

def main():
    todo = []
    for slug in SLUGS:
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        for blk in page['blocks']:
            if not CJK.search(E.clean(blk['zh'])):
                todo.append((slug, blk['id'], blk['en'], blk['tag']))
    print('untranslated blocks:', len(todo), flush=True)
    done = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for slug, bid, zh in ex.map(fix_one, todo):
            if CJK.search(E.clean(zh)):
                set_zh(slug, bid, zh); done += 1
    E.save_cache()
    print('repaired', done, 'of', len(todo), flush=True)

    # Global label normalization
    changed = 0
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'; trp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8')); tr = json.load(open(trp, encoding='utf8'))
        dirty = False
        for blk in page['blocks']:
            zh = blk['zh']
            z2 = E.polish(zh)
            z2 = z2.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
            z2 = z2.replace('aria-label="Go to ', 'aria-label="转至')
            z2 = z2.replace('aria-label="View ', 'aria-label="查看')
            z2 = re.sub(r'(See |see )Figure (\d+\.\d+)', lambda m: ('见' if m.group(1).startswith('S') else '见') + '图' + m.group(2), z2)
            z2 = re.sub(r'(?<![图见])\bFigure (\d+\.\d+)', r'图\1', z2)
            if z2 != zh:
                blk['zh'] = z2; blk['text_zh'] = E.clean(z2)
                tr['blocks'][blk['id']] = z2
                dirty = True; changed += 1
        if dirty:
            json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    print('label fixes:', changed, flush=True)
    rem = []
    for slug in SLUGS:
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        for blk in page['blocks']:
            if not CJK.search(E.clean(blk['zh'])): rem.append((slug, blk['id'], E.clean(blk['en'])[:120]))
    print('remaining no-Chinese:', len(rem), flush=True)
    for x in rem: print('  ', x)

if __name__ == '__main__':
    main()
