# -*- coding: utf-8 -*-
"""S010 chapter 4 end pages: projects, chapter review, chapter test."""
import sys
sys.path.insert(0, 'tools/translations')
from s010_helpers import *

# ---------------- 4-projects ----------------
slug='4-projects'
d=load(slug); B={b['id']:b['en'] for b in d['blocks']}
z={
 'title-4-projects': title2(slug, '项目实践'),
 'blk-00001': '<h3 data-type="title">     <span class="os-text">项目实践</span></h3>',
 'blk-00003': '<h4 data-type="title">累加记数系统</h4>',
 'para-00084': P(B['para-00084'], '上网搜索“累加记数系统”（additive number systems），会出现什么系统？'),
 'list-00007': LI(B['list-00007'], ['描述你找到的累加记数系统。']),
 'para-00085': P(B['para-00085'], '利用搜索引擎再找出三种累加记数系统。'),
 'list-00008': LI(B['list-00008'], [
   '比较并对照你找到的各个系统。例如，在使用新符号之前，一个符号最多可以重复使用多少次。',
   '列举三个仍在使用累加记数系统的场景。']),
 'blk-00005': '<h4 data-type="title">计算机与进制</h4>',
 'para-00086': P(B['para-00086'], '通过搜索确定计算机使用的是哪种进制。'),
 'para-00087': P(B['para-00087'], '人们是否曾尝试将其他进制用于计算机？'),
 'para-00088': P(B['para-00088'], '说明计算机采用该进制的原因及其合理性。'),
 'para-00089': P(B['para-00089'], '说明计算机所用进制与计算机电路之间的关系。'),
 'para-00090': P(B['para-00090'], '说明布尔逻辑与计算机所用进制之间的关系，并探讨二者为何可能是一致的。'),
 'para-00091': P(B['para-00091'], '目前有关于在计算机中使用量子比特（qubits）的研究。查一查什么是量子比特，以及它们如何提高计算速度。'),
 'blk-00007': '<h4 data-type="title">使用非十进制的其他文化</h4>',
 'para-00092': P(B['para-00092'], '通过搜索找出除巴比伦和玛雅之外，使用非十进制的三个文化。'),
 'list-00009': LI(B['list-00009'], [
   '指出每个系统所使用的进制。',
   '如果可能，探究该文化为何采用这种进制。',
   '任选其中一个系统加以说明，务必讨论它是累加系统、位值系统还是二者的结合，以及是否使用数字 0。']),
 'blk-00009': '<h4 data-type="title">零的历史</h4>',
 'para-00081': P(B['para-00081'], '利用手头任何资料，考察 0 在至少三种不同记数系统中的历史。至少说明这一发展发生在何时、为何发生，以及为什么 0 对位值制的使用至关重要。'),
 'blk-00011': '<h4 data-type="title">世界其他地区的记数系统</h4>',
 'para-00083': P(B['para-00083'], '利用手头任何资料，找出至少三种来自撒哈拉以南非洲、澳大利亚、中国或太平洋岛屿的记数系统。探究它们是位值系统、累加系统还是二者的组合，该系统的术语，是否使用 0，以及采用了什么进制（若为位值系统）。'),
}
save(slug, '项目实践', z)

# ---------------- 4-chapter-review ----------------
slug='4-chapter-review'
d=load(slug); B={b['id']:b['en'] for b in d['blocks']}
z={
 'title-4-chapter-review': title2(slug, '章节复习'),
 'blk-00001': '<h3 data-type="title">     <span class="os-text">章节复习</span></h3>',
 'blk-00003': B['blk-00003'].replace('aria-label="Go to Hindu-Arabic Positional System"', 'aria-label="前往印度-阿拉伯位值制"').replace('>Hindu-Arabic Positional System<', '>印度-阿拉伯位值制<'),
}
CR = {
 'blk-00005': [('What is the base of', '的底数是多少？'), (None, ''), (None, '')],
 'blk-00007': [('What is the exponent of', '的指数是多少？'), (None, ''), (None, '')],
 'blk-00009': [('Compute', '计算 '), (None, '。')],
 'blk-00013': [('Convert the expression', '将下式化为印度-阿拉伯数：'), (None, '。')],
 'blk-00035': [('In base 8', '在八进制中，数 '), (None, ''), (None, ' 中 3 的位值是多少？')],
 'blk-00045': [('Convert', '将 '), (None, ''), (None, ' 化为十进制数。')],
 'blk-00047': [('Convert', '将 '), (None, ''), (None, ' 化为十进制数。')],
 'blk-00049': [('Convert', '将 '), (None, ''), (None, ' 化为十进制数。')],
 'blk-00057': [('When converting', '从十进制转换为四进制时，得到的结果是 '), (None, ''), (None, '。如何判断其中出现了错误？')],
 'blk-00071': [('When adding', '在八进制下做加法得到结果 '), (None, ''), (None, '。如何判断其中出现了错误？')],
 'blk-00087': [('When multiplying', '计算 '), (None, ' 时得到结果 140。如何判断其中出现了错误？')],
}
for k, anchors in CR.items():
    z[k] = QP(B[k], anchors)
z.update({
 'blk-00011': QS(B['blk-00011'], '将印度-阿拉伯数 4,201 写成展开式。'),
 'blk-00015': QS(B['blk-00015'], '印度-阿拉伯、罗马、玛雅、巴比伦这些系统中，哪些是累加系统？'),
 'blk-00017': QS(B['blk-00017'], '印度-阿拉伯、罗马、玛雅、巴比伦这些系统中，哪些是位值系统？'),
 'blk-00019': QS(B['blk-00019'], '印度-阿拉伯、罗马、玛雅、巴比伦这些系统中，哪些使用 0？'),
 'blk-00021': QS(B['blk-00021'], '在巴比伦系统中，各位的位值以什么为基础？'),
 'blk-00023': QS(B['blk-00023'], '在玛雅系统中，各位的位值以什么为基础？'),
 'blk-00025': QS(B['blk-00025'], '将巴比伦数化为印度-阿拉伯数。'),
 'blk-00027': QS(B['blk-00027'], '将玛雅数化为印度-阿拉伯数。'),
 'blk-00029': QS(B['blk-00029'], '将罗马数字 MMCDXLVII 化为印度-阿拉伯数。'),
 'blk-00031': QS(B['blk-00031'], '将印度-阿拉伯数 394 化为罗马数字。'),
 'blk-00033': QS(B['blk-00033'], '列出五进制下从 0 到 100 的数。'),
 #CR 'blk-00035', [('In base 8', '在八进制中，数 '), (None, ' 中 3 的位值是多少？'), (None, '')]),
 'blk-00037': QS(B['blk-00037'], '十七进制系统需要多少个符号？'),
 'blk-00039': QS(B['blk-00039'], '一个数是六进制数意味着什么？'),
 'blk-00041': QS(B['blk-00041'], '十二进制系统使用哪些符号？'),
 'blk-00043': QS(B['blk-00043'], '把十进制数转换为二进制数时，位数会减少吗？'),
 #CR 'blk-00045', [('Convert', '将 '), (None, ' 化为十进制数。'), (None, '')]),
 #CR 'blk-00047', [('Convert', '将 '), (None, ' 化为十进制数。'), (None, '')]),
 #CR 'blk-00049', [('Convert', '将 '), (None, ' 化为十进制数。'), (None, '')]),
 'blk-00051': QS(B['blk-00051'], '将 459 化为八进制数。'),
 'blk-00053': QS(B['blk-00053'], '将 1198 化为十二进制数。'),
 'blk-00055': QS(B['blk-00055'], '将 38 化为二进制数。'),
 #CR 'blk-00057', [('When converting', '从十进制转换为四进制时，得到的结果是 '), (None, '。如何判断其中出现了错误？'), (None, '')]),
 'blk-00059': QS(B['blk-00059'], '构造五进制加法表。'),
 'blk-00061': QS(B['blk-00061'], '七进制系统有多少条加法规则？'),
 'blk-00063': QP(B['blk-00063'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00065': QP(B['blk-00065'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00067': QP(B['blk-00067'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00069': QP(B['blk-00069'], [('Calculate', '计算 '), (None, '。')]),
 #CR 'blk-00071', [('When adding', '在八进制下做加法得到结果 '), (None, '。如何判断其中出现了错误？'), (None, '')]),
 'blk-00073': QS(B['blk-00073'], '构造非十进制乘法表的过程是怎样的？'),
 'blk-00075': QS(B['blk-00075'], '构造七进制乘法表。'),
 'blk-00077': QS(B['blk-00077'], '三进制系统有多少条乘法规则？'),
 'blk-00079': QP(B['blk-00079'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00081': QP(B['blk-00081'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00083': QP(B['blk-00083'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00085': QP(B['blk-00085'], [('Calculate', '计算 '), (None, '。')]),
 #CR 'blk-00087', [('When multiplying', '计算 '), (None, ' 时得到结果 140。如何判断其中出现了错误？'), (None, '')]),
})
for b in d['blocks']: z.setdefault(b['id'], b['en'])
save(slug, '章节复习', z)

# ---------------- 4-chapter-test ----------------
slug='4-chapter-test'
d=load(slug); B={b['id']:b['en'] for b in d['blocks']}
z={
 'title-4-chapter-test': title2(slug, '章节测试'),
 'blk-00001': '<h3 data-type="title">     <span class="os-text">章节测试</span></h3>',
 'blk-00003': QS(B['blk-00003'], '将印度-阿拉伯数 5,789 写成展开式。'),
 'blk-00005': PGM(B['blk-00005'], [('Evaluate the expression', '计算下式：'), (None, '。')]),
 'blk-00007': PGM(B['blk-00007'], [('Rewrite', '将 '), (None, ' 改写为印度-阿拉伯数形式。')]),
 'blk-00009': QS(B['blk-00009'], '将巴比伦数化为印度-阿拉伯数。'),
 'blk-00011': QS(B['blk-00011'], '将玛雅数化为印度-阿拉伯数。'),
 'blk-00013': QS(B['blk-00013'], '巴比伦人使用的是哪种进制？'),
 'blk-00015': QS(B['blk-00015'], '罗马、巴比伦、玛雅这些系统中，哪些使用了位值？'),
 'blk-00017': QS(B['blk-00017'], '将罗马数字 MDXLVII 化为印度-阿拉伯数。'),
 'blk-00019': QS(B['blk-00019'], '九进制系统需要多少个符号？'),
 'blk-00021': QS(B['blk-00021'], '在大于 10 的进制系统中，用什么符号表示大于 9 的数位？'),
 'blk-00023': QP(B['blk-00023'], [('Convert', '将 '), (None, ''), (None, ' 化为十进制数。')]),
 'blk-00025': QP(B['blk-00025'], [('List', '列出四进制下直到 '), (None, ''), (None, ' 的所有数。')]),
 'blk-00027': QS(B['blk-00027'], '将 74 化为十二进制数。'),
 'blk-00029': QS(B['blk-00029'], '构造四进制加法表。'),
 'blk-00031': PGM(B['blk-00031'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00033': PGM(B['blk-00033'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00035': QP(B['blk-00035'], [('When calculating', '计算 '), (None, ' 时，一名学生得到 '), (None, '。如何判断出现了错误？'), (None, '')]),
 'blk-00037': QS(B['blk-00037'], '构造四进制乘法表。'),
 'blk-00039': QP(B['blk-00039'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00041': QP(B['blk-00041'], [('Calculate', '计算 '), (None, '。')]),
}
for b in d['blocks']: z.setdefault(b['id'], b['en'])
save(slug, '章节测试', z)
