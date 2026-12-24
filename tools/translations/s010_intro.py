# -*- coding: utf-8 -*-
"""S010 chapter 5 introduction."""
import sys
sys.path.insert(0, 'tools/translations')
from s010_helpers import *

slug='5-introduction'
d=load(slug); B={b['id']:b['en'] for b in d['blocks']}
chapters = [
 ('5.1', '代数表达式', 'Go to Section 5.1 Algebraic Expressions'),
 ('5.2', '一元一次方程及其应用', 'Go to Section 5.2 Linear Equations in One Variable with Applications'),
 ('5.3', '一元一次不等式及其应用', 'Go to Section 5.3 Linear Inequalities in One Variable with Applications'),
 ('5.4', '比与比例', 'Go to Section 5.4 Ratios and Proportions'),
 ('5.5', '二元一次方程与不等式的图像', 'Go to Section 5.5 Graphing Linear Equations and Inequalities'),
 ('5.6', '一元二次方程及其应用', 'Go to Section 5.6 Quadratic Equations In One Variable with Applications'),
 ('5.7', '函数', 'Go to Section 5.7 Functions'),
 ('5.8', '函数的图像', 'Go to Section 5.8 Graphing Functions'),
 ('5.9', '二元一次方程组', 'Go to Section 5.9 Systems of Linear Equations in Two Variables'),
 ('5.10', '二元一次不等式组', 'Go to Section 5.10 Systems of Linear Inequalities in Two Variables'),
 ('5.11', '线性规划', 'Go to Section 5.11 Linear Programming'),
]
outline = B['blk-00003']
for num, zh, aria in chapters:
    outline = re.sub(r'(aria-label=")'+re.escape(aria)+r'("[\s\S]*?<span class="os-number">'+re.escape(num)+r'</span>\s*<span class="os-divider"> </span>\s*<span[^>]*class="os-text">)[^<]*(</span>)',
                     lambda m: m.group(1)+'前往 '+num+' '+zh+m.group(2)+zh+m.group(3), outline)
z={
 'title-5-introduction': title2(slug, '引言'),
 'fig-00001': F(B['fig-00001'],
   '在这些代数方程中，<math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 表示不同的数。（来源：Larissa Chu，CC BY 4.0）',
   '一本便签本上写着四个方程：2 加 x 等于 5、x 等于 3、3 加 x 等于 8、x 等于 5，上面放着一支笔。'),
 'blk-00001': '<h2 class="os-title">本章大纲</h2>',
 'blk-00003': outline,
 'page_360436c3-6062-4052-a963-da2683d7fcfb_titlecreatedbycookbook': cook('360436c3-6062-4052-a963-da2683d7fcfb', B['page_360436c3-6062-4052-a963-da2683d7fcfb_titlecreatedbycookbook'], '引言'),
 'para-00001': PM(B['para-00001'], ['对许多学生来说，从算术跨入代数可能并不容易。很多学生难以接受数学中可以包含并非静止不变、而是会变化的情形。在基础算术中，像下面这样的情形：']),
 'para-00002': PM(B['para-00002'], ['是静态的，每次都会得到答案 8。然而，像下面这样的情形：']),
 'para-00003': PM(B['para-00003'], ['则可能得出许多不同的答案，因为答案取决于 ', ' 所代表的数量（数）。由于 ', ' 的值可以变化（表示不同的值），因此它被称为变量。']),
 'para-00004': PM(B['para-00004'], [
   '代数有助于更好地刻画现实生活中的情形。在上面第一个等式中，',
   ' 只能用来表示把这两个数相加的情形。例如，如果叔叔给你 5 美元、阿姨给你 3 美元，那么你总会收到 8 美元。第二个等式 ',
   ' 则能刻画更复杂的情形。例如，你想买一款售价 38 美元的游戏，但手里只有 3 美元。叔叔愿意按每小时 5 美元付钱让你为他工作。如果你已经工作了 5 小时，赚的钱够吗？如果不够，还需要工作多少小时？']),
}
save(slug, '引言', z)
