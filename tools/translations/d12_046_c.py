# -*- coding: utf-8 -*-
"""D12-046 part C: 5.3.0, 5.3.1, 5.3.2, 5.3.3."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_046_core import *

def sm(h, mapping):
    """Translate text segments (including inside MathML) without touching tags."""
    parts = re.split(r'(<[^>]+>)', h)
    pat = re.compile('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)))
    for i in range(0, len(parts), 2):
        if parts[i].strip():
            parts[i] = pat.sub(lambda x: mapping[x.group(0)], parts[i])
    return ''.join(parts)

# --- 5-3-0-lesson-overview ---
d = load('5-3-0-lesson-overview')
B = setup(d, '5-3-0-lesson-overview')
B['para-00001']['zh'] = rep(B['para-00001']['en'], [
    ('In this lesson, you will encounter two different growth patterns. You will think about and compare the patterns by performing calculations and using graphs. This lesson contains many opportunities for you to notice and make use of structure, for example, noticing that ',
     '本课中，你将遇到两种不同的增长模式，并通过计算与图象来思考和比较它们。本课中有许多机会让你发现并利用结构，例如注意到 '),
    (' can be expressed as ', ' 可以表示为 '),
    ('.', '。'),
])
B['para-00002']['zh'] = '你将通过表格考察两类模式：一类的特征是具有公差，另一类的特征是具有公比。随后你会把不同的表示形式与两个情境配对，借此体会表达式中的结构。'
B['list-00001']['zh'] = '''<ul id="list-00001">
  <li>利用计算和图象比较增长模式。</li>
  <li>用文字和表达式描述数值表中的模式。</li>
  <li>根据线性关系与指数关系的描述写出表达式并制作数值表。</li>
  <li>开始建立线性增长、指数增长与现实世界（尤其是财务情境）之间的联系。</li></ul>'''
B['list-00002']['zh'] = rep(B['list-00002']['en'], [
    ('5.3.1: Creating a Pictorial Representation of Exponential Growth', '5.3.1：用图示表示指数增长'),
    ('5.3.2: Exploring Different Growth Patterns', '5.3.2：探索不同的增长模式'),
    ('5.3.2: Self Check', '5.3.2：自我检测'),
    ('5.3.2: Additional Resources', '5.3.2：补充资源'),
    ('5.3.3: Compare and Contrast Two Patterns', '5.3.3：比较与对照两种模式'),
    ('5.3.3: Self Check', '5.3.3：自我检测'),
    ('5.3.3: Additional Resources', '5.3.3：补充资源'),
    ('5.3.4: Match Expressions and Tables with Situations', '5.3.4：将表达式和表格与情境配对'),
    ('5.3.4: Self Check', '5.3.4：自我检测'),
    ('5.3.4: Additional Resources', '5.3.4：补充资源'),
    ('5.3.5: Describe Mathematically Changes in Growth', '5.3.5：用数学语言描述增长的变化'),
])
B['list-00006']['zh'] = '<ul id="list-00006">\n  <li>5.3.6：练习</li>\n  <li>5.3.7：课程小结</li></ul>'
save('5-3-0-lesson-overview', d)

# --- 5-3-1-creating-a-pictorial-representation-of-exponential-growth ---
d = load('5-3-1-creating-a-pictorial-representation-of-exponential-growth')
B = setup(d, '5-3-1-creating-a-pictorial-representation-of-exponential-growth')
B['para-00002']['zh'] = '培养皿里有一些细菌。每小时，每个细菌都会分裂成 3 个细菌。'
B['para-00003']['zh'] = '这张图展示了第 0 小时和第 1 小时的一个细菌。请画出第 2 小时和第 3 小时的情形。'
save('5-3-1-creating-a-pictorial-representation-of-exponential-growth', d)

# --- 5-3-2-exploring-different-growth-patterns ---
d = load('5-3-2-exploring-different-growth-patterns')
B = setup(d, '5-3-2-exploring-different-growth-patterns')
B['para-00001']['zh'] = '你正沿着海滩散步，脚趾碰到了一个硬物。你伸手抓住一个把手，拉出了一盏灯！灯上满是沙子，你用毛巾拂去沙尘。啪！一位精灵出现了。'
B['para-00002']['zh'] = '他对你说：“谢谢你把我从那个瓶子里放出来！我都快得幽闭恐惧症了。你可以从这两个钱袋中选一个作为奖励。”'
B['list-00001']['zh'] = rep(B['list-00001']['en'], [
    ('Purse A, which contains $1,000 today. If you leave it alone, it will contain $1,200 tomorrow (by magic). The next day, it will be $1,400. This pattern of an additional $200 per day will continue.',
     '钱袋 A：今天装有 1,000 美元。不动它的话，明天（凭魔法）会变成 1,200 美元，后天是 1,400 美元，每天增加 200 美元的模式会一直持续。'),
    ('Purse B, which contains 1 penny today. Leave that penny in there because tomorrow it will (magically) turn into 2 pennies. The next day, there will be 4 pennies. The amount in the purse will continue to double each day.',
     '钱袋 B：今天装有 1 美分。把这一美分留在里面，明天它会（凭魔法）变成 2 美分，后天变成 4 美分，钱袋里的金额每天都会翻倍。'),
])
B['para-00015']['zh'] = '5. 精灵后来补充说，他会让每个钱袋里的钱增长三周。'
B['para-00025']['zh'] = '坚毅（grit）是指为实现长期目标而抱有的热情与毅力。'
B['para-00026']['zh'] = '想一想你目前的坚毅程度。下列陈述符合你的情况吗？'
B['list-00002']['zh'] = '<ul id="list-00002">\n          <li> 挫折不会让我气馁太久。 </li>\n          <li> 我从不停止努力以求进步。 </li></ul>'
B['para-00030']['zh'] = '下面的表格分别刻画了四个不同的函数，它们都呈现增长。哪一个的增长模式与其他三个不同？'
for k in ('blk-00009', 'blk-00011', 'blk-00013', 'blk-00015'):
    B[k]['zh'] = sm(B[k]['en'], {'x': 'x', 'y': 'y'})
B['para-00031']['zh'] = ('判断增长方式有几种检验方法。给出表格时，可以画出各自的图象，也可以检查变化率。'
    '线性函数的变化率恒定，相邻项具有 <span data-type="term" class="glossary-tooltip" id="term-00001" group-by="c">公差</span>。'
    '公差是加到或减自相邻项以得到下一项的数值。指数函数具有 '
    '<span data-type="term" class="glossary-tooltip" id="term-00002" group-by="c">恒定比值</span>（即公比）。'
    '恒定比值是乘或除相邻项以得到下一项的数值。')
B['list-00004']['zh'] = sm(B['list-00004']['en'], {
    'Table A is linear and has a slope of 8 since the change in ': '表 A 是线性的，斜率为 8，因为 ',
    ' is 8 and the change in ': ' 的变化量是 8，而 ',
    ' is 1.': ' 的变化量是 1。',
    'Table B is also linear because the change in ': '表 B 也是线性的，因为 ',
    ' is 16 and the change in ': ' 的变化量是 16，而 ',
    ' is 2 for a slope of 8.': ' 的变化量是 2，斜率为 8。',
    'Table C is an example of an exponential function. There is a common ratio instead of\n            a common difference. Notice that each ': '表 C 是指数函数的一个例子。它具有公比而非公差。注意每个 ',
    '-term is 4 times the\n            previous term. Therefore, the common ratio is 4.': ' 项都是前一项的 4 倍，因此公比为 4。',
    'Table D is also linear with a common difference of 4.': '表 D 也是线性的，公差为 4。',
})
B['para-00032']['zh'] = '表 C 是唯一的指数函数，而表 A、B、D 都是线性的，因此它的增长模式与其他三个不同。'
B['blk-00017']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">探索线性增长与指数增长</span></h4>'
B['para-00033']['zh'] = '下表显示的是游泳池开始注水后，不同时刻池内水的高度（单位：厘米）。'
B['para-00037']['zh'] = '说明你如何判断。'
B['para-00041']['zh'] = '该表格表示哪一类函数？'
save('5-3-2-exploring-different-growth-patterns', d)

# --- 5-3-3-compare-and-contrast-two-patterns ---
d = load('5-3-3-compare-and-contrast-two-patterns')
B = setup(d, '5-3-3-compare-and-contrast-two-patterns')
B['para-00001']['zh'] = '这些图象展示了两个钱袋中金额的变化。记住：钱袋 A 从 1,000 美元开始，每天增加 200 美元；钱袋 B 从 0.01 美元开始，每天翻倍。'
B['blk-00009']['zh'] = '<h4 data-type="title"> 比较与对照图象</h4>'
B['para-00028']['zh'] = '比较并对照 ' + re.findall(r'(<span class="os-math-in-para">.*?</span>)', B['para-00028']['en'], re.S)[0] + ' 与 ' + re.findall(r'(<span class="os-math-in-para">.*?</span>)', B['para-00028']['en'], re.S)[1] + ' 的图象。'
B['para-00029']['zh'] = '要比较并对照这两个函数的图象，首先得把它们画出来。'
B['blk-00011']['zh'] = sm(B['blk-00011']['en'], {'x': 'x', 'y': 'y'})
B['blk-00013']['zh'] = sm(B['blk-00013']['en'], {'x': 'x', 'y': 'y'})
B['para-00030']['zh'] = sm(B['para-00030']['en'], {
    'Both equations have a 2 and an ': '两个方程中都含有 2 和 ',
    ' in them, but in ': '，但在 ',
    ', ': ' 中，',
    ' is multiplied by 2, and in ': ' 乘以 2；而在 ',
    ', 2 is\n          the base and ': ' 中，2 是底数，',
    ' is the exponent. If you graph\n          the equations together on the same grid, it makes it easier to discuss the key features\n          and compare the graphs.': ' 是指数。若把两个方程画在同一坐标网格上，就更容易讨论关键特征并比较图象。',
})
B['list-00001']['zh'] = sm(B['list-00001']['en'], {
    'The graphs intersect at ': '两条图象相交于 ',
    ' and ': ' 和 ',
    '.': '。',
    ' has a ': ' 的 ',
    '-intercept of ': ' 轴截距为 ',
    'When ': '当 ',
    ' is greater than ': ' 大于 ',
    ', ': '，',
})
B['blk-00015']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">比较与对照图象</span></h4>'
B['para-00032']['zh'] = '比较并对照 ' + re.findall(r'(<span class="os-math-in-para">.*?</span>)', B['para-00032']['en'], re.S)[0] + ' 与 ' + re.findall(r'(<span class="os-math-in-para">.*?</span>)', B['para-00032']['en'], re.S)[1] + ' 的图象。'
save('5-3-3-compare-and-contrast-two-patterns', d)

sync_counts()
