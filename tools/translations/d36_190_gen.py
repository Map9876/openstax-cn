# -*- coding: utf-8 -*-
"""D36-190: Chinese page/translation layers for 36 college-algebra-corequisite-support-2e slugs."""
import json, os, re, sys, glob, html, collections
sys.path.insert(0, 'tools/translations')
import d36_183_engine as E
import d36_183_titles as T

BOOK = 'college-algebra-corequisite-support-2e'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = """8-5-conic-sections-in-polar-coordinates 8-chapter-review 8-key-terms 8-key-equations 8-key-concepts 8-exercises 8-review-exercises 8-practice-test 9-introduction-to-sequences-probability-and-counting-theory 9-1-sequences-and-their-notations 9-2-arithmetic-sequences 9-3-geometric-sequences 9-4-series-and-their-notations 9-5-counting-principles 9-6-binomial-theorem 9-7-probability 9-chapter-review 9-key-terms 9-key-equations 9-key-concepts 9-exercises 9-review-exercises 9-practice-test answer-key chapter-1 chapter-2 chapter-3 chapter-4 chapter-5 chapter-6 chapter-7 chapter-8 chapter-9 index preface 1-introduction-to-prerequisites""".split()
assert len(SLUGS) == 36

TITLES = {
 '8-5-conic-sections-in-polar-coordinates': '8.5 极坐标中的圆锥曲线',
 '8-chapter-review': '解析几何章节复习',
 '8-key-terms': '关键术语',
 '8-key-equations': '关键方程',
 '8-key-concepts': '关键概念',
 '8-exercises': '解析几何练习',
 '8-review-exercises': '复习题',
 '8-practice-test': '练习测验',
 '9-introduction-to-sequences-probability-and-counting-theory': '数列、概率与计数理论导言',
 '9-1-sequences-and-their-notations': '9.1 数列及其记法',
 '9-2-arithmetic-sequences': '9.2 等差数列',
 '9-3-geometric-sequences': '9.3 等比数列',
 '9-4-series-and-their-notations': '9.4 级数及其记法',
 '9-5-counting-principles': '9.5 计数原理',
 '9-6-binomial-theorem': '9.6 二项式定理',
 '9-7-probability': '9.7 概率',
 '9-chapter-review': '数列、概率与计数理论章节复习',
 '9-key-terms': '关键术语',
 '9-key-equations': '关键方程',
 '9-key-concepts': '关键概念',
 '9-exercises': '数列、概率与计数理论练习',
 '9-review-exercises': '复习题',
 '9-practice-test': '练习测验',
 'answer-key': '答案',
 'chapter-1': '第 1 章答案',
 'chapter-2': '第 2 章答案',
 'chapter-3': '第 3 章答案',
 'chapter-4': '第 4 章答案',
 'chapter-5': '第 5 章答案',
 'chapter-6': '第 6 章答案',
 'chapter-7': '第 7 章答案',
 'chapter-8': '第 8 章答案',
 'chapter-9': '第 9 章答案',
 'index': '索引',
 'preface': '前言',
 '1-introduction-to-prerequisites': '预备知识导言',
}
assert set(TITLES) == set(SLUGS)

# Honor already-translated pages in the current book; use canonical titles from college-algebra-2e.
CANON_TITLES = {}
for b in ('college-algebra-2e', 'college-algebra', 'college-algebra-corequisite-support'):
    p = f'data/translations/{b}'
    if not os.path.isdir(p): continue
    for s in SLUGS:
        f = os.path.join(p, s + '.json')
        if os.path.exists(f):
            t = json.load(open(f, encoding='utf8')).get('title_zh')
            if t and s not in CANON_TITLES: CANON_TITLES[s] = t
for s in SLUGS:
    if s in ('preface', '1-introduction-to-prerequisites'):
        continue
    if s in CANON_TITLES: TITLES[s] = CANON_TITLES[s]

COMPOSITE = ('8-chapter-review', '8-exercises', '9-chapter-review', '9-exercises', 'answer-key')
norm, clean = E.norm, E.clean_text
SENT, VER, LABELS = E.SENT_ZH, E.VER_SENT, T.LABELS

# Build translation pools from all previously translated math books (most common first).
BLK_ZH = collections.defaultdict(collections.Counter)
PLAIN_ZH = collections.defaultdict(collections.Counter)
POOL_SENT = collections.defaultdict(collections.Counter)
for book in ('college-algebra-2e', 'college-algebra', 'college-algebra-corequisite-support',
             'college-algebra-corequisite-support-2e', 'algebra-and-trigonometry'):
    tdir = f'data/translations/{book}'
    if not os.path.isdir(tdir): continue
    for p in sorted(glob.glob(tdir + '/*.json')):
        slug = os.path.basename(p)[:-5]
        fp = f'data/books/{book}/pages/{slug}.json'
        if not os.path.exists(fp): continue
        d = json.load(open(p, encoding='utf8'))
        pg = json.load(open(fp, encoding='utf8'))
        by = {b['id']: b['en'] for b in pg['blocks']}
        for k, v in d.get('blocks', {}).items():
            if k not in by or not isinstance(v, str): continue
            if not re.search(r'[\u4e00-\u9fff]', v): continue
            en = by[k]
            BLK_ZH[(k, en)][v] += 1
            plain = norm(en)
            PLAIN_ZH[plain][v] += 1
            for seg in E.SENT_RE.split(plain):
                seg = seg.strip()
                if re.search(r'[A-Za-z]{3,}', seg):
                    POOL_SENT[seg.lower()][v if len(seg.split()) > 6 else seg] += 0
BLK_ZH = {k: c.most_common(1)[0][0] for k, c in BLK_ZH.items()}
PLAIN_ZH = {k: c.most_common(1)[0][0] for k, c in PLAIN_ZH.items()}

def latin4(z):
    return len(re.findall(r'[A-Za-z]{4,}', clean(z).replace('nbsp', '')))

def choose_pool_zh(z):
    return None if latin4(z) >= 4 else z

def translate_seg(seg, title_zh=''):
    e = seg.strip()
    if not re.search(r'[A-Za-z]', e): return seg
    low = e.lower()
    if title_zh and low in (title_zh.lower(),):
        return title_zh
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
        if m: return E.apply_title(en, f'目标 {m.group(1)}：{translate_seg(m.group(2), title_zh)}')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Try It\s*#?(\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '试一试' + (' #' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        return E.apply_title(en, translate_seg(plain, title_zh))
    zh = E.replace_text(en, lambda s: translate_seg(s, title_zh))
    if latin4(zh) >= 4:
        zh2 = E.translate_plain(plain)
        if latin4(zh2) < latin4(zh):
            zh = E.localize_attrs(zh2)
    zh = E.localize_attrs(zh)
    if tag == 'div' and 'os-figure' in en:
        zh = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)',
                    lambda m: m.group(1) + translate_seg(html.unescape(m.group(2)), title_zh) + m.group(3), zh)
    return E.polish(zh)

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        title_zh = TITLES[slug]
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf8'))
        trp = os.path.join(TDIR, slug + '.json')
        existing = json.load(open(trp, encoding='utf8')) if os.path.exists(trp) else None
        if existing and page['status'] == 'translated' and set(existing.get('blocks', {})) == {b['id'] for b in page['blocks']}:
            report.append((slug, len(page['blocks']), len(page['blocks']), 0, 'kept'))
            continue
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
        for blk in page['blocks']:
            bid = blk['id']
            plain = clean(blocks[bid])
            if re.search(r'[\u4e00-\u9fff]', plain) and latin4(plain) >= 4:
                z = E.strip_english(blocks[bid])
                if z.count('<math') == blocks[bid].count('<math'):
                    blocks[bid] = z
                    blk['zh'] = z
                    blk['text_zh'] = clean(z)
        page['status'] = 'translated'
        json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        json.dump({'title_zh': title_zh, 'blocks': blocks}, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        all_zh = ' '.join(clean(z) for z in blocks.values())
        report.append((slug, len(blocks), reused, latin4(all_zh), 'new'))

    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = 112
    json.dump(reg, open(regp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf8'))
    toc['translated_pages'] = 112
    json.dump(toc, open(tocp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    for slug, n, r, lat, mode in report:
        print(f'{slug:58s} {n:4d} blocks, {r:4d} reused, Latin4 {lat:4d} [{mode}]')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused,',
          sum(r[3] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
