# -*- coding: utf-8 -*-
"""5.6.3"""
import sys
sys.path.insert(0, 'tools/translations')
from d12_048_core import *

d = load('5-6-3-interpreting-negative-exponents-in-exponential-decay')
B = setup(d, '5-6-3-interpreting-negative-exponents-in-exponential-decay')
B['para-00001']['zh'] = '<p id="para-00001">某人服用了一些药，但不记得服了多少。担心服药过量，她在接下来的几个小时里每小时做一次血液检测。</p>'
B['para-00002']['zh'] = '<p id="para-00002">回答下列问题。</p>'
B['para-00064']['zh'] = '<p id="para-00064">我们来看一道涉及指数衰减方程与负指数的问题。</p>'
B['para-00065']['zh'] = '<p id="para-00065">一位科学家记录了培养皿中细菌种群的数量，数据如下表所示。</p>'
m = math_parts(B['para-00066']['en'])
assert len(m) == 2, len(m)
B['para-00066']['zh'] = ('<p id="para-00066">自首次检测以来经过的天数 ' + m[0] +
    ' 与培养皿中估计存活的细菌数量 ' + m[1] + ' 相对应。</p>')
m = math_parts(B['para-00028']['en'])
assert len(m) == 3, len(m)
B['para-00028']['zh'] = ('<p id="para-00028">1. 衰减因子是多少？也就是说，在 ' + m[1] +
    ' 形式的方程中 ' + m[0] + ' 是多少？首次检测当天（第 0 天）的初始种群 ' + m[2] + ' 是多少？</p>')
m = math_parts(B['para-00037']['en'])
assert len(m) == 3, len(m)
B['para-00037']['zh'] = ('<p id="para-00037">由于第 0 天测得的细菌数为 40,000，故 ' + m[0] +
    '。由于每天之后细菌数量都减半，衰减因子 ' + m[1] + ' 为 ' + m[2] + '。</p>')
m = math_parts(B['para-00041']['en'])
assert len(m) == 1, len(m)
B['para-00041']['zh'] = '<p id="para-00041">表示这一情境的方程为 ' + m[0] + '。</p>'
m = math_parts(B['para-00044']['en'])
assert len(m) == 2, len(m)
B['para-00044']['zh'] = ('<p id="para-00044">2. 在本情境中 ' + m[0] + ' 和 ' + m[1] + ' 分别表示什么？</p>')
m = math_parts(B['para-00048']['en'])
assert len(m) == 3, len(m)
B['para-00048']['zh'] = ('<p id="para-00048">由于首次检测当天定义为 ' + m[0] + '，所以负的天数出现在首次检测之前。' +
    m[1] + ' 表示科学家首次检测前 1 天，' + m[2] + ' 表示首次检测前 3 天。</p>')
B['para-00052']['zh'] = '<p id="para-00052">3. 首次检测前 1 天有多少细菌？</p>'
m = math_parts(B['para-00056']['en'])
assert len(m) == 2, len(m)
B['para-00056']['zh'] = ('<p id="para-00056">把 –1 代入方程 ' + m[1] + ' 中的 ' + m[0] + '。</p>')
for k in ['para-00060','para-00063','para-00074','para-00075','para-00079','para-00080','para-00081','para-00082']:
    B[k]['zh'] = B[k]['en']
B['para-00076']['zh'] = '<p id="para-00076">检测前 1 天，培养皿中有 80,000 个细菌。</p>'
B['para-00077']['zh'] = '<p id="para-00077">4. 假设细菌种群在首次检测前 3 天达到峰值，那么峰值时有多少细菌？</p>'
m = math_parts(B['para-00078']['en'])
assert len(m) == 2, len(m)
B['para-00078']['zh'] = ('<p id="para-00078">把 –3 代入方程 ' + m[1] + ' 中的 ' + m[0] + '。</p>')
B['para-00083']['zh'] = '<p id="para-00083">在检测前 3 天、种群达到峰值时，培养皿中有 320,000 个细菌。</p>'
B['para-00067']['zh'] = '<p id="para-00067">一位投资者自 2016 年起跟踪某项投资的价值，其价值随时间折旧。数据如下表所示。</p>'
ms = math_parts(B['list-00004']['en'])
assert len(ms) == 2, len(ms)
B['list-00004']['zh'] = ('<ol id="list-00004" class="os-raise-noindent">\n'
  '              <li>表示这一情境的方程是什么？</li>\n'
  '              <li>在本情境中 ' + ms[0] + ' 和 ' + ms[1] + ' 分别表示什么？</li>\n'
  '              <li>如果这项投资的价值在 2014 年达到最高，那么它的最高价值是多少？</li></ol>')
save('5-6-3-interpreting-negative-exponents-in-exponential-decay', d)
sync_counts()
