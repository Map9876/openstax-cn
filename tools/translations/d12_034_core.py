# -*- coding: utf-8 -*-
"""D12-034 shared helpers for algebra-1 chapter 4 pages."""
import json, os, re, sys

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '4-2-3-finding-a-unique-output-for-each-input': '4.2.3 为每个输入找出唯一输出',
    '4-2-4-understanding-function-notation-using-application-problems': '4.2.4 借助应用题理解函数记号',
    '4-2-5-practice': '4.2.5 练习',
    '4-2-6-lesson-summary': '4.2.6 课程小结',
    '4-3-0-lesson-overview': '4.3.0 课程概览',
    '4-3-1-comparing-function-values': '4.3.1 比较函数值',
    '4-3-2-writing-statements-from-function-notation': '4.3.2 用函数记号写出语句',
    '4-3-3-comparing-statements-in-function-notation': '4.3.3 比较用函数记号写出的语句',
    '4-3-4-using-function-notation-with-a-real-world-example': '4.3.4 结合实际例子使用函数记号',
    '4-3-5-practice': '4.3.5 练习',
    '4-3-6-lesson-summary': '4.3.6 课程小结',
    '4-4-0-lesson-overview': '4.4.0 课程概览',
}

PHRASES = {
    'Activity': '活动',
    'Warm Up': '热身',
    'Cool Down': '收尾活动',
    'Additional Resources': '补充资源',
    'Are you ready for more?': '想进一步挑战吗？',
    'Checking In': '自我检测',
    'Self Check': '自我检测',
    'Example 1': '例 1',
    'Example 2': '例 2',
    'Solution': '解答',
    'Analysis': '分析',
    'Lesson Overview': '课程概览',
    'Practice': '练习',
    'Lesson Summary': '课程小结',
    'Video: Understanding Equations in Function Notation': '视频：理解用函数记号写出的方程',
    'Interpreting Equations in Function Notation': '解读用函数记号写出的方程',
    'Interpret Equations in Function Notation': '解读用函数记号写出的方程',
    'Meanings in Functions': '函数中的含义',
    'Comparing Outputs': '比较输出值',
    'Complete the following questions to practice the skills you have learned in this lesson.': '完成下列问题，练习本课所学的技能。',
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'Here are the <strong>activities</strong> that helped you reach those goals:': '以下<strong>活动</strong>帮助你达成了这些目标：',
    'After these activities, you completed the following <strong>practice</strong>:': '在这些活动之后，你完成了以下<strong>练习</strong>：',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'Here are the <strong>activities</strong> that will help you reach those goals:': '以下<strong>活动</strong>将帮助你达成这些目标：',
    'After that, you’ll <strong>practice and review</strong>.': '之后，你将<strong>练习与复习</strong>。',
    'Describe the connections between a statement in function notation and the graph of the function.': '描述用函数记号写出的语句与函数图象之间的联系。',
    'Use function notation to efficiently represent a relationship between two quantities in a situation.': '用函数记号高效地表示情境中两个量之间的关系。',
    'Use statements in function notation to sketch a graph of a function.': '利用用函数记号写出的语句草绘函数的图象。',
    'Use function notation to express functions that have specific inputs and outputs.': '用函数记号表示具有特定输入与输出的函数。',
    'Explain what function notation is and why it exists.': '解释什么是函数记号以及它为何存在。',
    'Explain a statement written in function notation in terms of a situation.': '结合情境解释用函数记号写出的语句。',
    '4.2.1: Interpreting Graphs to Answer Questions': '4.2.1：解读图象回答问题',
    '4.2.2: Interpreting Statements Written in Function Notation': '4.2.2：解读用函数记号写出的语句',
    '4.2.3: Finding a Unique Output for Each Input': '4.2.3：为每个输入找出唯一输出',
    '4.2.4: Understanding Function Notation Using Application Problems': '4.2.4：借助应用题理解函数记号',
    '4.2.5: Practice': '4.2.5：练习',
    '4.3.1: Comparing Function Values': '4.3.1：比较函数值',
    '4.3.2: Writing Statements from Function Notation': '4.3.2：用函数记号写出语句',
    '4.3.3: Comparing Statements in Function Notation': '4.3.3：比较用函数记号写出的语句',
    '4.3.4: Using Function Notation with a Real-World Example': '4.3.4：结合实际例子使用函数记号',
    '4.3.5: Practice': '4.3.5：练习',
    '4.4.1: Using Function Notation in Tables of Values': '4.4.1：在数值表中使用函数记号',
    '4.4.2: Defining Functions by a Rule': '4.4.2：用规则定义函数',
    '4.4.3: Using Tables to Find Function Rules': '4.4.3：利用表格求函数规则',
    '4.4.4: Writing a Rule Using Function Notation': '4.4.4：用函数记号写出规则',
    '4.4.5: Practice': '4.4.5：练习',
    '4.4.6: Lesson Summary': '4.4.6：课程小结',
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

def plain(en):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', en)).strip()

def setp(B, k, zh):
    b = B[k]
    if zh.startswith('<'):
        b['zh'] = zh
    else:
        b['zh'] = sub_text(b['en'], {plain(b['en']): zh})

def rep(en, pairs):
    """Translate prose segments of an HTML block while preserving every tag verbatim."""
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
            m = re.search(r'(•\s*)([^\n<]+)', h)
            b['zh'] = re.sub(r'(•\s*)([^\n<]+)', lambda x: x.group(1) + PHRASES.get(x.group(2).strip(), x.group(2)), h)
        elif h.strip().startswith('<h'):
            key = plain(h)
            if key in PHRASES:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                 lambda x, z=PHRASES[key]: x.group(1) + z + x.group(3), h)
            elif 'os-subtitle-label' in h:
                m = re.search(r'<span class="os-subtitle-label">([\s\S]*?)</span>', h)
                if m and m.group(1) in PHRASES:
                    b['zh'] = h.replace(m.group(1), PHRASES[m.group(1)])
        elif h.strip().startswith('<p'):
            key = plain(h)
            if key in PHRASES:
                b['zh'] = sub_text(h, PHRASES)
    simple = {k: v for k, v in PHRASES.items() if '<' not in k}
    for b in d['blocks']:
        if not b['zh']:
            b['zh'] = sub_text(b['en'], simple) or b['en']
    return {b['id']: b for b in d['blocks']}

def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))

def save(slug, d, title_zh=None):
    clean = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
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

def segs(en):
    parts = re.split(r'(<[^>]+>)', en)
    return [re.sub(r'\s+', ' ', parts[i]).strip() for i in range(0, len(parts), 2) if re.sub(r'\s+', ' ', parts[i]).strip()]

def seg_tr(en, mapping):
    """Translate text segments between tags, preserving every tag verbatim.

    A mapping value may use <n> to insert the n-th original non-empty text segment
    at that position (e.g. a MathML variable) instead of translating it away.
    """
    parts = re.split(r'(<[^>]+>)', en)
    used = set()
    seg_idx = [i for i in range(0, len(parts), 2) if re.sub(r'\s+', ' ', parts[i]).strip()]
    for i in range(0, len(parts), 2):
        k = re.sub(r'\s+', ' ', parts[i]).strip()
        if k in mapping and k.strip():
            val = mapping[k]
            used.add(k)
            for j in range(1, 10):
                if '[' + str(j) + ']' in val:
                    ti = seg_idx[j - 1]
                    orig = parts[ti]
                    lead = ' ' if orig[:1].isspace() else ''
                    trail = ' ' if orig[-1:].isspace() else ''
                    val = val.replace('[' + str(j) + ']', lead + orig.strip() + trail)
                    parts[ti] = ''
            lead = ' ' if parts[i][:1].isspace() else ''
            trail = ' ' if parts[i][-1:].isspace() else ''
            parts[i] = lead + val + trail
    unused = set(mapping) - used
    if unused:
        print('WARN unused segments:', unused)
    return ''.join(parts)
