# -*- coding: utf-8 -*-
"""D12-054 part C: 5.15.5 practice + 5.15.6, 5-project-5-overview, 5-analyze-data"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d12_054_core import *

# ---------- 5.15.5 ----------
s = '5-15-5-practice'
d = load(s); B = setup(d, s)
B['blk-00003']['zh'] = rep(B['blk-00003']['en'], [
    ('Whenever the input of a function ', '每当函数 '),
    (' increases by 1, the output increases by 5. Which of these equations could define ',
     ' 的输入增加 1 时，输出就增加 5。下列哪个方程可能定义了 '),
    ('?', '？'),
])
B['blk-00005']['zh'] = B['blk-00005']['en']

B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('The function ', '函数 '),
    (' is defined by ', ' 由 '),
    ('. Which of the following statements is true about the values of ',
     ' 定义。关于 '),
    ('? <strong>Select the two statements </strong>that apply.',
     ' 的值，下列哪些说法正确？<strong>选出两个</strong>正确选项。'),
    ('When the input ', '当输入 '),
    (' increases by 1, the value of ', ' 增加 1 时，'),
    (' increases by 2.', ' 的值增加 2。'),
    ('When the input ', '当输入 '),
    (' increases by 1, the value of ', ' 增加 1 时，'),
    (' increases by a factor of 2.', ' 的值变为原来的 2 倍。'),
    ('When the input ', '当输入 '),
    (' increases by 3, the value of ', ' 增加 3 时，'),
    (' increases by 8.', ' 的值增加 8。'),
    ('When the input ', '当输入 '),
    (' increases by 3, the value of ', ' 增加 3 时，'),
    (' increases by a factor of 8.', ' 的值变为原来的 8 倍。'),
    ('When the input ', '当输入 '),
    (' increases by 4, the value of ', ' 增加 4 时，'),
    (' increases by a factor of 4.', ' 的值变为原来的 4 倍。'),
])
assert 'When the input' not in B['blk-00007']['zh'], 'untranslated stem in blk-00007'

B['blk-00009']['zh'] = rep(B['blk-00009']['en'], [
    ('The function ', '函数 '),
    (' is given by ', ' 由 '),
    ('. Find the quotient ', ' 给出。求商 '),
    ('.', '。'),
])
B['blk-00011']['zh'] = B['blk-00011']['en']

B['blk-00013']['zh'] = rep(B['blk-00013']['en'], [
    ('Which of the following statements compare rates of ', '下列哪些说法比较了 '),
    (' and ', ' 与 '),
    ('?', ' 的变化率？'),
])
B['blk-00015']['zh'] = rep(B['blk-00015']['en'], [
    ('In ', '在 '),
    (' you add 3 to get to the next term; in ', ' 中，各项加 3 得到下一项；在 '),
    (' you multiply by 3 to get to the next term.', ' 中，各项乘 3 得到下一项。'),
    ('In ', '在 '),
    (' you add 3 to get to the next term; in ', ' 中，各项加 3 得到下一项；在 '),
    (' you multiply by 3 to get to the next term.', ' 中，各项乘 3 得到下一项。'),
    ('In ', '在 '),
    (' and ', ' 和 '),
    (' you add 3 to get to the next term.', ' 中，各项都是加 3 得到下一项。'),
    ('In ', '在 '),
    (' and ', ' 和 '),
    (' you multiply by 3 to get to the next term.', ' 中，各项都是乘 3 得到下一项。'),
])
assert 'In ' not in B['blk-00015']['zh'], 'untranslated stem in blk-00015'
assert save(s, d)

# ---------- 5.15.6 ----------
s = '5-15-6-lesson-summary'
d = load(s); B = setup(d, s)
for pid, zh in [('para-00002', '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'),
                ('para-00003', '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>')]:
    B[pid]['zh'] = zh
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.15.1: Writing Equivalent Expressions', '5.15.1：写出等价表达式'),
    ('In this activity, you practiced writing equivalent expressions using the order of operations, combining like terms, and using properties of exponents.',
     '在本活动中，你练习了运用运算顺序、合并同类项以及指数性质写出等价表达式。'),
    ('5.15.2: Linear Function Constant Rate of Change', '5.15.2：一次函数的恒定变化率'),
    ('In this activity, you revisited and extended your understanding of the constant rate of change for a linear function.',
     '在本活动中，你回顾并拓展了对一次函数恒定变化率的理解。'),
    ('5.15.2: Self Check', '5.15.2：自我检测'),
    ('5.15.2: Additional Resources', '5.15.2：补充资源'),
    ('5.15.3: Growth Rate of an Exponential Function', '5.15.3：指数函数的增长率'),
    ('In this activity, you examined what happens to the values of an exponential function ',
     '在本活动中，你考察了指数函数 '),
    (' when the input is increased by 1 and then when its value changes by a factor of ',
     ' 在输入增加 1 时的变化，以及其值按 '),
    ('5.15.3: Self Check', '5.15.3：自我检测'),
    ('5.15.3: Additional Resources', '5.15.3：补充资源'),
    ('5.15.4: Comparing Linear and Exponential Growth', '5.15.4：比较一次增长与指数增长'),
    ('In this activity, you compared linear and exponential growth.',
     '在本活动中，你比较了一次增长与指数增长。'),
])
# trailing clause after MathML b
B['list-00002']['zh'] = B['list-00002']['zh'].replace(
    '</math>.</li>', '</math> 倍变化时的情况。</li>')
assert save(s, d)

# ---------- 5-project-5-overview ----------
s = '5-project-5-overview'
d = load(s); B = setup(d, s)
B['para-00001']['zh'] = ('<p id="para-00001">在本项目中，你将使用迄今学过的主要函数类型（一次函数和指数函数）'
    '为不同人口建立模型。在第一个活动中，将给出三个城市的人口数据，要求你为每个城市建立一次或指数模型'
    '（若适用），并预测其他年份的人口。</p>')
B['para-00002']['zh'] = ('<p id="para-00002">在第二个活动中，你将研究世界人口。该任务更加开放，'
    '只提供有限的数据，很可能需要你自己收集更多数据。</p>')
B['para-00003']['zh'] = ('<p id="para-00003">在整个项目中，你将经历建模循环的不同环节。'
    '请务必谨慎：需要仔细思考如何选择合适的一次模型或指数模型。</p>')
B['para-00004']['zh'] = '<p id="para-00004">完成本项目后，你将展示如何：</p>'
for pid, zh in [('para-00002', '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'),
                ('para-00003', '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>')]:
    B[pid]['zh'] = zh
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('Determine how well a chosen model fits the given information.',
     '判断所选模型与给定信息的吻合程度。'),
    ('Determine whether to use a linear function or an exponential function to model real-world data.',
     '判断应使用一次函数还是指数函数对现实数据建模。'),
])
assert save(s, d)

# ---------- 5-analyze-data ----------
s = '5-analyze-data'
d = load(s); B = setup(d, s)
assert save(s, d)

sync_counts()
