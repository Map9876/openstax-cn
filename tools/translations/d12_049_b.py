# -*- coding: utf-8 -*-
"""5.6.7 - 5.7.1"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d12_049_core import *

# --- 5.6.7 ---
d = load('5-6-7-practice')
B = setup(d, '5-6-7-practice')
B['blk-00003']['zh'] = '<p>利用下面的情境回答第 1–3 题。</p>'
B['blk-00005']['zh'] = '<ul type="none"><li>在一片新形成的沼泽中，估计有 500 只蚊子。据估计，蚊子种群数量每天翻一番。</li></ul>'
m = math_parts(B['blk-00007']['en'])
assert len(m) == 2, len(m)
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Let ' + m[0] + ' represent the total population of mosquitoes and ' + m[1] + ' represent the number of days that have passed since the first estimate. What is the equation that represents the growth of the mosquito population?',
     '设 ' + m[0] + ' 表示蚊子总数，' + m[1] + ' 表示自首次估计以来经过的天数。表示蚊子种群增长的方程是哪一个？'),
])
B['blk-00009']['zh'] = B['blk-00009']['en']
m = math_parts(B['blk-00011']['en'])
assert len(m) == 1, len(m)
B['blk-00011']['zh'] = rep(B['blk-00011']['en'], [
    ('What does ' + m[0] + ' represent in this context?', '在本情境中 ' + m[0] + ' 表示什么？'),
])
B['blk-00013']['zh'] = rep(B['blk-00013']['en'], [
    ('This represents 2 days after the first estimate was taken.', '表示首次估计之后 2 天。'),
    ('This represents the day the first estimate was taken.', '表示首次估计的那一天。'),
    ('This represents the day before the first estimate was taken.', '表示首次估计的前一天。'),
    ('This represents 2 days before the first estimate was taken.', '表示首次估计之前 2 天。'),
])
B['blk-00015']['zh'] = rep(B['blk-00015']['en'], [
    ('What is the estimated number of mosquitoes that were in the new swamp 1 day before the estimate was taken?', '在首次估计的前 1 天，这片新沼泽中估计有多少只蚊子？'),
])
B['blk-00017']['zh'] = B['blk-00017']['en']
B['blk-00019']['zh'] = rep(B['blk-00019']['en'], [
    ('Which of the following is equivalent to 6,350,000 in scientific notation?', '下列哪一项是用科学记数法表示 6,350,000 的等价形式？'),
])
B['blk-00021']['zh'] = B['blk-00021']['en']
B['blk-00023']['zh'] = rep(B['blk-00023']['en'], [
    ('Which of the following is equivalent to 0.00032 in scientific notation?', '下列哪一项是用科学记数法表示 0.00032 的等价形式？'),
])
B['blk-00025']['zh'] = B['blk-00025']['en']
m = math_parts(B['blk-00027']['en'])
assert len(m) == 1, len(m)
B['blk-00027']['zh'] = rep(B['blk-00027']['en'], [
    ('Which of the following is equivalent to ' + m[0] + ' in decimal form?', '下列哪一项是 ' + m[0] + ' 的小数形式？'),
])
B['blk-00029']['zh'] = B['blk-00029']['en']
m = math_parts(B['blk-00031']['en'])
assert len(m) == 1, len(m)
B['blk-00031']['zh'] = rep(B['blk-00031']['en'], [
    ('Which of the following is equivalent to ' + m[0] + ' in decimal form?', '下列哪一项是 ' + m[0] + ' 的小数形式？'),
])
B['blk-00033']['zh'] = B['blk-00033']['en']
save('5-6-7-practice', d)

# --- 5.6.8 ---
d = load('5-6-8-lesson-summary')
B = setup(d, '5-6-8-lesson-summary')
B['list-00001']['zh'] = ('<ul id="list-00001">\n'
  '        <li>描述表示指数增长与衰减的方程中负指数的含义。</li>\n'
  '        <li>写出表示指数增长与衰减的方程来解决问题。</li>\n'
  '        <li>画出表示指数衰减的方程的图象来解决问题。</li>\n'
  '        <li>在小数形式与科学记数法之间转换数值。</li>\n'
  '        <li>运用科学记数法解决来自真实情境的问题。</li></ul>')
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('In this activity, you reviewed performing operations with exponents, including negative exponents. You used the Product Property of Exponents to simplify the expressions.',
     '本活动中，你复习了含负指数在内的指数运算，并用指数乘法性质化简表达式。'),
    ('In this activity, you wrote an equation of exponential growth to represent a real-life situation. You interpreted the meaning of negative exponents in this equation. You used negative exponents in exponential growth equations to solve real-world problems.',
     '本活动中，你写出了表示真实情境的指数增长方程，解释了方程中负指数的含义，并利用指数增长方程中的负指数解决真实问题。'),
    ('In this activity, you wrote an equation of exponential decay to represent a real-life situation. You also created a graph to represent the situation. You interpreted the meaning of negative exponents in this equation. You used negative exponents in exponential decay equations to solve real-world problems.',
     '本活动中，你写出了表示真实情境的指数衰减方程，并画出相应图象，解释了方程中负指数的含义，还利用指数衰减方程中的负指数解决真实问题。'),
    ('In this activity, you converted values between decimal form and scientific notation.',
     '本活动中，你在小数形式与科学记数法之间转换数值。'),
    ('In this activity, you used what you know about scientific notation to solve real-world problems.',
     '本活动中，你运用所学科学记数法知识解决真实问题。'),
    ('In this activity, you interpreted negative exponents in a scenario about the population of fish. Then you changed between the standard from and the scientific notation at specific points.',
     '本活动中，你解释了鱼类种群情境中的负指数，并在特定数值处完成标准形式与科学记数法之间的转换。'),
])

B['list-00002']['zh'] = sub_text(B['list-00002']['zh'], {
  '5.6.1: Checking Exponent Rules': '5.6.1：检验指数法则',
  '5.6.2: Interpreting Negative Exponents in Exponential Growth': '5.6.2：解释指数增长中的负指数',
  '5.6.3: Interpreting Negative Exponents in Exponential Decay': '5.6.3：解释指数衰减中的负指数',
  '5.6.4: Applying Scientific Notation': '5.6.4：应用科学记数法',
  '5.6.5: Applying Scientific Notation': '5.6.5：应用科学记数法',
  '5.6.6: Interpreting Negative Exponents and Scientific Notation': '5.6.6：解释负指数与科学记数法',
  'Self Check': '自我检测',
  'Additional Resources': '补充资源',
})

B['para-00002']['zh'] = '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
B['para-00003']['zh'] = '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>'
save('5-6-8-lesson-summary', d)

# --- 5.7.0 ---
d = load('5-7-0-lesson-overview')
B = setup(d, '5-7-0-lesson-overview')
B['para-00001']['zh'] = '<p id="para-00001">本课中，你将根据真实情境的文字描述和图象，判断情境具有指数增长还是指数衰减的特征。</p>'
B['list-00001']['zh'] = ('<ul id="list-00001">\n'
  '  <li>利用图象比较并对照涉及指数衰减的情境。</li>\n'
  '  <li>利用图象中的信息写出表示指数衰减的方程。</li></ul>')
B['para-00003']['zh'] = '<p id="para-00003">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
B['para-00004']['zh'] = '<p id="para-00004">之后，你将<strong>练习与复习</strong>。</p>'
save('5-7-0-lesson-overview', d)

# --- 5.7.1 ---
d = load('5-7-1-patterns-in-real-numbers')
B = setup(d, '5-7-1-patterns-in-real-numbers')
B['para-00001']['zh'] = rep(B['para-00001']['en'], [
    ('In the table, find as many patterns as you can. Use one or more patterns\n        to help you complete the table. Be prepared to explain your reasoning.',
     '在表格中尽可能多地找出规律。运用一个或多个规律帮助完成表格，并准备好解释你的推理。'),
])
save('5-7-1-patterns-in-real-numbers', d)
