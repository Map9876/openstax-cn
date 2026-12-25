# -*- coding: utf-8 -*-
"""D12-047 part C: 5.4.4, 5.4.5, 5.4.6, 5.4.7 + registry/toc sync."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_047_core import *

# --- 5-4-4 ---
d = load('5-4-4-graphing-exponential-expressions')
B = setup(d, '5-4-4-graphing-exponential-expressions')
B['para-00003']['zh'] = rep(B['para-00003']['en'], [
    ('Use the graphing tool or technology outside the course. Refer back to\n        your work in the table in activity 5.4.3: Exponential Change: The Growth Factor, where ',
     '使用绘图工具或课程之外的技术。回顾活动 5.4.3《指数变化：增长因子》中表格的结果，其中 '),
    ('. Use that\n        information and the given coordinate planes to graph the following using the Desmos tool\n        below.',
     '。利用这些信息和给定的坐标平面，借助下面的 Desmos 工具画出下列图象。'),
])
B['para-00004']['zh'] = rep(B['para-00004']['en'], [
    ('Use the equation ', '利用方程 '),
    (' to answer\n        questions 1 – 7', ' 回答问题 1–7'),
])
B['blk-00009']['zh'] = rep(B['blk-00009']['en'], [(' Domain ', ' 定义域 '), (' Range ', ' 值域 '), ('-intercept ', ' 轴截距 '), (' None ', ' 无 '), ('asymptote', '渐近线'), ('none', '无'), (' contains ', ' 经过 '), (' and ', ' 和 ')])
B['para-00035']['zh'] = '绘制任何函数的图象时，通常先从表格入手会很有帮助。表格至少应包含 3 到 5 项。信息越多，越容易勾勒出图象。下面的信息是通用性质，适用于大多数指数增长函数的图象。'
B['para-00036']['zh'] = '利用这些信息可以作出图象，并用光滑曲线连接各点。'
B['para-00038']['zh'] = '列出数值表后，把各点描在坐标平面上，记住指数函数的图象更像一条光滑曲线。有些点可能落在你所画的坐标系之外，但它们有助于“想象”图象如何延伸出坐标平面。'
B['para-00039']['zh'] = rep(B['para-00039']['en'], [
    ('An asymptote is a line or curve that a function approaches but does\n          not intersect or touch. In other words, as the input values of a function approach a\n          certain value or tend towards infinity or negative infinity, the function values get\n          arbitrarily close to the asymptote without actually crossing it. Asymptotes can provide\n          valuable information about the behavior of a function and can help in understanding its\n          limits and range.',
     '渐近线是函数无限接近但不相交、不接触的直线或曲线。换句话说，当函数的输入值趋近某个值或趋于无穷大、负无穷大时，函数值可以任意接近渐近线，却实际上不会穿过它。渐近线能提供有关函数性态的重要信息，有助于理解函数的极限和值域。'),
])
B['para-00040']['zh'] = rep(B['para-00040']['en'], [
    ('Since equation ', '由于方程 '),
    (' represents an exponential function, we determine the asymptote of this function by\n          considering the behavior of the function as ',
     ' 表示指数函数，我们通过考察当 '),
    (' approaches positive or negative\n          infinity.', ' 趋于正无穷或负无穷时函数的性态，来确定该函数的渐近线。'),
])
B['para-00041']['zh'] = rep(B['para-00041']['en'], [
    ('As ', '当 '),
    (' approaches positive infinity,\n          the values of ', ' 趋于正无穷时，'),
    (' will\n          grow exponentially larger. There is no upper bound, and the function increases without\n          bound as ', ' 的值将按指数规律无限增大。没有上界，随着 '),
    (' increases. Therefore, there is\n          no horizontal asymptote in the positive direction.', ' 增大，函数无界增长。因此，在正方向上没有水平渐近线。'),
])
B['para-00042']['zh'] = rep(B['para-00042']['en'], [
    ('Similarly, as ', '类似地，当 '),
    (' approaches negative infinity,\n          the values of ', ' 趋于负无穷时，'),
    (' will\n          become very small but never reach zero. In this case, there is also no horizontal\n          asymptote in the negative direction.',
     ' 的值会变得非常小，但永远不会等于零。此时，在负方向上也没有水平渐近线。'),
])
m43 = math_parts(B['para-00043']['en'])
assert len(m43) == 2, len(m43)
B['para-00043']['zh'] = ('<p id="para-00043">因此，函数 ' + m43[0]
    + ' 在两个方向上都没有水平渐近线。随着 ' + m43[1]
    + ' 增大或减小，图象将持续上升、延伸出坐标平面，永无止境。</p>')
B['blk-00011']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">绘制指数函数的图象</span></h4>'
save('5-4-4-graphing-exponential-expressions', d)

# --- 5-4-5 ---
d = load('5-4-5-interpret-the-growth-factor-of-the-equation')
B = setup(d, '5-4-5-interpret-the-growth-factor-of-the-equation')
save('5-4-5-interpret-the-growth-factor-of-the-equation', d)

# --- 5-4-6 ---
d = load('5-4-6-practice')
B = setup(d, '5-4-6-practice')
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('<strong>Select three </strong>', '<strong>选出三个</strong>'),
    ('expressions that are equivalent to ', '与 '),
    ('.', ' 等价的表达式。'),
])
B['blk-00009']['zh'] = rep(B['blk-00009']['en'], [
    ('Choose an equation that relates ', '选择一个方程，把 '),
    (', the value of the bond, to ', '（债券价值）与 '),
    (', the number of decades since the bond was bought.', '（自购买债券以来经过的十年数）联系起来。'),
])
B['blk-00015']['zh'] = rep(B['blk-00015']['en'], [
    ('Use the following information to answer questions 11 and 12.', '利用以下信息回答问题 11 和 12。'),
    ('Bank Account A starts with $5,000 and grows by $1,000 each week. ', '银行账户 A 以 5,000 美元起存，每周增加 1,000 美元。'),
    ('Bank Account B starts with $1 and doubles each week', '银行账户 B 以 1 美元起存，每周翻一番'),
    ('Which account has more money after one week?', '一周后哪个账户的钱更多？'),
])
B['blk-00017']['zh'] = rep(B['blk-00017']['en'], [
    ('Bank Account A', '银行账户 A'),
    ('Bank Account B', '银行账户 B'),
])
save('5-4-6-practice', d)

# --- 5-4-7 ---
d = load('5-4-7-lesson-summary')
B = setup(d, '5-4-7-lesson-summary')
B['para-00003']['zh'] = '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>'
B['list-00001']['zh'] = '''<ul id="list-00001">
        <li>解释表示指数增长的方程与图象之间的联系。</li>
        <li>写出并解释表示指数增长的方程。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.4.1: Exponent Rules', '5.4.1：指数法则'),
    ('In this activity, you reviewed the basic properties of simplifying exponents and practiced their use.',
     '本活动中，你复习了化简指数式的基本性质，并练习了这些性质的运用。'),
    ('5.4.2: Zero Exponent Rule', '5.4.2：零指数法则'),
    ('In this activity, you focused on zero as an exponent. You looked at patterns in exponents to determine the value of zero as an exponent and applied the basic rules of exponents with zero.',
     '本活动中，你重点研究了零作为指数的情况：通过观察指数中的规律确定零次幂的值，并运用含零指数的基本指数法则。'),
    ('5.4.2: Self Check', '5.4.2：自我检测'),
    ('5.4.2: Additional Resources', '5.4.2：补充资源'),
    ('5.4.3: Exponential Change: The Growth Factor', '5.4.3：指数变化：增长因子'),
    ('In this activity, you learned to continue the exponential growth tables to the equations of the form ',
     '本活动中，你学会了把指数增长表推广为 '),
    ('.', ' 形式的方程。'),
    ('5.4.3: Self Check', '5.4.3：自我检测'),
    ('5.4.3: Additional Resources', '5.4.3：补充资源'),
    ('5.4.4: Graphing Exponential Expressions', '5.4.4：绘制指数表达式的图象'),
    ('In this activity, you continued working with the multiple representations of exponential functions. During this activity, you expanded upon the table that was created in 5.4.3 and represented it in a graph.',
     '本活动中，你继续研究指数函数的多种表示：在 5.4.3 所建表格的基础上加以扩展，并用图象表示出来。'),
    ('5.4.4: Self Check', '5.4.4：自我检测'),
    ('5.4.4: Additional Resources', '5.4.4：补充资源'),
    ('5.4.5: Interpret the Growth Factor of the Equation', '5.4.5：解释方程中的增长因子'),
    ('In this activity, you analyzed all of the parts of an exponential equation and what they meant in the context of a problem.',
     '本活动中，你分析了指数方程的各个部分以及它们在问题情境中的含义。'),
])
B['list-00008']['zh'] = '<ul id="list-00008">\n        <li>5.4.6：练习</li></ul>'
save('5-4-7-lesson-summary', d)

sync_counts()
