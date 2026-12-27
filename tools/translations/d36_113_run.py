# -*- coding: utf-8 -*-
"""D36-113 batch translator for biology-ap-courses (33.3–36.1, 36 pages)."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_113_engine as E

BOOK = 'biology-ap-courses'
SLUGS = [l.strip() for l in open('/tmp/d36_113_slugs.txt') if l.strip()]
TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
REG = json.load(open('data/registry/books.json'))

TITLES = {
    '33-3-antibodies': '33.3 抗体',
    '33-4-disruptions-in-the-immune-system': '33.4 免疫系统的失调',
    '34-introduction': '引言',
    '34-1-reproduction-methods': '34.1 繁殖方式',
    '34-2-fertilization': '34.2 受精',
    '34-3-human-reproductive-anatomy-and-gametogenesis': '34.3 人类生殖解剖学与配子发生',
    '34-4-hormonal-control-of-human-reproduction': '34.4 人类生殖的激素调控',
    '34-5-fertilization-and-early-embryonic-development': '34.5 受精与早期胚胎发育',
    '34-6-organogenesis-and-vertebrate-axis-formation': '34.6 器官发生与脊椎动物体轴形成',
    '34-7-human-pregnancy-and-birth': '34.7 人类妊娠与分娩',
    '35-introduction': '引言',
    '35-1-the-scope-of-ecology': '35.1 生态学的范围',
    '35-2-biogeography': '35.2 生物地理学',
    '35-3-terrestrial-biomes': '35.3 陆地生物群系',
    '35-4-aquatic-biomes': '35.4 水生生物群系',
    '35-5-climate-and-the-effects-of-global-climate-change': '35.5 气候与全球气候变化的影响',
    '36-introduction': '引言',
    '36-1-population-demography': '36.1 种群统计学',
}

def title_zh(slug):
    if slug in TITLES: return TITLES[slug]
    t = TOC['by_slug'][slug]['title'].replace('\xa0', ' ').replace('&nbsp;', ' ').strip()
    return {
        'Introduction': '引言', 'Key Terms': '关键术语', 'Chapter Summary': '本章小结',
        'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思维题',
        'Science Practice Challenge Questions': '科学实践挑战题',
    }.get(t, 'AP® 课程备考' if t.startswith('Test Prep for AP') else E.tr_heading(t))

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
            zh = E.translate_block(b, tz)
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
