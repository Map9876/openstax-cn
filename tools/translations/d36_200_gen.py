# -*- coding: utf-8 -*-
"""D36-200: Chinese page/translation layers for 36 college-physics slugs (ch27.8-30.5)."""
import json, os, re, sys, glob, html, collections, shutil
sys.path.insert(0, 'tools/translations')
sys.path.insert(0, '/tmp')
import d36_183_engine as E
import d36_183_titles as T
import d36_200_lex as L
import d36_200_improve as TR

BOOK = 'college-physics'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = open('/tmp/d36_200_slugs.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36

TITLES = {
 '27-8-polarization': '27.8 偏振',
 '27-9-extended-topic-microscopy-enhanced-by-the-wave-characteristics-of-light': '27.9 *拓展专题* 利用光的波动特性增强的显微术',
 '27-glossary': '第 27 章 术语表',
 '27-section-summary': '第 27 章 本节小结',
 '27-conceptual-questions': '第 27 章 概念题',
 '27-problems-exercises': '第 27 章 习题与练习',
 '28-introduction-to-special-relativity': '第 28 章 狭义相对论导论',
 '28-1-einsteins-postulates': '28.1 爱因斯坦的假设',
 '28-2-simultaneity-and-time-dilation': '28.2 同时性与时间膨胀',
 '28-3-length-contraction': '28.3 长度收缩',
 '28-4-relativistic-addition-of-velocities': '28.4 相对论速度叠加',
 '28-5-relativistic-momentum': '28.5 相对论动量',
 '28-6-relativistic-energy': '28.6 相对论能量',
 '28-glossary': '第 28 章 术语表',
 '28-section-summary': '第 28 章 本节小结',
 '28-conceptual-questions': '第 28 章 概念题',
 '28-problems-exercises': '第 28 章 习题与练习',
 '29-introduction-to-quantum-physics': '第 29 章 量子物理导论',
 '29-1-quantization-of-energy': '29.1 能量的量子化',
 '29-2-the-photoelectric-effect': '29.2 光电效应',
 '29-3-photon-energies-and-the-electromagnetic-spectrum': '29.3 光子能量与电磁波谱',
 '29-4-photon-momentum': '29.4 光子动量',
 '29-5-the-particle-wave-duality': '29.5 粒子波动二象性',
 '29-6-the-wave-nature-of-matter': '29.6 物质的波动性',
 '29-7-probability-the-heisenberg-uncertainty-principle': '29.7 概率：海森堡不确定性原理',
 '29-8-the-particle-wave-duality-reviewed': '29.8 粒子波动二象性回顾',
 '29-glossary': '第 29 章 术语表',
 '29-section-summary': '第 29 章 本节小结',
 '29-conceptual-questions': '第 29 章 概念题',
 '29-problems-exercises': '第 29 章 习题与练习',
 '30-introduction-to-atomic-physics': '第 30 章 原子物理导论',
 '30-1-discovery-of-the-atom': '30.1 原子的发现',
 '30-2-discovery-of-the-parts-of-the-atom-electrons-and-nuclei': '30.2 原子组成部分的发现：电子与原子核',
 '30-3-bohrs-theory-of-the-hydrogen-atom': '30.3 玻尔的氢原子理论',
 '30-4-x-rays-atomic-origins-and-applications': '30.4 X 射线：原子起源与应用',
 '30-5-applications-of-atomic-excitations-and-de-excitations': '30.5 原子激发与退激发的应用',
}
assert set(TITLES) == set(SLUGS)

# Translation pools from earlier translated chapters of college-physics (clean translations only)
BLK_ZH = collections.defaultdict(collections.Counter)
PLAIN_ZH = collections.defaultdict(collections.Counter)
for p in sorted(glob.glob(f'data/translations/{BOOK}/*.json')):
    slug = os.path.basename(p)[:-5]
    if slug in SLUGS: continue
    fp = os.path.join(PDIR, slug + '.json')
    if not os.path.exists(fp): continue
    try:
        d = json.load(open(p, encoding='utf8'))
        pg = json.load(open(fp, encoding='utf8'))
    except Exception: continue
    by = {b['id']: b['en'] for b in pg['blocks']}
    for k, v in d.get('blocks', {}).items():
        if k not in by or not isinstance(v, str): continue
        if not re.search(r'[\u4e00-\u9fff]', v) or TR.latin4(v) > 8: continue
        en = by[k]
        BLK_ZH[(k, en)][v] += 1
        PLAIN_ZH[TR.clean(en)][v] += 1
BLK_ZH = {k: c.most_common(1)[0][0] for k, c in BLK_ZH.items()}
PLAIN_ZH = {k: c.most_common(1)[0][0] for k, c in PLAIN_ZH.items()}

def translate_block(b, title_zh):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = TR.clean(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return E.apply_title(en, title_zh)
    if (bid, en) in BLK_ZH: return BLK_ZH[(bid, en)]
    if plain in PLAIN_ZH: return PLAIN_ZH[plain]
    return TR.tr_block(b, title_zh)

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
            report.append((slug, len(page['blocks']), 0, 0, 'kept'))
            continue
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = TR.clean(zh)
        page['status'] = 'translated'
        json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        json.dump({'title_zh': title_zh, 'blocks': blocks}, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        all_zh = ' '.join(TR.clean(z) for z in blocks.values())
        report.append((slug, len(blocks), TR.latin4(all_zh), sum(1 for z in blocks.values() if not re.search(r'[\u4e00-\u9fff]', TR.clean(z))), 'new'))

    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = 360
    json.dump(reg, open(regp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf8'))
    toc['translated_pages'] = 360
    json.dump(toc, open(tocp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    for slug, n, lat, noch, mode in report:
        print(f'{slug:72s} {n:4d} blocks, Latin4 {lat:4d}, no-Chinese {noch:3d} [{mode}]')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
