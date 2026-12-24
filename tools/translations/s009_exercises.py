# -*- coding: utf-8 -*-
"""S009 chapter review & chapter test (preserve MathML, translate prose)."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *

def QP(en, zh):
    """Translate a question-stem with prose text nodes while keeping <math> intact."""
    return re.sub(r'(<div data-type="question-stem">)([\s\S]*)(</div>)',
                  lambda m: m.group(1) + PGM(m.group(2), zh) + m.group(3), en, count=1)

def QS(en, zh, br=False):
    """Replace the whole inner HTML of a question-stem (for pure-text questions)."""
    return re.sub(r'(<div data-type="question-stem">)([\s\S]*)(</div>)',
                  lambda m: m.group(1) + (zh if br else '<br>\n'+zh) + m.group(3), en, count=1)

# ---------------- 3-chapter-review ----------------
slug='3-chapter-review'
d=load(slug)
B={b['id']:b['en'] for b in d['blocks']}
z={
 'title-3-chapter-review': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">章节复习</span></h2>',
 'blk-00001': '<h3 data-type="title">\n    <span class="os-text">章节复习</span></h3>',
 'blk-00003': re.sub(r'(<span class="os-text">)[^<]*(</span>)', r'\1质数与合数\2',
                     re.sub(r'aria-label="Go to [^"]*"', 'aria-label="前往质数与合数"', B['blk-00003'])),
 'blk-00005': QS(B['blk-00005'], '判断下列每个数是质数、合数还是两者都不是：<br>\n201、34、17、1、37。', br=True),
 'blk-00007': QS(B['blk-00007'], '求 500 的质因数分解。'),
 'blk-00009': QS(B['blk-00009'], '求 80 和 340 的最大公约数。'),
 'blk-00011': QS(B['blk-00011'], '求 30、40 和 70 的最大公约数。'),
 'blk-00013': QS(B['blk-00013'], '求 45 和 60 的最小公倍数。'),
 'blk-00015': QS(B['blk-00015'], '贝拉和 JJ 在动物园做志愿者。贝拉每 8 天去一次，JJ 每 14 天去一次。两次共同志愿服务之间相隔多少天？'),
 'blk-00017': QP(B['blk-00017'], [('Identify', '找出下列列表中所有的整数：'), (None, '。')]),
 'blk-00019': QP(B['blk-00019'], [('Plot', '在同一条数轴上标出下列各数：<br>'), (None, '。')]),
 'blk-00021': QS(B['blk-00021'], '哪两个数的绝对值是 18？'),
 'blk-00023': QP(B['blk-00023'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00025': QP(B['blk-00025'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00027': QP(B['blk-00027'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00029': QS(B['blk-00029'], '6 名学生合租一所房子。每月总租金（含暖气和电费）为 3,120 美元。若每人平均分摊，每名学生需付多少钱？'),
 'blk-00031': QP(B['blk-00031'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00033': QP(B['blk-00033'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00035': B['blk-00035'].replace('<div data-type="question-stem">', '<div data-type="question-stem">计算 '),
 'blk-00037': B['blk-00037'].replace('<div data-type="question-stem">', '<div data-type="question-stem">计算 '),
 'blk-00039': B['blk-00039'].replace('<div data-type="question-stem">', '<div data-type="question-stem">计算 '),
 'blk-00041': QP(B['blk-00041'], [('Reduce', '将 '), (None, ' 化为最简分数。')]),
 'blk-00043': QP(B['blk-00043'], [('Convert', '将 '), (None, ' 化为带分数并约至最简。')]),
 'blk-00045': QP(B['blk-00045'], [('Convert', '将 '), (None, ' 化为小数形式。')]),
 'blk-00047': QP(B['blk-00047'], [('Convert', '将 '), (None, ' 化为小数形式。')]),
 'blk-00049': QP(B['blk-00049'], [('Calculate', '计算 '), (None, ' 并约至最简。')]),
 'blk-00051': QP(B['blk-00051'], [('Compute', '计算 '), (None, ' 并约至最简。')]),
 'blk-00053': QS(B['blk-00053'], '求 400 的 30%。'),
 'blk-00055': QS(B['blk-00055'], '18 是 40 的百分之几？'),
 'blk-00057': QS(B['blk-00057'], '芬尼根教授的科幻课程共有 60 名学生，其中 15% 表示读过《银河系漫游指南》。有多少名学生读过这本书？'),
 'blk-00059': QP(B['blk-00059'], [('Simplify', '将平方根化为最简形式：'), (None, '。')]),
 'blk-00061': QP(B['blk-00061'], [('Calculate', '不用计算器计算 '), (None, '。若无法计算，请说明理由。')]),
 'blk-00063': QP(B['blk-00063'], [('Calculate', '不用计算器计算 '), (None, '。若无法计算，请说明理由。')]),
 'blk-00065': QP(B['blk-00065'], [('Rationalize', '将 '), (None, ' 的分母有理化，并化简分数。')]),
 'blk-00067': QP(B['blk-00067'], [('Find', '求 '), (None, ' 的共轭式，并求 '), (None, ' 与其共轭式的乘积。')]),
 'blk-00069': QP(B['blk-00069'], [('Rationalize', '将 '), (None, ' 的分母有理化，并化简分数。')]),
 'blk-00071': QP(B['blk-00071'], [('Identify', '将下列列表中的数分别归为自然数、整数、有理数或实数：'), (None, '、−0.43、18、−43、'), (None, '。')]),
 'blk-00073': QP(B['blk-00073'], [('Identify', '指出下列等式所体现的实数性质：'), (None, '。')]),
 'blk-00075': QP(B['blk-00075'], [('Identify', '指出下列等式所体现的实数性质：'), (None, '。')]),
 'blk-00077': QP(B['blk-00077'], [('Identify', '指出下列等式所体现的实数性质：'), (None, '。')]),
 'blk-00079': QP(B['blk-00079'], [('Identify', '指出下列等式所体现的实数性质：'), (None, '。')]),
 'blk-00081': QP(B['blk-00081'], [('Use', '用心算计算 '), (None, '。')]),
 'blk-00083': QS(B['blk-00083'], '求 74 除以 9 的余数（模 9）。'),
 'blk-00085': QP(B['blk-00085'], [('Use', '用钟表算术计算 '), (None, '。')]),
 'blk-00087': QP(B['blk-00087'], [('Use', '用钟表算术计算 '), (None, '。')]),
 'blk-00089': QS(B['blk-00089'], '今天是星期三。44 天后是星期几？'),
 'blk-00091': QS(B['blk-00091'], '现在是 4:00。100 小时后是几点？'),
 'blk-00093': QS(B['blk-00093'], 'Acuriguard 公司的保安每 4 天提交一次校园活动报告。如果他们在星期一提交报告，那么再提交 10 次报告后是星期几？'),
 'blk-00095': QP(B['blk-00095'], [('Use', '用指数运算法则化简 '), (None, '。')]),
 'blk-00097': QP(B['blk-00097'], [('Use', '用指数运算法则化简 '), (None, '。')]),
 'blk-00099': QP(B['blk-00099'], [('Use', '用指数运算法则化简 '), (None, '。')]),
 'blk-00101': QP(B['blk-00101'], [('Use', '用指数运算法则化简 '), (None, '。')]),
 'blk-00103': QP(B['blk-00103'], [('Use', '用指数运算法则化简 '), (None, '。')]),
 'blk-00105': QP(B['blk-00105'], [('Use', '用指数运算法则化简 '), (None, '。')]),
 'blk-00107': QP(B['blk-00107'], [('Rewrite', '将 '), (None, ' 改写为不含分母的形式。')]),
 'blk-00109': QP(B['blk-00109'], [('Rewrite', '将 '), (None, ' 改写为不含负指数的形式。')]),
 'blk-00111': QP(B['blk-00111'], [('Convert', '将 '), (None, ' 化为科学记数法。')]),
 'blk-00113': QP(B['blk-00113'], [('Convert', '将 '), (None, ' 化为普通记数法。')]),
 'blk-00115': QP(B['blk-00115'], [('Convert', '将 '), (None, ' 化为科学记数法。')]),
 'blk-00117': QP(B['blk-00117'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00119': QP(B['blk-00119'], [('Calculate', '计算 '), (None, '。')]),
 'blk-00121': QS(B['blk-00121'], '六分仪座矮椭球星系的直径为 8,400 光年（ly）。用科学记数法表示该直径。'),
 'blk-00123': QP(B['blk-00123'], [('The', '网罟座 II 星系的直径为 '), (None, ' 光年（ly），而仙女座星系的直径为 '), (None, '。仙女座星系比网罟座 II 星系大多少倍？')]),
 'blk-00125': QS(B['blk-00125'], '求下列数列的公差：{19, 13, 7, 1, −5, …}。'),
 'blk-00127': QP(B['blk-00127'], [('Find', '已知等差数列的首项 '), (None, '、公差 '), (None, '，求第 25 项 '), (None, '。')]),
 'blk-00129': QP(B['blk-00129'], [('Find', '已知等差数列的第 8 项 '), (None, '、第 15 项 '), (None, '，求其首项和公差。')]),
 'blk-00131': QP(B['blk-00131'], [('Find', '已知等差数列的首项 '), (None, '、公差 '), (None, '，求前 30 项之和 '), (None, '。')]),
 'blk-00133': QS(B['blk-00133'], '杰姆把 5 枚便士叠成一摞，每天再往这摞里加 3 枚。10 天后这摞里有多少枚便士？'),
 'blk-00135': QS(B['blk-00135'], '求下列等比数列的公比：{6, 18, 54, 162, …}。'),
 'blk-00137': QP(B['blk-00137'], [('Find', '已知等比数列的首项 '), (None, '、公比 '), (None, '，求第 6 项 '), (None, '。')]),
 'blk-00139': QP(B['blk-00139'], [('Find', '已知等比数列的首项 '), (None, '、公比 '), (None, '，求前 12 项之和 '), (None, '。')]),
 'blk-00141': QS(B['blk-00141'], '卡罗兰和泰勒存入 8,500 美元到一个按年复利 5.5% 计息的账户。若此后不再存入任何钱，15 年后账户里会有多少钱？'),
 'blk-00143': QP(B['blk-00143'], [('The', '2013 年电子书总销量为 2.42 亿册（'), (None, '）。此后每年销量下降 3%（'), (None, '）。2013 年至 2022 年间共售出多少册电子书？')]),
}
save(slug, '章节复习', z)

# ---------------- 3-chapter-test ----------------
slug='3-chapter-test'
d=load(slug)
B={b['id']:b['en'] for b in d['blocks']}
z={
 'title-3-chapter-test': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">章节测验</span></h2>',
 'blk-00001': '<h3 data-type="title">\n    <span class="os-text">章节测验</span></h3>',
 'blk-00003': QS(B['blk-00003'], '求 300 的质因数分解。'),
 'blk-00005': QS(B['blk-00005'], '要用瓷砖铺满一块 650 cm × 1,200 cm 的区域。若所用瓷砖都必须是整块，最大可用多大边长的正方形瓷砖？'),
 'blk-00007': QP(B['blk-00007'], [('Calculate', '计算下列各式：'), (None, '。')]),
 'blk-00009': QS(B['blk-00009'], 'PEMDAS 代表什么？'),
 'blk-00011': QS(B['blk-00011'], '大卫的退税金额为 1,560 美元。他决定花掉退税的 20%。大卫花了多少钱？'),
 'blk-00013': QP(B['blk-00013'], [('Convert', '将 '), (None, ' 化为带分数。')]),
 'blk-00015': QP(B['blk-00015'], [('Convert', '将 '), (None, ' 化为整数分数。')]),
 'blk-00017': QP(B['blk-00017'], [('Simplify', '化简下列平方根：'), (None, '。')]),
 'blk-00019': QP(B['blk-00019'], [('What', '求 '), (None, ' 的共轭式？')]),
 'blk-00021': QP(B['blk-00021'], [('Rationalize', '将 '), (None, ' 的分母有理化。')]),
 'blk-00023': QS(B['blk-00023'], '哪两个数的集合构成实数集？'),
 'blk-00025': QP(B['blk-00025'], [('Which', '下列等式体现了实数的哪条性质：'), (None, '？')]),
 'blk-00027': QS(B['blk-00027'], '乔丽塔认为她和家人开车去度假需要 30 小时。若他们在 2:00 出发，应该在几点到达（忽略上午／下午）？'),
 'blk-00029': QS(B['blk-00029'], '假设肠道内某细菌的世代时间（分裂所需时间）为 16 小时。若它在 4:00 第一次分裂，那么此后第 80 次分裂时是几点？'),
 'blk-00031': QP(B['blk-00031'], [('Simplify', '化简 '), (None, '。')]),
 'blk-00033': QP(B['blk-00033'], [('The', '月球距地球 '), (None, ' 米，一张一美元纸币的厚度为 '), (None, ' 米。若能将一美元纸币完美堆叠，需要多少张才能到达月球？')]),
 'blk-00035': QS(B['blk-00035'], '一张长桌可坐 8 人：每侧 3 人、两端各 1 人。若把第二张桌子首尾相接拼上，则可坐 14 人：每侧 6 人、两端各 1 人；每再加一张桌子就多坐 6 人。把 10 张这样的桌子首尾相接，一共可坐多少人？'),
 'blk-00037': QS(B['blk-00037'], '剧院第一排有 25 个座位，之后每排比前一排多 2 个座位。若剧院共有 80 排，总共可容纳多少人？'),
 'blk-00039': QS(B['blk-00039'], '爱丽丝将 2,500 美元存入一张按年复利 6% 计息的债券。20 年后这张债券价值多少？'),
 'blk-00041': QS(B['blk-00041'], '首项为 5、公比为 3 的等比数列的第 15 项是多少？'),
}
save(slug, '章节测验', z)
