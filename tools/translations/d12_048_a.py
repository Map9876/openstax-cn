# -*- coding: utf-8 -*-
"""5.5.0 - 5.5.4"""
import sys
sys.path.insert(0, 'tools/translations')
from d12_048_core import *

# --- 5.5.0 ---
d = load('5-5-0-lesson-overview')
B = setup(d, '5-5-0-lesson-overview')
B['para-00001']['zh'] = '<p id="para-00001">本课中，你将进一步学习增长因子。在了解指数衰减的同时，继续练习写方程和解释图象。</p>'
B['para-00002']['zh'] = '<p id="para-00002">学完本课后，你将能够：</p>'
m = math_parts(B['list-00001']['en'])
assert len(m) == 3, len(m)
B['list-00001']['zh'] = ('<ul id="list-00001">\n'
  '  <li>只用乘法表示“把一个量减少它自身的某个分数”。</li>\n'
  '  <li>写出表示按指数衰减的量的表达式或方程。</li>\n'
  '  <li>理解“指数增长”和“指数衰减”的含义。</li>\n'
  '  <li>解释写成 ' + m[2] + ' 形式的指数衰减方程中 ' + m[0] + ' 与 ' + m[1] + ' 的含义。</li>\n'
  '  <li>从图象中求出增长因子，并写出表示指数衰减的方程。</li>\n'
  '  <li>画出表示增长因子介于 0 与 1 之间的量的变化方程的图象。</li></ul>')
B['para-00003']['zh'] = '<p id="para-00003">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
B['para-00004']['zh'] = '<p id="para-00004">之后，你将<strong>练习与复习</strong>。</p>'
save('5-5-0-lesson-overview', d)

# --- 5.5.1 ---
d = load('5-5-1-identifying-linear-and-exponential-quantities')
B = setup(d, '5-5-1-identifying-linear-and-exponential-quantities')
B['para-00001']['zh'] = '<p id="para-00001">利用你发现的规律完成表格。写出推理过程，并在纸上完成作答。</p>'
# tables are numeric; keep markup intact
save('5-5-1-identifying-linear-and-exponential-quantities', d)

# --- 5.5.2 ---
d = load('5-5-2-exponential-decay')
B = setup(d, '5-5-2-exponential-decay')
m = math_parts(B['para-00001']['en'])
assert len(m) == 2, len(m)
B['para-00001']['zh'] = ('<p id="para-00001">一辆新车购买后，每年都会损失其价值的 ' + m[0] +
    '。换一种说法，这辆车每年保留其价值的 ' + m[1] + '。假设一辆新车的价值为 18,000 美元。</p>')
m = math_parts(B['para-00008']['en'])
assert len(m) == 2, len(m)
B['para-00008']['zh'] = ('<p id="para-00008" class="custom-question-container"><span class="custom-question-number">3. </span>'
    '写出一个方程，把汽车价值（单位：美元）' + m[0] + '与年数 ' + m[1] + ' 联系起来。</p>')
B['para-00026']['zh'] = '<p id="para-00026">四月初，一个蚁群的种群数量为 5,000 只。</p>'
ms = math_parts(B['list-00001']['en'])
assert len(ms) == 5, len(ms)
B['list-00001']['zh'] = ('<ol id="list-00001" class="os-raise-noindent">\n'
  '          <li>四月期间，蚁群减少了 ' + ms[0] + '。写出表示四月底蚂蚁数量的表达式。</li>\n'
  '          <li>五月期间，蚁群又减少了自身规模的 ' + ms[1] + '。写出表示五月底蚂蚁数量的表达式。</li>\n'
  '          <li>蚁群每月继续减少自身规模的 ' + ms[2] + '。写出表示 6 个月后蚂蚁数量的表达式。</li>\n'
  '          <li>写出表示 ' + ms[4] + ' 个月后蚂蚁数量 ' + ms[3] + ' 的方程。</li></ol>')
ms = math_parts(B['para-00027']['en'])
assert len(ms) == 3, len(ms)
B['para-00027']['zh'] = ('<p id="para-00027">分析指数衰减时，若已知减少的分数或百分比，要记住：用 1 减去该分数或百分比得到增长因子。'
    '对于这个蚁群，由于每月减少 ' + ms[0] + '，这意味着增长因子是 ' + ms[1] + ' 或 ' + ms[2] + '。</p>')
B['para-00028']['zh'] = '<p id="para-00028">第 1 部分要求写出表示四月底蚂蚁数量的表达式。有几种写法：</p>'
B['para-00029']['zh'] = '<p id="para-00029">每一行都是对上一行的化简。第 2 部分还有几种写法。</p>'
m = math_parts(B['para-00030']['en'])
assert len(m) == 1, len(m)
B['para-00030']['zh'] = ('<p id="para-00030">第 2 部分要求求出四月总数的 ' + m[0] + '。可以用下列几个表达式表示：</p>')
ms = math_parts(B['para-00031']['en'])
assert len(ms) == 3, len(ms)
B['para-00031']['zh'] = ('<p id="para-00031">基本上，就是把四月的结果再乘以 ' + ms[0] + '，因为增长因子是 ' + ms[1] +
    '。也可以看作把初始值乘以 ' + ms[2] + ' 两次。</p>')
ms = math_parts(B['para-00032']['en'])
assert len(ms) == 3, len(ms)
B['para-00032']['zh'] = ('<p id="para-00032">第 3 部分要求把这个规律推广到初始种群测量后的第 6 个月。第 ' + ms[0] +
    ' 个月时，已把初始值乘以增长因子两次，因此本情境中需要把初始值乘以增长因子 6 次，即取 6 次方。'
    '可能的答案为 ' + ms[1] + ' 或 ' + ms[2] + '，这意味着 6 个月后种群数量约为 1,311 只。</p>')
ms = math_parts(B['para-00033']['en'])
assert len(ms) == 4, len(ms)
B['para-00033']['zh'] = ('<p id="para-00033">第 4 部分要求写出表示这一情境的一般方程。利用第 3 部分的规律可以看出，它可以写成指数形式 ' +
    ms[0] + '，其中 ' + ms[1] + ' 是初始值，' + ms[2] + ' 是增长因子。按照题目所给变量，方程为 ' + ms[3] + '。</p>')
m = math_parts(B['para-00034']['en'])
assert len(m) == 1, len(m)
B['para-00034']['zh'] = ('<p id="para-00034">医生开了 125 毫克某种治疗药物，其药效每小时减弱 ' + m[0] + '。</p>')
B['para-00035']['zh'] = '<p id="para-00035">a. 写出表示 1 小时后剩余药量的表达式。</p>'
B['para-00036']['zh'] = '<p id="para-00036">b. 写出表示 3 小时后剩余药量的表达式。</p>'
ms = math_parts(B['para-00037']['en'])
assert len(ms) == 2, len(ms)
B['para-00037']['zh'] = ('<p id="para-00037">c. 写出表示 ' + ms[1] + ' 小时后剩余药量 ' + ms[0] + ' 的方程。</p>')
save('5-5-2-exponential-decay', d)

# --- 5.5.3 ---
d = load('5-5-3-using-graphs-to-represent-exponential-decay')
B = setup(d, '5-5-3-using-graphs-to-represent-exponential-decay')
B['para-00001']['zh'] = '<p id="para-00001">为了控制湖中的藻华，科学家投放了一些处理药剂。</p>'
ms = math_parts(B['para-00002']['en'])
assert len(ms) == 3, len(ms)
B['para-00002']['zh'] = ('<p id="para-00002">处理开始后，藻类覆盖面积（单位：平方码）' + ms[0] + ' 由方程 ' + ms[1] +
    ' 给出。时间 ' + ms[2] + ' 以周为单位。</p>')
ms = math_parts(B['para-00020']['en'])
assert len(ms) == 3, len(ms)
B['para-00020']['zh'] = ('<p id="para-00020">迁徙蝴蝶的种群数量 ' + ms[0] + ' 满足方程 ' + ms[1] +
    '，其中 ' + ms[2] + ' 是它们开始迁徙以来的周数。</p>')
m = math_parts(B['para-00021']['en'])
assert len(m) == 1, len(m)
B['para-00021']['zh'] = ('<p id="para-00021">回答下列问题，以完成表格并绘制图象，展示自开始迁徙起各周迁徙蝴蝶的种群数量 ' + m[0] + '。</p>')
ym = re.search(r'<math display="inline">.*?</math>', B['list-00001']['en'], re.S).group(0)
B['list-00001']['zh'] = ('<ol id="list-00001" class="os-raise-noindent">\n'
  '          <li>它们开始迁徙时的蝴蝶数量。</li>\n'
  '          <li>开始迁徙 1 周后的蝴蝶数量。</li>\n'
  '          <li>开始迁徙 3 周后的蝴蝶数量。</li>\n'
  '          <li>作出最能表示蝴蝶种群数量的图象。</li>\n'
  '          <li>图象的纵截距（即 ' + ym + '-截距）是多少？它关于蝴蝶种群数量告诉你什么？</li>\n'
  '          <li>蝴蝶种群数量何时达到约 50,000？</li>\n'
  '          <li>图象的渐近线是什么？它关于蝴蝶种群随时间的変化告诉你什么？</li></ol>').replace('変化', '变化')
B['para-00022']['zh'] = '<p id="para-00022">得到表示情境的方程后，就可以代入数值，按运算顺序求出表格中的各个值。</p>'
save('5-5-3-using-graphs-to-represent-exponential-decay', d)

# --- 5.5.4 ---
d = load('5-5-4-justifying-exponential-models')
B = setup(d, '5-5-4-justifying-exponential-models')
B['para-00001']['zh'] = '<p id="para-00001">一位糖尿病患者注射了 100 微克胰岛素。图象显示了随时间（单位：分钟）变化，留在他血液中的胰岛素量（单位：微克）。</p>'
B['para-00044']['zh'] = '<p id="para-00044">图象显示了一位患者体内某种化学物质在不同时刻的含量，时间以首次检测以来的小时数计。</p>'
B['para-00045']['zh'] = '<p id="para-00045">患者体内这种化学物质的含量是否可能按指数衰减？说明你如何判断。</p>'
B['para-00047']['zh'] = '<p id="para-00047">图象看起来确实具有指数衰减的形状。要确认患者体内的化学物质是否按指数衰减，可以求出增长因子。由于各项通常都乘以增长因子，可以用相邻两项相除，看看每次的增长因子是否相同。</p>'
ms = math_parts(B['para-00048']['en'])
assert len(ms) == 5, len(ms)
B['para-00048']['zh'] = ('<p id="para-00048">由于 ' + ms[0] + '，增长因子为 ' + ms[1] +
    '。因此它按指数衰减，方程为 ' + ms[2] + '，其中 ' + ms[3] +
    ' 是患者体内化学物质的含量（单位：mg），' + ms[4] + ' 是时间（单位：小时）。</p>')
B['para-00049']['zh'] = ('<p id="para-00049">随着时间推移，患者体内化学物质的含量趋近 0 mg。在图象中可以看到数据点趋近 ' + ms[0] +
    '-轴，即 ' + ms[1] + ' 处。数据点所趋近的直线方程称为渐近线，本例中为 ' + ms[2] + '。</p>')
B['para-00050']['zh'] = '<p id="para-00050">下表表示读过某本书的人数。该表是否表示指数增长？准备好说明你的推理。</p>'
save('5-5-4-justifying-exponential-models', d)
