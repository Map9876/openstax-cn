# -*- coding: utf-8 -*-
"""S077 shared helpers and titles for back-matter and chapter 1 pages."""
import sys
sys.path.insert(0, 'tools/translations')
from s076_core import *

TITLES.update({
    '16-key-terms': '关键术语',
    '16-review-questions': '复习题',
    '16-suggested-readings': '延伸阅读',
    'references': '参考文献',
    'index': '索引',
})

HEADINGS.update({
    'References': '参考文献',
    'Index': '索引',
    'Suggested Readings': '延伸阅读',
    'What Is Politics and What Is Political Science?': '什么是政治，什么是政治学？',
})

CHAPTER_TITLES = {
    'What Is Politics and What Is Political Science?': '1 什么是政治，什么是政治学？',
    'Political Behavior Is Human Behavior': '2 政治行为即人类行为',
    'Political Ideology': '3 政治意识形态',
    'Civil Liberties': '4 公民自由',
    'Political Participation and Public Opinion': '5 政治参与与公众舆论',
    'The Fundamentals of Group Political Activity': '6 群体政治活动的基础',
    'Civil Rights': '7 公民权利',
    'Interest Groups, Political Parties, and Elections': '8 利益集团、政党与选举',
    'Legislatures': '9 立法机关',
    'Executives, Cabinets, and Bureaucracies': '10 行政机关、内阁与官僚机构',
    'Courts and Law': '11 法院与法律',
    'The Media': '12 媒体',
    'Governing Regimes': '13 治理政体',
    'International Relations': '14 国际关系',
    'International Law and International Organizations': '15 国际法与国际组织',
    'International Political Economy': '16 国际政治经济学',
}


def defs(slug, mapping):
    d = load(slug)
    setup(d, slug)
    B = {b['id']: b for b in d['blocks']}
    assert set(mapping) == {k for k in B if k.startswith('def-')}, (slug, set(mapping) ^ {k for k in B if k.startswith('def-')})
    for k, (term, desc) in mapping.items():
        B[k]['zh'] = '<dl id="' + k + '"><dt>' + term + '</dt> <dd>' + desc + '</dd></dl>'
    return d, B
