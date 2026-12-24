# -*- coding: utf-8 -*-
"""S009 contemporary-mathematics short pages (intro, key terms/concepts, videos)."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *

# ---------------- 4-introduction ----------------
slug='4-introduction'
d=load(slug)
fig=d['blocks'][1]['en']
z={
 'title-4-introduction': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">引言</span></h2>',
 'fig-00001': F(fig,
   '不同文化发展出了不同的记录数量的方法。（来源：改编自 Sandstein 的作品《瑞士阿尔卑斯山的计数木棒》，瑞士阿尔卑斯博物馆永久藏品／维基共享资源，CC BY 3.0）',
   '博物馆中陈列着羊形木制计数棒。'),
 'blk-00001': '<h2 class="os-title">本章大纲</h2>',
 'blk-00003': LI(d['blocks'][3]['en'], [
   '印度-阿拉伯位值制', '早期记数系统', '不同进制间的转换', '不同进制下的加减法', '不同进制下的乘除法']),
 'page_a8a16148-9dce-4df4-bfc5-ea652d4f34e3_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_a8a16148-9dce-4df4-bfc5-ea652d4f34e3_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">引言</span></h2>',
 'para-00001': P(d['blocks'][5]['en'], '如今，几乎所有文化都使用我们熟悉的印度-阿拉伯记数系统，它采用数字 0、1、2、3、4、5、6、7、8、9，以及以 10 的幂为基础的位值。这是较晚才出现的成果：该系统直到公元 6 或 7 世纪才发展起来，又经过一段时间才传遍世界，这意味着其他文化在其他时代不得不自行发明计数与记录数量的方法。由于文化和时代各异，计数系统也存在显著差异。农业和宗教活动需要计数与计量时间，贸易 likewise 需要计数。有些语言只有表示“一”“二”和“许多”的词；其他文化则发展出更复杂的数量表示方式，例如新几内亚的奥克萨普明人（Oksapmin）就使用了多达 27 个词来构成他们的记数系统。'.replace('likewise ','同样')),
 'para-00002': P(d['blocks'][6]['en'], '把数量以可记录的形式表示，很可能始于简单的刻痕系统：在木棒或骨头上划一道痕，就代表所计物体中的一个。今天仍能看到这种划痕记数（tally marks）。这类系统用重复符号表示多个。还有一些系统用不同符号表示不同数量，但仍保留一定的重复，例如罗马数字。'),
 'para-00003': P(d['blocks'][7]['en'], '人们还设计了其他依赖位值的系统，就像今天使用的印度-阿拉伯系统一样。不过位值系统需要数字零，而零并非一开始就被认识，其发展经历了一段时间。这些位值系统内部也有差异：有些以二十为计数单位，有些以十为单位，还有些混合使用（这又多了一个去夏威夷看看的理由）。即便到了今天，虽然我们都用十进位来使用和思考数字，计算机却是按两个一组来设计的，这要求我们换一种视角来看待记数。'),
}
save(slug, '引言', z)

# ---------------- 4-key-terms ----------------
slug='4-key-terms'
d=load(slug)
z={
 'title-4-key-terms': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">关键术语</span></h2>',
 'blk-00001': '<h3 data-type="title">\n    <span class="os-text">关键术语</span></h3>',
 'list-00008': LI(d['blocks'][2]['en'], ['数字符号', '数', '指数表达式', '底数', '指数', '位值', '十进制系统', '印度-阿拉伯记数系统', '展开式']),
 'list-00007': LI(d['blocks'][3]['en'], ['累加记数系统', '位值记数系统', '巴比伦记数系统', '玛雅记数系统', '罗马记数系统']),
 'list-00012': LI(d['blocks'][4]['en'], ['十进制', '余数', '被除数', '除数', '商']),
}
save(slug, '关键术语', z)

# ---------------- 4-key-concepts ----------------
slug='4-key-concepts'
d=load(slug)
z={
 'title-4-key-concepts': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">核心概念</span></h2>',
 'blk-00001': '<h3 data-type="title">\n    <span class="os-text">核心概念</span></h3>',
 'list-00009': LI(d['blocks'][2]['en'], [
   '指数用于表示底数的重复相乘。',
   '在算术运算中，乘方先于乘、除、加、减进行。计算乘方时，将底数自乘，次数等于指数。',
   '目前使用的记数系统是印度-阿拉伯系统。该系统中的数字依据其在数中的位置而取值，位值由数字乘以 10 的适当次幂确定。',
   '印度-阿拉伯数的展开式是每一位数字乘以该位值对应的 10 的次幂所得各项之和。']),
 'list-00008': LI(d['blocks'][3]['en'], [
   '历史上出现过许多记数系统。一种是累加系统，通过重复符号来表示更大的数；另一种是位值系统，由数字及其所在位置共同决定所表示的数量。',
   '巴比伦系统是位值系统与累加系统的结合，以 60 为底数。利用其位值结构，可以在巴比伦数与印度-阿拉伯数之间进行转换。',
   '玛雅系统也是位值系统与累加系统的结合，以 20 为底数。利用其位值结构，可以在玛雅数与印度-阿拉伯数之间进行转换。',
   '罗马系统是一种累加系统。知道每个符号所代表的值，就能在罗马数与印度-阿拉伯数之间进行转换。']),
 'list-00013': LI(d['blocks'][4]['en'], [
   '我们使用的系统是十进制系统。十进制并非唯一可用的进制。要使用其他进制，可以先列出该进制下的数字。',
   '为表明一个数是用非十进制书写的，可在数的末尾加上下标，该下标即表示这个数的进制。',
   '以小于 10 的进制书写的数使用与十进制相同的符号；而以大于 10 的进制书写时，用 A、B、C、…… 表示大于 9 的数位。',
   '要把非十进制表示的数转换为十进制数，应先将其写成展开式，再计算该表达式。',
   '要把十进制数转换为另一进制的数，需反复用新进制去除这个十进制数，各次除法所得余数便构成新进制下的各位数字。',
   '进行进制转换时可以检出常见错误。']),
 'list-00006': LI(d['blocks'][5]['en'], [
   '非十进制的加法表可用与十进制相同的方法构造，包括使用数轴。',
   '非十进制下的加法与十进制加法步骤相同，只是要使用该进制的加法表。',
   '非十进制下的减法与十进制减法步骤相同，只是要使用该进制的加法表。']),
 'list-00011': LI(d['blocks'][6]['en'], [
   '非十进制的乘法表可用与十进制相同的方法构造，包括重复加法以及使用该进制的加法表。',
   '非十进制下的乘法与十进制乘法步骤相同，只是要使用该进制的乘法表。',
   '非十进制下的基本除法与十进制基本除法步骤相同，采用“求缺因子”的方法。']),
}
save(slug, '核心概念', z)

# ---------------- 4-videos ----------------
slug='4-videos'
d=load(slug)
z={
 'title-4-videos': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">视频</span></h2>',
 'blk-00001': '<h3 data-type="title">\n    <span class="os-text">视频</span></h3>',
 'list-00010': LI(d['blocks'][2]['en'], ['指数记法']),
 'list-00009': LI(d['blocks'][3]['en'], [
   '巴比伦数与印度-阿拉伯数的相互转换', '玛雅数转换为印度-阿拉伯数', '罗马数转换为印度-阿拉伯数', '印度-阿拉伯数转换为罗马数']),
 'list-00002': LI(d['blocks'][4]['en'], ['将七进制转换为十进制', '从十进制转换为其他进制']),
}
# translate aria-labels in links too
for k in ('list-00010','list-00009','list-00002'):
    pass
labels = {
 'Exponential Notation': '指数记法',
 'Converting Between Babylonian and Hindu-Arabic numbers': '巴比伦数与印度-阿拉伯数的相互转换',
 'Converting Mayan Numbers to Hindu-Arabic Numbers': '玛雅数转换为印度-阿拉伯数',
 'Converting From Roman Numbers to Hindu-Arabic Numbers': '罗马数转换为印度-阿拉伯数',
 'Converting From Hindu-Arabic Numbers to Roman Numbers': '印度-阿拉伯数转换为罗马数',
 'Convert Base 7 to Base 10': '将七进制转换为十进制',
 'Converting from Base 10 to Another Base': '从十进制转换为其他进制',
}
for k in ('list-00010','list-00009','list-00002'):
    z[k] = re.sub(r'aria-label="([^"]+)"', lambda m: 'aria-label="' + labels.get(m.group(1), m.group(1)) + '"', z[k])
# rebuild video lists from en preserving <a> attributes
vtitles = {
 'Exponential Notation': '指数记法',
 'Converting Between Babylonian and Hindu-Arabic numbers': '巴比伦数与印度-阿拉伯数的相互转换',
 'Converting Mayan Numbers to Hindu-Arabic Numbers': '玛雅数转换为印度-阿拉伯数',
 'Converting From Roman Numbers to Hindu-Arabic Numbers': '罗马数转换为印度-阿拉伯数',
 'Converting From Hindu-Arabic Numbers to Roman Numbers': '印度-阿拉伯数转换为罗马数',
 'Convert Base 7 to Base 10': '将七进制转换为十进制',
 'Converting from Base 10 to Another Base': '从十进制转换为其他进制',
}
for bid in ('list-00010', 'list-00009', 'list-00002'):
    en = d['blocks'][[b['id'] for b in d['blocks']].index(bid)]['en']
    z[bid] = re.sub(r'(<a\b[^>]*>)([^<]*)(</a>)', lambda m: m.group(1) + vtitles.get(m.group(2), m.group(2)) + m.group(3), en)
save(slug, '视频', z)
