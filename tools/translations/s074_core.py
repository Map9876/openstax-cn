# -*- coding: utf-8 -*-
"""S074 helpers: id-preserving HTML localization for chapter 13/14 pages."""
import json
import os
import re

ROOT = '/workspace'
BOOK = 'introduction-political-science'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '13-3-recent-trends-illiberal-representative-regimes': '13.3 近期趋势：非自由主义代议政体',
    '13-summary': '本章小结',
    '13-key-terms': '关键术语',
    '13-review-questions': '复习题',
    '13-suggested-readings': '延伸阅读',
    '14-introduction': '导言',
    '14-1-what-is-power-and-how-do-we-measure-it': '14.1 什么是权力，我们如何衡量它？',
    '14-2-understanding-the-different-types-of-actors-in-the-international-system': '14.2 理解国际体系中的不同行为体类型',
    '14-3-sovereignty-and-anarchy': '14.3 主权与无政府状态',
    '14-4-using-levels-of-analysis-to-understand-conflict': '14.4 运用分析层次理解冲突',
    '14-5-the-realist-worldview': '14.5 现实主义世界观',
    '14-6-the-liberal-and-social-worldview': '14.6 自由主义与社会建构主义世界观',
}

HEADINGS = {
    'Summary': '本章小结',
    'Key Terms': '关键术语',
    'Review Questions': '复习题',
    'Suggested Readings': '延伸阅读',
    'Introduction': '导言',
    'Chapter Outline': '本章大纲',
    'Learning Outcomes': '学习成果',
}

COMMON_TITLES = {
    'Learning Outcomes': '学习成果',
    'Military Power': '军事权力',
    'Deterrence in Foreign Policy': '外交政策中的威慑',
    'Economic Power': '经济权力',
    'Draw Me The Economy: What Is Comparative Advantage?': '画图理解经济：什么是比较优势？',
    'Political Power': '政治权力',
    'How Did the United States Intervene in Iran in 1953?': '美国在 1953 年如何干预伊朗？',
    'Soft Power': '软实力',
    'States': '国家',
    'New Transitional Government of National Unity Formed in South Sudan': '南苏丹成立新的民族团结过渡政府',
    'Intergovernmental Organizations': '政府间组织',
    'Nongovernmental Organizations': '非政府组织',
    'International Anarchy': '国际无政府状态',
    'Individual Level': '个人层次',
    'State Level': '国家层次',
    'Global Level': '全球层次',
    'The Link between Policy and the Levels of Analysis': '政策与分析层次之间的联系',
    'The History of the Cuban Missile Crisis': '古巴导弹危机的历史',
    'Realism': '现实主义',
    'Jason Bourne Goes to Extremes to Avoid Capture in The Bourne Ultimatum': '《谍影重重3》中杰森·伯恩为免被捕不惜一切',
    'Neorealism': '新现实主义',
    'Understanding the Global Community—Realism/Neorealism': '理解全球共同体——现实主义／新现实主义',
    'Liberalism': '自由主义',
    'Collective Security': '集体安全',
    'Complex Interdependence': '复杂相互依存',
    'Constructivism': '建构主义',
    'Theory in Action: Constructivism': '理论实践：建构主义',
    'Hungary': '匈牙利',
    'India': '印度',
    'Pakistan': '巴基斯坦',
    'European Elections: Exit Polls Show Victory for Orban’s Fidesz Party in Hungary in 2019': '欧洲议会选举：2019 年匈牙利出口民调显示欧尔班领导的青民盟获胜',
}

OUTLINE = [
    ('14.1', 'What Is Power, and How Do We Measure It?', '什么是权力，我们如何衡量它？'),
    ('14.2', 'Understanding the Different Types of Actors in the International System', '理解国际体系中的不同行为体类型'),
    ('14.3', 'Sovereignty and Anarchy', '主权与无政府状态'),
    ('14.4', 'Using Levels of Analysis to Understand Conflict', '运用分析层次理解冲突'),
    ('14.5', 'The Realist Worldview', '现实主义世界观'),
    ('14.6', 'The Liberal and Social Worldview', '自由主义与社会建构主义世界观'),
    ('14.7', 'Critical Worldviews', '批判性世界观'),
]

OUTCOMES = {
    '13-3-recent-trends-illiberal-representative-regimes': [
        '解释当代自由主义与政治政体之间的联系。',
        '考察治理政体所设定的目标与优先事项的多样性。',
        '讨论政治史以及当代政治与法律发展。',
    ],
    '14-1-what-is-power-and-how-do-we-measure-it': [
        '界定国际关系意义上的权力。',
        '描述政治行为体可能拥有的不同权力类型。',
        '解释硬实力与软实力的区别。',
    ],
    '14-2-understanding-the-different-types-of-actors-in-the-international-system': [
        '描述当代国际体系中的主要行为体。',
        '讨论国家的四项特征。',
        '区分国家（state）与民族（nation）。',
        '讨论国际组织与强国之间的关系。',
        '识别非政府组织的能力。',
    ],
    '14-3-sovereignty-and-anarchy': [
        '解释主权为何是国际体系中各国的关键要素。',
        '在国际体系的语境下界定无政府状态。',
        '解释主权与无政府状态之间的关系。',
    ],
    '14-4-using-levels-of-analysis-to-understand-conflict': [
        '界定不同的分析层次，并说明如何用它们解释国家间冲突。',
        '描述分析层次与国家政策之间的关系。',
        '指出分析层次的两项用途。',
        '识别每一分析层次的主要特征。',
    ],
    '14-5-the-realist-worldview': [
        '描述如何运用理论与世界观理解国际关系。',
        '解释现实主义世界观，包括其核心概念及可能的局限或批评。',
        '识别并区分现实主义理论的不同分支。',
        '运用博弈论原则解释国家间的互动。',
    ],
    '14-6-the-liberal-and-social-worldview': [
        '解释自由主义世界观，包括其核心概念及可能的局限或批评。',
        '讨论复杂相互依存。',
        '解释建构主义世界观，包括其核心概念及可能的局限或批评。',
    ],
}


def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))


def save(slug, d, title_zh=None):
    clean = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
    for b in d['blocks']:
        if b['zh']:
            b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = title_zh or TITLES[slug]
    d['status'] = 'translated'
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    missing = [b['id'] for b in d['blocks'] if not b['zh']]
    print(('OK ' if not missing else 'MISSING ') + slug + ': ' + str(len(d['blocks'])) + ' blocks' + ((' -> ' + ', '.join(missing)) if missing else ''))
    return not missing


def sub_tag(html, tag, mapping):
    pat = re.compile(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)')
    def repl(m):
        key = re.sub(r'\s+', ' ', m.group(2)).strip()
        return m.group(1) + mapping[key] + m.group(3) if key in mapping else m.group(0)
    return pat.sub(repl, html)


def sub_all_tags(html, tag, mapping):
    pat = re.compile(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)')
    def repl(m):
        key = re.sub(r'\s+', ' ', m.group(2)).strip()
        return m.group(1) + mapping[key] + m.group(3) if key in mapping else m.group(0)
    return pat.sub(repl, html)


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


def sub_attr(html, attr, mapping):
    pat = re.compile(r'(\b' + attr + r'=")([^"]*)(")')
    import html as htmllib
    def repl(m):
        v = htmllib.unescape(m.group(2))
        if v in mapping:
            return m.group(1) + mapping[v].replace('"', '&quot;') + m.group(3)
        return m.group(0)
    return pat.sub(repl, html)


def ul_localize(en, items_zh):
    return sub_all_tags(en, 'li', items_zh)


def dl_localize(en, terms_zh, defs_zh):
    z = sub_all_tags(en, 'dt', terms_zh)
    return sub_all_tags(z, 'dd', defs_zh)


def ol_localize(en, items_zh):
    return sub_all_tags(en, 'div', items_zh)


def fig_localize(en, caption_zh, alt_map=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
    import html as htmllib
    for attr in ('data-alt', 'alt', 'aria-label'):
        pat = re.compile(r'(\b' + attr + r'=")([^"]*)(")')
        def repl(m):
            v = htmllib.unescape(m.group(2))
            if alt_map and v in alt_map:
                return m.group(1) + alt_map[v].replace('"', '&quot;') + m.group(3)
            if attr == 'aria-label' and v.startswith('Go to '):
                return m.group(1) + '转至 ' + v[6:].replace('"', '&quot;') + m.group(3)
            return m.group(0)
        z = pat.sub(repl, z)
    return z


def setup_headings(d, slug, title_zh):
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = sub_all_tags(h, 'span', HEADINGS)
            b['zh'] = sub_text(b['zh'], HEADINGS)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + title_zh.split(' ', 1)[-1] + x.group(3), h)
        elif i == 'blk-00001':
            b['zh'] = sub_tag(h, 'span', HEADINGS)
            b['zh'] = sub_text(b['zh'], HEADINGS)
        elif i == 'para-00001' and 'By the end of this section' in h:
            b['zh'] = h.replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
        elif i == 'list-00001' and slug in OUTCOMES:
            b['zh'] = ul_localize(h, dict(zip(
                [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<li[^>]*>([\s\S]*?)</li>', h)],
                OUTCOMES[slug])))
        else:
            key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
            if key in COMMON_TITLES:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                 lambda x, z=COMMON_TITLES[key]: x.group(1) + z + x.group(3), h)
