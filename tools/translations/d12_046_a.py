# -*- coding: utf-8 -*-
"""D12-046 part A: 5.1.7, 5.2.0, 5.2.1, 5.2.2, 5.2.3."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_046_core import *

# --- 5-1-7-lesson-summary ---
d = load('5-1-7-lesson-summary')
B = setup(d, '5-1-7-lesson-summary')
B['list-00001']['zh'] = '''<ul id="list-00001">
        <li>运用指数的各种性质化简表达式。</li>
        <li>化简含零指数的表达式。</li>
        <li>利用负指数的定义化简表达式。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.1.1: Understanding Exponents', '5.1.1：理解指数'),
    ('In this activity, you reviewed the concept of exponents. You converted exponential expressions into repeated multiplication expressions.',
     '本活动中，你复习了指数的概念，把指数式改写为重复乘法表达式。'),
    ('5.1.2: Using Product and Quotient Properties for Exponents', '5.1.2：运用指数的乘法与除法性质'),
    ('In this activity, you learned how to use the Product Property for Exponents to rewrite multiplication problems involving exponential terms with the same base. To simplify, the exponential terms are added and the same base is kept. You also learned how to use the Quotient Property for Exponents to rewrite division problems involving exponential terms with the same base. To simplify those, the exponential terms are subtracted and the same base is kept.',
     '本活动中，你学习了如何运用指数乘法性质改写同底数幂相乘的问题：化简时指数相加、底数不变。你还学习了如何运用指数除法性质改写同底数幂相除的问题：化简时指数相减、底数不变。'),
    ('5.1.2: Self Check', '5.1.2：自我检测'),
    ('5.1.2: Addition Resources', '5.1.2：补充资源'),
    ('5.1.3: Using Zero Exponent Property and Negative Exponents', '5.1.3：运用零指数性质与负指数'),
    ('In this activity, you used the Zero Exponent Property to simplify any non-zero number raised to the zero power. The solution is always 1. You also learned how to use the definition of a negative exponent to simplify exponential expressions. To simplify an expression with a negative exponent, the reciprocal of the base is used and the sign of the exponent is flipped.',
     '本活动中，你运用零指数性质化简任意非零数的零次幂，结果总为 1。你还学习了如何利用负指数的定义化简指数式：取底数的倒数，并改变指数的符号。'),
    ('5.1.3: Self Check', '5.1.3：自我检测'),
    ('5.1.3: Addition Resources', '5.1.3：补充资源'),
    ('5.1.4: Using Power Properties for Exponents', '5.1.4：运用指数的幂性质'),
    ('In this activity, you learned various power properties for exponents. The Quotient to a Negative Power Property is used to simplify values being divided while all raised to a negative exponent. You learned that the Power Property for Exponents is used when an exponential expression is raised to another power. The Product to a Power Property for Exponents states that when you raise products to a power, all factors being multiplied are raised to that power. Finally, you learned the Quotient to a Power Property for Exponents. This is used to simplify a division expression that is raised to a power.',
     '本活动中，你学习了指数的各种幂性质：商的负整数次幂性质用于化简整体带负指数的除法式；幂的乘方性质用于一个幂再乘方的情况；积的乘方性质指出乘积乘方时每个因数都要乘方；最后你还学习了商的乘方性质，用于化简整体乘方的除法式。'),
    ('5.1.4: Self Check', '5.1.4：自我检测'),
    ('5.1.4: Addition Resources', '5.1.4：补充资源'),
    ('5.1.5: Simplifying Exponents', '5.1.5：化简指数式'),
    ('In this activity, you simplified expressions using all the properties you practiced in the lesson. You also reviewed each of the properties you learned.',
     '本活动中，你综合运用本课练习过的所有性质化简表达式，并复习了所学的每条性质。'),
])
B['list-00008']['zh'] = '<ul id="list-00008">\n        <li>5.1.6：练习</li></ul>'
save('5-1-7-lesson-summary', d)

# --- 5-2-0-lesson-overview ---
d = load('5-2-0-lesson-overview')
B = setup(d, '5-2-0-lesson-overview')
B['list-00001']['zh'] = '''<ul id="list-00001">
  <li>化简根指数为偶数和奇数的根式表达式。</li>
  <li>把含有理指数的表达式改写为根式。</li>
  <li>运用指数性质处理有理指数。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.2.1: Perfect Squares Revisited', '5.2.1：回顾完全平方数'),
    ('5.2.2: The ', '5.2.2：'),
    (' Root', ' 次方根'),
    ('5.2.2: Self Check', '5.2.2：自我检测'),
    ('5.2.2: Additional Resources', '5.2.2：补充资源'),
    ('5.2.3: Radicals and Rational Exponents', '5.2.3：根式与有理指数'),
    ('5.2.3: Self Check', '5.2.3：自我检测'),
    ('5.2.3: Additional Resources', '5.2.3：补充资源'),
    ('5.2.4: Properties of Exponents with Rationals', '5.2.4：有理指数的指数性质'),
])
B['list-00005']['zh'] = '<ul id="list-00005">\n  <li>5.2.5：练习</li>\n  <li>5.2.6：课程小结</li></ul>'
save('5-2-0-lesson-overview', d)

# --- 5-2-1-perfect-squares-revisited ---
d = load('5-2-1-perfect-squares-revisited')
B = setup(d, '5-2-1-perfect-squares-revisited')
B['para-00015']['zh'] = rep(B['para-00015']['en'], [
    ('Talk to a partner. What do you think the answer to ', '与同伴讨论。你认为 '),
    (' would be?', ' 的答案是多少？'),
])
save('5-2-1-perfect-squares-revisited', d)

# --- 5-2-2-the-nth-root ---
d = load('5-2-2-the-nth-root')
B = setup(d, '5-2-2-the-nth-root')
B['para-00002']['zh'] = rep(B['para-00002']['en'], [
    ('<span class="custom-question-number">1. </span>', '<span class="custom-question-number">1. </span>'),
    ('Complete the table when ', '在纸上完成 '),
    (' on your paper and check\n            your answers.', ' 时的表格，并核对答案。'),
])
M12 = {
 'The': 'n 次方根又称根式，记作',
 'root, or radical, is written': '。若',
 '. If': '，则',
 ', then': ' 是',
 'is an': ' 的一个',
 'root of': ' 次方根。',
 '. The': '。其中的',
 'is called the': ' 称为根式的',
 'index': '根指数',
 'of the radical. Just like': '。正如',
 'is called the\n        square root,': ' 称为平方根，',
 'is the cubed\n        root,': ' 称为立方根，',
 'is the fourth\n        root, and so on. The number inside the radical is called the': ' 称为四次方根，依此类推。根号内的数称为',
 'radicand': '被开方数',
 '.': '。',
}
parts = re.split(r'(<[^>]+>)', B['para-00012']['en'])
for i in range(0, len(parts), 2):
    k = parts[i].strip()
    if k in M12:
        lead = ' ' if parts[i][:1].isspace() else ''
        trail = ' ' if parts[i][-1:].isspace() else ''
        parts[i] = lead + M12[k] + trail
parts[2] = ' '
zh12 = ''.join(parts)
# place the lead-in before the first math (n^th) and fix math ordering
first_math = re.search(r'<span class="os-math-in-para">', zh12).start()
zh12 = zh12[:first_math].replace(' ', '') + 'n 次方根又称根式，记作 ' + zh12[first_math:]
# "若 [math] 则 [math] 是 [math] 的一个 [math] 次方根" -> reorder to "若 b^n=a，则 b 是 a 的一个 n 次方根"
maths = re.findall(r'<span class="os-math-in-para">.*?</span>', zh12, re.S)
assert len(maths) == 10, len(maths)
nth = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', maths[0])).strip()
nth_zh = 'n'
zh12 = ('n 次方根又称根式，记作 ' + maths[1]
        + '。若 ' + maths[2] + '，则 ' + maths[3] + ' 是 ' + maths[5]
        + ' 的一个 n 次方根（其中 ' + maths[6]
        + ' 称为根指数）。正如 ' + maths[7] + ' 称为平方根，'
        + maths[8] + ' 称为立方根，' + maths[9] + ' 称为四次方根，依此类推。'
        + '根号内的数称为 <span data-type="term" class="glossary-tooltip" id="term-00005" group-by="r">被开方数</span>。')
B['para-00012']['zh'] = zh12
B['para-00013']['zh'] = rep(B['para-00013']['en'], [
    ('Using what you did with the powers in number 1, complete the table\n            to find the roots of each.',
     '利用第 1 题中关于幂的结果，完成表格，求出各自的方根。'),
])
B['blk-00005']['zh'] = rep(B['blk-00005']['en'], [('Simplify ', '化简 ')])
B['para-00019']['zh'] = ('化简 <span data-type="term" class="glossary-tooltip" id="term-00001" group-by="r">根式</span>时，'
    '想一想哪个数作为因数连乘 <span data-type="term" class="glossary-tooltip" id="term-00002" group-by="i">根指数</span>'
    '所指示的次数，正好得到根号内的数。')
B['para-00020']['zh'] = '在上例中，'
B['para-00022']['zh'] = rep(B['para-00022']['en'], [
    ('Remember, when the index is odd, the root is allowed to be negative.\n          When the index is even, the root cannot be negative.',
     '记住：根指数为奇数时，方根可以是负数；根指数为偶数时，方根不能为负数。'),
])
save('5-2-2-the-nth-root', d)

# --- 5-2-3-radicals-and-rational-exponents ---
d = load('5-2-3-radicals-and-rational-exponents')
B = setup(d, '5-2-3-radicals-and-rational-exponents')
B['para-00001']['zh'] = '若 ' + re.search(r'(<span class="os-math-in-para">.*?</span>)', B['para-00001']['en'], re.S).group(1) + ' 是实数且 ' + re.findall(r'(<span class="os-math-in-para">.*?</span>)', B['para-00001']['en'], re.S)[1] + '，则 ' + re.findall(r'(<span class="os-math-in-para">.*?</span>)', B['para-00001']['en'], re.S)[2] + '。'
B['para-00002']['zh'] = '因此，根式可以改写为有理指数形式。'
B['para-00003']['zh'] = '与同伴合作，在纸上把每个根式写成含理指数的项，然后与同伴交流。'
B['para-00016']['zh'] = '现在与同伴合作，把每个项改写为等价的根式。'
B['blk-00005']['zh'] = '<h4 data-type="title">视频：学习有理指数</h4>'
B['para-00029']['zh'] = '观看下面的视频，进一步了解有理指数。'
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Rewrite ', '把 '),
    (' as a term with a rational exponent.', ' 改写为含有理指数的项。'),
])
B['para-00033']['zh'] = '把根式写成含有理指数的项时，根号内幂的指数成为分数指数的分子，根指数成为分母。'
B['para-00034']['zh'] = '在上例中，2 是幂指数，成为分数的分子；5 是根指数，成为分数的分母。'
B['para-00035']['zh'] = '<p id="para-00035"><strong>步骤 1</strong> - 确定根指数。</p>'
B['para-00036']['zh'] = '<p id="para-00036"><strong>步骤 2</strong> - 确定指数（根号内的幂次）。</p>'
B['para-00037']['zh'] = '<p id="para-00037"><strong>步骤 3</strong> - 把幂写在根指数之上，化为有理指数。</p>'
B['para-00038']['zh'] = '我们来化简一个含变量的有理指数式。'
B['para-00041']['zh'] = '<p id="para-00041"><strong>步骤 1</strong> - 确定根指数。</p>'
B['para-00042']['zh'] = '<p id="para-00042"><strong>步骤 2</strong> - 确定指数（根号内的幂次）。</p>'
B['para-00043']['zh'] = '<p id="para-00043"><strong>步骤 3</strong> - 把幂写在根指数之上，化为有理指数。</p>'
B['para-00044']['zh'] = rep(B['para-00044']['en'], [
    ('Write ', '把 '),
    ('          as a term with a rational exponent.', ' 改写为含有理指数的项。'),
])
B['para-00051']['zh'] = rep(B['para-00051']['en'], [
    ('Write ', '把 '),
    ('          as a term with a rational exponent.', ' 改写为含有理指数的项。'),
])
save('5-2-3-radicals-and-rational-exponents', d)
