# -*- coding: utf-8 -*-
"""D36-196: Chinese page/translation layers for 36 college-physics slugs (ch16.5-18)."""
import json, os, re, sys, glob, html, collections
sys.path.insert(0, 'tools/translations')
import d36_183_engine as E
import d36_183_titles as T

BOOK = 'college-physics'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = """16-5-energy-and-the-simple-harmonic-oscillator 16-6-uniform-circular-motion-and-simple-harmonic-motion 16-7-damped-harmonic-motion 16-8-forced-oscillations-and-resonance 16-9-waves 16-10-superposition-and-interference 16-11-energy-in-waves-intensity 16-glossary 16-section-summary 16-conceptual-questions 16-problems-exercises 17-introduction-to-the-physics-of-hearing 17-1-sound 17-2-speed-of-sound-frequency-and-wavelength 17-3-sound-intensity-and-sound-level 17-4-doppler-effect-and-sonic-booms 17-5-sound-interference-and-resonance-standing-waves-in-air-columns 17-6-hearing 17-7-ultrasound 17-glossary 17-section-summary 17-conceptual-questions 17-problems-exercises 18-introduction-to-electric-charge-and-electric-field 18-1-static-electricity-and-charge-conservation-of-charge 18-2-conductors-and-insulators 18-3-coulombs-law 18-4-electric-field-concept-of-a-field-revisited 18-5-electric-field-lines-multiple-charges 18-6-electric-forces-in-biology 18-7-conductors-and-electric-fields-in-static-equilibrium 18-8-applications-of-electrostatics 18-glossary 18-section-summary 18-conceptual-questions 18-problems-exercises""".split()
assert len(SLUGS) == 36

TITLES = {
 '16-5-energy-and-the-simple-harmonic-oscillator': '16.5 能量与简谐振子',
 '16-6-uniform-circular-motion-and-simple-harmonic-motion': '16.6 匀速圆周运动与简谐运动',
 '16-7-damped-harmonic-motion': '16.7 阻尼谐运动',
 '16-8-forced-oscillations-and-resonance': '16.8 受迫振动与共振',
 '16-9-waves': '16.9 波',
 '16-10-superposition-and-interference': '16.10 叠加与干涉',
 '16-11-energy-in-waves-intensity': '16.11 波的能量：强度',
 '16-glossary': '术语表',
 '16-section-summary': '节摘要',
 '16-conceptual-questions': '概念题',
 '16-problems-exercises': '习题与练习',
 '17-introduction-to-the-physics-of-hearing': '听觉物理学导言',
 '17-1-sound': '17.1 声音',
 '17-2-speed-of-sound-frequency-and-wavelength': '17.2 声速、频率与波长',
 '17-3-sound-intensity-and-sound-level': '17.3 声强与声级',
 '17-4-doppler-effect-and-sonic-booms': '17.4 多普勒效应与声爆',
 '17-5-sound-interference-and-resonance-standing-waves-in-air-columns': '17.5 声音的干涉与共振：空气柱中的驻波',
 '17-6-hearing': '17.6 听觉',
 '17-7-ultrasound': '17.7 超声波',
 '17-glossary': '术语表',
 '17-section-summary': '节摘要',
 '17-conceptual-questions': '概念题',
 '17-problems-exercises': '习题与练习',
 '18-introduction-to-electric-charge-and-electric-field': '电荷与电场导言',
 '18-1-static-electricity-and-charge-conservation-of-charge': '18.1 静电与电荷：电荷守恒',
 '18-2-conductors-and-insulators': '18.2 导体与绝缘体',
 '18-3-coulombs-law': '18.3 库仑定律',
 '18-4-electric-field-concept-of-a-field-revisited': '18.4 电场：重访场的概念',
 '18-5-electric-field-lines-multiple-charges': '18.5 电场线：多个电荷',
 '18-6-electric-forces-in-biology': '18.6 生物学中的电场力',
 '18-7-conductors-and-electric-fields-in-static-equilibrium': '18.7 静电平衡中的导体与电场',
 '18-8-applications-of-electrostatics': '18.8 静电学的应用',
 '18-glossary': '术语表',
 '18-section-summary': '节摘要',
 '18-conceptual-questions': '概念题',
 '18-problems-exercises': '习题与练习',
}
assert set(TITLES) == set(SLUGS)

# Canonical titles for shared generic pages from earlier translated chapters of this book.
CANON = {}
for b in ('college-physics',):
    tdir = f'data/translations/{b}'
    for s in SLUGS:
        f = os.path.join(tdir, s + '.json')
        if os.path.exists(f):
            t = json.load(open(f, encoding='utf8')).get('title_zh')
            if t: CANON[s] = t
for s in ('16-glossary', '16-section-summary', '16-conceptual-questions', '16-problems-exercises',
          '17-glossary', '17-section-summary', '17-conceptual-questions', '17-problems-exercises',
          '18-glossary', '18-section-summary', '18-conceptual-questions', '18-problems-exercises'):
    if s in CANON: TITLES[s] = CANON[s]

norm, clean = E.norm, E.clean_text
SENT, VER, LABELS = E.SENT_ZH, E.VER_SENT, T.LABELS

# Translation pools from all previously translated books, weighted by frequency.
BLK_ZH = collections.defaultdict(collections.Counter)
PLAIN_ZH = collections.defaultdict(collections.Counter)
for book in ('college-physics', 'physics', 'college-physics-2e', 'university-physics-volume-1',
             'biology-2e', 'chemistry-2e', 'college-algebra-2e'):
    tdir = f'data/translations/{book}'
    if not os.path.isdir(tdir): continue
    for p in sorted(glob.glob(tdir + '/*.json')):
        slug = os.path.basename(p)[:-5]
        fp = f'data/books/{book}/pages/{slug}.json'
        if not os.path.exists(fp): continue
        try:
            d = json.load(open(p, encoding='utf8'))
            pg = json.load(open(fp, encoding='utf8'))
        except Exception: continue
        by = {b['id']: b['en'] for b in pg['blocks']}
        for k, v in d.get('blocks', {}).items():
            if k not in by or not isinstance(v, str): continue
            if not re.search(r'[\u4e00-\u9fff]', v): continue
            en = by[k]
            BLK_ZH[(k, en)][v] += 1
            PLAIN_ZH[norm(en)][v] += 1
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
    if title_zh and low == title_zh.lower(): return title_zh
    for tab in (PLAIN_ZH, SENT, VER):
        key = norm(e).lower() if tab is not PLAIN_ZH else norm(e)
        hit = tab.get(key) or tab.get(e)
        if hit and latin4(hit) <= 8: return hit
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
    if low in VER and latin4(VER[low]) <= 8: return VER[low]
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
        zh2 = E.localize_attrs(E.translate_plain(plain))
        if latin4(zh2) < latin4(zh): zh = zh2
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
        if b['slug'] == BOOK: b['translated_pages'] = 216
    json.dump(reg, open(regp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf8'))
    toc['translated_pages'] = 216
    json.dump(toc, open(tocp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    for slug, n, r, lat, mode in report:
        print(f'{slug:68s} {n:4d} blocks, {r:4d} reused, Latin4 {lat:4d} [{mode}]')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused,',
          sum(r[3] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
