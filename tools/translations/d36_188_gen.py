# -*- coding: utf-8 -*-
"""D36-188: Chinese page/translation layers for 36 college-algebra-corequisite-support-2e slugs."""
import json, os, re, sys, glob, collections, html
sys.path.insert(0, 'tools/translations')
import d36_183_engine as E
import d36_186_titles as T

BOOK = 'college-algebra-corequisite-support-2e'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = """3-6-absolute-value-functions 3-7-inverse-functions 3-chapter-review 3-key-terms 3-key-equations 3-key-concepts 3-exercises 3-review-exercises 3-practice-test 4-introduction-to-linear-functions 4-1-linear-functions 4-2-modeling-with-linear-functions 4-3-fitting-linear-models-to-data 4-chapter-review 4-key-terms 4-key-concepts 4-exercises 4-review-exercises 4-practice-test 5-introduction-to-polynomial-and-rational-functions 5-1-quadratic-functions 5-2-power-functions-and-polynomial-functions 5-3-graphs-of-polynomial-functions 5-4-dividing-polynomials 5-5-zeros-of-polynomial-functions 5-6-rational-functions 5-7-inverses-and-radical-functions 5-8-modeling-using-variation 5-chapter-review 5-key-terms 5-key-equations 5-key-concepts 5-exercises 5-review-exercises 5-practice-test 6-introduction-to-exponential-and-logarithmic-functions""".split()
assert len(SLUGS) == 36

TITLES = {
 '3-6-absolute-value-functions': '3.6 绝对值函数',
 '3-7-inverse-functions': '3.7 反函数',
 '3-chapter-review': '函数章节复习',
 '3-key-terms': '关键术语',
 '3-key-equations': '关键方程',
 '3-key-concepts': '关键概念',
 '3-exercises': '函数练习',
 '3-review-exercises': '复习题',
 '3-practice-test': '练习测验',
 '4-introduction-to-linear-functions': '线性函数导言',
 '4-1-linear-functions': '4.1 线性函数',
 '4-2-modeling-with-linear-functions': '4.2 用线性函数建模',
 '4-3-fitting-linear-models-to-data': '4.3 用线性模型拟合数据',
 '4-chapter-review': '线性函数章节复习',
 '4-key-terms': '关键术语',
 '4-key-concepts': '关键概念',
 '4-exercises': '线性函数练习',
 '4-review-exercises': '复习题',
 '4-practice-test': '练习测验',
 '5-introduction-to-polynomial-and-rational-functions': '多项式函数与有理函数导言',
 '5-1-quadratic-functions': '5.1 二次函数',
 '5-2-power-functions-and-polynomial-functions': '5.2 幂函数与多项式函数',
 '5-3-graphs-of-polynomial-functions': '5.3 多项式函数的图象',
 '5-4-dividing-polynomials': '5.4 多项式除法',
 '5-5-zeros-of-polynomial-functions': '5.5 多项式函数的零点',
 '5-6-rational-functions': '5.6 有理函数',
 '5-7-inverses-and-radical-functions': '5.7 反函数与根式函数',
 '5-8-modeling-using-variation': '5.8 利用变分建模',
 '5-chapter-review': '多项式函数与有理函数章节复习',
 '5-key-terms': '关键术语',
 '5-key-equations': '关键方程',
 '5-key-concepts': '关键概念',
 '5-exercises': '多项式函数与有理函数练习',
 '5-review-exercises': '复习题',
 '5-practice-test': '练习测验',
 '6-introduction-to-exponential-and-logarithmic-functions': '指数函数与对数函数导言',
}
assert set(TITLES) == set(SLUGS)

# Composite end-of-chapter pages absent from OpenStax web; follow established single-title convention.
COMPOSITE = ('3-chapter-review', '3-exercises', '4-chapter-review', '4-exercises',
             '5-chapter-review', '5-exercises')

norm, clean = E.norm, E.clean_text
BLK_ZH = collections.defaultdict(collections.Counter)
PLAIN_ZH = collections.defaultdict(collections.Counter)
for book in ('college-algebra-2e', 'college-algebra', 'college-algebra-corequisite-support'):
    for p in sorted(glob.glob(f'data/translations/{book}/*.json')):
        slug = os.path.basename(p)[:-5]
        fp = f'data/books/{book}/pages/{slug}.json'
        if not os.path.exists(fp): continue
        d = json.load(open(p, encoding='utf-8'))
        pg = json.load(open(fp, encoding='utf-8'))
        by = {b['id']: b['en'] for b in pg['blocks']}
        for k, v in d.get('blocks', {}).items():
            if k not in by or not isinstance(v, str): continue
            if not re.search(r'[\u4e00-\u9fff]', v): continue
            BLK_ZH[(k, by[k])][v] += 1
            PLAIN_ZH[norm(by[k])][v] += 1
BLK_ZH = {k: c.most_common(1)[0][0] for k, c in BLK_ZH.items()}
PLAIN_ZH = {k: c.most_common(1)[0][0] for k, c in PLAIN_ZH.items()}

SENT, VER, LABELS = E.SENT_ZH, E.VER_SENT, T.LABELS

def latin4(z):
    return len(re.findall(r'[A-Za-z]{4,}', clean(z).replace('nbsp', '')))

def choose_pool_zh(z):
    return None if latin4(z) >= 4 else z

def translate_seg(seg):
    e = seg.strip()
    if not re.search(r'[A-Za-z]', e): return seg
    for tab in (PLAIN_ZH, SENT, VER):
        key = norm(e).lower() if tab is not PLAIN_ZH else norm(e)
        hit = tab.get(key) or tab.get(e)
        if hit and latin4(hit) <= 8:
            return hit
    parts = E.SENT_RE.split(norm(e))
    if len(parts) > 1:
        out = []
        for part in parts:
            key = part.strip().lower()
            hit = SENT.get(key) or VER.get(key) or PLAIN_ZH.get(part.strip())
            out.append(hit if hit and latin4(hit) <= 8 else E.translate_clause(part))
        return ' '.join(out)
    return E.translate_clause(e)

def translate_block(b, title_zh):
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
    low = plain.lower()
    if low in VER and latin4(VER[low]) <= 8:
        return VER[low]
    if low in SENT and latin4(SENT[low]) <= 8:
        return E.apply_title(en, SENT[low]) if tag in ('h2', 'h3', 'h4') else SENT[low]
    if tag in ('h2', 'h3', 'h4'):
        if plain in LABELS: return E.apply_title(en, LABELS[plain])
        if low in LABELS: return E.apply_title(en, LABELS[low])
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
    if latin4(zh) >= 4:
        zh2 = E.translate_plain(plain)
        if latin4(zh2) < latin4(zh):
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
        title_zh = TITLES[slug]
        if slug in COMPOSITE:
            toc_meta = json.load(open(os.path.join(os.path.dirname(PDIR), 'toc.json'), encoding='utf-8'))['by_slug'][slug]
            en_title = toc_meta['title']
            page = {
                'book': BOOK, 'slug': slug,
                'title': {'en': en_title, 'zh': title_zh},
                'chapter': '', 'chapter_title': '', 'unit': None,
                'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                'status': 'translated',
                'blocks': [{
                    'id': f'title-{slug}', 'tag': 'h2',
                    'en': f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{en_title}</span></h2>',
                    'zh': f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{title_zh}</span></h2>',
                    'text_en': en_title, 'text_zh': title_zh,
                }],
            }
            blocks = {f'title-{slug}': page['blocks'][0]['zh']}
            reused = 0
        else:
            pp = os.path.join(PDIR, slug + '.json')
            page = json.load(open(pp, encoding='utf-8'))
            page['title']['zh'] = title_zh
            blocks = {}
            reused = 0
            for blk in page['blocks']:
                zh = translate_block(blk, title_zh)
                if ('<math' in blk['en'] or '<table' in blk['en'] or '<li' in blk['en']) and latin4(zh) >= 4:
                    z2 = E.localize_attrs(E.translate_plain(norm(blk['en'])))
                    if latin4(z2) < latin4(zh): zh = z2
                if (blk['id'], blk['en']) in BLK_ZH or norm(blk['en']) in PLAIN_ZH: reused += 1
                blocks[blk['id']] = zh
                blk['zh'] = zh
                blk['text_zh'] = clean(zh)
            page['status'] = 'translated'
        for blk in page['blocks']:
            bid = blk['id']
            plain = clean(blocks[bid])
            if re.search(r'[\u4e00-\u9fff]', plain) and latin4(plain) >= 4:
                z = E.strip_english(blocks[bid])
                if z.count('<math') == blocks[bid].count('<math'):
                    blocks[bid] = z
                    blk['zh'] = z
                    blk['text_zh'] = clean(z)
        json.dump(page, open(os.path.join(PDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump({'title_zh': title_zh, 'blocks': blocks},
                  open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=2)
        all_zh = ' '.join(clean(z) for z in blocks.values())
        report.append((slug, len(blocks), reused, latin4(all_zh)))

    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = 72
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = 72
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, r, lat in report:
        print(f'{slug:58s} {n:4d} blocks, {r:4d} reused, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused,',
          sum(r[3] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
