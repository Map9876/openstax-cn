# -*- coding: utf-8 -*-
"""S019: 11-introduction, 11-chapter-summary, 11-key-terms"""
import sys, json, os
sys.path.insert(0, 'tools/translations')
from s018_common import *

# 11-introduction
s = '11-introduction'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
m = {f'title-{s}': title3(s, '引言')}
m['fig-00001'] = fig_auto(B['fig-00001'], s, 'fig-00001').replace(
    'Voters cast their ballots in one of the world’s many democracies.',
    '选民在世界上众多民主国家之一投下选票。').replace(
    'Several people are casting their vote in polling booths.',
    '数人在投票亭内投票。')
m['blk-00001'] = H2(B['blk-00001'], '本章大纲')
m['blk-00003'] = LI_nodes(B['blk-00003'], [
    ['11.1', '投票方法'], ['11.2', '投票方法的公平性'],
    ['11.3', '标准除数、标准配额与名额分配问题'],
    ['11.4', '名额分配方法'], ['11.5', '名额分配方法的公平性'],
])
m['page_9e30fe54-2f99-4f45-afae-2704e6013baf_titlecreatedbycookbook'] = H2(
    B['page_9e30fe54-2f99-4f45-afae-2704e6013baf_titlecreatedbycookbook'], '引言')
m['para-00001'] = P(B['para-00001'],
    '如果朋友问你：“你上一次投票是什么时候？”你会怎么回答？也许你会说上一次投票是在最近一次总统选举中，或者你会说自己不愿投票。想到投票时，你可能会想到总统竞选或连任广告，但其实投票的方式有很多种。今天你有没有给某条帖子点过赞、关注过某位创作者、加过陌生人为好友，或在线点过红心？在数字时代，一天之内投票好几次都是可能的。投票系统不仅是推动地球上每一个民主制度的引擎，也是驱动社交媒体以及生活许多其他方面的动力。深入理解这些投票系统，将有助于你更有效地参与我们所生活的世界。')
apply(s, '引言', m, auto_figs=False)

# 11-chapter-summary (sub-book-tree node; OpenStax shell is JS-only, mirrors 7/8/9/10)
s = '11-chapter-summary'
out = {
  f'title-{s}': title3(s, '本章小结'),
  'blk-00001': '<p>第 11 章 投票与名额分配：投票方法、投票方法的公平性、标准除数、标准配额与名额分配问题、名额分配方法，以及名额分配方法的公平性小结。</p>',
}
page = {
  'book': BOOK, 'slug': s, 'title': {'en': 'Chapter Summary', 'zh': '本章小结'},
  'chapter': '', 'chapter_title': '11 Voting and Apportionment', 'unit': None,
  'source_url': f'https://openstax.org/books/{BOOK}/pages/{s}', 'status': 'translated',
  'blocks': [
    {'id': f'title-{s}', 'tag': 'h2', 'en': title3(s, 'Chapter Summary'), 'zh': out[f'title-{s}'],
     'text_en': 'Chapter Summary', 'text_zh': '本章小结'},
    {'id': 'blk-00001', 'tag': 'p',
     'en': '<p>Chapter 11 Voting and Apportionment: Summary of voting methods, fairness in voting methods, standard divisors, standard quotas, the apportionment problem, apportionment methods, and fairness in apportionment methods.</p>',
     'zh': out['blk-00001'],
     'text_en': 'Chapter 11 Voting and Apportionment: Summary of voting methods, fairness in voting methods, standard divisors, standard quotas, the apportionment problem, apportionment methods, and fairness in apportionment methods.',
     'text_zh': clean(out['blk-00001'])},
  ]
}
json.dump(page, open(f'data/books/{BOOK}/pages/{s}.json', 'w'), ensure_ascii=False, indent=2)
json.dump({'title_zh': '本章小结', 'blocks': out},
          open(f'data/translations/{BOOK}/{s}.json', 'w'), ensure_ascii=False, indent=2)
print(f'OK {s}: 2 blocks')

# 11-key-terms
s = '11-key-terms'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
m = {f'title-{s}': title3(s, '关键术语'), 'blk-00001': H34(B['blk-00001'], '关键术语')}
TERMS = {
 'list-00029': ['多数', '相对多数', '决胜选举', '决胜投票制', '两轮制',
                '黑尔法', '偏好排序', '排序选票', '排序选择投票（RCV）', '即时决胜投票（IRV）',
                '波达计数法', '波达得分', '折中候选人', '分歧候选人', '两两比较法',
                '孔多塞投票法', '孔多塞候选人', '认可投票制', '认可选票', '搅局候选人'],
 'list-00017': ['多数准则', '多数暴政', '孔多塞准则', '孔多塞方法', '单调性准则',
                '提升排名', '降低排名', '无关备选方案独立性准则（IIA）', '阿罗不可能性定理', '基数投票制'],
 'list-00014': ['分配', '名额分配问题', '成比例的', '部分对部分比率', '代议制民主',
                '标准除数', '州', '席位', '议席总数', '州人口', '总人口', '标准配额'],
 'list-00015': ['名额分配问题', '下配额', '上配额'],
 'list-00012': ['名额分配悖论', '亚拉巴马悖论', '重新分配', '人口增长率', '人口悖论', '新州悖论'],
}
for bid, items in TERMS.items():
    m[bid] = LI_flat(B[bid], items)
apply(s, '关键术语', m, auto_figs=False)
