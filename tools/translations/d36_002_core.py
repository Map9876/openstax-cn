# -*- coding: utf-8 -*-
"""D36-002 shared translation helpers for algebra-1 Unit 6 factoring pages."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

SLUGS = open('/tmp/slugs.txt', encoding='utf-8').read().strip().split('\n')

TITLES = {
    '6-3-7-lesson-summary': '6.3.7 课程小结',
    '6-4-0-lesson-overview': '6.4.0 课程概览',
    '6-4-1-finding-factors': '6.4.1 求因数',
    '6-4-2-finding-the-gcf-of-two-or-more-expressions': '6.4.2 求两个或更多代数式的最大公因数',
    '6-4-3-factoring-the-gcf-from-polynomials': '6.4.3 提取多项式的最大公因数',
    '6-4-4-factoring-polynomials-by-grouping': '6.4.4 用分组法分解多项式',
    '6-4-5-can-you-factor-the-polynomial': '6.4.5 你能分解这个多项式吗？',
    '6-4-6-practice': '6.4.6 练习',
    '6-4-7-lesson-summary': '6.4.7 课程小结',
    '6-5-0-lesson-overview': '6.5.0 课程概览',
    '6-5-1-undoing-foil': '6.5.1 逆向运用 FOIL 法则',
    '6-5-2-factoring-trinomials-with-leading-coefficients-of-1': '6.5.2 分解首项系数为 1 的三项式',
    '6-5-3-factoring-trinomials-using-trial-and-error': '6.5.3 用试错法分解三项式',
    '6-5-4-factoring-trinomials-using-the-ac-method-and-substitution': '6.5.4 用“ac”法和换元法分解三项式',
    '6-5-5-choosing-your-own-method-to-factor-trinomials': '6.5.5 自行选择方法分解三项式',
    '6-5-6-practice': '6.5.6 练习',
    '6-5-7-lesson-summary': '6.5.7 课程小结',
    '6-6-0-lesson-overview': '6.6.0 课程概览',
    '6-6-1-identifying-perfect-square-trinomials': '6.6.1 识别完全平方三项式',
    '6-6-2-factoring-perfect-square-trinomials': '6.6.2 分解完全平方三项式',
    '6-6-3-factoring-the-difference-of-squares': '6.6.3 分解平方差',
    '6-6-4-sorting-polynomials-by-factoring-methods': '6.6.4 按分解方法对多项式分类',
    '6-6-5-practice': '6.6.5 练习',
    '6-6-6-lesson-summary': '6.6.6 课程小结',
    '6-7-0-lesson-overview': '6.7.0 课程概览',
    '6-7-1-factoring-strategies-for-polynomials': '6.7.1 多项式分解策略',
    '6-7-2-reviewing-general-strategies-to-factor-a-polynomial': '6.7.2 复习分解多项式的通用策略',
    '6-7-3-implementing-general-strategies-for-factoring': '6.7.3 运用分解多项式的通用策略',
    '6-7-4-is-the-polynomial-completely-factored': '6.7.4 多项式是否已彻底分解？',
    '6-7-5-practice': '6.7.5 练习',
    '6-7-6-lesson-summary': '6.7.6 课程小结',
    '6-project-6-overview': '项目 6 概览',
    '6-areas-of-rectangles': '长方形的面积',
    '6-dimensions-and-areas-of-rectangles': '长方形的尺寸与面积',
    '6-create-your-own-rectangles': '自己创建长方形',
    '6-unit-6-wrap-up': '第 6 单元总结',
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def prose_indices(h):
    return [i for i, p in enumerate(re.split(r'(<[^>]+>)', h))
            if p and not p.startswith('<') and p.strip() and re.search(r'[A-Za-z]{2}', p)
            and 'nbsp' not in p]

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))

def save(slug, d, zh_nodes):
    """zh_nodes: dict block_id -> list of Chinese text nodes matching prose_indices(h)."""
    for b in d['blocks']:
        i, h = b['id'], b['en']
        pis = prose_indices(h)
        if i in ('title-' + slug,) or (i.endswith('_titlecreatedbycookbook')):
            tzh = TITLES[slug]
            short = tzh.split(' ', 1)[-1] if re.match(r'^\d', tzh) and ' ' in tzh else tzh
            if i.startswith('title-'):
                b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>'
            else:
                b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                                 lambda x: x.group(1) + short + x.group(3), h)
        elif i == 'blk-00001' and '<p class="folio-module">' in h:
            tzh = TITLES[slug]
            short = tzh.split(' ', 1)[-1] if re.match(r'^\d', tzh) and ' ' in tzh else tzh
            b['zh'] = re.sub(r'(<p class="folio-module">)([\s\S]*?)(</p>)',
                             lambda x: x.group(1) + '\n  ' + short + x.group(3), h)
        else:
            zs = zh_nodes.get(i)
            parts = re.split(r'(<[^>]+>)', h)
            if zs is not None:
                assert len(zs) == len(pis), (slug, i, 'count', len(zs), len(pis), [norm(parts[j])[:70] for j in pis])
                for j, z in zip(pis, zs):
                    parts[j] = z
            else:
                for j in pis:
                    parts[j] = GLOSSARY.get(norm(parts[j]), norm(parts[j]))
            b['zh'] = ''.join(parts)
        b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = TITLES[slug]
    d['status'] = 'translated'
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)

def sync_counts():
    reg_path = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(reg_path, encoding='utf-8'))
    toc_path = os.path.join(ROOT, 'data/books/algebra-1/toc.json')
    toc = json.load(open(toc_path, encoding='utf-8'))
    count = len([f for f in os.listdir(TRS) if f.endswith('.json')])
    for b in reg['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = count
    toc['translated_pages'] = count
    with open(reg_path, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
    with open(toc_path, 'w', encoding='utf-8') as f:
        json.dump(toc, f, ensure_ascii=False, indent=2)
    print('translated_pages ->', count)

from d36_002_glossary import GLOSSARY
