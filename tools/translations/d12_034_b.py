# -*- coding: utf-8 -*-
"""D12-034 part B: 4.3.0, 4.3.1, 4.3.2, 4.3.3, 4.3.4."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_034_core import *

# --- 4-3-0-lesson-overview ---
d = load('4-3-0-lesson-overview')
B = setup(d, '4-3-0-lesson-overview')
setp(B, 'para-00001', "本课将继续培养你结合情境解读用函数记号写出的语句的能力，包括关于不等式的推理。")
B['list-00002']['zh'] = '''<ul id="list-00002">
  <li>4.3.1：比较函数值</li>
  <li>4.3.2：用函数记号写出语句 <ul id="list-00003">
    <li>4.3.2：自我检测</li>
    <li>4.3.2：补充资源</li>
  </ul></li>
 
  <li>4.3.3：比较用函数记号写出的语句 <ul id="list-00004">
    <li>4.3.3：自我检测</li>
    <li>4.3.3：补充资源</li>
  </ul></li>
 
  <li>4.3.4：结合实际例子使用函数记号</li></ul>'''
save('4-3-0-lesson-overview', d)

# --- 4-3-1-comparing-function-values ---
d = load('4-3-1-comparing-function-values')
B = setup(d, '4-3-1-comparing-function-values')
B['para-00002']['zh'] = seg_tr(B['para-00002']['en'], {
    'Here is a graph that represents function': '下图表示函数',
    ', which gives the height of a drone, in meters,': '，它给出无人机离地',
    'seconds after it leaves the ground.': '秒后的高度（单位：米）。',
})
save('4-3-1-comparing-function-values', d)

# --- 4-3-2-writing-statements-from-function-notation ---
d = load('4-3-2-writing-statements-from-function-notation')
B = setup(d, '4-3-2-writing-statements-from-function-notation')
M = {
 'para-00002': {
  'The function': '函数',
  'gives the number of people, in millions, who own a smartphone,': '给出 2000 年后',
  'years after the year 2000. So, any value for which': '年拥有智能手机的人数（单位：百万人）。因此，',
  'is negative would represent the number of years before 2000.': '为负值表示 2000 年之前的年数。',
 },
 'para-00030': {
  'Watch the following video to learn more about reading equations in function notation.': '观看以下视频，进一步了解如何读懂用函数记号写出的方程。',
 },
 'para-00035': {
  'What does a statement like': '像',
  'mean?': '这样的语句是什么意思？',
 },
 'para-00036': {
  'On its own,': '单独来看，',
  'only tells us that when': '只告诉我们，当',
  'takes 3 as its input, its output is 12.': '以 3 为输入时，其输出为 12。',
 },
 'para-00037': {
  'If we know what quantities the': '不过，如果我们知道',
  'and': '与',
  'represent, however, we can learn much more about the situation that the function represents.': '分别表示什么量，就能对函数所表示的情境有更多了解。',
 },
 'para-00038': {
  'If function': '如果函数',
  'gives the perimeter of a square whose side length is': '给出边长为',
  'and both measurements are in inches, then we can interpret': '的正方形的周长，且两个长度都以英寸计，那么可以把',
  'to mean “a square whose side length is 3 inches has a perimeter of 12 inches.”': '理解为“边长为 3 英寸的正方形，其周长为 12 英寸”。',
 },
 'para-00039': {
  'We can also interpret statements like': '我们也可以把像',
  'to mean “a square with side length': '这样的语句理解为“边长为',
  'has a perimeter of 32 inches,” which then allows us to reason that': '的正方形，其周长为 32 英寸”，由此可以推知',
  'must be 8 inches and to write': '必为 8 英寸，并写成',
  '.': '。',
 },
 'para-00040': {
  'If function': '如果函数',
  'gives the number of blog subscribers, in thousands,': '给出博客开通',
  'months after a blogger started publishing online, then': '个月后博客订阅者的人数（单位：千人），那么',
  'means “3 months after a blogger started publishing online, the blog has 12,000 subscribers.”': '表示“博客开通 3 个月后，该博客有 12,000 名订阅者”。',
 },
 'para-00041': {
  'It is important to pay attention to the units of measurement when analyzing a function. Otherwise, we might mistake what is happening in the situation. If we miss that': '分析函数时注意计量单位很重要，否则可能误解情境中发生的事情。如果忽略了',
  'is measured in thousands, we might misinterpret': '以千人为单位，就可能把',
  'to mean “there are 36 blog subscribers after': '误解为“',
  'months,” while it actually means “after 36 months, there are': '个月后有 36 名博客订阅者”，而它实际表示“36 个月后，有',
  'thousands of blog subscribers.”': '千名博客订阅者”。',
 },
 'para-00042': {
  'If a function': '如果函数',
  'gives the area of a square, with a side length': '给出边长为',
  'centimeters, then what does the function': '厘米的正方形的面积，那么',
  'mean?': '是什么意思？',
 },
}
for k, m in M.items():
    B[k]['zh'] = seg_tr(B[k]['en'], m)
save('4-3-2-writing-statements-from-function-notation', d)

# --- 4-3-3-comparing-statements-in-function-notation ---
d = load('4-3-3-comparing-statements-in-function-notation')
B = setup(d, '4-3-3-comparing-statements-in-function-notation')
M = {
 'para-00001': {
  'The function': '函数',
  'gives the temperature, in degrees Fahrenheit, of a pot of water on a stove,': '给出炉子上一锅水在点火后',
  'minutes after the stove is turned on.': '分钟时的温度（单位：华氏度）。',
 },
 'para-00002': {
  'Take turns with your partner to explain the meaning of each statement in this situation. When it’s your partner’s turn, listen carefully to their interpretation. If you disagree, discuss your thinking and work to reach an agreement.': '与同伴轮流解释每个语句在此情境中的含义。同伴发言时，请仔细倾听他们的解释。如果意见不同，讨论各自的想法并力求达成一致。',
 },
 'para-00025': {
  'Creativity is the ability to think of new solutions. When you approach life with a creative attitude, you are more open to new ideas and possibilities, better able to understand others’ perspectives, and more likely to seek out multiple solutions to problems.': '创造力是想出新解决办法的能力。以创造性的态度面对生活时，你会更乐于接受新想法与新可能，更善于理解他人的观点，也更可能为解决同一问题寻找多种办法。',
 },
 'para-00026': {
  'Think about your current sense of creativity. Are the following statements true for you?': '想一想你目前对自身创造力的感受。下列说法符合你的情况吗？',
 },
 'list-00001': {
  'I often seek out new experiences and ways of doing things.': '我经常尝试新的经历和做事方式。',
  'I like to think of different ways to reach my goals.': '我喜欢思考达成目标的不同方法。',
 },
 'para-00030': {
  'Function': '函数',
  'gives the depth, in inches, of water in a tub as a function of time,': '给出浴缸开始排水后',
  ', in minutes, since the tub started being drained.': '分钟时浴缸中水的深度（单位：英寸）。',
 },
 'para-00032': {
  'Each point on the graph has the coordinates': '图象上每个点的坐标为',
  ', where the first value is the input of the function and the second value is the output.': '，其中第一个值是函数的输入，第二个值是输出。',
 },
 'para-00033': {
  'Function': '函数',
  'gives the depth of the pool water after': '给出泳池注水',
  'hours of it being refilled.': '小时后的水深。',
 },
 'para-00034': {
  'What does the statement': '在本情境中，语句',
  'mean in the context of the situation?': '是什么意思？',
 },
 'blk-00009': {'Comparing Outputs': '比较输出值'},
}
for k, m in M.items():
    B[k]['zh'] = seg_tr(B[k]['en'], m)
B['list-00002']['zh'] = seg_tr(B['list-00002']['en'], {
    'represents the depth of water 2 minutes after the tub started being drained. The graph passes through': '表示浴缸开始排水 2 分钟后的水深。图象经过',
    ', so the depth of water is 5 inches when': '，所以当',
    '. The equation': '时水深为 5 英寸。方程',
    'captures this information.': '概括了这条信息。',
})
B['list-00003']['zh'] = seg_tr(B['list-00003']['en'], {
    'gives the depth of the water when the draining began, at': '给出开始排水时（即',
    '. The graph shows the depth of water to be 6 inches at that time, so we can write': '）的水深。图象显示此时水深为 6 英寸，因此可以写成',
    '.': '。',
})
B['list-00004']['zh'] = seg_tr(B['list-00004']['en'], {
    'tells us that': '告诉我们，',
    'minutes after the tub started draining, the depth of the water is 3 inches. The graph shows that this happens when': '分钟时水深为 3 英寸。图象显示这发生在',
    'is 6.': '为 6 时。',
    'In the graph,': '在图象中，',
    '.': '。',
})
save('4-3-3-comparing-statements-in-function-notation', d)

# --- 4-3-4-using-function-notation-with-a-real-world-example ---
d = load('4-3-4-using-function-notation-with-a-real-world-example')
B = setup(d, '4-3-4-using-function-notation-with-a-real-world-example')
B['para-00001']['zh'] = seg_tr(B['para-00001']['en'], {
    'An art museum opens at 9 a.m. and closes at 5 p.m. The function': '某艺术博物馆上午 9 点开馆，下午 5 点闭馆。函数',
    'gives the number of visitors in the museum': '给出开馆',
    'hours after it opens.': '小时后馆内的参观人数。',
})
save('4-3-4-using-function-notation-with-a-real-world-example', d)
