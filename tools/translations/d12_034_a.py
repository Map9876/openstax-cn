# -*- coding: utf-8 -*-
"""D12-034 part A: 4.2.3, 4.2.4, 4.2.5, 4.2.6."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_034_core import *

# --- 4-2-3-finding-a-unique-output-for-each-input ---
d = load('4-2-3-finding-a-unique-output-for-each-input')
B = setup(d, '4-2-3-finding-a-unique-output-for-each-input')
setp(B, 'para-00001', "规则 G 以一个人的姓名为输入，输出其高中毕业日期。")
setp(B, 'para-00007', "规则 P 以一个高中毕业日期为输入，输出具有该毕业日期的一个人。")
setp(B, 'para-00061', "复习以下例题，帮助你更好地理解函数中的含义。")
setp(B, 'para-00062', '<p id="para-00062" class="example-title"><strong>例 1</strong></p>')
setp(B, 'para-00070', '<p id="para-00070" class="example-title"><strong>例 2</strong></p>')
M = {
 'para-00063': {
  'The number of cubic yards of dirt,': '所需泥土体积（单位：立方码）',
  ', needed to cover a garden with an area of': '，对应花园面积',
  'square feet is given by': '平方英尺，由',
  '.': '',
 },
 'para-00064': {
  'A garden with area 5000': '面积为 5000',
  'requires 50': '的花园需要 50',
  'of dirt. Express this information in terms of the function': '立方码泥土。用函数',
  'g': 'g',
  '.': '表示这条信息。',
 },
 'para-00067': {
  '2.': '2.',
  'Explain the meaning of the statement': '解释语句',
  '.': '的含义。',
 },
 'para-00071': {
  'Let': '设',
  'be the number of ducks in a lake': '表示 1990 年后',
  'years after 1990. Explain the meaning of each statement:': '年湖中鸭子的数量。解释下列每个语句的含义：',
 },
 'para-00078': {
  'The amount of garbage,': '人口为',
  ', produced by a city with population': '的城市每周产生的垃圾量',
  'is given by': '由',
  '.': '给出。',
  'is measured in tons per week, and': '的单位是吨／周，',
  'is measured in thousands of people.': '的单位是千人。',
 },
 'para-00079': {
  '1.': '1.',
  'The town of Tola has a population of 40,000 and produces 13 tons of garbage each week. Express this information in terms of the function': '托拉镇有 40,000 人，每周产生 13 吨垃圾。用函数',
  '.': '表示这条信息。',
 },
 'para-00083': {
  '2.': '2.',
  'Explain the meaning of the statement': '解释语句',
  '.': '的含义。',
 },
 'para-00054': {
  '1.': '1.',
  'Write a rule that describes these input-output pairs:': '写出一条能描述下列输入—输出对的规则：',
 },
 'para-00123': {'(ONE)': '（ONE）'},
 'para-00124': {'(TWO)': '（TWO）'},
 'para-00125': {'(THREE)': '（THREE）'},
 'para-00126': {'(FOUR)': '（FOUR）'},
}
for k, m in M.items():
    B[k]['zh'] = seg_tr(B[k]['en'], m)
# 用逐段替换保留数学标记与其语义顺序
B['para-00063']['zh'] = rep(B['para-00063']['en'], [
  ('The number of cubic yards of dirt, ', '覆盖面积为 '),
  (', needed to\n                cover a garden with an area of ', ' 平方英尺的花园所需泥土体积（单位：立方码）由 '),
  (' square feet\n                is given by ', ' 给出，即 '),
  ('\n                .', '。'),
])
B['para-00078']['zh'] = rep(B['para-00078']['en'], [
  ('The amount of garbage, ', '人口为 '),
  (', produced by a city\n            with population ', ' 的城市每周产生的垃圾量 '),
  (' is given by ', ' 由 '),
  ('. ', '。 '),
  (' is measured in tons\n            per week, and ', ' 的单位是吨／周，'),
  (' is measured in\n            thousands of people.', ' 的单位是千人。'),
])
d2 = load('4-2-5-practice')
Bp = {b['id']: b for b in d2['blocks']}
Bp['blk-00003']['zh'] = rep(Bp['blk-00003']['en'], [
  ('Function ', '函数 '),
  (' gives the number of inches, ', ' 给出下雨'),
  (', of rain after ', ' 小时后的降雨量（单位：英寸），记作 '),
  (', hours. Choose which function notation represents this situation.', '。选择哪个函数记号表示这一情境。'),
])
with open(os.path.join(PAGES, '4-2-5-practice.json'), 'w', encoding='utf-8') as f:
    json.dump(d2, f, ensure_ascii=False, indent=2)
save('4-2-5-practice', d2)
# 纯数学语句，无需改动
B['para-00072']['zh'] = B['para-00072']['en']
B['para-00075']['zh'] = B['para-00075']['en']
save('4-2-3-finding-a-unique-output-for-each-input', d)

# --- 4-2-4-understanding-function-notation-using-application-problems ---
d = load('4-2-4-understanding-function-notation-using-application-problems')
B = setup(d, '4-2-4-understanding-function-notation-using-application-problems')
B['para-00001']['zh'] = seg_tr(B['para-00001']['en'], {
    'Function': '函数',
    'gives a puppy’s weight, in pounds, as a function of its age, in months.': '给出一只幼犬的体重（单位：磅）关于其月龄的函数。',
})
save('4-2-4-understanding-function-notation-using-application-problems', d)

# --- 4-2-5-practice ---
d = load('4-2-5-practice')
B = setup(d, '4-2-5-practice')
B['blk-00005']['zh'] = B['blk-00005']['en']
save('4-2-5-practice', d)

# --- 4-2-6-lesson-summary ---
d = load('4-2-6-lesson-summary')
B = setup(d, '4-2-6-lesson-summary')
B['list-00002']['zh'] = '''<ul id="list-00002">
        <li>4.2.1：解读图象回答问题 <ul id="list-00003">
            <li>本活动中，你利用图象回答问题，也通过解读图象上的点来回答问题。</li>
          </ul></li>

        <li>4.2.2：解读用函数记号写出的语句 <ul id="list-00004">
            <li>本活动中，你用函数记号表示不同的情境，并随着情境变化找出函数的输入。</li>
            <li>4.2.2：自我检测</li>
            <li>4.2.2：补充资源</li>
          </ul></li>

        <li>4.2.3：为每个输入找出唯一输出 <ul id="list-00005">
            <li>本活动中，你根据规则找出输入与输出，并判断这些输入与输出是否构成函数。</li>
            <li>4.2.3：自我检测</li>
            <li>4.2.3：补充资源</li>
          </ul></li>

        <li>4.2.4：借助应用题理解函数记号 <ul id="list-00006">
            <li>本活动中，你结合情境读懂函数记号，也用函数记号表示给定的情境。</li>
          </ul></li></ul>'''
B['para-00003']['zh'] = sub_text(B['para-00003']['en'], {'After these activities, you completed the following': '在这些活动之后，你完成了以下', 'practice': '练习'})
save('4-2-6-lesson-summary', d)
