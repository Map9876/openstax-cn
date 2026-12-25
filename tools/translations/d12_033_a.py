# -*- coding: utf-8 -*-
"""D12-033 part A: wrap-up, 4.1.0, 4.1.1, 4.1.2."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_033_core import *

# --- 4-unit-4-overview-wrap-up ---
d = load('4-unit-4-overview-wrap-up')
setup(d, '4-unit-4-overview-wrap-up')
B = {b['id']: b for b in d['blocks']}
B['list-00001']['zh'] = '<ul id="list-00001">\n  <li>求斜率</li>\n  <li>描述图象</li>\n  <li>延展规律</li></ul>'
B['para-00001']['zh'] = '<p id="para-00001">如果你仍在 struggling，一定要向老师寻求额外帮助。没有人第一次做这类题就能做好。坚持下去，会越来越容易。</p>'.replace('仍在 struggling', '感到吃力')
save('4-unit-4-overview-wrap-up', d)

# --- 4-1-0-lesson-overview ---
d = load('4-1-0-lesson-overview')
setup(d, '4-1-0-lesson-overview')
B = {b['id']: b for b in d['blocks']}
B['para-00001']['zh'] = '<p id="para-00001">本课将学习函数。你将考察情境中的函数实例及其各种表示方式。</p>'
B['list-00001']['zh'] = '<ul id="list-00001">\n  <li>说明两个量之间的关系何时是函数。</li>\n  <li>识别函数中的自变量与因变量，并用文字和图象表示函数。</li>\n  <li>解释函数的描述与图象能告诉我们关于情境的哪些信息。</li></ul>'
B['list-00002']['zh'] = '''<ul id="list-00002">
  <li>4.1.1：通过推理对比两种关系</li>
  <li>4.1.2：用图象推理两个量之间的关系<ul id="list-00003">
      <li>4.1.2：自我检测</li>
      <li>4.1.2：补充资源</li>
    </ul>
 </li>
  <li>4.1.3：考察关系与函数<ul id="list-00004">
      <li>4.1.3：自我检测</li>
      <li>4.1.3：补充资源</li>
    </ul>
 </li>
  <li>4.1.4：描述函数关系<ul id="list-00005">
      <li>4.1.4：自我检测</li>
      <li>4.1.4：补充资源</li>
    </ul>
 </li>
  <li>4.1.5：为两个变量之间的关系建模</li></ul>'''
B['para-00003']['zh'] = '<p id="para-00003">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
B['para-00004']['zh'] = '<p id="para-00004">之后，你将<strong>练习与复习</strong>。</p>'
B['list-00006']['zh'] = '<ul id="list-00006">\n  <li>4.1.6：练习</li>\n  <li>4.1.7：课程小结</li></ul>'
save('4-1-0-lesson-overview', d)

# --- 4-1-1-contrasting-two-relationships-by-reasoning ---
d = load('4-1-1-contrasting-two-relationships-by-reasoning')
setup(d, '4-1-1-contrasting-two-relationships-by-reasoning')
B = {b['id']: b for b in d['blocks']}
P = {
 'para-00001': '一位顾客在百吉饼店买 13 个百吉饼。店员说：“一共是 16.25 美元。”店里的 Jaime、Pedro 和 Hannah 都觉得算错了。',
 'list-00001': 'Jaime 说：“总价不应该是 13.25 美元吗？”\nPedro 说：“我觉得应该是 13.00 美元。”\nHannah 说：“不对，我觉得应该是 11.25 美元。”',
 'para-00002': '想一想，店员、Jaime、Pedro 和 Hannah 怎么可能都说得对。',
 'para-00003': '在下面的活动中，你需要利用百吉饼店标示的定价信息，判断对于 13 个百吉饼的价格，谁的说法正确。',
 'para-00005': '根据百吉饼店招牌上的定价信息制作一张数值表，找出计算 13 个百吉饼价格的各种可能方式。',
 'para-00007': '利用上一题制作的表格，解释情境中每个人为什么都是对的。',
 'para-00008': 'a. 利用第 1 题制作的表格，解释为什么店员认为 13 个百吉饼的总价应为 16.25 美元。',
 'para-00011': 'b. 利用第 1 题制作的表格，解释为什么 Jaime 认为 13 个百吉饼的总价应为 13.25 美元。',
 'para-00014': 'c. 利用第 1 题制作的表格，解释为什么 Pedro 认为 13 个百吉饼的总价应为 13.00 美元。',
 'para-00017': 'd. 利用第 1 题制作的表格，解释为什么 Hannah 认为 13 个百吉饼的总价应为 11.25 美元。',
 'para-00020': '根据百吉饼店招牌上的定价信息制作一张数值表，找出购买不同数量百吉饼时的最优价格。',
 'para-00025': '在本活动中，对于给定的百吉饼数量，只有一个<strong>最优价格</strong>，因此最优价格是所购百吉饼数量的<strong>函数</strong>。',
}
for k, v in P.items():
    b = B[k]
    if b['tag'] == 'ul':
        b['zh'] = '<ul id="list-00001">\n' + '\n'.join('        <li>' + x.strip() + '</li>' for x in v.split('\n')) + '</ul>'
    elif k == 'para-00001':
        b['zh'] = b['en'].replace('A customer at a bagel shop is buying 13 bagels. The store worker says, “That would be $16.25.”\nJaime, Pedro, and Hannah, who are in the shop, all think it is a mistake.', v)
    elif k == 'para-00025':
        b['zh'] = b['en'].replace('In this activity, because there was only one <strong>best price</strong> for a particular number of bagels, the best price is a <strong>function</strong> of the number of bagels bought.', v)
    elif k == 'para-00005':
        b['zh'] = b['en'].replace('Create a table of values using the pricing information from the bagel shop’s sign to identify the different possibilities for calculating the price of 13 bagels.', v)
    elif k == 'para-00007':
        b['zh'] = b['en'].replace('Use the table you created in the previous question to explain how each person in the scenario is correct.', v)
    elif k == 'para-00020':
        b['zh'] = b['en'].replace('Create a table of values using the pricing information from the bagel shop’s sign to identify the best price for each number of bagels bought.', v)
    else:
        b['zh'] = sub_text(b['en'], {re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip(): v})
save('4-1-1-contrasting-two-relationships-by-reasoning', d)

# --- 4-1-2-reasoning-graphically-about-the-relationship-between-the-two-quantities ---
d = load('4-1-2-reasoning-graphically-about-the-relationship-between-the-two-quantities')
setup(d, '4-1-2-reasoning-graphically-about-the-relationship-between-the-two-quantities')
B = {b['id']: b for b in d['blocks']}
P = {
 'para-00001': '连续三天，一位狗主人把狗的 5 英尺长牵引绳拴在商店外的一根柱子上，自己进店买饮料。每次他都在几分钟内回来。',
 'para-00003': '下面描述狗每天的活动。',
 'para-00004': '老师会指定一天让你分析。请草绘一张图象，表示自主人离开后，狗与柱子的距离（单位：英尺）关于时间（单位：秒）的函数。',
 'para-00005': '然后，与小组中分析第 2 天活动和分析第 3 天活动的同学交流。合作解释各自的图象，并在核对答案前按需修改。务必也草绘出对方的图象。',
 'para-00006': '第 _____ 天',
 'para-00017': '用函数图象表示日常情境，有助于直观呈现情境中发生的事情。',
 'para-00018': '<p id="para-00018" class="example-title">\n     <strong>例 1</strong></p>',
 'para-00019': '图象显示 Mia 每次跑步的距离 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mrow><mi>y</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>y</mi></mrow></annotation-xml></semantics></math></span>（单位：英里）与跑步时间 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mrow><mi>x</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>x</mi></mrow></annotation-xml></semantics></math></span>（单位：分钟）的关系。',
 'para-00021': '注意：0 分钟时，Mia 跑了 0 英里；30 分钟时，跑了 3 英里；180 分钟时，跑了 18 英里。',
 'blk-00011': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">用图象表示日常情境</span></h4>',
 'para-00022': 'Sky 在图书馆待 5 小时。她先上网 1 小时，然后休息 1 小时读书，接着又上网 2 小时，之后朋友来聊了 1 小时。她在图书馆的最后 1 小时都在上网。',
 'para-00023': '请画出这一情境的图象，其中上网时间（单位：小时）是在图书馆所待时间（单位：小时）的函数。',
}
for k, v in P.items():
    b = B[k]
    b['zh'] = v if v.startswith('<') else sub_text(b['en'], {re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip(): v})
B['blk-00009']['zh'] = '<h4 data-type="title">用图象表示日常情境</h4>'
B['list-00001']['zh'] = '''<ul id="list-00001">
        <li>第 1 天：狗在等待主人期间一直四处走动。</li>
        <li>第 2 天：狗头一分钟四处走动，随后趴下直到主人回来。</li>
        <li>第 3 天：狗想跟着主人进店，但被牵引绳拦住。随后它开始沿一个方向绕柱子走，一直走到牵引绳完全缠在柱子上，然后待在原地直到主人回来。</li>
        <li>每天主人离开时，狗离柱子 1.5 英尺。</li>
        <li>每天主人离开 60 秒后，狗离柱子 4 英尺。</li></ul>'''
save('4-1-2-reasoning-graphically-about-the-relationship-between-the-two-quantities', d)
