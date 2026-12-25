# -*- coding: utf-8 -*-
"""5.6.2"""
import sys
sys.path.insert(0, 'tools/translations')
from d12_048_core import *

d = load('5-6-2-interpreting-negative-exponents-in-exponential-growth')
B = setup(d, '5-6-2-interpreting-negative-exponents-in-exponential-growth')
B['para-00001']['zh'] = '<p id="para-00001">一位海洋生物学家估计，某处珊瑚结构的体积为 1,200 立方厘米，并且其体积每年翻一番。</p>'
m = math_parts(B['para-00003']['en'])
assert len(m) == 5, len(m)
B['para-00003']['zh'] = ('<p id="para-00003" class="custom-question-container"><span class="custom-question-number">1. </span>'
    '写出 ' + m[0] + ' 形式的方程表示这一关系，其中 ' + m[1] + ' 是自测量珊瑚以来经过的年数，' +
    m[2] + ' 是珊瑚的体积（单位：立方厘米）。（你需要确定本情境中 ' + m[3] + ' 和 ' + m[4] + ' 的数值。）</p>')
m = math_parts(B['para-00089']['en'])
assert len(m) == 2, len(m)
B['para-00089']['zh'] = ('<p id="para-00089" class="custom-question-container"><span class="custom-question-number">2. </span>'
    '求当 ' + m[0] + ' 为 5、1、0、–1 和 –2 时珊瑚的体积。注意，当 ' + m[1] +
    ' 时，表示海洋生物学家做出最初估算的前一年。</p>')
ms = re.findall(r'<math\b[^>]*>.*?</math>', B['blk-00005']['en'], re.S)
assert len(ms) == 3, len(ms)
B['blk-00005']['zh'] = rep(B['blk-00005']['en'], [
    ('Using the equation ', '利用方程 '),
    (', find the value of ' + ms[1] + ' when ' + ms[2] + '.', '，求当 ' + ms[2] + ' 时 ' + ms[1] + ' 的值。'),
])
B['para-00029']['zh'] = '<p id="para-00029">我们来看一道涉及指数增长方程和负指数的问题。</p>'
m = math_parts(B['para-00030']['en'])
assert len(m) == 2, len(m)
B['para-00030']['zh'] = ('<p id="para-00030">一场森林大火已经燃烧了数天。过火面积（单位：英亩）由方程 ' + m[0] +
    ' 给出，其中 ' + m[1] + ' 是自首次测量火场面积以来经过的天数。</p>')
B['para-00031']['zh'] = '<p id="para-00031"> 1. 我们来填写表格。</p>'
m = math_parts(B['para-00032']['en'])
assert len(m) == 2, len(m)
B['para-00032']['zh'] = ('<p id="para-00032">给定 ' + m[1] + '，求 ' + m[0] + ' 的值，可按以下步骤进行：</p>')
for k in ['para-00033','para-00041','para-00049','para-00057','para-00060']:
    B[k]['zh'] = rep(B[k]['en'], [('Example', '例')])
for k in ['para-00035','para-00043','para-00051','para-00063']:
    B[k]['zh'] = re.sub(r'<strong>Step 1</strong>\s*-\s*Substitute the given domain value for d\s*into the expression\.',
                        '<strong>第 1 步</strong>：将给定的自变量值代入表达式。', B[k]['en'])
for k in ['para-00037','para-00045','para-00053','para-00065']:
    B[k]['zh'] = re.sub(r'<strong>Step 2</strong>\s*-\s*Evaluate the exponential value\. Recall\s+that a negative exponent represents how many times the reciprocal of the base should be\s+multiplied\.',
                        '<strong>第 2 步</strong>：计算指数幂。回想一下，负指数表示底数的倒数应当连乘多少次。', B[k]['en'])
for k in ['para-00039','para-00047','para-00055','para-00067']:
    B[k]['zh'] = re.sub(r'<strong>Step 3</strong>\s*-\s*Evaluate the remaining expression to\s+determine ',
                        '<strong>第 3 步</strong>：计算剩余表达式，求出 ', B[k]['en']).replace('</span>.</p>', '</span>。</p>')
for k in ['para-00034', 'para-00042', 'para-00050']:
    ms = math_parts(B[k]['en'])
    assert len(ms) == 2, (k, len(ms))
    B[k]['zh'] = '<p id="' + k + '">求当 ' + ms[1] + ' 时 ' + ms[0] + ' 的值。</p>'
m = math_parts(B['para-00058']['en'])
assert len(m) == 2, len(m)
B['para-00058']['zh'] = ('<p id="para-00058">' + m[1] + ' 时 ' + m[0] + ' 的值告诉你关于火灾过火面积的什么信息？</p>')
m = math_parts(B['para-00059']['en'])
assert len(m) == 2, len(m)
B['para-00059']['zh'] = ('<p id="para-00059">' + m[1] + ' 时的 ' + m[0] +
    ' 值表示在首次测量前 1 天，已有 2,400 英亩被烧毁。</p>')
B['para-00061']['zh'] = '<p id="para-00061">在测得 4,800 英亩过火面积的一周前，大火已经烧毁了多少面积？说明你的推理。</p>'
m = math_parts(B['para-00062']['en'])
assert len(m) == 2, len(m)
B['para-00062']['zh'] = ('<p id="para-00062">由于一周有 7 天，要求测得火场面积的一周前已烧毁的面积，需要求 ' + m[1] +
    ' 时 ' + m[0] + ' 的值。</p>')
ms = math_parts(B['para-00069']['en'])
assert len(ms) == 5, len(ms)
B['para-00069']['zh'] = ('<p id="para-00069">' + ms[0] + ' 英亩。这是在测得 ' + ms[1] +
    ' 英亩的一周前已烧毁的面积。其求法是把 ' + ms[2] + ' 代入 d，因为这表示首次测得 ' + ms[4] +
    ' 英亩之前的 ' + ms[3] + ' 天。</p>')
B['para-00070']['zh'] = '<p id="para-00070">一栋房屋在 2015 年的价值为 400,000 美元，其价值每十年翻一番。</p>'
m = math_parts(B['para-00071']['en'])
assert len(m) == 3, len(m)
B['para-00071']['zh'] = ('<p id="para-00071">1. 若 ' + m[0] + ' 是该房屋的价值（单位：美元），请写出 ' + m[1] +
    ' 关于 ' + m[2] + '（自 2015 年以来经过的十年数）的方程。</p>')
B['para-00078']['zh'] = '<p id="para-00078">3. 这个值表示什么？</p>'
B['para-00082']['zh'] = '<p id="para-00082">4. 这个值表示什么？</p>'
save('5-6-2-interpreting-negative-exponents-in-exponential-growth', d)
