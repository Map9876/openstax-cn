# -*- coding: utf-8 -*-
"""S009 section 4.1 Hindu-Arabic Positional System."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *
from s009_helpers import QP, QS

slug='4-1-hindu-arabic-positional-system'
d=load(slug)
B={b['id']:b['en'] for b in d['blocks']}
z={
 'title-4-1-hindu-arabic-positional-system': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">4.1 印度-阿拉伯位值制</span></h2>',
 'page_c0ee35ee-fd76-454b-8da8-1691a1fe7de1_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_c0ee35ee-fd76-454b-8da8-1691a1fe7de1_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">4.1 印度-阿拉伯位值制</span></h2>',
 'fig-00001': F(B['fig-00001'],
   '图 4.2 这份手稿是印度数字早期的一个实例。（来源：改编自《巴克沙利手稿》，牛津大学博德利图书馆／公有领域）',
   '展示印度数字的手稿。'),
 'blk-00001': '<h3 data-type="title">学习目标</h3>',
 'para-00001': P(B['para-00001'], '完成本节学习后，你应能够：'),
 'list-00001': LI(B['list-00001'], ['计算指数表达式。', '将印度-阿拉伯数写成展开式。', '将展开式表示的数化为印度-阿拉伯数。']),
 'para-00002': P(B['para-00002'], '现代的计数与计算系统未必是自然形成的。用不同符号表示不同数量或数目，是相对较晚的发明。在漫长的人类历史中，用刻痕或圆点逐个标记所计物品一直是常规做法。现代系统不再用重复符号表示一个事物的多个，而是用数字在<span data-type="term" id="term-00001" group-by="n">数字符号</span>中的位置来决定该数字所代表的值。数字符号是用于表示数的符号；<span data-type="term" id="term-00002" group-by="n">数</span>则是表示数量或数目的抽象概念。'),
 'para-00003': P(B['para-00003'], '分清数字符号与数的区别很重要。就像一个人可以有多个称呼，如哥哥、父亲、丈夫、叔叔，指的都是同一个人约翰·史密斯。这个人约翰·史密斯就是“数”，而哥哥、父亲、丈夫、叔叔这些称呼就是“数字符号”。'),
 'blk-00003': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">印度-阿拉伯数字</span></h4>',
 'para-00005': P(B['para-00005'], '我们用于计数与计算的系统采用以 10 的幂为基础的位值。本节复习指数与位值制。'),
 'blk-00005': '<h3 data-type="title">计算指数表达式</h3>',
 'para-00006': PM(B['para-00006'], [
   '大多数现代记数系统都依赖位值，即所表示的数量不仅取决于数字本身，还取决于该数字在数中的位置。位值是某个特定数的幂，因此大多数记数系统实际上都是指数表达式。',
   '指数表达式',
   '是任何含有指数的数学表达式。计算这样的表达式就是求出它的值。本章将使用正整数指数。在此之前，先回顾一下指数及其含义。假设要把一个数自乘若干次，记这个数为 ',
   '，自乘的次数为 ',
   '。记该乘法为 ',
   '。我们说 ',
   '，即',
   '底数',
   '，升到 ',
   ' 次幂，即',
   '指数',
   '。例如，把 13 自乘八次，写作 ',
   '，读作“13 的 8 次幂”。']),
 'para-00007': P(B['para-00007'], '计算指数表达式时，要牢记运算顺序。按照运算顺序规则，先算括号内的计算，再算乘方，然后算乘除，最后算加减。'),
 'blk-00007': '<h4 data-type="title">计算指数表达式</h4>',
 'para-00009': P(B['para-00009'], '计算下列指数表达式。'),
 'blk-00015': '<h3 data-type="title">将印度-阿拉伯数写成展开式</h3>',
 'blk-00017': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">库苏马普拉的阿耶波多与婆罗摩笈多</span></h4>',
 'blk-00019': '<h4 data-type="title">把数写成展开式</h4>',
 'para-00011': P(B['para-00011'], '看到数 738 并把它读出来时，你会说什么？你大概会说“七百三十八”，同时纳闷问这个问题究竟有什么意义。你不会说“七、三、八”。学龄前儿童可能会那么说。这是否让你好奇，为什么？'),
 'para-00012': P(B['para-00012'], '原因是你学过<span data-type="term" id="term-00004" group-by="p">位值</span>，也就是数中各位数字的位置决定了这些数字的值。你知道在三位数中，第一位是百位，第二位是十位，最后一位是个位。这些位值依赖 10 的幂，因此该记数系统是<span data-type="term" id="term-00005" group-by="b">十进制系统</span>。'),
 'para-00013': P(B['para-00013'], '正是这种位值观念使我们的记数系统如此有用。你还学过<span data-type="term" id="term-00006" group-by="H">印度-阿拉伯记数系统</span>。该系统使用数字 0、1、2、3、4、5、6、7、8、9，并以 10 的幂为基础采用位值，至今仍在使用。'),
 'para-00014': PM(B['para-00014'], [
   '用这些位值来写一个数，就是把它写成',
   '展开式',
   '。对于一个 ',
   ' 位数，展开式是第一位数字乘以 10 的 ',
   ' 减 1 次幂，再加上其后每位数字乘以比前一 10 的幂少 1 次的 10 的幂。例如，数 738 可写为 ',
   '。']),
 'para-00015': PM(B['para-00015'], [
   '那么四位数，如 5,825 呢？读出来是“五千八百二十五”。写成展开式就是 ',
   '。注意，最大指数比位数少 1，且随着数位向右移动，指数依次减 1。']),
 'para-00017': P(B['para-00017'], '将下列各数写成展开式。'),
 'blk-00027': '<h3 data-type="title">将展开式表示的数化为印度-阿拉伯数</h3>',
 'blk-00029': '<h4 data-type="title">把展开式表示的数化为印度-阿拉伯数</h4>',
 'para-00026': P(B['para-00026'], '从展开式化回印度-阿拉伯数，是把数展开的逆过程，等价于计算该指数表达式的值。'),
 'para-00027': P(B['para-00027'], '将下列各式化为印度-阿拉伯数。'),
 'blk-00037': '<h3 data-type="title">检验理解</h3>',
 'blk-00047': '<h3 data-type="title">4.1 节练习</h3>',
 'blk-00039': QS(B['blk-00039'], '什么是位值制？'),
 'blk-00041': QP(B['blk-00041'], [('Evaluate', '计算下列指数表达式：'), (None, '。')]),
 'blk-00043': QS(B['blk-00043'], '把下列数写成展开式：45,209。'),
 'blk-00045': QS(B['blk-00045'], '在我们的记数系统中，哪个数决定了各位数字的值？'),
 'blk-00047': QS(B['blk-00047'], '数字符号与数有何区别？'),
 'blk-00049': QP(B['blk-00049'], [('Express', '把下式表示为印度-阿拉伯数：'), (None, '。')]),
 'blk-00053': QS(B['blk-00053'], '一个系统称为位值制意味着什么？'),
 'blk-00055': QS(B['blk-00055'], '在今天我们使用的系统中，各位的位值以哪个数为基础？'),
 'blk-00057': QS(B['blk-00057'], '数字符号与数有何区别？'),
 'blk-00059': QS(B['blk-00059'], '是什么把数字符号与数联系起来？'),
}
# All remaining blocks are pure math or numeric question-stems -> keep markup unchanged
for b in d['blocks']:
    z.setdefault(b['id'], b['en'])
save(slug, '4.1 印度-阿拉伯位值制', z)
