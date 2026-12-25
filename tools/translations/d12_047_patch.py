# -*- coding: utf-8 -*-
"""Explicit clean translations for prose blocks with glossary tags / complex inline markup."""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from d12_047_core import *

def patch(slug, mapping):
    p = os.path.join(PAGES, slug + '.json')
    d = json.load(open(p, encoding='utf-8'))
    B = {b['id']: b for b in d['blocks']}
    for bid, zh in mapping.items():
        assert bid in B, (slug, bid)
        B[bid]['zh'] = zh
    save(slug, d)

# --- 5-3-4 ---
patch('5-3-4-match-expressions-and-tables-with-situations', {
    'para-00001': '下面是两种情境的文字描述，随后给出的表格和表达式可帮助回答情境中的某个问题。',
    'para-00002': '借助情境 1 和情境 2 的描述回答问题 1–6。准备好说明表格或表达式是如何回答问题的。',
    'para-00021': '观看下面的视频，进一步学习如何把函数的文字表示与表格和表达式配对。',
    'para-00023': '下面是两种情境的文字描述，随后给出的表格和表达式可帮助回答情境中的某个问题。',
    'para-00028': '把每种表示（表格或表达式）与其中一个情境配对。准备好说明表格或表达式是如何回答问题的。',
    'para-00034': '一个水箱中有 80 加仑水，正以每分钟 3 加仑的速度注水。4 分钟后水箱里将有多少加仑水？',
})

# --- 5-3-6 ---
d = load('5-3-6-practice')
B = setup(d, '5-3-6-practice')
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Which of the following statements are true? ', '下列哪些说法正确？'),
    ('<strong>Select two</strong>', '<strong>选出两项</strong>'),
    (' that apply.', ''),
])
save('5-3-6-practice', d)

# --- 5-3-7, 5-4-0 ---
d = load('5-3-7-lesson-summary')
B = setup(d, '5-3-7-lesson-summary')
B['para-00002']['zh'] = '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
save('5-3-7-lesson-summary', d)

d = load('5-4-0-lesson-overview')
B = setup(d, '5-4-0-lesson-overview')
en = B['para-00001']['en']
ms = [en[m.start():en.index('</span>', m.start()) + 7] for m in re.finditer('<span class="os-math-in-para">', en)] if False else re.findall(r'<span data-type="term"[^>]*>.*?</span>', en, re.S)
assert len(ms) == 2, len(ms)
B['para-00001']['zh'] = ('<p id="para-00001">本课中，你将学习表示指数增长的方程，以及指数函数中的'
    + ms[0] + '（即' + ms[1] + '）。你将把这一知识运用于关于细菌增长的真实情境活动。</p>')
B['para-00003']['zh'] = '<p id="para-00003">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
B['para-00004']['zh'] = "<p id=\"para-00004\">之后，你将<strong>练习与复习</strong>。</p>"
save('5-4-0-lesson-overview', d)

# --- 5-4-3 ---
d = load('5-4-3-exponential-change-the-growth-factor')
B = setup(d, '5-4-3-exponential-change-the-growth-factor')
g = re.search(r'<span data-type="term"[^>]*>growth factor</span>', B['para-00001']['en']).group(0)
B['para-00001']['zh'] = '<p id="para-00001">在指数函数中，输入每增加 1，输出就乘以同一个因数。这个乘数称为' + g + '。</p>'
B['para-00019']['zh'] = rep(B['para-00019']['en'], [
    ('<span class="custom-question-number">1. </span>', '<span class="custom-question-number">1. </span>'),
    ('In a biology lab, 500 bacteria reproduce by splitting. Every hour, on the hour, each\n            bacterium splits into two bacteria. Fill in the table by writing an expression to show the\n            number of bacteria after each hour.',
     '在生物实验室里，500 个细菌通过分裂繁殖。每小时整点时，每个细菌分裂成两个细菌。填写表格，写出表示每小时后细菌数量的表达式。'),
])
for bid, letter in [('para-00002','a'),('para-00005','b'),('para-00010','c'),('para-00014','d'),('para-00022','e')]:
    B[bid]['zh'] = '<p id="' + bid + '">' + letter + ' _____</p>'
B['para-00053']['zh'] = '表中所示指数函数的常数比（也称增长因子）是多少？把每一项改写，以显示初始值以及常数比的重复使用。'
B['para-00056']['zh'] = rep(B['para-00056']['en'], [
    ('A function that models ', '刻画'),
    (' grows by a rate proportional to the amount present. For any real number ',
     '的函数按与现有量成正比的速率增长。对任意实数 '),
    ('&nbsp;and any positive real\n          numbers ', ' 以及任意正实数 '),
    ('&nbsp;such that ', ' 且满足 '),
    (', an exponential growth\n          function has the form', '，指数增长函数具有以下形式：'),
])
B['para-00061']['zh'] = '下列指数函数的常数比是多少？'
save('5-4-3-exponential-change-the-growth-factor', d)

# --- 5-4-4 ---
d = load('5-4-4-graphing-exponential-expressions')
B = setup(d, '5-4-4-graphing-exponential-expressions')
B['para-00002']['zh'] = '在指数函数中，输入每增加 1，输出就乘以同一个因数。这个乘数称为增长因子。'
en3 = B['para-00003']['en']
ms3 = re.findall(r'<span class="os-math-in-para">.*?</span>', en3, re.S)
assert len(ms3) == 2, len(ms3)
B['para-00003']['zh'] = ('<p id="para-00003">使用绘图工具或课程之外的技术。回顾活动 5.4.3《指数变化：增长因子》中表格的结果，其中 '
    + ms3[0] + ' 和 ' + ms3[1]
    + '。利用这些信息和给定的坐标平面，借助下面的 Desmos 工具画出下列图象。</p>')
B['blk-00009']['zh'] = rep(B['blk-00009']['en'], [
    (' Domain ', ' 定义域 '), (' Range ', ' 值域 '),
    ('-intercept </td>\n                <td> None ', ' 轴截距 </td>\n                <td> 无 '),
    ('-intercept </td>', ' 轴截距 </td>'),
    ('asymptote', '渐近线'), ('none', '无'), (' contains ', ' 经过 '), (' and ', ' 和 '),
])
save('5-4-4-graphing-exponential-expressions', d)

# --- 5-4-7 ---
d = load('5-4-7-lesson-summary')
B = setup(d, '5-4-7-lesson-summary')
B['para-00002']['zh'] = '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
save('5-4-7-lesson-summary', d)
