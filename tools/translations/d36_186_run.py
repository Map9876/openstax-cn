# -*- coding: utf-8 -*-
"""D36-186: build Chinese page/translation layers for 36 college-algebra-corequisite-support slugs."""
import json, os, re, sys, glob, collections, html
sys.path.insert(0, 'tools/translations')
import d36_183_engine as E
import d36_186_titles as T

BOOK = 'college-algebra-corequisite-support'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36
norm = E.norm
clean = E.clean_text

# Verified translation pools from sister editions (2e preferred, then college-algebra)
BLK_ZH = collections.defaultdict(collections.Counter)
PLAIN_ZH = collections.defaultdict(collections.Counter)
for book in ('college-algebra', 'college-algebra-2e'):
    for p in sorted(glob.glob(f'data/translations/{book}/*.json')):
        slug = os.path.basename(p)[:-5]
        fp = f'data/books/{book}/pages/{slug}.json'
        if not os.path.exists(fp): continue
        d = json.load(open(p, encoding='utf-8'))
        pg = json.load(open(fp, encoding='utf-8'))
        by = {b['id']: b['en'] for b in pg['blocks']}
        for k, v in d['blocks'].items():
            if k not in by or not isinstance(v, str): continue
            if not re.search(r'[\u4e00-\u9fff]', v): continue
            BLK_ZH[(k, by[k])][v] += 1
            PLAIN_ZH[norm(by[k])][v] += 1
BLK_ZH = {k: c.most_common(1)[0][0] for k, c in BLK_ZH.items()}
PLAIN_ZH = {k: c.most_common(1)[0][0] for k, c in PLAIN_ZH.items()}

# 5 composite PDF-derived slugs are absent on OpenStax web; mirror the established
# single-title-page convention used by prior batches for these exact slugs.
COMPOSITE = ('8-chapter-review', '8-exercises', '9-chapter-review', '9-exercises', 'answer-key')

SENT = E.SENT_ZH
VER = E.VER_SENT
LABELS = T.LABELS

def choose_pool_zh(z):
    """Drop residual untranslated English from partial sister translations."""
    if len(re.findall(r'[A-Za-z]{4,}', clean(z).replace('nbsp', ''))) >= 4:
        return None
    return z

def translate_seg(seg):
    e = seg.strip()
    if not re.search(r'[A-Za-z]', e): return seg
    for tab in (PLAIN_ZH, SENT, VER):
        key = norm(e).lower() if tab is not PLAIN_ZH else norm(e)
        hit = tab.get(key) or tab.get(e)
        if hit and len(re.findall(r'[A-Za-z]{4,}', clean(hit).replace('nbsp', ''))) <= 8:
            return hit
    parts = E.SENT_RE.split(norm(e))
    if len(parts) > 1:
        out = []
        for part in parts:
            key = part.strip().lower()
            hit = SENT.get(key) or VER.get(key) or PLAIN_ZH.get(part.strip())
            out.append(hit if hit and len(re.findall(r'[A-Za-z]{4,}', clean(hit))) <= 8 else E.translate_clause(part))
        return ' '.join(out)
    return E.translate_clause(e)

def translate_block(b, title_zh, slug):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return E.apply_title(en, title_zh)
    if (bid, en) in BLK_ZH:
        z = choose_pool_zh(BLK_ZH[(bid, en)])
        if z: return z
    if plain in PLAIN_ZH:
        z = choose_pool_zh(PLAIN_ZH[plain])
        if z: return z
    if plain.lower() in VER:
        z = VER[plain.lower()]
        if len(re.findall(r'[A-Za-z]{4,}', clean(z))) <= 8: return z
    low = plain.lower()
    if low in SENT:
        hit = SENT[low]
        if len(re.findall(r'[A-Za-z]{4,}', clean(hit))) <= 8:
            return E.apply_title(en, hit) if tag in ('h2','h3','h4') else hit
    if tag in ('h2', 'h3', 'h4'):
        if plain in LABELS: return E.apply_title(en, LABELS[plain])
        if plain.lower() in LABELS: return E.apply_title(en, LABELS[plain.lower()])
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain.strip())
        if m: return E.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Objective\s+(\d+):?\s*(.*)', plain.strip(), re.I)
        if m: return E.apply_title(en, f'目标 {m.group(1)}：{translate_seg(m.group(2))}')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Try It\s*#?(\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '试一试' + (' #' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        return E.apply_title(en, translate_seg(plain))
    zh = E.replace_text(en, translate_seg)
    if len(re.findall(r"[A-Za-z]{4,}", clean(zh).replace('nbsp', ''))) >= 4:
        zh2 = E.translate_plain(plain)
        if len(re.findall(r'[A-Za-z]{4,}', clean(zh2).replace('nbsp',''))) < len(re.findall(r'[A-Za-z]{4,}', clean(zh).replace('nbsp',''))):
            zh = E.localize_attrs(zh2)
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
        title_zh = T.TITLES[slug]
        if slug in COMPOSITE:
            page = {
                'book': BOOK, 'slug': slug,
                'title': {'en': json.load(open(f'data/books/college-algebra/pages/{slug}.json'))['title']['en'], 'zh': title_zh},
                'chapter': '', 'chapter_title': '', 'unit': None,
                'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                'status': 'translated',
                'blocks': [{
                    'id': f'title-{slug}', 'tag': 'h2',
                    'en': f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{json.load(open(f"data/books/college-algebra/pages/{slug}.json"))["title"]["en"]}</span></h2>',
                    'zh': f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{title_zh}</span></h2>',
                    'text_en': json.load(open(f'data/books/college-algebra/pages/{slug}.json'))['title']['en'],
                    'text_zh': title_zh,
                }],
            }
            blocks = {f'title-{slug}': page['blocks'][0]['zh']}
            reused = 0
        else:
            page = json.load(open(pp, encoding='utf-8'))
            page['title']['zh'] = title_zh
            blocks = {}
            reused = 0
            for blk in page['blocks']:
                zh = translate_block(blk, title_zh, slug)
                if ('<math' in blk['en'] or '<table' in blk['en'] or '<li' in blk['en']) \
                        and len(re.findall(r'[A-Za-z]{4,}', clean(zh).replace('nbsp', ''))) >= 4:
                    zh = E.translate_plain(norm(blk['en']))
                    zh = E.localize_attrs(zh)
                if (blk['id'], blk['en']) in BLK_ZH or norm(blk['en']) in PLAIN_ZH: reused += 1
                blocks[blk['id']] = zh
                blk['zh'] = zh
                blk['text_zh'] = clean(zh)
            page['status'] = 'translated'
        # Strip residual English in blocks with Chinese content
        for blk in page['blocks']:
            bid = blk['id']
            plain = clean(blocks[bid])
            if re.search(r'[\u4e00-\u9fff]', plain) and re.search(r'[A-Za-z]{4,}', plain.replace('nbsp', '')):
                z = E.strip_english(blocks[bid])
                # keep MathML / URLs / attribute values intact: only strip where safe
                if z.count('<math') == blocks[bid].count('<math'):
                    blocks[bid] = z
                    blk['zh'] = z
                    blk['text_zh'] = clean(z)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump({'title_zh': title_zh, 'blocks': blocks},
                  open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=2)
        all_zh = ' '.join(clean(z) for z in blocks.values())
        lat = len(re.findall(r'[A-Za-z]{4,}', all_zh))
        report.append((slug, len(blocks), reused, lat))

    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = 142
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = 142
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, r, lat in report:
        print(f'{slug:58s} {n:4d} blocks, {r:4d} reused, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused,',
          sum(r[3] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
