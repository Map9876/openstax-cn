# -*- coding: utf-8 -*-
"""D12-054 part B: 5.15.2, 5.15.3, 5.15.4, 5.15.5"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d12_054_core import *

# ---------- 5.15.2 ----------
s = '5-15-2-linear-function-constant-rate-of-change'
d = load(s); B = setup(d, s)
m = math_parts(B['para-00001']['en'])
assert len(m) == 2, len(m)
B['para-00001']['zh'] = ('<p id="para-00001">下图是 ' + m[0] + ' 的图象，其中 ' + m[1]
                         + '。</p>')

para27 = ('<p id="para-00027">对于下表中的函数 ' + '{{0}}' + '，假设它在所有实数上都有定义。'
          '请在最后一列计算 ' + '{{1}}' + '。（此处的符号 ' + '{{2}}' + ' 表示“变化量”。）'
          '你注意到 ' + '{{3}}' + ' 有什么规律？这个函数可能是一次函数还是指数函数？'
          '请写出一个一次函数或指数函数的公式，使其产生与表中相同的输入—输出对。</p>')
mm = math_parts(B['para-00027']['en'])
assert len(mm) == 4, len(mm)
for i in range(4): para27 = para27.replace('{{%d}}' % i, mm[i])
B['para-00027']['zh'] = para27

mm = math_parts(B['para-00028']['en'])
assert len(mm) == 7, len(mm)
B['para-00028']['zh'] = (
    '<p id="para-00028">对每一行，你都用后一项减去前一项的 ' + mm[0] + ' 值。'
    '第一行是 ' + mm[1] + '，接着是 ' + mm[2] + '，然后是 ' + mm[3] + '，再是 ' + mm[4] + '。'
    '回想一下关于一次函数的斜率或变化率的课程：分子始终是 ' + mm[5]
    + '（即输出）的变化量，这与 ' + mm[6] + ' 的变化量相同。'
    '注意到相邻各项的变化量都相同，都是 4。这说明变化率恒定，因此该函数是一次函数。</p>')

mm = math_parts(B['para-00029']['en'])
assert len(mm) == 6, len(mm)
B['para-00029']['zh'] = (
    '<p id="para-00029">由于该函数是一次函数，其方程具有 ' + mm[0] + ' 的形式。'
    '变化率为 4。初始值就是 ' + mm[1] + ' 轴截距，即 ' + mm[2] + ' 处的值。'
    '在本表中，' + mm[3] + ' 比表中所列首项小 4，因此 ' + mm[4] + '。'
    '该表对应的一次函数方程为 ' + mm[5] + '。</p>')

B['para-00030']['zh'] = ('<p id="para-00030">对于所给图象，假设函数在全体实数上有定义。'
                         '变化率是多少？请写出定义该函数的方程。</p>')
assert save(s, d)

# ---------- 5.15.3 ----------
s = '5-15-3-growth-rate-of-an-exponential-function'
d = load(s); B = setup(d, s)
m = math_parts(B['para-00001']['en'])
assert len(m) == 2, len(m)
B['para-00001']['zh'] = ('<p id="para-00001">下表给出了指数函数 ' + m[0] + ' 的部分输入值与输出值。'
                         '方程 ' + m[1] + ' 定义了该函数。</p>')
B['para-00046']['zh'] = ('<p id="para-00046">观看下面的视频，进一步了解如何分析指数函数的表格：</p>')

mm = math_parts(B['para-00061']['en'])
assert len(mm) == 4, len(mm)
B['para-00061']['zh'] = (
    '<p id="para-00061">对于下表中的函数 ' + mm[0] + '，假设它在所有实数上都有定义。'
    '请在最后一列计算 ' + mm[1] + '。（此处的符号 ' + mm[2] + ' 表示“变化量”。）'
    '你注意到 ' + mm[3] + ' 有什么规律？这个函数可能是一次函数还是指数函数？'
    '请写出一个一次函数或指数函数的公式，使其产生与表中相同的输入—输出对。</p>')

mm = math_parts(B['para-00062']['en'])
assert len(mm) == 5, len(mm)
B['para-00062']['zh'] = (
    '<p id="para-00062">对每一行，你都用后一项减去前一项的 ' + mm[0] + ' 值。'
    '第一行是 ' + mm[1] + '，接着是 ' + mm[2] + '，然后是 ' + mm[3] + '，再是 ' + mm[4] + '。'
    '由于变化率不一致，它不是一次函数。指数函数具有增长因子，即各项反复乘上的同一个倍数。'
    '如果用相邻项相除，你会发现增长率是 3。注意，相邻项之间的变化量也按 3 倍增长。</p>')

mm = math_parts(B['para-00063']['en'])
assert len(mm) == 5, len(mm)
B['para-00063']['zh'] = (
    '<p id="para-00063">由于该函数是指数函数，其方程具有 ' + mm[0] + ' 的形式。'
    '增长率为 3。初始值就是 ' + mm[1] + ' 轴截距，即 ' + mm[2] + ' 处的值。'
    '表中已给出 ' + mm[3] + '，所以初始值为 2。'
    '该表对应的方程为 ' + mm[4] + '。</p>')

B['para-00064']['zh'] = ('<p id="para-00064">对于所给图象，假设函数在全体实数上有定义。'
                         '变化率是多少？请写出定义该函数的方程。</p>')
assert save(s, d)

# ---------- 5.15.4 ----------
s = '5-15-4-comparing-linear-and-exponential-growth'
d = load(s); B = setup(d, s)
m = math_parts(B['para-00009']['en'])
assert len(m) == 2, len(m)
B['para-00009']['zh'] = (re.sub(r'(<p id="para-00009"[^>]*>)([\s\S]*?)(</p>)',
    lambda x: x.group(1) + '指数函数 ' + m[0] + ' 由 ' + m[1] + ' 定义。' + x.group(3),
    B['para-00009']['en']))
m = math_parts(B['para-00010']['en'])
assert len(m) == 2, len(m)
B['para-00010']['zh'] = ('<p id="para-00010">a. 证明 ' + m[0] + ' 与 ' + m[1]
                         + ' 的商为 4。</p>')
B['para-00017']['zh'] = ('<p id="para-00017">指数模型可以帮助你理解投资的力量。由于利率为 10%，'
                         '这位投资者在两年内用 1000 美元的初始投资赚了 210 美元。</p>')
assert save(s, d)

