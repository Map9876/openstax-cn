# -*- coding: utf-8 -*-
"""S076 shared helpers and titles for chapter 15/16 pages."""
import sys
sys.path.insert(0, 'tools/translations')
from s074_core import *

TITLES.update({
    '15-summary': '本章小结',
    '15-key-terms': '关键术语',
    '15-review-questions': '复习题',
    '15-suggested-readings': '延伸阅读',
    '16-introduction': '导言',
    '16-1-the-origins-of-international-political-economy': '16.1 国际政治经济学的起源',
    '16-2-the-advent-of-the-liberal-economy': '16.2 自由市场经济的兴起',
    '16-3-the-bretton-woods-institutions': '16.3 布雷顿森林体系机构',
    '16-4-the-post-cold-war-period-and-modernization-theory': '16.4 冷战后期与现代化理论',
    '16-5-from-the-1990s-to-the-2020s-current-issues-in-ipe': '16.5 从 20 世纪 90 年代到 2020 年代：国际政治经济学的当代议题',
    '16-6-considering-poverty-inequality-and-the-environmental-crisis': '16.6 审视贫困、不平等与环境危机',
    '16-summary': '本章小结',
})

HEADINGS.update({
    'Chapter Outline': '本章大纲',
    'Learning Outcomes': '学习成果',
    'Globalization and International Trade': '全球化与国际贸易',
    'Winners and Losers in International Trade': '国际贸易中的赢家与输家',
    'International Finance and Crises': '国际金融与危机',
    'Exchange Rate Regimes in a Globalized Economy': '全球化经济中的汇率制度',
    'Exchange Rates': '汇率',
    'Poverty and Inequality': '贫困与不平等',
    'The Environmental Crisis': '环境危机',
    'The International Monetary Fund': '国际货币基金组织',
    'The World Bank': '世界银行',
    'From the GATT to the WTO': '从关贸总协定到世界贸易组织',
    'Conditionalities': '附加条件',
    'The IMF in Practice': '国际货币基金组织的实践',
    'What’s the Difference Between the IMF and the World Bank?': '国际货币基金组织与世界银行有何区别？',
    'A (Brief) History of the World’s Trade Wars': '世界贸易战（简）史',
    'Why Does Democracy Matter for Development?': '民主为何对发展至关重要？',
    'Turning Points in History - Industrial Revolution': '历史转折点——工业革命',
    'Degrowth? Is It Time to Live Better with Less?': '去增长？是时候以更少过得更好了吗？',
    'Laíssa Vasconcelos, International Trade Coordinator': '拉伊萨·瓦斯康塞洛斯，国际贸易协调员',
    'Aspects of International Relations: International Political Economy': '国际关系的诸面向：国际政治经济学',
    'Mercantilism': '重商主义',
})

OUTLINE_16 = [
    ('16.1', 'The Origins of International Political Economy', '国际政治经济学的起源'),
    ('16.2', 'The Advent of the Liberal Economy', '自由市场经济的兴起'),
    ('16.3', 'The Bretton Woods Institutions', '布雷顿森林体系机构'),
    ('16.4', 'The Post–Cold War Period and Modernization Theory', '冷战后期与现代化理论'),
    ('16.5', 'From the 1990s to the 2020s: Current Issues in IPE', '从 20 世纪 90 年代到 2020 年代：国际政治经济学的当代议题'),
    ('16.6', 'Considering Poverty, Inequality, and the Environmental Crisis', '审视贫困、不平等与环境危机'),
]

OUTCOMES = {
 '16-1-the-origins-of-international-political-economy': [
   '界定国际政治经济学（IPE）。',
   '描述重商主义。',
   '依重商主义理论界定财富。',
 ],
 '16-2-the-advent-of-the-liberal-economy': [
   '解释市场经济的起源。',
   '依古典自由主义理论界定财富。',
   '阐述亚当·斯密关于三个分析层次的论证。',
 ],
 '16-3-the-bretton-woods-institutions': [
   '描述布雷顿森林体系机构创立的背景。',
   '解释国际货币基金组织、世界银行、关贸总协定与世界贸易组织的起源与使命。',
 ],
 '16-4-the-post-cold-war-period-and-modernization-theory': [
   '描述冷战结束所开启的变化。',
   '解释现代化理论的核心主张。',
   '列举对现代化理论的一项反驳。',
 ],
 '16-5-from-the-1990s-to-the-2020s-current-issues-in-ipe': [
   '描述冷战结束后数十年间国际政治经济学的变化。',
   '解释各国政府如何回应国际贸易。',
   '描述各国政府对国际金融与危机的回应。',
   '辨析不同汇率制度的利弊。',
 ],
 '16-6-considering-poverty-inequality-and-the-environmental-crisis': [
   '解释贫困、不平等与环境危机的起源。',
   '讨论对自由主义经济理论与市场经济的典型批评。',
 ],
}


def cite_aria(z):
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至参考文献 \1"', z)
    z = re.sub(r'aria-label="Go to Section ([^"]+)"', lambda m: 'aria-label="转至' + m.group(1) + '"', z)
    return z

def para(b, zh):
    b['zh'] = '<p id="' + b['id'] + '">' + cite_aria(zh) + '</p>'

def fig(b, cap_zh, alt_zhs=None):
    z = fig_localize(b['en'], cap_zh, None)
    if alt_zhs:
        import html as htmllib
        for attr in ('data-alt', 'alt', 'aria-label'):
            pat = re.compile(r'(\b' + attr + r'=")([^"]*)(")')
            def repl(m, attr=attr):
                v = htmllib.unescape(m.group(2))
                if attr == 'aria-label' and v.startswith('Click to enlarge image of '):
                    core = v[len('Click to enlarge image of '):]
                    return m.group(1) + ('点击放大图片：' + alt_zhs.get(core, core)).replace('"', '&quot;') + m.group(3)
                if v in alt_zhs:
                    return m.group(1) + alt_zhs[v].replace('"', '&quot;') + m.group(3)
                return m.group(0)
            z = pat.sub(repl, z)
    b['zh'] = cite_aria(z)

def setup(d, slug, title_zh=None):
    setup_headings(d, slug, title_zh or TITLES[slug])
    for b in d['blocks']:
        if b['zh']:
            b['zh'] = cite_aria(b['zh'])
