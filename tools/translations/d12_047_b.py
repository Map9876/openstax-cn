# -*- coding: utf-8 -*-
"""D12-047 part B: 5.4.0, 5.4.1, 5.4.2, 5.4.3."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_047_core import *

# --- 5-4-0 ---
d = load('5-4-0-lesson-overview')
B = setup(d, '5-4-0-lesson-overview')
B['list-00001']['zh'] = '''<ul id="list-00001">
  <li>解释表示指数增长的方程与图象之间的联系。</li>
  <li>写出并解释表示指数增长的方程。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.4.1: Exponent Rules', '5.4.1：指数法则'),
    ('5.4.2: Zero Exponent Rule', '5.4.2：零指数法则'),
    ('5.4.2: Self Check', '5.4.2：自我检测'),
    ('5.4.2: Additional Resources', '5.4.2：补充资源'),
    ('5.4.3: Exponential Change: The Growth Factor', '5.4.3：指数变化：增长因子'),
    ('5.4.3: Self Check', '5.4.3：自我检测'),
    ('5.4.3: Additional Resources', '5.4.3：补充资源'),
    ('5.4.4: Graphing Exponential Expressions', '5.4.4：绘制指数表达式的图象'),
    ('5.4.4: Self Check', '5.4.4：自我检测'),
    ('5.4.4: Additional Resources', '5.4.4：补充资源'),
    ('5.4.5: Interpret the Growth Factor of the Equation', '5.4.5：解释方程中的增长因子'),
])
B['list-00006']['zh'] = '<ul id="list-00006">\n        <li>5.4.6：练习</li>\n        <li>5.4.7：课程小结</li></ul>'
save('5-4-0-lesson-overview', d)

# --- 5-4-1 ---
d = load('5-4-1-exponent-rules')
B = setup(d, '5-4-1-exponent-rules')
save('5-4-1-exponent-rules', d)

# --- 5-4-2 ---
d = load('5-4-2-zero-exponent-rule')
B = setup(d, '5-4-2-zero-exponent-rule')
m = math_parts(B['para-00031']['en'])
assert len(m) == 4
B['para-00031']['zh'] = '为什么 ' + m[0] + ' 与 ' + m[1] + ' 都等于 1，而 ' + m[2] + ' 与 ' + m[3] + ' 不相同？'
B['para-00032']['zh'] = '<p id="para-00032">回答这个问题有助于我们理解<span data-type="term" class="glossary-tooltip" id="term-00001" group-by="z">零指数法则</span>。</p>'
B['para-00033']['zh'] = rep(B['para-00033']['en'], [
    ('Exponents in general represent repeated multiplication, much like\n          multiplication represents repeated addition. Let’s use that understanding to evaluate ',
     '一般地，指数表示重复乘法，正如乘法表示重复加法。利用这一理解来计算 '),
    (' and ', ' 和 '),
    (':', '：'),
])
B['para-00036']['zh'] = rep(B['para-00036']['en'], [
    ('8 and 125 are obviously very different, but the method to get to each\n          answer was the same. If we rewrite it as a table, we can work backward to understand how ',
     '8 和 125 显然大不相同，但得到各自结果的方法是一样的。若把它改写成表格，就可以倒推理解为什么 '),
    (' and ', ' 和 '),
    (' are\n          both 1.', ' 都等于 1。'),
])
B['para-00037']['zh'] = rep(B['para-00037']['en'], [
    ('Using ', '利用 '),
    (' and\n          filling in the parts we have found results in Table 1:', ' 并填入已求出的部分，得到表 1：'),
])
B['para-00038']['zh'] = rep(B['para-00038']['en'], [
    ('Repeating that process for ', '对 '),
    (' results in Table 2:', ' 重复这一过程，得到表 2：'),
])
B['para-00041']['zh'] = rep(B['para-00041']['en'], [
    ('After you have worked backward in each table, you will see that ', '在两张表中分别倒推之后，你会发现 '),
    (' both\n          equal 1. When 1 is the exponent, your answer is the same as the common ratio, so when you\n          divide by the common ratio, you end up with 1 as your answer every time. This is an\n          important rule that can save a lot of time.',
     ' 都等于 1。当指数为 1 时，结果等于常数比，所以除以常数比时每次都会得到 1。这是一条能节省大量时间的重要法则。'),
])
B['blk-00009']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">零作为指数</span></h4>'
save('5-4-2-zero-exponent-rule', d)

# --- 5-4-3 ---
d = load('5-4-3-exponential-change-the-growth-factor')
B = setup(d, '5-4-3-exponential-change-the-growth-factor')
B['blk-00005']['zh'] = rep(B['blk-00005']['en'], [
    ('The population of a city is 100,000. It doubles each decade. Write an equation ',
     '一座城市的人口为 100,000，每十年翻一番。写出一个方程 '),
    (' that relates the population to ', '，把人口与 '),
    (', time in decades.', '（以十年为单位的时间）联系起来。'),
])
B['para-00036']['zh'] = rep(B['para-00036']['en'], [
    ('Which equation relates ', '哪个方程把'),
    (', the number of\n              bacteria, to ', '（细菌数量）与 '),
    (', the number of\n              hours?', '（小时数）联系起来？'),
])
en = B['list-00002']['en']
ms = [en[m.start():en.index('</math>', m.start()) + 7] for m in re.finditer('<math', en)]
assert len(ms) == 3, len(ms)
B['list-00002']['zh'] = ('<ul id="list-00002">\n            <li>' + ms[0]
    + ' 是函数的初始值或起始值。</li>\n            <li>' + ms[1]
    + ' 是每单位 ' + ms[2] + ' 的增长因子或增长乘数。</li></ul>')
B['para-00059']['zh'] = rep(B['para-00059']['en'], [
    ('The initial or starting value of the function is 4, because that is\n          when the value of ', '函数的初始值为 4，因为此时 '),
    (' is 0.', ' 的值为 0。'),
])
B['para-00060']['zh'] = rep(B['para-00060']['en'], [
    ('The constant ratio, ', '常数比 '),
    (', would be 3, since every value\n          in the table is 3 times the previous term.', ' 为 3，因为表中每一项都是前一项的 3 倍。'),
])
save('5-4-3-exponential-change-the-growth-factor', d)
