# -*- coding: utf-8 -*-
"""D36-006 shared translation helpers for algebra-1 (vertex form / transformations / Unit 8 start)."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = open('/tmp/slugs.txt', encoding='utf-8').read().strip().split('\n')

TITLES = {
    '7-15-1-analyzing-two-sets-of-equations': '7.15.1 分析两组方程',
    '7-15-2-the-vertex-form': '7.15.2 顶点形式',
    '7-15-3-the-coordinates-of-the-vertex': '7.15.3 顶点的坐标',
    '7-15-4-the-graph-of-a-function-in-vertex-form': '7.15.4 顶点形式函数的图象',
    '7-15-5-practice': '7.15.5 练习',
    '7-15-6-lesson-summary': '7.15.6 课程小结',
    '7-16-0-lesson-overview': '7.16.0 课程概览',
    '7-16-1-three-forms-of-quadratic-expressions': '7.16.1 二次表达式的三种形式',
    '7-16-2-graph-functions-in-vertex-form': '7.16.2 用顶点形式画函数图象',
    '7-16-3-quadratic-equations-and-graphs': '7.16.3 二次方程与图象',
    '7-16-4-sketching-a-graph-of-an-equation': '7.16.4 草绘方程的图象',
    '7-16-5-practice': '7.16.5 练习',
    '7-16-6-lesson-summary': '7.16.6 课程小结',
    '7-17-0-lesson-overview': '7.17.0 课程概览',
    '7-17-1-quadratic-expressions-in-different-forms': '7.17.1 不同形式的二次表达式',
    '7-17-2-modify-expressions-to-translate-graphs': '7.17.2 修改表达式以平移图象',
    '7-17-3-changing-the-parameters-of-a-quadratic-expression': '7.17.3 改变二次表达式的参数',
    '7-17-4-transforming-the-parent-function': '7.17.4 变换母函数',
    '7-17-5-equations-of-graph-translations': '7.17.5 图象平移的方程',
    '7-17-6-practice': '7.17.6 练习',
    '7-17-7-lesson-summary': '7.17.7 课程小结',
    '7-project-7-overview': '项目 7 概览',
    '7-introduction-to-fountain-design': '喷泉设计简介',
    '7-design-a-fountain': '设计一座喷泉',
    '7-unit-7-wrap-up': '第 7 单元总结',
    '8-unit-8-overview': '第 8 单元概览',
    '8-write-equivalent-expressions-mini-lesson-review': '写出等价表达式：微课复习',
    '8-find-intercepts-mini-lesson-review': '求截距：微课复习',
    '8-match-quadratic-graphs-and-their-equations-mini-lesson-review': '匹配二次函数的图象与方程：微课复习',
    '8-unit-8-overview-wrap-up': '第 8 单元概览：总结',
    '8-1-0-lesson-overview': '8.1.0 课程概览',
    '8-1-1-understanding-a-situation-with-quadratic-equations': '8.1.1 用二次方程理解情境',
    '8-1-2-modeling-a-quadratic-problem': '8.1.2 建立二次问题模型',
    '8-1-3-formulating-a-quadratic-equation-to-represent-the-model': '8.1.3 列出表示模型的二次方程',
    '8-1-4-interpreting-a-solution': '8.1.4 解释解的含义',
    '8-1-5-practice': '8.1.5 练习',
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
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i == 'title-' + slug:
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + TITLES[slug] + '</span></h2>'
        elif i.endswith('_titlecreatedbycookbook'):
            tzh = TITLES[slug]
            short = tzh.split(' ', 1)[-1] if re.match(r'^\d', tzh) and ' ' in tzh else tzh
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + short + x.group(3), h)
        elif i == 'blk-00001' and '<p class="folio-module">' in h:
            tzh = TITLES[slug]
            short = tzh.split(' ', 1)[-1] if re.match(r'^\d', tzh) and ' ' in tzh else tzh
            b['zh'] = re.sub(r'(<p class="folio-module">)([\s\S]*?)(</p>)',
                             lambda x: x.group(1) + '\n  ' + short + x.group(3), h)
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
                zh = zs[k] if zs and k < len(zs) else None
                if zh is None:
                    zh = GLOSSARY.get(en, en)
                parts[j] = zh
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

def residual():
    out = []
    for slug in SLUGS:
        d = load(slug)
        for b in d['blocks']:
            en_nodes = [norm(re.split(r'(<[^>]+>)', b['en'])[i]) for i in prose_indices(b['en'])]
            zh_nodes = [norm(re.split(r'(<[^>]+>)', b['zh'])[i]) for i in prose_indices(b['zh'])]
            for e, z in zip(en_nodes, zh_nodes):
                if re.search(r'[A-Za-z]{3}', e) and not re.search(r'[\u4e00-\u9fff]', z):
                    if not re.search(r'(MathML|checkmark|nbsp)', e):
                        out.append((slug, b['id'], e[:140]))
    return out

from d36_006_glossary import GLOSSARY
