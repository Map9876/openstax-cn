# -*- coding: utf-8 -*-
"""D36-181: 生成 college-algebra-2e 36 页中英文逐块对齐数据。"""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_181_engine as E
import d36_181_terms as T

BOOK = 'college-algebra-2e'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36

def translate_block(b, title_zh, slug):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = E.clean_text(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return E.apply_title(en, title_zh)
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.LABELS: return E.apply_title(en, T.LABELS[plain])
        if plain.lower() in T.WORDS: return E.apply_title(en, T.WORDS[plain.lower()])
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain.strip())
        if m: return E.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Try It\s*#?(\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '试一试' + (' #' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        return E.apply_title(en, E.translate_plain(plain))
    zh = E.translate_html(en)
    zh = E.localize_attrs(zh)
    if tag == 'div' and 'os-figure' in en:
        def cap(m):
            return m.group(1) + E.translate_plain(html.unescape(m.group(2))) + m.group(3)
        zh = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', cap, zh)
    return zh

import html

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = T.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh, slug)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = E.clean_text(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        all_zh = ' '.join(E.clean_text(z) for z in blocks.values())
        res = len(re.findall(r'[A-Za-z]{4,}', all_zh))
        report.append((slug, len(blocks), res))
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = len(os.listdir(PDIR))
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = next(b['translated_pages'] for b in reg['books'] if b['slug'] == BOOK)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, res in report:
        print(f'{slug:58s} {n:4d} blocks, residual Latin4 {res:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
