# -*- coding: utf-8 -*-
"""5.6.4 - 5.6.6"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d12_049_core import *

# --- 5.6.4 ---
d = load('5-6-4-using-scientific-notation')
B = setup(d, '5-6-4-using-scientific-notation')
B['blk-00007']['zh'] = '<div data-type="question-stem">下列哪个等式是正确的？</div>'
B['para-00001']['zh'] = rep(B['para-00001']['en'], [
    ('How would you write each of the following numbers in scientific\n            notation?', '你会如何用科学记数法写出下列各数？'),
])
B['para-00004']['zh'] = rep(B['para-00004']['en'], [
    ('How would you write each of the following scientific notation values\n            in decimal form?', '你会如何把下列科学记数法表示的数写成小数形式？'),
])
B['para-00007']['zh'] = rep(B['para-00007']['en'], [
    ('Watch the following video to learn more about rewriting scientific\n        notation in decimal form and decimal form in scientific notation.', '观看下面的视频，进一步了解如何在科学记数法与小数形式之间相互改写。'),
])
B['para-00009']['zh'] = rep(B['para-00009']['en'], [
    ('Working with very large or very small numbers can be awkward. Since\n          our number system is base ten, we can use powers of ten to rewrite very large or very\n          small numbers to make them easier to work with. Consider the numbers 4,000 and 0.004.',
     '处理非常大或非常小的数往往很不方便。由于我们的数系以十为底，可以用 10 的幂来改写极大或极小的数，使其更便于运算。以 4,000 和 0.004 为例。'),
])
m = math_parts(B['para-00010']['en'])
assert len(m) == 2, len(m)
B['para-00010']['zh'] = ('<p id="para-00010">利用位值，可以改写 4,000 和 0.004。我们知道 4,000 表示 ' + m[0] +
    '，而 0.004 表示 ' + m[1] + '。</p>')
B['para-00011']['zh'] = rep(B['para-00011']['en'], [
    ('If we write the 1,000 as a power of ten in exponential form, we can\n          rewrite these numbers in this way:', '如果把 1,000 写成指数形式的 10 的幂，就可以这样改写这两个数：'),
])
B['para-00012']['zh'] = '<p id="para-00012">4,000</p>'
B['para-00015']['zh'] = '<p id="para-00015">0.004</p>'
for k in ['para-00013','para-00014','para-00016','para-00017','para-00018','para-00021','para-00024','para-00028','para-00029','para-00036','para-00037']:
    B[k]['zh'] = B[k]['en']
B['para-00019']['zh'] = rep(B['para-00019']['en'], [
    ('When a number is written as a product of two numbers, where the first\n          factor is a number greater than or equal to 1 but less than 10, and the second factor is a\n          power of 10 written in exponential form, it is said to be in',
     '当一个数写成两个数的乘积，其中第一个因数大于或等于 1 且小于 10，第二个因数是写成指数形式的 10 的幂时，就称这个数用了'),
    ('scientific notation', '科学记数法'),
]).replace('</span>.', '</span>。')
B['para-00020']['zh'] = '<p id="para-00020">用下列形式表示的数就是科学记数法：</p>'
B['para-00021']['zh'] = rep(B['para-00021']['en'], [('</span>, where ', '</span>，其中 '), (' and ', ' 与 '), ('&nbsp;is an integer.', ' 是整数。')])
B['blk-00015']['zh'] = '<h4 data-type="title">把小数改写成科学记数法：</h4>'
B['para-00023']['zh'] = rep(B['para-00023']['en'], [
    ('Step 1. Move the decimal point so that the first factor is greater\n          than or equal to 1 but less than 10.', '第 1 步：移动小数点，使第一个因数大于或等于 1 且小于 10。'),
])
B['para-00024']['zh'] = rep(B['para-00024']['en'], [
    ('Step 2. Count the number of decimal places,', '第 2 步：数出小数点移动的位数'),
    (', that the decimal point was\n          moved.', '，记为 '),
])
B['para-00024']['zh'] = ('<p id="para-00024">第 2 步：数出小数点移动的位数 ' + math_parts(B['para-00024']['en'])[0] + '。</p>')
B['para-00025']['zh'] = rep(B['para-00025']['en'], [
    ('Step 3. Write the number as a product with a power of 10. If the\n          original number is', '第 3 步：把该数写成与 10 的幂相乘的形式。如果原数'),
])
B['list-00001']['zh'] = rep(B['list-00001']['en'], [
    ('greater than 1, the power of 10 will be', '大于 1，则 10 的幂为'),
    ('between 0 and 1, the power of 10 will be', '介于 0 与 1 之间，则 10 的幂为'),
]).replace('</math>\n            .</li>', '</math>。</li>')
B['para-00026']['zh'] = '<p id="para-00026">第 4 步：检验。</p>'
B['para-00027']['zh'] = '<p id="para-00027" class="example-title"><strong>例</strong></p>'
B['para-00052']['zh'] = '<p id="para-00052">用科学记数法表示：</p>'
B['list-00002']['zh'] = B['list-00002']['en'].replace('Solution', '解答')
B['blk-00017']['zh'] = '<h4 data-type="title">把科学记数法改写成小数形式：</h4>'
B['para-00028']['zh'] = ('<p id="para-00028">第 1 步：确定 10 的因数上的指数 ' + math_parts(B['para-00028']['en'])[0] + '。</p>')
B['para-00029']['zh'] = ('<p id="para-00029">第 2 步：将小数点移动 ' + math_parts(B['para-00029']['en'])[0] + ' 位，必要时补 0。</p>')
B['list-00003']['zh'] = rep(B['list-00003']['en'], [
    ('If the exponent is positive, move the decimal point', '若指数为正，则把小数点向右移动'),
    ('places to the right.', '位。'),
    ('If the exponent is negative, move the decimal point', '若指数为负，则把小数点向左移动'),
    ('places to the left.', '位。'),
])
B['para-00030']['zh'] = '<p id="para-00030">第 3 步：检验。</p>'
B['para-00031']['zh'] = '<p id="para-00031" class="example-title"><strong>例</strong></p>'
B['para-00053']['zh'] = '<p id="para-00053">写成小数形式：</p>'
B['list-00004']['zh'] = B['list-00004']['en'].replace('Solution', '解答')
B['para-00032']['zh'] = '<p id="para-00032">用科学记数法表示。</p>'
B['para-00033']['zh'] = '<p id="para-00033">1. 65,000,000</p>'
B['para-00034']['zh'] = '<p id="para-00034">2. 0.00034</p>'
B['para-00035']['zh'] = '<p id="para-00035">写成小数形式。</p>'
B['para-00036']['zh'] = '<p id="para-00036">3. ' + math_parts(B['para-00036']['en'])[0] + '</p>'
B['para-00037']['zh'] = '<p id="para-00037">4. ' + math_parts(B['para-00037']['en'])[0] + '</p>'
save('5-6-4-using-scientific-notation', d)

# --- 5.6.5 ---
d = load('5-6-5-applying-scientific-notation')
B = setup(d, '5-6-5-applying-scientific-notation')
B['blk-00005']['zh'] = '<div data-type="question-stem">下面显示的数中哪一个最大？</div>'
for k, v in [
    ('para-00009', '我们来看如何解决一道涉及科学记数法的真实问题。'),
    ('para-00010', '下面是不同微小动物标本的测量长度。把它们按从最短到最长的顺序排列。'),
    ('para-00011', '为解决这道题，可以把所有测量值都改写成小数形式或标准形式。'),
    ('para-00012', '我们把所有测量值从科学记数法改写成小数形式。'),
    ('para-00013', '现在可以把这些小数按从最短到最长的顺序排列：'),
    ('para-00014', 'B、D、C、A、E、F'),
    ('para-00015', '再把每个长度改写成科学记数法来检验答案。'),
    ('para-00016', '绝对值最大的负指数表示最小的数，因此 B 是最短的长度。'),
    ('para-00017', '绝对值最小的负指数表示最大的数，因此 F 是最长的长度。'),
    ('para-00018', '当指数相同时，比较数的十进制部分。'),
    ('para-00019', '从最短到最长的正确顺序是 B、D、C、A、E、F。'),
    ('para-00020', '表中的测量值是所给各类波的样本波长。请按从最短到最长的顺序排列。'),
]:
    B[k]['zh'] = '<p id="' + k + '">' + v + '</p>'
save('5-6-5-applying-scientific-notation', d)

# --- 5.6.6 ---
d = load('5-6-6-interpreting-negative-exponents-and-scientific-notation')
B = setup(d, '5-6-6-interpreting-negative-exponents-and-scientific-notation')
m = math_parts(B['para-00001']['en'])
assert len(m) == 2, len(m)
B['para-00001']['zh'] = ('<p id="para-00001">方程 ' + m[0] + ' 表示一个大型湖泊中某种入侵鱼类的种群数量，其中 ' +
    m[1] + ' 表示自 2005 年（首次调查湖中鱼群数量的年份）以来经过的年数。</p>')
save('5-6-6-interpreting-negative-exponents-and-scientific-notation', d)
