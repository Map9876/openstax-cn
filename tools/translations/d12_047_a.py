# -*- coding: utf-8 -*-
"""D12-047 part A: 5.3.4, 5.3.5, 5.3.6, 5.3.7."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_047_core import *

# --- 5-3-4 ---
d = load('5-3-4-match-expressions-and-tables-with-situations')
B = setup(d, '5-3-4-match-expressions-and-tables-with-situations')
B['para-00006']['zh'] = rep(B['para-00006']['en'], [('Which situation best describes the following table?', '下列哪个情境最能描述下面的表格？')])
B['para-00015']['zh'] = rep(B['para-00015']['en'], [('Which situation best describes the following table?', '下列哪个情境最能描述下面的表格？')])
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Which of the following is ', '下列哪一项'),
    ('<strong>NOT</strong>', '<strong>不</strong>'),
    (' an example of a way to represent a chain of stores that currently has 4 stores but plans to double the number of stores they have each year for the next 5 years?',
     '是表示某连锁店的一种方式？该连锁店目前有 4 家门店，计划在未来 5 年内每年把门店数量翻一番。'),
])
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('<strong>years</strong>', '<strong>年数</strong>'),
    ('<strong>number of stores</strong>', '<strong>门店数量</strong>'),
    ('data-summary="Growth of a store count over five years, starting at 5 and doubling annually."',
     'data-summary="五年间门店数量的增长，从 5 家开始，每年翻一番。"'),
    ('data-summary="Store count growth over a five-year period, from year 0 to year 5."',
     'data-summary="五年间（第 0 年至第 5 年）门店数量的增长。"'),
])
B['list-00003']['zh'] = rep(B['list-00003']['en'], [
    ('Plan A is to open 20 new stores each year for a food company that currently has 5 convenience stores. In both\n        scenarios, the initial value or starting point is 5 stores, which is why in each table the first value is ',
     '方案 A 是让一家目前拥有 5 家便利店的食品公司每年新开 20 家门店。两种情境的初始值或起点都是 5 家门店，因此每张表的第一个值都是 '),
    ('.\n        If they are opening 20 additional stores each year, they are adding 20 stores to the total from the previous year.\n        So in year 1 there would be 25 total stores, in year 2 there would be 45 total stores, and so on. These values are\n        represented in option 6, so option 6 would represent Plan A.',
     '。\n        由于每年新开 20 家门店，就是在上一年的总数上增加 20 家。所以第 1 年共有 25 家门店，第 2 年共有 45 家门店，依此类推。这些数值体现在选项 6 中，因此选项 6 表示方案 A。'),
    ('The mathematical expressions contain either multiplication or addition. Plan A is ADDING 20 stores a year, so\n        year 5 could be represented as option 1 because it would be the initial number of stores plus 20 per year for 5\n        years, or ',
     '这些数学表达式要么含乘法，要么含加法。方案 A 是每年增加 20 家门店，所以第 5 年可用选项 1 表示，即初始门店数加上 5 年每年 20 家，也就是 '),
    ('Option 5 is also added, and represents Plan A since ',
     '选项 5 也是加法，同样表示方案 A，因为 '),
    (' is the same as ',
     ' 与 '),
    ('.', '。'),
])
B['list-00004']['zh'] = rep(B['list-00004']['en'], [
    ('Plan B would also start at 5, but it says to double the number of stores each year. Double means to MULTIPLY by\n        2, so it would be ',
     '方案 B 同样从 5 家开始，但要求每年把门店数量翻一番。“翻一番”意味着乘以 2，因此是 '),
    (', which is option 3.', '，即选项 3。'),
    ('Since ', '由于 '),
    (' can be simplified to ', ' 可以化简为 '),
    (', option 2 also represents\n        Plan B.', '，选项 2 也表示方案 B。'),
    ('Option 4 is the other table option, and as mentioned before, each table should have an initial value of 5 stores.\n        Since Plan B is to double the number of stores, at the end of year 1 there should be 10 stores. When you check\n        option 4, you can see that each term is double the term before.',
     '选项 4 是另一个表格选项。如前所述，每张表的初始值都应为 5 家门店。由于方案 B 要求门店数每年翻一番，第 1 年末应有 10 家门店。查看选项 4 可以发现，每一项都是前一项的两倍。'),
])
save('5-3-4-match-expressions-and-tables-with-situations', d)

# --- 5-3-5 ---
d = load('5-3-5-describe-mathematically-changes-in-growth')
B = setup(d, '5-3-5-describe-mathematically-changes-in-growth')
save('5-3-5-describe-mathematically-changes-in-growth', d)

# --- 5-3-6 ---
d = load('5-3-6-practice')
B = setup(d, '5-3-6-practice')
B['blk-00007']['zh'] = rep(B['blk-00007']['en'], [
    ('Which of the following statements are true? ', '下列哪些说法正确？'),
    ('<strong>Select two</strong>', '<strong>选出两项</strong>'),
    ('Investment A has a higher initial balance than investment B.', '投资 A 的初始余额高于投资 B。'),
    ('Investment A has a common ratio.', '投资 A 有常数比。'),
    ('Investment B has a common ratio.', '投资 B 有常数比。'),
    ('Investment A is growing by the same number of dollars each year.', '投资 A 每年增加相同数量的美元。'),
    ('Investment B is growing by the same number of dollars each year.', '投资 B 每年增加相同数量的美元。'),
    ('After 12 years, investment B will result in more money.', '12 年后，投资 B 的钱更多。'),
])
B['blk-00017']['zh'] = rep(B['blk-00017']['en'], [
    ('The population of a city is 100,000. It doubles each decade for 5 decades. ', '一座城市的人口为 100,000，每十年翻一番，共持续 5 个十年。'),
    ('<strong>Select the two</strong>', '<strong>选出两个</strong>'),
    ('expressions that represent the population of the city after 5 decades.', '表示 5 个十年后该城市人口的表达式。'),
    ('<li>32,000</li>', '<li>32,000</li>'),
    ('<li>320,000</li>', '<li>320,000</li>'),
])
B['blk-00021']['zh'] = rep(B['blk-00021']['en'], [
    ('Account C will contain more money than account D after 10 weeks.', '10 周后，账户 C 的钱会比账户 D 多。'),
    ('Account C will contain more money than account D after 7 weeks.', '7 周后，账户 C 的钱会比账户 D 多。'),
    ('Account C will never contain more money than account D.', '账户 C 的钱永远不会比账户 D 多。'),
    ('Account C will contain more money than account D after 2 weeks.', '2 周后，账户 C 的钱会比账户 D 多。'),
])
save('5-3-6-practice', d)

# --- 5-3-7 ---
d = load('5-3-7-lesson-summary')
B = setup(d, '5-3-7-lesson-summary')
B['para-00003']['zh'] = '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>'
B['list-00001']['zh'] = '''<ul id="list-00001">
        <li>利用计算和图象比较增长模式。</li>
        <li>用文字和表达式描述数值表中的模式。</li>
        <li>根据线性关系与指数关系的描述写出表达式并制作数值表。</li>
        <li>开始建立线性增长、指数增长与现实世界（尤其是财务情境）之间的联系。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.3.1: Creating a Pictorial Representation of Exponential Growth', '5.3.1：用图示表示指数增长'),
    ('In this activity, you create a pictorial representation of exponential growth.', '本活动中，你用图示表示指数增长。'),
    ('5.3.2: Exploring Different Growth Patterns', '5.3.2：探索不同的增长模式'),
    ('In this activity, you explored two growth patterns and learned that a doubling pattern eventually grows very, very large, even with a small starting value.',
     '本活动中，你探索了两种增长模式，发现即使初始值很小，翻番模式最终也会增长得非常非常大。'),
    ('5.3.2: Self Check', '5.3.2：自我检测'),
    ('5.3.2: Addition Resources', '5.3.2：补充资源'),
    ('5.3.3: Compare and Contrast Two Pattern', '5.3.3：比较与对照两种模式'),
    ('In this activity, you compared and contrasted the two patterns visually. You did this by making sense of the provided graphs and used them to answer questions in the context of the scenario. You recalled that a quantity that grows by adding the same amount at each step forms a line when plotted. Also, after viewing an example, you learned that a quantity that grows by the same ratio or factor at each step forms a curve when plotted.',
     '本活动中，你从图象上比较并对照了两种模式：理解所给图象并用它们回答情境中的问题。你回顾了每步增加相同数量的量在描点作图时形成直线；此外，通过一个例子，你学到每步按相同比或相同因子增长的量在作图时形成曲线。'),
    ('5.3.3: Self Check', '5.3.3：自我检测'),
    ('5.3.3: Addition Resources', '5.3.3：补充资源'),
    ('5.3.4: Match Expressions and Tables with Situations', '5.3.4：将表达式和表格与情境配对'),
    ('In this activity, you studied two stories characterized by different growth patterns and then matched expressions and tables with the two situations.',
     '本活动中，你研究了两个具有不同增长模式的故事，然后把表达式和表格与这两种情境配对。'),
    ('5.3.4: Self Check', '5.3.4：自我检测'),
    ('5.3.4: Addition Resources', '5.3.4：补充资源'),
    ('5.3.5: Describe Mathematically Changes in Growth', '5.3.5：用数学语言描述增长的变化'),
    ('In this activity, you described mathematically, as precisely as you could, how a population changed over time.',
     '本活动中，你尽可能精确地用数学语言描述了某个种群随时间的变化。'),
])
B['list-00008']['zh'] = '<ul id="list-00008">\n        <li>5.3.6：练习</li></ul>'
save('5-3-7-lesson-summary', d)
