# -*- coding: utf-8 -*-
"""D12-048 shared helpers for algebra-1 chapter 5.5/5.6 pages."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '5-5-0-lesson-overview': '5.5.0 课程概览',
    '5-5-1-identifying-linear-and-exponential-quantities': '5.5.1 识别线性量与指数量',
    '5-5-2-exponential-decay': '5.5.2 指数衰减',
    '5-5-3-using-graphs-to-represent-exponential-decay': '5.5.3 用图象表示指数衰减',
    '5-5-4-justifying-exponential-models': '5.5.4 论证指数模型',
    '5-5-5-writing-equations-to-represent-exponential-decay': '5.5.5 写出表示指数衰减的方程',
    '5-5-6-practice': '5.5.6 练习',
    '5-5-7-lesson-summary': '5.5.7 课程小结',
    '5-6-0-lesson-overview': '5.6.0 课程概览',
    '5-6-1-checking-exponent-rules': '5.6.1 检验指数法则',
    '5-6-2-interpreting-negative-exponents-in-exponential-growth': '5.6.2 解释指数增长中的负指数',
    '5-6-3-interpreting-negative-exponents-in-exponential-decay': '5.6.3 解释指数衰减中的负指数',
}

PHRASES = {
    'Warm Up': '热身',
    'Activity': '活动',
    'Cool Down': '收尾活动',
    'Checking In': '自我检测',
    'Self Check': '自我检测',
    'Additional Resources': '补充资源',
    'Are you ready for more?': '想进一步挑战吗？',
    'Lesson Overview': '课程概览',
    'Lesson Summary': '课程小结',
    'Practice': '练习',
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'Here are the activities that will help you reach those goals:': '以下活动将帮助你达成这些目标：',
    'After these activities, you completed the following practice :': '在这些活动之后，你完成了以下练习：',
    'After that, you’ll practice and review .': '之后，你将练习与复习。',
    'Complete the following questions to practice the skills you have learned in this lesson.': '完成下列问题，练习本课所学的技能。',
    '5.5.1: Identifying Linear and Exponential Quantities': '5.5.1：识别线性量与指数量',
    '5.5.2: Exponential Decay': '5.5.2：指数衰减',
    '5.5.3: Using Graphs to Represent Exponential Decay': '5.5.3：用图象表示指数衰减',
    '5.5.4: Justifying Exponential Models': '5.5.4：论证指数模型',
    '5.5.5: Writing Equations to Represent Exponential Decay': '5.5.5：写出表示指数衰减的方程',
    '5.5.6: Practice': '5.5.6：练习',
    '5.5.7: Lesson Summary': '5.5.7：课程小结',
    '5.6.1: Checking Exponent Rules': '5.6.1：检验指数法则',
    '5.6.2: Interpreting Negative Exponents in Exponential Growth': '5.6.2：解释指数增长中的负指数',
    '5.6.3: Interpreting Negative Exponents in Exponential Decay': '5.6.3：解释指数衰减中的负指数',
    '5.6.4: Using Scientific Notation': '5.6.4：使用科学记数法',
    '5.6.5: Applying Scientific Notation': '5.6.5：应用科学记数法',
    '5.6.6: Interpreting Negative Exponents and Scientific Notation': '5.6.6：解释负指数与科学记数法',
    '5.6.7: Practice': '5.6.7：练习',
    '5.6.8: Lesson Summary': '5.6.8：课程小结',
    'Analyzing Exponential Decay': '分析指数衰减',
    'Connecting Tables and Graphs in Exponential Decay Functions': '联系指数衰减函数中的表格与图象',
    'More Exponential Models': '更多指数模型',
    'Interpreting Negative Exponents in Exponential Growth': '解释指数增长中的负指数',
    'Interpreting Negative Exponents in Exponential Decay': '解释指数衰减中的负指数',
    '5.5.2: Self Check': '5.5.2：自我检测',
    '5.5.2: Additional Resources': '5.5.2：补充资源',
    '5.5.3: Self Check': '5.5.3：自我检测',
    '5.5.3: Additional Resources': '5.5.3：补充资源',
    '5.5.4: Self Check': '5.5.4：自我检测',
    '5.5.4: Additional Resources': '5.5.4：补充资源',
    '5.6.2: Self Check': '5.6.2：自我检测',
    '5.6.2: Additional Resources': '5.6.2：补充资源',
    '5.6.3: Self Check': '5.6.3：自我检测',
    '5.6.3: Additional Resources': '5.6.3：补充资源',
    '5.6.4: Self Check': '5.6.4：自我检测',
    '5.6.4: Additional Resources': '5.6.4：补充资源',
    '5.6.5: Self Check': '5.6.5：自我检测',
    '5.6.5: Additional Resources': '5.6.5：补充资源',
}

def clean(h):
    h = re.sub(r'<!--[\s\S]*?-->', ' ', h)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def sub_text(html, mapping):
    if not mapping:
        return html
    pat = re.compile('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)))
    out, i = [], 0
    for m in re.finditer(r'<[^>]+>', html):
        if m.start() > i:
            out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    if i < len(html):
        out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:]))
    return ''.join(out)

def rep(en, pairs):
    for a, b in pairs:
        assert a in en, 'missing segment: ' + repr(a)
        en = en.replace(a, b, 1)
    return en

def math_parts(html):
    spans = re.findall(r'<span class="os-math-in-para">.*?</span>', html, re.S)
    if spans:
        return spans
    return re.findall(r'<math\b[^>]*>.*?</math>', html, re.S)

def setup(d, slug):
    tzh = TITLES[slug]
    suffix = tzh.split(' ', 1)[-1] if ' ' in tzh and tzh[0].isdigit() else tzh
    simple = {k: v for k, v in PHRASES.items() if '<' not in k}
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>'
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + suffix + x.group(3), h)
            b['zh'] = re.sub(r'(<span class="os-divider">)([\s\S]*?)(</span>)', r'\1 \3', b['zh'])
        elif i == 'blk-00001':
            b['zh'] = re.sub(r'(•\s*)([^\n<]+)', lambda x: x.group(1) + suffix, h)
        elif h.strip().startswith('<h'):
            key = clean(h)
            if key in PHRASES:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                 lambda x, z=PHRASES[key]: x.group(1) + z + x.group(3), h)
            elif 'os-subtitle-label' in h:
                m = re.search(r'<span class="os-subtitle-label">([\s\S]*?)</span>', h)
                if m and m.group(1) in PHRASES:
                    b['zh'] = h.replace(m.group(1), PHRASES[m.group(1)])
        if not b['zh']:
            b['zh'] = sub_text(h, simple)
    return {b['id']: b for b in d['blocks']}

def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))

def save(slug, d, title_zh=None):
    tzh = title_zh or TITLES[slug]
    for b in d['blocks']:
        if b['zh']:
            b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = tzh
    d['status'] = 'translated'
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    missing = [b['id'] for b in d['blocks'] if not b['zh']]
    print(('OK ' if not missing else 'MISSING ') + slug + ': ' + str(len(d['blocks'])) + ' blocks' + ((' -> ' + ', '.join(missing)) if missing else ''))
    return not missing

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
