# -*- coding: utf-8 -*-
"""S075 shared helpers and titles for chapter 14/15 pages."""
import sys
sys.path.insert(0, 'tools/translations')
from s074_core import *

TITLES.update({
    '14-7-critical-worldviews': '14.7 批判性世界观',
    '14-summary': '本章小结',
    '14-key-terms': '关键术语',
    '14-review-questions': '复习题',
    '14-suggested-readings': '延伸阅读',
    '15-introduction': '导言',
    '15-1-the-problem-of-global-governance': '15.1 全球治理的问题',
    '15-2-international-law': '15.2 国际法',
    '15-3-the-united-nations-and-global-intergovernmental-organizations-igos': '15.3 联合国与全球政府间组织（IGOs）',
    '15-4-how-do-regional-igos-contribute-to-global-governance': '15.4 区域政府间组织如何为全球治理作出贡献？',
    '15-5-non-state-actors-nongovernmental-organizations-ngos': '15.5 非国家行为体：非政府组织（NGOs）',
    '15-6-non-state-actors-beyond-ngos': '15.6 非政府组织之外的非国家行为体',
})

HEADINGS.update({
    'Critical Worldviews': '批判性世界观',
    'Marxism': '马克思主义',
    'Feminism': '女性主义',
    'The Problem of Global Governance': '全球治理的问题',
    'Tragedy of the Commons': '公地悲剧',
    'International Law': '国际法',
    'How Does International Law Establish the Rights and Obligations of States?': '国际法如何确立国家的权利与义务？',
    'Examples of International Law': '国际法的实例',
    'How Is International Law Enforced?': '国际法如何执行？',
    'How Does International Law Contribute to Global Governance?': '国际法如何为全球治理作出贡献？',
    'The United Nations and Global Intergovernmental Organizations (IGOs)': '联合国与全球政府间组织（IGOs）',
    'The Founding and Mission of the UN': '联合国的成立与使命',
    'How Is the UN Structured?': '联合国如何组织？',
    'What Tools Does the UN Have to Help Keep Peace?': '联合国有哪些维护和平的工具？',
    'UN Specialized Agencies and Related IGOs': '联合国专门机构与相关政府间组织',
    'What Constrains the Effectiveness of the UN and Global IGOs?': '哪些因素制约联合国与全球政府间组织的效能？',
    'How Do Regional IGOs Contribute to Global Governance?': '区域政府间组织如何为全球治理作出贡献？',
    'NATO': '北大西洋公约组织（北约）',
    'Regional Security IGOs Since the Forming of NATO': '北约成立以来的区域安全政府间组织',
    'The European Union': '欧洲联盟（欧盟）',
    'Regional Economic Organizations': '区域经济组织',
    'Other Types of Regional IGOs': '其他类型的区域政府间组织',
    'What Do NGOs Do?': '非政府组织做什么？',
    'What Are Some Weaknesses of NGOs?': '非政府组织有哪些弱点？',
    'What Role Do NGOs Play in Providing Collective Goods?': '非政府组织在提供集体物品方面发挥什么作用？',
    'How Do NGOs Contribute to Global Governance?': '非政府组织如何为全球治理作出贡献？',
    'Multinational Corporations': '跨国公司',
    'National Identity Groups': '民族认同群体',
    'Religious Non-state Actors': '宗教性非国家行为体',
    'Violent Non-state Actors': '暴力性非国家行为体',
    'NATO’s Purpose and Current Mission': '北约的宗旨与当前使命',
    'What Kinds of Conflicts Exist within NATO?': '北约内部存在哪些冲突？',
    'The Purpose of the EU': '欧盟的宗旨',
    'The Organizational Structure of the EU': '欧盟的组织结构',
    'EU Priorities': '欧盟的优先事项',
    'What Kinds of Conflicts Exist within the EU?': '欧盟内部存在哪些冲突？',
    'Examples of MNCs': '跨国公司的实例',
    'What Are Some Criticisms of MNCs?': '对跨国公司有哪些批评？',
    'Do MNCs Contribute to Global Governance?': '跨国公司是否为全球治理作出贡献？',
    'Regional Autonomy Movements': '区域自治运动',
    'Secessionist Movements': '分离主义运动',
    'Irredentist Movements': '收复失地运动',
    'The Transnational Nature of Religion': '宗教的跨国性质',
    'The Role of Religious Leaders': '宗教领袖的作用',
    'Violence in the Name of Religion': '以宗教之名实施的暴力',
    'How Do RNAs Contribute to Global Governance?': '宗教性非国家行为体如何为全球治理作出贡献？',
    'Transnational Organized Crime': '跨国有组织犯罪',
    'Terrorist Organizations': '恐怖组织',
})

OUTLINE_15 = [
    ('15.1', 'The Problem of Global Governance', '全球治理的问题'),
    ('15.2', 'International Law', '国际法'),
    ('15.3', 'The United Nations and Global Intergovernmental Organizations (IGOs)', '联合国与全球政府间组织（IGOs）'),
    ('15.4', 'How Do Regional IGOs Contribute to Global Governance?', '区域政府间组织如何为全球治理作出贡献？'),
    ('15.5', 'Non-state Actors: Nongovernmental Organizations (NGOs)', '非国家行为体：非政府组织（NGOs）'),
    ('15.6', 'Non-state Actors beyond NGOs', '非政府组织之外的非国家行为体'),
]

def cite_aria(b):
    b['zh'] = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至参考文献 \1"', b['zh'])
    b['zh'] = re.sub(r'aria-label="Go to Chapter (\d+): ([^"]+)"', r'aria-label="转至第 \1 章：\2"', b['zh'])
    b['zh'] = re.sub(r'aria-label="Go to Section ([^"]+)"', lambda m: 'aria-label="转至' + m.group(1) + '"', b['zh'])

def para(b, zh):
    b['zh'] = '<p id="' + b['id'] + '">' + zh + '</p>'
    cite_aria(b)

def fig(b, cap_zh, alt_zhs=None):
    z = fig_localize(b['en'], cap_zh, None)
    if alt_zhs:
        import html as htmllib
        for attr in ('data-alt', 'alt'):
            pat = re.compile(r'(\b' + attr + r'=")([^"]*)(")')
            def repl(m, attr=attr):
                v = htmllib.unescape(m.group(2))
                if v in alt_zhs:
                    return m.group(1) + alt_zhs[v].replace('"', '&quot;') + m.group(3)
                if attr == 'aria-label' and v.startswith('Click to enlarge image of '):
                    core = v[len('Click to enlarge image of '):]
                    return m.group(1) + ('点击放大图片：' + alt_zhs.get(core, core)).replace('"', '&quot;') + m.group(3)
                return m.group(0)
            z = pat.sub(repl, z)
        z = re.sub(r'(aria-label=")Click to enlarge image of ([^"]+)(")',
                   lambda m: m.group(1) + '点击放大图片：' + alt_zhs.get(m.group(2), m.group(2)) + m.group(3), z)
    cite_aria(b)
    b['zh'] = z

def setup(d, slug):
    setup_headings(d, slug, TITLES[slug])
    for b in d['blocks']:
        if b['id'].startswith('title-'):
            b['zh'] = b['zh'].replace('15.6 Non-state Actors beyond NGOs', '15.6 非政府组织之外的非国家行为体')
        if b['zh']:
            cite_aria(b)
