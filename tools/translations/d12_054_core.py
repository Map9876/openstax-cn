# -*- coding: utf-8 -*-
"""D12-054 shared helpers for algebra-1 5.14.4 - 5.analyze-data pages."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '5-14-4-using-function-notation-to-compare-linear-and-exponential-functions':
        '5.14.4 用函数记号比较一次函数与指数函数',
    '5-14-5-practice': '5.14.5 练习',
    '5-14-6-lesson-summary': '5.14.6 课程小结',
    '5-15-0-lesson-overview': '5.15.0 课程概览',
    '5-15-1-writing-equivalent-expressions': '5.15.1 写出等价表达式',
    '5-15-2-linear-function-constant-rate-of-change': '5.15.2 一次函数的恒定变化率',
    '5-15-3-growth-rate-of-an-exponential-function': '5.15.3 指数函数的增长率',
    '5-15-4-comparing-linear-and-exponential-growth': '5.15.4 比较一次增长与指数增长',
    '5-15-5-practice': '5.15.5 练习',
    '5-15-6-lesson-summary': '5.15.6 课程小结',
    '5-project-5-overview': '项目 5 概览',
    '5-analyze-data': '分析数据',
}

PHRASES = {
    'Warm Up': '热身',
    'Activity': '活动',
    'Cool Down': '收尾活动',
    'Checking In': '自我检测',
    '5.14.2: Self Check': '5.14.2：自我检测',
    '5.14.2: Additional Resources': '5.14.2：补充资源',
    '5.14.3: Self Check': '5.14.3：自我检测',
    '5.14.3: Additional Resources': '5.14.3：补充资源',
    '5.15.2: Self Check': '5.15.2：自我检测',
    '5.15.2: Additional Resources': '5.15.2：补充资源',
    '5.15.3: Self Check': '5.15.3：自我检测',
    '5.15.3: Additional Resources': '5.15.3：补充资源',
    'Self Check': '自我检测',
    'Additional Resources': '补充资源',
    'Lesson Overview': '课程概览',
    'Lesson Summary': '课程小结',
    'Practice': '练习',
    'Cool Down': '收尾活动',
    'Determining Rate of Change of Linear Functions': '确定一次函数的变化率',
    'Determining the Growth Rate of Exponential Functions': '确定指数函数的增长率',
    'Video: Analyzing Tables of Exponential Functions': '视频：分析指数函数的表格',
    'Project Activities': '项目活动',
    'Learning Targets': '学习目标',
    'Analyze Data': '分析数据',
    'Writing Equations to Model Populations': '写出人口建模方程',
    'Open-ended Modeling with Data Investigation': '开放式数据调查建模',
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'Here are the activities that helped you reach those goals:':
        '以下活动帮助你达成了这些目标：',
    'Here are the <strong>activities</strong> that helped you reach those goals:':
        '以下<strong>活动</strong>帮助你达成了这些目标：',
    'Here are the <strong>activities</strong> that will help you reach those goals:':
        '以下是帮助你达成这些目标的<strong>活动</strong>：',
    'Here are the activities that helped you reach those goals:':
        '以下活动帮助你达成了这些目标：',
    'After these activities, you completed the following <strong>practice</strong> :':
        '在这些活动之后，你完成了以下<strong>练习</strong>：',
    'After these activities, you completed the following practice :':
        '在这些活动之后，你完成了以下练习：',
    'Here are the <strong>activities</strong> that will help you reach those goals:':
        '以下是帮助你达成这些目标的<strong>活动</strong>：',
    'Complete the following questions to practice the skills you have learned in this lesson.':
        '完成下列问题，练习本课所学的技能。',
    'Use tables, calculations, and graphs to compare growth rates of linear and exponential functions and predict how the quantities eventually change.':
        '利用表格、计算和图象比较一次函数与指数函数的增长率，并预测这两个量最终如何变化。',
    'After these activities, you completed the following <strong>practice and review</strong>:':
        '在这些活动之后，你完成了以下<strong>练习与复习</strong>：',
    'After these activities, you completed the following <strong>practice</strong> :':
        '在这些活动之后，你完成了以下<strong>练习</strong>：',
    'After these activities, you completed the following <strong>practice</strong>:':
        '在这些活动之后，你完成了以下<strong>练习</strong>：',
    'After these activities, you completed the following <strong>practice and review</strong> :':
        '在这些活动之后，你完成了以下<strong>练习与复习</strong>：',
    'After that, you’ll <strong>practice and review</strong>.':
        '之后，你将进行<strong>练习与复习</strong>。',
    'When you finish this project, you will have demonstrated how to:':
        '完成本项目后，你将展示如何：',
    'Determine how well a chosen model fits the given information.':
        '判断所选模型与给定信息的吻合程度。',
    'Determine whether to use a linear function or an exponential function to model real-world data.':
        '判断应使用一次函数还是指数函数对现实数据建模。',
    'Calculate rates of change of functions given graphs, equations, or tables.':
        '根据图象、方程或表格计算函数的变化率。',
    'Use rates of change to describe how a linear function and an exponential function change over equal intervals.':
        '用变化率描述一次函数与指数函数在相等区间上的变化方式。',
    '5.14.1: Distinguish Linear and Exponential Growth': '5.14.1：区分一次增长与指数增长',
    '5.14.2: Using Tables to Compare Linear and Exponential Growth Functions':
        '5.14.2：用表格比较一次增长函数与指数增长函数',
    '5.14.3: Compare Linear Functions with Exponential Functions':
        '5.14.3：比较一次函数与指数函数',
    '5.14.4: Using Function Notation to Compare Linear and Exponential Functions':
        '5.14.4：用函数记号比较一次函数与指数函数',
    '5.14.5: Practice': '5.14.5：练习',
    '5.14.6: Lesson Summary': '5.14.6：课程小结',
    '5.15.1: Writing Equivalent Expressions': '5.15.1：写出等价表达式',
    '5.15.2: Linear Function Constant Rate of Change': '5.15.2：一次函数的恒定变化率',
    '5.15.3: Growth Rate of an Exponential Function': '5.15.3：指数函数的增长率',
    '5.15.4: Comparing Linear and Exponential Growth': '5.15.4：比较一次增长与指数增长',
    '5.15.5: Practice': '5.15.5：练习',
    '5.15.6: Lesson Summary': '5.15.6：课程小结',
    'Self Check': '自我检测',
    'Additional Resources': '补充资源',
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
        b['zh'] = ''
        if i.startswith('title-'):
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>'
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + suffix + x.group(3), h)
            b['zh'] = re.sub(r'(<span class="os-divider">)([\s\S]*?)(</span>)', r'\1 \3', b['zh'])
        elif i == 'blk-00001':
            if '•' in h:
                b['zh'] = re.sub(r'(•\s*)([^\n<]+)', lambda x: x.group(1) + suffix, h)
            else:
                b['zh'] = h.replace(clean(h), suffix)
        elif h.strip().startswith('<h'):
            key = clean(h)
            if key in PHRASES:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                 lambda x, z=PHRASES[key]: x.group(1) + z + x.group(3), h)
            elif 'os-subtitle-label' in h:
                m = re.search(r'<span class="os-subtitle-label">([\s\S]*?)</span>', h)
                if m and clean(m.group(1)) in PHRASES:
                    b['zh'] = h.replace(m.group(1), PHRASES[clean(m.group(1))])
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
