# -*- coding: utf-8 -*-
"""D12-034 part C: 4.3.5, 4.3.6, 4.4.0 + registry/toc counts."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_034_core import *

# --- 4-3-5-practice ---
d = load('4-3-5-practice')
B = setup(d, '4-3-5-practice')
B['blk-00003']['zh'] = seg_tr(B['blk-00003']['en'], {
    'Select the': '选出',
    'two': '两个',
    'points that are on the graph of': '位于',
    'if we know that': '的图象上的点，已知',
    'and': '且',
    '.': '。',
})
B['blk-00005']['zh'] = seg_tr(B['blk-00005']['en'], {
    'The function': '函数',
    'tells how many people are living on floor': '表示一栋公寓楼第',
    'of an apartment building. What does': '层居住的人数。',
    'mean?': '是什么意思？',
})
B['blk-00007']['zh'] = seg_tr(B['blk-00007']['en'], {
    'There are 4 people living on floor 82.': '第 82 层住着 4 个人。',
    'There are 82 people living on floor 4.': '第 4 层住着 82 个人。',
})
B['blk-00009']['zh'] = seg_tr(B['blk-00009']['en'], {
    'The function,': '函数',
    ', gives the temperature of a house, in degrees Fahrenheit,': '给出午夜后',
    'hours after midnight. Choose which function notation represents the temperature at 6 a.m. was 70 degrees.': '小时时房屋的室温（单位：华氏度）。选择哪个函数记号表示“上午 6 点的温度为 70 度”。',
})
B['blk-00011']['zh'] = B['blk-00011']['en']
save('4-3-5-practice', d)

# --- 4-3-6-lesson-summary ---
d = load('4-3-6-lesson-summary')
B = setup(d, '4-3-6-lesson-summary')
B['list-00002']['zh'] = '''<ul id="list-00002">
        <li>4.3.1：比较函数值 <ul id="list-00003">
            <li>本活动中，你根据函数记号和图象比较了函数值。</li>
          </ul></li>

        <li>4.3.2：用函数记号写出语句 <ul id="list-00004">
            <li>本活动中，你结合给定情境解读函数记号的含义，并写出描述该情境的语句。</li>
            <li>4.3.2：自我检测</li>
            <li>4.3.2：补充资源</li>
          </ul></li>

        <li>4.3.3：比较用函数记号写出的语句 <ul id="list-00005">
            <li>本活动中，你解读含有函数记号的等式与不等式，比较哪些值相等、哪些更大或更小。</li>
            <li>4.3.3：自我检测</li>
            <li>4.3.3：补充资源</li>
          </ul></li>

        <li>4.3.4：结合实际例子使用函数记号 <ul id="list-00006">
            <li>本活动中，你考察了一个使用函数记号的真实例子，其中输入是时间，输出是网站访问人数。</li>
          </ul></li></ul>'''
save('4-3-6-lesson-summary', d)

# --- 4-4-0-lesson-overview ---
d = load('4-4-0-lesson-overview')
B = setup(d, '4-4-0-lesson-overview')
setp(B, 'para-00001', "本课将使用函数记号描述函数的规则，或描述函数在任意输入值处的表现。此外，你将用符号表示情境以解决问题。")
B['list-00001']['zh'] = '<ul id="list-00001">\n  <li>解释用函数记号写出的函数规则，并制作表格和图象来表示这些函数。</li>\n  <li>写出表示函数规则的方程。</li></ul>'
B['list-00002']['zh'] = '''<ul id="list-00002">
  <li>4.4.1：在数值表中使用函数记号</li>
  <li>4.4.2：用规则定义函数 <ul id="list-00003">
    <li>4.4.2：自我检测</li>
    <li>4.4.2：补充资源</li>
  </ul></li>
 
  <li>4.4.3：利用表格求函数规则 <ul id="list-00004">
    <li>4.4.3：自我检测</li>
    <li>4.4.3：补充资源</li>
  </ul></li>
 
  <li>4.4.4：用函数记号写出规则</li></ul>'''
save('4-4-0-lesson-overview', d)

sync_counts()
