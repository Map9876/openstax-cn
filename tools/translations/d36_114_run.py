# -*- coding: utf-8 -*-
"""D36-114 batch translator for biology-ap-courses (36.2–38.4 + appendices + index, 36 pages)."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_114_core as C
import d36_114_patch as P
import d36_114_qa as Q
E = C.E

BOOK = 'biology-ap-courses'
SLUGS = [l.strip() for l in open('/tmp/d36_114_slugs.txt') if l.strip()]
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
REG = json.load(open('data/registry/books.json'))

TITLES = {
 '36-2-life-histories-and-natural-selection': '36.2 生活史与自然选择',
 '36-3-environmental-limits-to-population-growth': '36.3 种群增长的环境限制',
 '36-4-population-dynamics-and-regulation': '36.4 种群动态与调节',
 '36-5-human-population-growth': '36.5 人类种群增长',
 '36-6-community-ecology': '36.6 群落生态学',
 '36-7-behavioral-biology-proximate-and-ultimate-causes-of-behavior': '36.7 行为生物学：行为的近因与远因',
 '37-introduction': '引言',
 '37-1-ecology-for-ecosystems': '37.1 生态系统生态学',
 '37-2-energy-flow-through-ecosystems': '37.2 生态系统中的能量流动',
 '37-3-biogeochemical-cycles': '37.3 生物地球化学循环',
 '38-introduction': '引言',
 '38-1-the-biodiversity-crisis': '38.1 生物多样性危机',
 '38-2-the-importance-of-biodiversity-to-human-life': '38.2 生物多样性对人类生活的重要性',
 '38-3-threats-to-biodiversity': '38.3 生物多样性面临的威胁',
 '38-4-preserving-biodiversity': '38.4 保护生物多样性',
 'a-the-periodic-table-of-elements': 'A | 元素周期表',
 'b-geological-time': 'B | 地质年代',
 'c-measurements-and-the-metric-system': 'C | 测量与公制',
 'index': '索引',
}

COMMON = {
 'Introduction': '引言', 'Key Terms': '关键术语', 'Chapter Summary': '本章小结',
 'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思维题',
 'Science Practice Challenge Questions': '科学实践挑战题',
}

def title_zh(slug):
    if slug in TITLES: return TITLES[slug]
    t = TOC['by_slug'][slug]['title'].replace('\xa0', ' ').replace('&nbsp;', ' ').strip()
    if t in COMMON: return COMMON[t]
    if t.startswith('Test Prep for AP'): return 'AP® 课程备考'
    return E.tr_heading(t)

def run(write=True):
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    total = 0
    for slug in SLUGS:
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        d = json.load(open(pp))
        tz = title_zh(slug)
        d['title']['zh'] = tz
        tr = {'title_zh': tz, 'blocks': {}}
        for b in d['blocks']:
            zh = P.post(Q.apply(E.translate_block(b, tz)))
            b['zh'] = zh
            b['text_zh'] = E.clean(zh)
            tr['blocks'][b['id']] = zh
        if write:
            d['status'] = 'translated'
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        total += len(d['blocks'])
        print(f'{"✓" if write else "·"} {slug}: {len(d["blocks"])} blocks -> {tz}')
    print('TOTAL', total, 'blocks across', len(SLUGS), 'pages')
    pages_dir = f'data/books/{BOOK}/pages'
    translated = sum(1 for f in os.listdir(pages_dir) if f.endswith('.json')
                     and json.load(open(os.path.join(pages_dir, f))).get('status') == 'translated')
    TOC['translated_pages'] = translated
    for b in REG['books']:
        if b['slug'] == BOOK: b['translated_pages'] = translated
    if write:
        json.dump(TOC, open(f'data/books/{BOOK}/toc.json', 'w'), ensure_ascii=False, indent=2)
        json.dump(REG, open('data/registry/books.json', 'w'), ensure_ascii=False, indent=2)
    print('translated_pages=', translated)

if __name__ == '__main__':
    run('--check' not in sys.argv)
