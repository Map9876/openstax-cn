# -*- coding: utf-8 -*-
"""5.7.2 - 5.7.6"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d12_049_core import *

# --- 5.7.2 ---
d = load('5-7-2-comparing-graphs')
B = setup(d, '5-7-2-comparing-graphs')
B['para-00001']['zh'] = rep(B['para-00001']['en'], [
    ('The value of some cell phones changes exponentially after initial\n        release. Here are graphs showing the depreciation of two phones 1, 2, and 3 years after they\n        were released.',
     '一些手机在初次发布后，其价值按指数规律变化。下面的图象显示了两种手机在发布后第 1、2、3 年的贬值情况。'),
])
# rebuild 5.7.2 headings/list with proper math order from original
ma, mb, my = re.findall(r'<math\b[^>]*>.*?</math>', B['blk-00009']['en'], re.S)
B['blk-00009']['zh'] = ('<h4 data-type="title">分析指数函数 ' + my + ' 中的 ' + ma + ' 与 ' + mb + '</h4>')
B['blk-00011']['zh'] = re.sub(r'(<span class="os-subtitle-label">)([\s\S]*?)(</span>)',
    lambda x: x.group(1) + '分析指数函数 ' + my + ' 中的 ' + ma + ' 与 ' + mb + x.group(3), B['blk-00011']['en'])
ms = re.findall(r'<math\b[^>]*>.*?</math>', B['list-00001']['en'], re.S)
assert len(ms) == 4, len(ms)
B['list-00001']['zh'] = ('<ol id="list-00001" class="os-raise-noindent">\n'
  '          <li>哪幅图象的 ' + ms[1] + ' 值最大？</li>\n'
  '          <li>哪幅图象的 ' + ms[1] + ' 值最小？</li>\n'
  '          <li>哪幅图象的 ' + ms[3] + ' 值最大？</li>\n'
  '          <li>哪幅图象的 ' + ms[3] + ' 值最小？</li></ol>')
mp = math_parts(B['para-00046']['en'])
assert len(mp) == 4, len(mp)
my2, ma2, mb2, mg2 = mp
B['para-00046']['zh'] = ('<p id="para-00046">使用 ' + my2 + ' 形式时，要记住：' + ma2 +
    ' 是初始值，即 ' + mb2 + ' 截距，而 ' + mg2 +
    ' 是增长因子。当增长因子大于 1 时，反映指数增长函数；当增长因子介于 0 与 1 之间时，反映指数衰减函数。</p>')
B['para-00047']['zh'] = rep(B['para-00047']['en'], [
    ('For question 1, you are looking for the largest growth factor, which\n          would mean an exponential growth function that is increasing the most rapidly. First,\n          identify the graphs that reflect exponential growth, which would be D, E, and F, and then\n          decide which is the steepest. Graph D increases much faster than both graphs E and F.',
     '对于第 1 题，要找最大的增长因子，也就是增长最快的指数增长函数。先找出表示指数增长的图象，即 D、E、F，再判断哪一幅最陡。图象 D 的增长比图象 E 和 F 都快得多。'),
])
m = math_parts(B['para-00048']['en'])
assert len(m) == 3, len(m)
B['para-00048']['zh'] = ('<p id="para-00048">对于第 2 题，要找衰减最陡的指数衰减，因此需要 ' + m[0] +
    ' 值最小的图象。表示指数衰减的是图象 A、B、C。其中 ' + m[1] + ' 值最接近 0 的是图象 C。'
    '图象 C 的指数衰减最陡，因为它的 ' + m[2] + ' 值最接近 0，因而最小。</p>')
ms = math_parts(B['para-00049']['en'])
assert len(ms) == 3, len(ms)
B['para-00049']['zh'] = ('<p id="para-00049">对于第 3 题，要找最大的初始值或 ' + ms[0] +
    ' 截距。它对应的可以是增长函数，也可以是衰减函数；只需与其他图象相比，与 ' + ms[1] +
    ' 轴的交点更高即可。图象 C 的 ' + ms[2] + ' 值最高。</p>')
ms = math_parts(B['para-00050']['en'])
assert len(ms) == 3, len(ms)
B['para-00050']['zh'] = ('<p id="para-00050">对于第 4 题，要找最小的初始值或 ' + ms[0] +
    ' 截距。它对应的可以是增长函数，也可以是衰减函数；只需与其他图象相比，与 ' + ms[1] +
    ' 轴的交点更低即可。图象 F 的 ' + ms[2] + ' 值最低。</p>')
B['para-00052']['zh'] = '<p id="para-00052">1. 哪些图象表示指数增长？</p>'
B['para-00053']['zh'] = '<p id="para-00053">2. 哪些图象表示指数衰减？</p>'
m = math_parts(B['para-00054']['en'])
B['para-00054']['zh'] = '<p id="para-00054">3. 哪幅图象的 ' + m[0] + ' 值最高？</p>'
m = math_parts(B['para-00055']['en'])
B['para-00055']['zh'] = '<p id="para-00055">4. 哪幅图象的 ' + m[0] + ' 值最高？</p>'
save('5-7-2-comparing-graphs', d)

# --- 5.7.3 ---
d = load('5-7-3-describing-graphs')
B = setup(d, '5-7-3-describing-graphs')
B['para-00001']['zh'] = rep(B['para-00001']['en'], [
    ('Your teacher will give you a ', '老师会给你一'),
    ('set\n        of cards', '套卡片'),
    (' containing descriptions of situations and graphs. Match each situation with\n        a graph that represents it. Record your matches and be prepared to explain your reasoning.',
     '，上面写有情境描述和图象。把每个情境与表示它的图象配对，记录配对结果并准备好解释你的推理。'),
])
B['para-00002']['zh'] = rep(B['para-00002']['en'], [
    ('Use the cards to answer questions 1 – 4. Match each graph representation\n        to the description of the situation characterized by exponential change. Then choose the\n        relationship between the number of years since purchase and the value.',
     '利用卡片回答第 1–4 题。把每幅图象与以指数变化为特征的情境描述配对，然后选择自购买以来的年数与价值之间的关系。'),
])
B['para-00003']['zh'] = rep(B['para-00003']['en'], [
    ('Choose the description of exponential change shown in the graph.', '选出与图象所示的指数变化相符的描述。'),
])
m1, m2 = math_parts(B['list-00001']['en'])
B['list-00001']['zh'] = ('<ol id="list-00001" type="a">\n'
  '          <li><p id="para-00005">某只股票的价值大约每 4 年翻一番。</p></li>\n'
  '          <li><p id="para-00006">一辆汽车购买后每年损失其价值的 ' + m1 + '。</p></li>\n'
  '          <li><p id="para-00007">某只股票的价值大约每 8 年增至原来的三倍。</p></li>\n'
  '          <li><p id="para-00008">一台笔记本电脑购买后每年损失其价值的 ' + m2 + '。</p></li></ol>')
B['para-00070']['zh'] = '<p id="para-00070">把每幅图象与以指数变化为特征的情境描述配对。</p>'
B['para-00071']['zh'] = '<p id="para-00071">图象 1</p>'
B['para-00073']['zh'] = '<p id="para-00073">图象 2</p>'
ms = math_parts(B['para-00074']['en'])
assert len(ms) == 2, len(ms)
B['para-00074']['zh'] = ('<p id="para-00074">情境 1：一种危险的细菌化合物在封闭环境中形成，但立即被检测到。'
    '已知这种细菌在封闭环境中每小时浓度翻一番，可用函数 ' + ms[0] + ' 建模，其中 ' + ms[1] + ' 以小时为单位。</p>')
m = math_parts(B['para-00075']['en'])
assert len(m) == 1, len(m)
B['para-00075']['zh'] = ('<p id="para-00075">情境 2：赤蠵龟每 2 至 4 年繁殖一次，每窝产约 120 枚卵。'
    '利用这些信息，可推导出一个近似方程来建立海龟种群模型。与生物学研究中的常见做法一样，我们只计雌龟。'
    '若保护区内最初有 1 只雌龟，并假设所有海龟都存活，则雌龟种群可近似表示为 ' + m[0] + '。</p>')
m = math_parts(B['para-00076']['en'])
assert len(m) == 1, len(m)
B['para-00076']['zh'] = ('<p id="para-00076">由于两幅图象都表示指数增长且坐标标签相同，需要更仔细地观察。'
    '最大的区别在于 ' + m[0] + ' 截距即初始值。图象 1 的初始值为 100，图象 2 的初始值非常小。'
    '重读情境可知，情境 1 从 100 个细菌开始，情境 2 从 1 只雌龟开始。'
    '由此可判断情境 1 对应图象 1，情境 2 对应图象 2。</p>')
B['para-00078']['zh'] = '<p id="para-00078">为每幅图象写出一个可能的情境。确保包含有关指数函数的词汇。</p>'
save('5-7-3-describing-graphs', d)

# --- 5.7.4 ---
d = load('5-7-4-quantities-that-change-exponentially')
B = setup(d, '5-7-4-quantities-that-change-exponentially')
save('5-7-4-quantities-that-change-exponentially', d)

# --- 5.7.5 ---
d = load('5-7-5-practice')
B = setup(d, '5-7-5-practice')
B['blk-00003']['zh'] = rep(B['blk-00003']['en'], [
    ('Which algae population is decreasing more rapidly? Explain how you know.', '哪一个藻类种群减少得更快？说明你如何判断。'),
])
B['blk-00005']['zh'] = rep(B['blk-00005']['en'], [
    ('The algae bloom represented by the triangles because its graph is steeper.', '用三角形表示的藻华，因为其图象更陡。'),
    ('The algae bloom represented by the circles because the curve is always below the other one on the graph.', '用圆形表示的藻华，因为其曲线在图象中始终位于另一条曲线下方。'),
    ('Both algae blooms are decreasing at the same rate.', '两片藻华以相同的速率减少。'),
    ('The algae bloom represented by the triangles because the curve has a higher ', '用三角形表示的藻华，因为其曲线的 '),
    ('-intercept.', ' 截距更高。'),
])
ma, mt = math_parts(B['blk-00007']['en'])
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Which of the following is an equation representing the area of the burn, ' + ma + ', after ' + mt + ' weeks?',
     '下列哪个方程表示 ' + mt + ' 周后烧伤面积 ' + ma + '？'),
])
B['blk-00009']['zh'] = B['blk-00009']['en']
B['blk-00011']['zh'] = rep(B['blk-00011']['en'], [
    ('What is the area of the burn after 7 weeks? Round to three decimal places.', '7 周后烧伤面积是多少？保留三位小数。'),
])
B['blk-00013']['zh'] = rep(B['blk-00013']['en'], [
    ('Given a formula for an exponential function, is it possible to determine whether the function grows or decays exponentially just by looking at the formula? Explain.',
     '给定一个指数函数的公式，仅通过观察公式能否判断该函数是指数增长还是指数衰减？请解释。'),
])
B['blk-00015']['zh'] = rep(B['blk-00015']['en'], [
    ('No, it is not possible to determine growth and decay from the formula.', '不能，仅凭公式无法判断增长或衰减。'),
    ('Yes, if the growth rate is greater than one it’s growth; if the growth rate is, less than zero it’s decay.', '能，若增长率大于 1 则为增长；若增长率小于 0 则为衰减。'),
    ('Yes, if the growth rate is between zero and one it’s decay; if the growth rate is greater than one it is growth.', '能，若增长率介于 0 与 1 之间则为衰减；若增长率大于 1 则为增长。'),
    ('Yes, if the initial value is greater than one it’s growth; if the initial value is less than one it’s decay.', '能，若初始值大于 1 则为增长；若初始值小于 1 则为衰减。'),
])
save('5-7-5-practice', d)

# --- 5.7.6 ---
d = load('5-7-6-lesson-summary')
B = setup(d, '5-7-6-lesson-summary')
B['list-00001']['zh'] = ('<ul id="list-00001">\n'
  '        <li>利用图象比较并对照涉及指数衰减的情境。</li>\n'
  '        <li>利用图象中的信息写出表示指数衰减的方程。</li></ul>')
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('In this activity, you analyzed all the possible patterns connecting a set of numbers in a table. The numbers were written in both decimal and fraction form, and you may have noticed different patterns in each format.',
     '本活动中，你分析了表格中一组数之间所有可能的规律。这些数同时以小数和分数形式给出，你可能注意到两种形式下呈现的规律不同。'),
    ('In this activity, you looked at the graphs of the values of different cell phones over time. You were able to analyze each cell phone and compare them to one another by looking at key features of the graphs.',
     '本活动中，你观察了不同手机价值随时间变化的图象，并通过图象的关键特征分析并比较了各款手机。'),
    ('In this activity, you connected the verbal description of a graph to the matching graph. Each description was a real-life scenario, and all of the graphs were exponential. You had to consider words that represent different growth rates and whether the situation was growth or decay.',
     '本活动中，你把图象的文字描述与对应的图象配对。每个描述都是真实情境，所有图象都是指数型的。你需要考虑表示不同增长率的词语，以及情境是增长还是衰减。'),
    ('In this activity, you analyzed a graph and determined which of the scenarios provided it matches. It was a wrap up of all of the other skills from this lesson.',
     '本活动中，你分析了一幅图象并判断它与所给哪个情境相符，汇总了本课的所有其他技能。'),
])
B['para-00003']['zh'] = '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>'

B['para-00002']['zh'] = '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>'
B['list-00002']['zh'] = sub_text(B['list-00002']['zh'], {
  '5.7.1: Patterns in Real Numbers': '5.7.1：实数中的规律',
  '5.7.2: Comparing Graphs': '5.7.2：比较图象',
  '5.7.3: Describing Graphs': '5.7.3：描述图象',
  '5.7.4: Quantities that Change Exponentially': '5.7.4：按指数变化的量',
  'Self Check': '自我检测',
  'Additional Resources': '补充资源',
})
save('5-7-6-lesson-summary', d)
sync_counts()
