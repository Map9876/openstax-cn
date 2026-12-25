# -*- coding: utf-8 -*-
"""5.5.5 - 5.6.1"""
import sys
sys.path.insert(0, 'tools/translations')
from d12_048_core import *

# --- 5.5.5 ---
d = load('5-5-5-writing-equations-to-represent-exponential-decay')
B = setup(d, '5-5-5-writing-equations-to-represent-exponential-decay')
B['para-00001']['zh'] = '<p id="para-00001">对乙酰氨基酚是一种常见的止痛退烧药。下图显示了成年人服用常规剂量后，不同时刻体内对乙酰氨基酚的含量（单位：毫克）。</p>'
save('5-5-5-writing-equations-to-represent-exponential-decay', d)

# --- 5.5.6 ---
d = load('5-5-6-practice')
B = setup(d, '5-5-6-practice')
B['para-00012']['zh'] = '<p id="para-00012"><strong>完成下列问题，练习本课所学的技能。</strong></p>'
B['blk-00003']['zh'] = rep(B['blk-00003']['en'], [
    ('A new bicycle sells for $300. It is on sale for ', '一辆新自行车售价 300 美元，现按原价'),
    (' off the regular price. ', ' 的折扣销售。'),
    ('<strong>Select three</strong> expressions that represent the sale price of the bicycle in dollars.', '<strong>选出三个</strong>表示这辆自行车折后售价（单位：美元）的表达式。'),
])
B['blk-00005']['zh'] = rep(B['blk-00005']['en'], [
    ('Which of the following expressions would represent the value of the computer, in dollars, after ', '下列哪个表达式表示 '),
    (' years?', ' 年后这台电脑的价值（单位：美元）？'),
])
B['blk-00009']['zh'] = rep(B['blk-00009']['en'], [
    ('Use your equation from question 3 to find ', '用第 3 题中的方程求当 '),
    (' when ', ' 时 '),
    (' is 5. What does this value of ', ' 为 5 时的 '),
    (' mean?', ' 值表示什么？'),
])
B['blk-00011']['zh'] = rep(B['blk-00011']['en'], [
    ('253.13; After 5 years, the computer’s value is $253.13.', '253.13；5 年后，这台电脑的价值为 253.13 美元。'),
    ('3,000; After 5 years, the computer’s value is $3,000.', '3,000；5 年后，这台电脑的价值为 3,000 美元。'),
    ('142.38; After 5 years, the computer’s value is $142.38.', '142.38；5 年后，这台电脑的价值为 142.38 美元。'),
    ('189.84; After 5 years, the computer’s value is $189.84.', '189.84；5 年后，这台电脑的价值为 189.84 美元。'),
])
B['blk-00013']['zh'] = rep(B['blk-00013']['en'], [
    ('What does the number 100\n mean in this situation?', '在这个情境中，数字 100 表示什么？'),
])
B['blk-00015']['zh'] = rep(B['blk-00015']['en'], [
    ('The area after the paper is folded', '纸张折叠后的面积'),
    ('The area before the paper is folded', '纸张折叠前的面积'),
    ('The number of folds to have an area of 0', '使面积为 0 所需的折叠次数'),
    ('The growth factor of the situation', '该情境中的增长因子'),
])
B['blk-00017']['zh'] = rep(B['blk-00017']['en'], [
    ('What does the number ', '在这个情境中，数字 '),
    (' mean in this situation?', ' 表示什么？'),
])
B['blk-00019']['zh'] = rep(B['blk-00019']['en'], [
    ('The area of the paper before it is folded', '纸张折叠前的面积'),
    ('The area of the paper after 1 fold', '纸张折叠 1 次后的面积'),
    ('The growth factor of the situation', '该情境中的增长因子'),
    ('The initial value of the situation', '该情境中的初始值'),
])
B['blk-00021']['zh'] = rep(B['blk-00021']['en'], [
    ('Lin has 13 mystery novels. Each month, she gets 2 more. ', '小林有 13 本悬疑小说，每个月又新买 2 本。'),
    ('<strong>Select three</strong> expressions that represent the total number of mystery novels Lin has after 3 months.', '<strong>选出三个</strong>表示 3 个月后小林拥有的悬疑小说总数的表达式。'),
])
B['blk-00023']['zh'] = rep(B['blk-00023']['en'], [
    ('The height of a plant in mm is 7. It doubles each week. ', '一株植物的高度为 7 mm，每周翻一番。'),
    ('<strong>Select two</strong> expressions that represent the height of the plant, in mm, after 4 weeks.', '<strong>选出两个</strong>表示 4 周后这株植物高度（单位：mm）的表达式。'),
])
save('5-5-6-practice', d)

# --- 5.5.7 ---
d = load('5-5-7-lesson-summary')
B = setup(d, '5-5-7-lesson-summary')
m = math_parts(B['list-00001']['en'])
assert len(m) == 3, len(m)
B['list-00001']['zh'] = ('<ul id="list-00001">\n'
  '        <li>只用乘法表示“把一个量减少它自身的某个分数”。</li>\n'
  '        <li>写出表示按指数衰减的量的表达式或方程。</li>\n'
  '        <li>理解“指数增长”和“指数衰减”的含义。</li>\n'
  '        <li>解释写成 ' + m[2] + ' 形式的指数衰减方程中 ' + m[0] + ' 与 ' + m[1] + ' 的含义。</li>\n'
  '        <li>从图象中求出增长因子，并写出表示指数衰减的方程。</li>\n'
  '        <li>画出表示增长因子介于 0 与 1 之间的量的变化方程的图象。</li></ul>')
B['para-00002']['zh'] = '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('In this activity, you analyzed the difference between linear and exponential\n          tables. You also extended the pattern of the equation of each.', '本活动中，你分析了线性表格与指数表格的区别，并延伸了各自方程的规律。'),
    ('In this activity, you learned how the value of a used car can be represented using\n          exponential decay. You also learned how to use the values from the problem to write the\n          equation.', '本活动中，你学习了如何用指数衰减表示二手车价值，并学习如何利用题目中的数值写出方程。'),
    ('In this activity, you analyzed how an algae bloom shrinks after being treated. The\n          values of the equations were analyzed in the context of the situation, and each of the\n          observations was graphed.', '本活动中，你分析了藻华经处理后如何缩小，并在情境中分析方程的各项数值，把每个观察结果画成图象。'),
    ('In this activity, you analyzed how much insulin is left in a diabetic’s\n          bloodstream over time. This scenario was used to justify the fact that the insulin\n          decreases exponentially over time.', '本活动中，你分析了糖尿病患者血液中随时间推移剩余的胰岛素量，并用这一情境论证胰岛素随时间按指数减少。'),
    ('In this activity, you used the graph of the breakdown of acetaminophen to create\n          an exponential equation to represent the situation.', '本活动中，你利用对乙酰氨基酚分解的图象写出了表示这一情境的指数方程。'),
])
B['para-00003']['zh'] = '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>'
save('5-5-7-lesson-summary', d)

# --- 5.6.0 ---
d = load('5-6-0-lesson-overview')
B = setup(d, '5-6-0-lesson-overview')
B['para-00001']['zh'] = '<p id="para-00001">本课中，你将在指数增长与衰减的情境下考察负指数的含义。利用表格中的数据，你将写出方程并回答问题，其中有些问题需要处理表示时间的负值。在其中一个活动中，你还需作出图象。与本单元许多其他活动一样，数学运算都依托具体情境并从中加以解释。这类含负指数的方程常用于解决需要做估算的真实问题，包括人口规模、财务计算以及许多其他科学测量。</p>'
B['para-00002']['zh'] = '<p id="para-00002">你将学会在小数形式与科学记数法之间熟练转换，从而在任何情境中都能方便地表示并运算很大或很小的数值。科学家在真实测量中经常遇到极大或极小的数，科学记数法是表示这类数的极其有用的工具。</p>'
B['para-00003']['zh'] = '<p id="para-00003">学完本课后，你将能够：</p>'
B['list-00001']['zh'] = ('<ul id="list-00001">\n'
  '  <li>描述表示指数增长与衰减的方程中负指数的含义。</li>\n'
  '  <li>写出表示指数增长与衰减的方程来解决问题。</li>\n'
  '  <li>画出表示指数衰减的方程的图象来解决问题。</li>\n'
  '  <li>在小数形式与科学记数法之间转换数值。</li>\n'
  '  <li>运用科学记数法解决来自真实情境的问题。</li></ul>')
B['para-00004']['zh'] = '<p id="para-00004">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
B['para-00005']['zh'] = '<p id="para-00005">之后，你将<strong>练习与复习</strong>。</p>'
save('5-6-0-lesson-overview', d)

# --- 5.6.1 ---
d = load('5-6-1-checking-exponent-rules')
B = setup(d, '5-6-1-checking-exponent-rules')
B['para-00001']['zh'] = '<p id="para-00001">你会如何把下列各式改写为只含一个指数的等价表达式？</p>'
save('5-6-1-checking-exponent-rules', d)
