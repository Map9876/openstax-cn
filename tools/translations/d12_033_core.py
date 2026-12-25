# -*- coding: utf-8 -*-
"""D12-033 shared helpers for algebra-1 chapter 4 pages."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '4-unit-4-overview-wrap-up': '第 4 单元概述：总结',
    '4-1-0-lesson-overview': '4.1.0 课程概览',
    '4-1-1-contrasting-two-relationships-by-reasoning': '4.1.1 通过推理对比两种关系',
    '4-1-2-reasoning-graphically-about-the-relationship-between-the-two-quantities': '4.1.2 用图象推理两个量之间的关系',
    '4-1-3-examining-relations-and-functions': '4.1.3 考察关系与函数',
    '4-1-4-describing-functional-relationships': '4.1.4 描述函数关系',
    '4-1-5-modeling-relationships-between-two-variables': '4.1.5 为两个变量之间的关系建模',
    '4-1-6-practice': '4.1.6 练习',
    '4-1-7-lesson-summary': '4.1.7 课程小结',
    '4-2-0-lesson-overview': '4.2.0 课程概览',
    '4-2-1-interpreting-graphs-to-answer-questions': '4.2.1 解读图象回答问题',
    '4-2-2-interpreting-statements-written-in-function-notation': '4.2.2 解读用函数记号写出的语句',
}

# common heading / recurring sentence translations
PHRASES = {
    'Warm Up': '热身',
    'Activity': '活动',
    'Cool Down': '收尾活动',
    'Additional Resources': '补充资源',
    'Are you ready for more?': '想进一步挑战吗？',
    'Checking In': '自我检测',
    'Self Check': '自我检测',
    'Example 1': '例 1',
    'Solution': '解答',
    'Analysis': '分析',
    'Day 1': '第 1 天',
    'Day 2': '第 2 天',
    'Day 3': '第 3 天',
    'Lesson Overview': '课程概览',
    'Practice': '练习',
    'Lesson Summary': '课程小结',
    'Explain when a relationship between two quantities is a function.': '说明两个量之间的关系何时是函数。',
    'Identify independent and dependent variables in a function, and use words and graphs to represent the function.': '识别函数中的自变量与因变量，并用文字和图象表示该函数。',
    'Explain what descriptions and graphs of functions tell us about situations.': '解释函数的描述与图象能告诉我们关于情境的哪些信息。',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'Here are the <strong>activities</strong> that will help you reach those goals:': '以下<strong>活动</strong>将帮助你达成这些目标：',
    'After that, you’ll <strong>practice and review</strong>.': '之后，你将<strong>练习与复习</strong>。',
}


def sub_text(html, mapping):
    if not mapping:
        return html
    pat = re.compile('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)))
    out = []
    i = 0
    for m in re.finditer(r'<[^>]+>', html):
        if m.start() > i:
            out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    if i < len(html):
        out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:]))
    return ''.join(out)


def sub_tags(html, tag, mapping):
    pat = re.compile(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)')
    def repl(m):
        key = re.sub(r'\s+', ' ', m.group(2)).strip()
        return m.group(1) + mapping[key] + m.group(3) if key in mapping else m.group(0)
    return pat.sub(repl, html)


def li_localize(en, items_zh):
    # top-level <li>...</li> in order; keep nested <ul> intact by handling outer list items
    return sub_tags(en, 'li', items_zh)


def save(slug, d, title_zh=None, extra=None):
    clean = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
    tzh = title_zh or TITLES[slug]
    for b in d['blocks']:
        if b['zh']:
            b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = tzh
    d['status'] = 'translated'
    if extra:
        extra(d)
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    missing = [b['id'] for b in d['blocks'] if not b['zh']]
    print(('OK ' if not missing else 'MISSING ') + slug + ': ' + str(len(d['blocks'])) + ' blocks' + ((' -> ' + ', '.join(missing)) if missing else ''))
    return not missing


def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))


def setup(d, slug):
    tzh = TITLES[slug]
    # heading suffix (text after section number)
    suffix = tzh.split(' ', 1)[-1] if ' ' in tzh and tzh[0].isdigit() else tzh
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>'
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + suffix + x.group(3), h)
            b['zh'] = re.sub(r'(<span class="os-divider">)([\s\S]*?)(</span>)', r'\1 \3', b['zh'])
        elif i == 'blk-00001':
            b['zh'] = sub_text(h.replace('•', '•'), PHRASES)
            # folio-module: "4.1.0 • Lesson Overview" -> "4.1.0 • 课程概览"
            b['zh'] = re.sub(r'(•\s*)([^\n<]+)', lambda m: m.group(1) + PHRASES.get(m.group(2).strip(), m.group(2)), b['zh'])
        elif h.strip().startswith('<p'):
            key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
            if key in PHRASES:
                b['zh'] = sub_text(h, PHRASES)
            elif key.endswith('Lesson Overview') and '•' in key:
                b['zh'] = sub_text(h, PHRASES)
        elif h.strip().startswith('<h') and re.search(r'<h[234][^>]*>', h):
            key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
            if key in PHRASES:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                 lambda x, z=PHRASES[key]: x.group(1) + z + x.group(3), h)
