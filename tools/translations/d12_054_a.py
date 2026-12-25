# -*- coding: utf-8 -*-
"""D12-054 part A: 5.14.4, 5.14.5, 5.14.6, 5.15.0, 5.15.1"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d12_054_core import *

# ---------- 5.14.4 ----------
s = '5-14-4-using-function-notation-to-compare-linear-and-exponential-functions'
d = load(s); B = setup(d, s)
m = math_parts(B['para-00001']['en'])
assert len(m) == 4, len(m)
B['para-00001']['zh'] = rep(B['para-00001']['en'], [
    ('<p id="para-00001">The function ', '<p id="para-00001">函数 '),
    (' is given by ', ' 由 '),
    (', and the function ', ' 给出，函数 '),
    (' is given by ', ' 由 '),
    ('. For each question, show your reasoning.', ' 给出。对每一问，请展示你的推理过程。'),
])
assert save(s, d)

# ---------- 5.14.5 ----------
s = '5-14-5-practice'
d = load(s); B = setup(d, s)
for k in ['blk-00003', 'blk-00005']:
    zh_q = ('如下给出。哪些函数是一次函数？<strong>选出三个</strong>正确选项。'
            if k == 'blk-00003' else
            '如下给出。哪些函数是指数函数？<strong>选出两个</strong>正确选项。')
    en = B[k]['en']
    z = rep(en, [('Functions ', '函数 '), (', and ', ' 和 ')])
    z = re.sub(r' are given below\. Which functions are (?:linear|exponential)\? <strong>Select the (?:three|two)</strong> answers that apply\.',
               zh_q, z, count=1)
    B[k]['zh'] = z
assert save(s, d)

# ---------- 5.14.6 ----------
s = '5-14-6-lesson-summary'
d = load(s); B = setup(d, s)
B['para-00002']['zh'] = '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
B['para-00003']['zh'] = '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习与复习</strong>：</p>'
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.14.1: Distinguish Linear and Exponential Growth', '5.14.1：区分一次增长与指数增长'),
    ('In this activity, you analyzed a graph to determine if it was linear or exponential growth. You also had to justify your response and decide what information would make it easier to determine if the graph was linear or exponential.',
     '在本活动中，你分析了一幅图象，判断它表示一次增长还是指数增长。你还需要说明判断理由，并思考哪些信息有助于更容易地判断图象是一次增长还是指数增长。'),
    ('5.14.2: Using Tables to Compare Linear and Exponential Growth Functions',
     '5.14.2：用表格比较一次增长函数与指数增长函数'),
    ('In this activity, you compared linear and exponential growth in a context involving simple and compound interest. You were also required to analyze the necessary mathematics in the context of a real-world situation and justify your choices.',
     '在本活动中，你在单利与复利的情境下比较了一次增长与指数增长，并结合现实情境分析所需的数学知识，说明自己的选择。'),
    ('5.14.2: Self Check', '5.14.2：自我检测'),
    ('5.14.2: Additional Resources', '5.14.2：补充资源'),
    ('5.14.3: Compare Linear Functions with Exponential Functions', '5.14.3：比较一次函数与指数函数'),
    ('In this activity, you compared a linear function with an exponential one without a context, and you noticed that the exponential function grew much more slowly over a long period of time.',
     '在本活动中，你在没有情境的情况下比较了一次函数与指数函数，并注意到指数函数在很长一段时间内增长得慢得多。'),
    ('5.14.3: Self Check', '5.14.3：自我检测'),
    ('5.14.3: Additional Resources', '5.14.3：补充资源'),
    ('5.14.4: Using Function Notation to Compare Linear and Exponential Functions',
     '5.14.4：用函数记号比较一次函数与指数函数'),
    ('In this activity, you explored approaches to estimate values to compare the two functions when only the equations are provided.',
     '在本活动中，你探索了在只给出方程的情况下估计函数值以比较两个函数的方法。'),
]).replace('&nbsp;', '')
assert save(s, d)

# ---------- 5.15.0 ----------
s = '5-15-0-lesson-overview'
d = load(s); B = setup(d, s)
B['para-00001']['zh'] = '<p id="para-00001">本课中，你将证明：一次函数在相等区间上的变化量相等，而指数函数在相等区间上按相等倍数增长。</p>'
B['para-00002']['zh'] = '<p id="para-00002">学完本课后，你将能够：</p>'
B['para-00003']['zh'] = '<p id="para-00003">以下是帮助你达成这些目标的<strong>活动</strong>：</p>'
B['para-00004']['zh'] = '<p id="para-00004">之后，你将进行<strong>练习与复习</strong>。</p>'
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.15.1: Writing Equivalent Expressions', '5.15.1：写出等价表达式'),
    ('5.15.2: Linear Function Constant Rate of Change', '5.15.2：一次函数的恒定变化率'),
    ('5.15.2: Self Check', '5.15.2：自我检测'),
    ('5.15.2: Additional Resources', '5.15.2：补充资源'),
    ('5.15.3: Growth Rate of an Exponential Function', '5.15.3：指数函数的增长率'),
    ('5.15.3: Self Check', '5.15.3：自我检测'),
    ('5.15.3: Additional Resources', '5.15.3：补充资源'),
    ('5.15.4: Comparing Linear and Exponential Growth', '5.15.4：比较一次增长与指数增长'),
])
assert save(s, d)

# ---------- 5.15.1 ----------
s = '5-15-1-writing-equivalent-expressions'
d = load(s); B = setup(d, s)
B['para-00001']['zh'] = '<p id="para-00001">对每个给定的表达式，写出一个项数尽可能少的等价表达式。</p>'
assert save(s, d)
