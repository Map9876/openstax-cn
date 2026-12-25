# -*- coding: utf-8 -*-
"""D36-014 shared translation helpers for algebra-and-trigonometry (Ch 3-6)."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-and-trigonometry'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = open('/tmp/slugs_d36_014.txt', encoding='utf-8').read().strip().split('\n')

TITLES = {
 '3-6-absolute-value-functions': '3.6 绝对值函数',
 '3-7-inverse-functions': '3.7 反函数',
 '3-chapter-review': '函数章节复习',
 '3-key-terms': '关键术语',
 '3-key-equations': '关键方程',
 '3-key-concepts': '关键概念',
 '3-exercises': '函数练习',
 '3-review-exercises': '复习题',
 '3-practice-test': '模拟测验',
 '4-introduction-to-linear-functions': '第 4 章 线性函数导论',
 '4-1-linear-functions': '4.1 线性函数',
 '4-2-modeling-with-linear-functions': '4.2 用线性函数建模',
 '4-3-fitting-linear-models-to-data': '4.3 用数据拟合线性模型',
 '4-chapter-review': '线性函数章节复习',
 '4-key-terms': '关键术语',
 '4-key-concepts': '关键概念',
 '4-exercises': '线性函数练习',
 '4-review-exercises': '复习题',
 '4-practice-test': '模拟测验',
 '5-introduction-to-polynomial-and-rational-functions': '第 5 章 多项式函数与有理函数导论',
 '5-1-quadratic-functions': '5.1 二次函数',
 '5-2-power-functions-and-polynomial-functions': '5.2 幂函数与多项式函数',
 '5-3-graphs-of-polynomial-functions': '5.3 多项式函数的图象',
 '5-4-dividing-polynomials': '5.4 多项式除法',
 '5-5-zeros-of-polynomial-functions': '5.5 多项式函数的零点',
 '5-6-rational-functions': '5.6 有理函数',
 '5-7-inverses-and-radical-functions': '5.7 反函数与根式函数',
 '5-8-modeling-using-variation': '5.8 用变分建模',
 '5-chapter-review': '多项式函数与有理函数章节复习',
 '5-key-terms': '关键术语',
 '5-key-equations': '关键方程',
 '5-key-concepts': '关键概念',
 '5-exercises': '多项式函数与有理函数练习',
 '5-review-exercises': '复习题',
 '5-practice-test': '模拟测验',
 '6-introduction-to-exponential-and-logarithmic-functions': '第 6 章 指数函数与对数函数导论',
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def prose_indices(h):
    return [i for i, p in enumerate(re.split(r'(<[^>]+>)', h))
            if p and not p.startswith('<') and p.strip() and re.search(r'[A-Za-z]{2}', p)
            and 'nbsp' not in p]

def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))

def save(slug, d, overrides=None):
    """overrides: dict block_id -> list of Chinese translations aligned to prose_indices(en)."""
    overrides = overrides or {}
    title_zh = TITLES.get(slug, d['title']['en'])
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i == 'title-' + slug:
            num = re.search(r'<span class="os-number">([^<]*)</span>', h)
            n = num.group(1) if num else ''
            b['zh'] = '<h2 data-type="document-title"><span class="os-number">' + n + '</span> <span class="os-text">' + title_zh + '</span></h2>'
        elif i.endswith('_titlecreatedbycookbook'):
            short = title_zh.split(' ', 1)[-1] if re.match(r'^\d', title_zh) and ' ' in title_zh else title_zh
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + short + x.group(3), h)
        else:
            pis = prose_indices(h)
            parts = re.split(r'(<[^>]+>)', h)
            zs = overrides.get(i)
            if zs is not None:
                assert len(zs) == len(pis), (slug, i, 'count', len(zs), len(pis), [norm(parts[j])[:70] for j in pis])
            else:
                zs = []
            for k, j in enumerate(pis):
                en = norm(parts[j])
                zh = zs[k] if k < len(zs) and zs[k] else None
                if zh is None:
                    zh = LONG.get(en) or GLOSSARY.get(en) or GLOSSARY.get(en.strip(), en)
                if re.search(r'\s$', parts[j]) and not zh.endswith(' '):
                    zh += ' '
                parts[j] = zh
            b['zh'] = ''.join(parts)
        b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = title_zh
    d['status'] = 'translated'
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': title_zh, 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    os.makedirs(TRS, exist_ok=True)
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)

def sync_counts():
    reg_path = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(reg_path, encoding='utf-8'))
    toc_path = os.path.join(ROOT, 'data/books/' + BOOK + '/toc.json')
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

def residual():
    out = []
    for slug in SLUGS:
        d = load(slug)
        for b in d['blocks']:
            en_nodes = [norm(re.split(r'(<[^>]+>)', b['en'])[i]) for i in prose_indices(b['en'])]
            zh_nodes = [norm(re.split(r'(<[^>]+>)', b['zh'])[i]) for i in prose_indices(b['zh'])]
            for e, z in zip(en_nodes, zh_nodes):
                if re.search(r'[A-Za-z]{3}', e) and not re.search(r'[\u4e00-\u9fff]', z) and not re.match(r'(https?://|&gt;|&lt;)', e):
                    out.append((slug, b['id'], e[:140]))
    return out

from d36_014_long import LONG
from d36_014_glossary import GLOSSARY
from d36_014_patch import PATCH
from d36_014_patch2 import PATCH2
GLOSSARY.update(PATCH)
GLOSSARY.update(PATCH2)
