# -*- coding: utf-8 -*-
"""D12-046 shared helpers for algebra-1 chapter 5 pages."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '5-1-7-lesson-summary': '5.1.7 课程小结',
    '5-2-0-lesson-overview': '5.2.0 课程概览',
    '5-2-1-perfect-squares-revisited': '5.2.1 回顾完全平方数',
    '5-2-2-the-nth-root': '5.2.2 n 次方根',
    '5-2-3-radicals-and-rational-exponents': '5.2.3 根式与有理指数',
    '5-2-4-properties-of-exponents-with-rationals': '5.2.4 有理指数的指数性质',
    '5-2-5-practice': '5.2.5 练习',
    '5-2-6-lesson-summary': '5.2.6 课程小结',
    '5-3-0-lesson-overview': '5.3.0 课程概览',
    '5-3-1-creating-a-pictorial-representation-of-exponential-growth': '5.3.1 用图示表示指数增长',
    '5-3-2-exploring-different-growth-patterns': '5.3.2 探索不同的增长模式',
    '5-3-3-compare-and-contrast-two-patterns': '5.3.3 比较与对照两种模式',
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
    'Example 1': '例 1',
    'Example 2': '例 2',
    'Simplifying Radicals': '化简根式',
    'Rewriting Radicals': '改写根式',
    'Compare and Contrast Graphs': '比较与对照图象',
    'Exploring Linear and Exponential Growth': '探索线性增长与指数增长',
    'Video: Learning About Rational Exponents': '视频：学习有理指数',
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'In this lesson, you will learn how to write terms that include rational exponents as radicals and vice versa.': '本课中，你将学习如何把含有理指数的项写成根式，以及反过来把根式写成有理指数形式。',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'Here are the <strong>activities</strong> that helped you reach those goals:': '以下<strong>活动</strong>帮助你达成了这些目标：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'After these activities, you completed the following <strong>practice</strong>:': '在这些活动之后，你完成了以下<strong>练习</strong>：',
    'After these activities, you completed the following practice :': '在这些活动之后，你完成了以下练习：',
    'After these activities, you completed the following <strong>practice</strong>\n        :': '在这些活动之后，你完成了以下<strong>练习</strong>：',
    'Here are the <strong>activities</strong> that will help you reach those goals:': '以下<strong>活动</strong>将帮助你达成这些目标：',
    'Here are the activities that will help you reach those goals:': '以下活动将帮助你达成这些目标：',
    'After that, you’ll <strong>practice and review</strong>.': '之后，你将<strong>练习与复习</strong>。',
    'After that, you’ll practice and review .': '之后，你将练习与复习。',
    'Complete the following questions to practice the skills you have learned in this lesson.': '完成下列问题，练习本课所学的技能。',
    'Complete the following questions to practice the skills you have learned in this lesson': '完成下列问题，练习本课所学的技能',
    'Simplifying expressions using different properties for exponents.': '运用指数的各种性质化简表达式。',
    'Simplify expressions using different properties for exponents.': '运用指数的各种性质化简表达式。',
    'Simplify expressions containing exponents of zero.': '化简含零指数的表达式。',
    'Use the definition of a negative exponent to simplify expressions.': '利用负指数的定义化简表达式。',
    'Simplify radical expressions with even and odd indexes.': '化简根指数为偶数和奇数的根式表达式。',
    'Rewrite expressions with rational exponents as roots.': '把含有理指数的表达式改写为根式。',
    'Use properties for exponents with rational exponents.': '运用指数性质处理有理指数。',
    'Use properties of exponents with rational exponents.': '运用指数性质处理有理指数。',
    'Compare growth patterns using calculations and graphs.': '利用计算和图象比较增长模式。',
    'Use words and expressions to describe patterns in tables of values.': '用文字和表达式描述数值表中的模式。',
    'Write expressions and create tables of values to represent them using descriptions of linear and exponential relationships.': '根据线性关系与指数关系的描述写出表达式并制作数值表。',
    'Begin making connections between linear and exponential growth and the real world (especially financially).': '开始建立线性增长、指数增长与现实世界（尤其是财务情境）之间的联系。',
    'Work with a partner to discuss and answer the following questions.': '与同伴合作，讨论并回答下列问题。',
    'Simplify.': '化简。',
    'Explain how you know.': '说明你如何判断。',
    'What type of function is represented by the table?': '该表格表示哪一类函数？',
    'true': '正确',
    'false': '错误',
    '5.1.1: Understanding Exponents': '5.1.1：理解指数',
    '5.1.2: Using Product and Quotient Properties for Exponents': '5.1.2：运用指数的乘法与除法性质',
    '5.1.3: Using Zero Exponent Property and Negative Exponents': '5.1.3：运用零指数性质与负指数',
    '5.1.4: Using Power Properties for Exponents': '5.1.4：运用指数的幂性质',
    '5.1.5: Simplifying Exponents': '5.1.5：化简指数式',
    '5.1.6: Practice': '5.1.6：练习',
    '5.2.1: Perfect Squares Revisited': '5.2.1：回顾完全平方数',
    '5.2.2: The nth Root': '5.2.2：n 次方根',
    '5.2.3: Radicals and Rational Exponents': '5.2.3：根式与有理指数',
    '5.2.4: Properties of Exponents with Rationals': '5.2.4：有理指数的指数性质',
    '5.2.5: Practice': '5.2.5：练习',
    '5.2.6: Lesson Summary': '5.2.6：课程小结',
    '5.3.1: Creating a Pictorial Representation of Exponential Growth': '5.3.1：用图示表示指数增长',
    '5.3.2: Exploring Different Growth Patterns': '5.3.2：探索不同的增长模式',
    '5.3.3: Compare and Contrast Two Patterns': '5.3.3：比较与对照两种模式',
    '5.3.4: Match Expressions and Tables with Situations': '5.3.4：将表达式和表格与情境配对',
    '5.3.5: Describe Mathematically Changes in Growth': '5.3.5：用数学语言描述增长的变化',
    '5.3.6: Practice': '5.3.6：练习',
    '5.3.7: Lesson Summary': '5.3.7：课程小结',
}

STEP = {
    'Step 1': '步骤 1',
    'Step 2': '步骤 2',
    'Step 3': '步骤 3',
    'Identify the index.': '确定根指数。',
    'Identify the exponent (inside the radical).': '确定指数（根号内的幂次）。',
    'Write the power over the root.': '把幂写在根指数之上，化为有理指数。',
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
    """Translate prose segments while preserving every tag verbatim."""
    for a, b in pairs:
        assert a in en, 'missing segment: ' + repr(a)
        en = en.replace(a, b, 1)
    return en

def setup(d, slug):
    tzh = TITLES[slug]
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
            # folio header uses the translated title (without the section number)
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
        elif h.strip().startswith('<p'):
            key = clean(h)
            if key in PHRASES:
                b['zh'] = sub_text(h, PHRASES)
            elif key.replace('  ', ' ') in PHRASES:
                b['zh'] = sub_text(h, PHRASES)
    for b in d['blocks']:
        key = clean(b['en'])
        if 'Here are the activities that helped you reach those goals' in key:
            b['zh'] = '<p id="' + b['id'] + '">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
        elif 'Here are the activities that will help you reach those goals' in key:
            b['zh'] = '<p id="' + b['id'] + '">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
        elif 'After these activities, you completed the following practice' in key:
            b['zh'] = '<p id="' + b['id'] + '">在这些活动之后，你完成了以下<strong>练习</strong>：</p>'
        elif 'After that, you’ll practice and review' in key:
            b['zh'] = '<p id="' + b['id'] + '">之后，你将<strong>练习与复习</strong>。</p>'
    simple = {k: v for k, v in PHRASES.items() if '<' not in k}
    for b in d['blocks']:
        if not b['zh']:
            b['zh'] = sub_text(b['en'], simple) or b['en']
        if 'activities that helped you reach those goals' in b['en']:
            b['zh'] = b['zh'].replace('以下活动帮助你达成了这些目标：', '以下<strong>活动</strong>帮助你达成了这些目标：')
        if 'activities that will help you reach those goals' in b['en']:
            b['zh'] = b['zh'].replace('以下活动将帮助你达成这些目标：', '以下<strong>活动</strong>将帮助你达成这些目标：')
        if 'completed the following practice' in b['en']:
            b['zh'] = b['zh'].replace('以下练习：', '以下<strong>练习</strong>：')
        if 'practice and review' in b['en']:
            b['zh'] = b['zh'].replace('练习与复习。', '<strong>练习与复习</strong>。')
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
