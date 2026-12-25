# -*- coding: utf-8 -*-
"""D12-046 part B: 5.2.4, 5.2.5, 5.2.6."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_046_core import *

# --- 5-2-4-properties-of-exponents-with-rationals ---
d = load('5-2-4-properties-of-exponents-with-rationals')
B = setup(d, '5-2-4-properties-of-exponents-with-rationals')
B['para-00001']['zh'] = '你在前一课的活动中学到了指数的性质，这些性质同样适用于有理指数。'
B['para-00002']['zh'] = '化简下列各表达式，然后核对答案。'
save('5-2-4-properties-of-exponents-with-rationals', d)

# --- 5-2-5-practice ---
d = load('5-2-5-practice')
B = setup(d, '5-2-5-practice')
B['para-00011']['zh'] = '<p id="para-00011"><strong>完成下列问题，练习本课所学的技能。</strong></p>'
B['blk-00003']['zh'] = rep(B['blk-00003']['en'], [('Simplify ', '化简 ')])
B['blk-00005']['zh'] = rep(B['blk-00005']['en'], [('Simplify ', '化简 ')])
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Which of the following is equivalent to ', '下列哪一项与 '),
    ('?', ' 等价？'),
])
B['blk-00011']['zh'] = rep(B['blk-00011']['en'], [
    ('Which of the following is equivalent to ', '下列哪一项与 '),
    ('?', ' 等价？'),
])
B['blk-00015']['zh'] = rep(B['blk-00015']['en'], [('Simplify ', '化简 ')])
B['blk-00019']['zh'] = rep(B['blk-00019']['en'], [('Simplify ', '化简 ')])
B['blk-00023']['zh'] = rep(B['blk-00023']['en'], [('True or false:', '判断正误：')])
B['blk-00027']['zh'] = rep(B['blk-00027']['en'], [('True or false:', '判断正误：')])
B['blk-00031']['zh'] = rep(B['blk-00031']['en'], [
    ('Which of the following expressions are equivalent to perfect squares? <strong>Select the three</strong> that apply.',
     '下列哪个表达式与完全平方数等价？<strong>选出符合条件的三项</strong>。'),
])
B['blk-00033']['zh'] = rep(B['blk-00033']['en'], [
    ('Which of the following is equivalent to ', '下列哪一项与 '),
    ('?', ' 等价？'),
])
B['blk-00025']['zh'] = B['blk-00025']['en'].replace('>true<', '>正确<').replace('>false<', '>错误<')
B['blk-00029']['zh'] = B['blk-00029']['en'].replace('>true<', '>正确<').replace('>false<', '>错误<')
save('5-2-5-practice', d)

# --- 5-2-6-lesson-summary ---
d = load('5-2-6-lesson-summary')
B = setup(d, '5-2-6-lesson-summary')
B['list-00001']['zh'] = '''<ul id="list-00001">
        <li>化简根指数为偶数和奇数的根式表达式。</li>
        <li>把含有理指数的表达式改写为根式。</li>
        <li>运用指数性质处理有理指数。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.2.1: Perfect Squares Revisited', '5.2.1：回顾完全平方数'),
    ('In this activity, you were reminded of perfect squares and how they are related to\n          repeated multiplication and square roots. You looked at which operations were equivalent\n          and which ones were inverses of each other.',
     '本活动中，你回顾了完全平方数及其与重复乘法、平方根的关系，并考察了哪些运算等价、哪些运算互为逆运算。'),
    ('5.2.2: The ', '5.2.2：'),
    (' Root', ' 次方根'),
    ('In this activity, you analyzed what happens to negative numbers when they are\n          raised to an odd and even power. You were also introduced to new vocabulary such as\n          radical, index, and radicand and discovered how they are related to perfect squares and\n          square roots.',
     '本活动中，你分析了负数取奇次幂与偶次幂时的结果，并学习了根式、根指数、被开方数等新术语，发现它们与完全平方数和平方根的联系。'),
    ('5.2.2: Self Check', '5.2.2：自我检测'),
    ('5.2.2: Addition Resources', '5.2.2：补充资源'),
    ('5.2.3: Radicals and Rational Exponents', '5.2.3：根式与有理指数'),
    ('In this activity, you extended radicals and root indices even further by looking\n          at rational exponents. You rewrote expressions from radical form to rational exponent\n          form.',
     '本活动中，你通过有理指数进一步拓展了根式与根指数的知识，把表达式从根式形式改写为有理指数形式。'),
    ('5.2.3: Self Check', '5.2.3：自我检测'),
    ('5.2.3: Addition Resources', '5.2.3：补充资源'),
    ('5.2.4: Properties of Exponents with Rationals', '5.2.4：有理指数的指数性质'),
    ('In this activity, you applied the properties of exponents to expressions with\n          rational exponents. You were able to practice using the same properties of exponents from\n          an earlier lesson.',
     '本活动中，你把指数性质应用于含有理指数的表达式，练习使用了前一课学过的指数性质。'),
])
B['list-00007']['zh'] = '<ul id="list-00007">\n        <li>5.2.5：练习</li></ul>'
save('5-2-6-lesson-summary', d)
