# -*- coding: utf-8 -*-
"""D36-183: build Chinese page/translation layers for 36 college-algebra-corequisite-support slugs."""
import json, os, re, sys, glob, collections, html
sys.path.insert(0, 'tools/translations')
import d36_183_engine as E
import d36_183_titles as T

BOOK = 'college-algebra-corequisite-support'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36
norm = E.norm

# Build verified translation pools from sister college-algebra-2e edition
BLK_ZH = collections.defaultdict(collections.Counter)   # (id, exact en) -> zh
PLAIN_ZH = collections.defaultdict(collections.Counter)  # plain en -> zh
for p in glob.glob('data/translations/college-algebra-2e/*.json'):
    slug = os.path.basename(p)[:-5]
    fp = f'data/books/college-algebra-2e/pages/{slug}.json'
    if not os.path.exists(fp): continue
    d = json.load(open(p, encoding='utf-8'))
    pg = json.load(open(fp, encoding='utf-8'))
    by = {b['id']: b['en'] for b in pg['blocks']}
    for k, v in d['blocks'].items():
        if k not in by or not isinstance(v, str): continue
        BLK_ZH[(k, by[k])][v] += 1
        PLAIN_ZH[norm(by[k])][v] += 1
BLK_ZH = {k: c.most_common(1)[0][0] for k, c in BLK_ZH.items()}
PLAIN_ZH = {k: c.most_common(1)[0][0] for k, c in PLAIN_ZH.items()}

SENT = E.SENT_ZH
VER = E.VER_SENT

def translate_seg(seg):
    e = seg.strip()
    if not re.search(r'[A-Za-z]', e): return seg
    if e in PLAIN_ZH: return PLAIN_ZH[e]
    n = norm(e)
    if n in PLAIN_ZH: return PLAIN_ZH[n]
    nl = n.lower()
    if nl in SENT: return SENT[nl]
    if nl in VER and len(re.findall(r'[A-Za-z]{4,}', VER[nl])) <= 12: return VER[nl]
    parts = E.SENT_RE.split(n)
    if len(parts) > 1:
        out = []
        for part in parts:
            key = part.strip().lower()
            if key in SENT: out.append(SENT[key])
            elif key in PLAIN_ZH: out.append(PLAIN_ZH[key])
            elif key in VER and len(re.findall(r'[A-Za-z]{4,}', VER[key])) <= 12: out.append(VER[key])
            else: out.append(E.translate_clause(part))
        return ' '.join(out)
    return E.translate_clause(e)

def translate_block(b, title_zh):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return E.apply_title(en, title_zh)
    if (bid, en) in BLK_ZH:
        z = BLK_ZH[(bid, en)]
        return E.strip_english(z) if len(re.findall(r'[A-Za-z]{4,}', E.clean_text(z).replace("nbsp", ""))) >= 6 else z
    if plain in PLAIN_ZH:
        z = PLAIN_ZH[plain]
        return E.strip_english(z) if len(re.findall(r'[A-Za-z]{4,}', E.clean_text(z).replace("nbsp", ""))) >= 6 else z
    if plain.lower() in VER:
        z = VER[plain.lower()]
        if len(re.findall(r'[A-Za-z]{4,}', z)) <= 12: return z
    low = plain.lower()
    if low in SENT: return E.apply_title(en, SENT[low]) if tag in ('h2', 'h3', 'h4') else SENT[low]
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.LABELS: return E.apply_title(en, T.LABELS[plain])
        if plain.lower() in T.LABELS: return E.apply_title(en, T.LABELS[plain.lower()])
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain.strip())
        if m: return E.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Objective\s+(\d+):\s*(.*)', plain.strip(), re.I)
        if m: return E.apply_title(en, f'目标 {m.group(1)}：{translate_seg(m.group(2))}')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Try It\s*#?(\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '试一试' + (' #' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        return E.apply_title(en, translate_seg(plain))
    zh = E.replace_text(en, translate_seg)
    if len(re.findall(r"[A-Za-z]{4,}", E.clean_text(zh).replace("nbsp", ""))) >= 6:
        zh = E.translate_plain(plain)
        zh = E.localize_attrs(zh)
    zh = E.localize_attrs(zh)
    if tag == 'div' and 'os-figure' in en:
        zh = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)',
                    lambda m: m.group(1) + translate_seg(html.unescape(m.group(2))) + m.group(3), zh)
    return E.polish(zh)

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = T.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        reused = 0
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh)
            if ('<math' in blk['en'] or '<table' in blk['en'] or '<li' in blk['en']) \
                    and len(re.findall(r'[A-Za-z]{4,}', E.clean_text(zh).replace('nbsp', ''))) >= 4:
                zh = E.translate_plain(E.norm(blk['en']))
                zh = E.localize_attrs(zh)
            if (blk['id'], blk['en']) in BLK_ZH or norm(blk['en']) in PLAIN_ZH: reused += 1
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = E.clean_text(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        for blk in page['blocks']:
            plain = E.clean_text(blocks[blk['id']])
            if re.search(r'[\u4e00-\u9fff]', plain) and re.search(r'[A-Za-z]{4,}', plain.replace("nbsp", "")):
                blocks[blk['id']] = E.strip_english(blocks[blk['id']])
                blk['zh'] = blocks[blk['id']]
                blk['text_zh'] = E.clean_text(blocks[blk['id']])
        all_zh = ' '.join(E.clean_text(z) for z in blocks.values())
        report.append((slug, len(blocks), reused, len(re.findall(r'[A-Za-z]{4,}', all_zh))))
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = len(SLUGS)
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = len(SLUGS)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, r, lat in report:
        print(f'{slug:58s} {n:4d} blocks, {r:4d} reused, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused,',
          sum(r[3] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
