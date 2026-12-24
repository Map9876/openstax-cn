# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *

S = '3-3-order-of-operations'
d = load(S)
by = {}
by['title-3-3-order-of-operations'] = head(S, '', '3.3 运算顺序')[f'title-{S}']
by['page_0e424591-ed1d-485b-8c2a-cc58dacf0177_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_0e424591-ed1d-485b-8c2a-cc58dacf0177_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">3.3</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">运算顺序</span></h2>'
by['fig-00001'] = F(d['blocks'][2]['en'], '计算器可能会自动按运算顺序处理计算。（来源：Leonid Mamchenkov/Flickr 作品“Precision”，CC BY 2.0）', '笔记本上写着一道数学计算题，旁边放着计算器和钢笔。')
by['para-00001'] = P(d['blocks'][3]['en'], '完成本模块后，你应能够：')
by['list-00001'] = O(d['blocks'][4]['en'], ['运用运算顺序化简表达式。', '运用含括号等分组符号的运算顺序化简表达式。'])
by['para-00002'] = P(d['blocks'][5]['en'], '算 否 定 确 保 有 人 期 待 规 则 明 确 我 们 所 需 要 做 的 事 情 首 先 计 算 它 们 应 该 被 计 算。')
by['para-00003'] = P(d['blocks'][6]['en'], '你大概读完这句话也摸不着头绪。它似乎与计算有关，又像是在谈需求，甚至可能一边读一边试图把词序重新排列成你认为合理的顺序。这句话之所以讲不通，是因为词语没有遵循你预期的顺序。如果重新排列，原意是“为确保每个人都按同一规则计算，我们需要明确规定哪些运算应先进行”。否则，各人可能得到不同答案。')
by['para-00004'] = PGM(d['blocks'][7]['en'], [
 ('Similarly, when working with math expressions', '同样，在处理数学表达式和方程时，若不遵循'), ('order of operations', '运算顺序'),
 (', arithmetic expressions make no sense.', '规则，算术表达式就会变得无法理解。哪怕一个简单表达式，若没有规则告诉我们先算什么，也会产生歧义。例如'),
 (' can be calculated in many ways.', '可以有多种算法：你可能得到 5,184，也可能得到 80 或 96。问题在于，没有一套人人遵守的规则，就无法确定哪个结果正确。'),
])
by['blk-00001'] = h3(d['blocks'][8]['en'], '运用运算顺序化简表达式')
by['para-00005'] = P(d['blocks'][9]['en'], '执行数学运算的先后顺序是一种约定，使任何人都能正确计算。该顺序可用缩写 EMDAS 记忆：指数（Exponents）、乘法（Multiplication）、除法（Division）、加法（Addition）、减法（Subtraction）。')
by['para-00006'] = P(d['blocks'][10]['en'], '那么 EMDAS 告诉我们该怎么做？在一个算式中，从左到右先计算所有指数。指数算完后，再从左到右逐次计算乘法和除法。乘法与除法在同一优先级上，因此在此步骤遇到哪一个就计算哪一个。乘除完成后，再从左到右逐次计算加法和减法；加法与减法同样同级。')
by['blk-00003'] = h3(d['blocks'][11]['en'], '运用两种运算顺序')
by['blk-00005'] = Q(d['blocks'][12]['en'], '计算 43 + 18 × 15。')
by['blk-00007'] = h3(d['blocks'][13]['en'], '运用两种运算顺序')
by['blk-00009'] = Q(d['blocks'][14]['en'], '计算 60² / 50。')
by['blk-00011'] = h3(d['blocks'][15]['en'], '运用三种运算顺序')
by['blk-00013'] = Q(d['blocks'][16]['en'], '计算 3 × 6³ − 18。')
by['para-00029'] = P(d['blocks'][17]['en'], '即使待计算的表达式更复杂，我们仍按 EMDAS 的顺序执行运算。')
by['blk-00015'] = h3(d['blocks'][18]['en'], '运用八种运算顺序')
by['para-00031'] = P(d['blocks'][19]['en'], '正确应用运算顺序计算下列各题：')
by['blk-00017'] = Q(d['blocks'][20]['en'], '正确应用运算顺序计算：13 + 3⁴ × 8 / 6 × 5² − 3 × 4。')
by['blk-00019'] = h3(d['blocks'][21]['en'], '运用六种运算顺序')
by['para-00048'] = P(d['blocks'][22]['en'], '正确应用运算顺序规则准确计算下列各题：')
by['blk-00021'] = Q(d['blocks'][23]['en'], '正确应用运算顺序规则准确计算：12 / (−4) + 8 × 9 / 12 × 2³ − 24 × 25 / 10。')
by['blk-00023'] = h3(d['blocks'][24]['en'], '运用运算顺序')
by['blk-00025'] = Q(d['blocks'][25]['en'], '正确应用运算顺序规则准确计算：3 × 4³ × 7 + 24 / 6 × 7² − 9 / 3 × 8。')
by['blk-00027'] = h3(d['blocks'][26]['en'], '运用含分组符号的运算顺序')
by['para-00066'] = P(d['blocks'][27]['en'], '我们已经学习了如何用 EMDAS 表示运算顺序来正确计算表达式。但有时可能希望乘法先于指数，或减法先于除法。要表示某项运算不按常规顺序执行，就把它放进括号中。出现括号时，先计算括号内的运算。加上括号可以彻底改变一个表达式的结果。')
by['para-00067'] = PGM(d['blocks'][28]['en'], [
 ('As said previously, parentheses indicate', '如前所述，括号表示某些运算应按标准运算顺序之外的方式执行。例如，若想在平方之前先算 4 与 7 的乘法，就把乘法放进括号：'),
 ('.', '。'),
])
by['para-00068'] = P(d['blocks'][29]['en'], '这意味着括号内的运算优先，即先于其他运算执行。因此，按运算顺序计算算术表达式的第一步是先做括号内的运算；在括号内仍遵循 EMDAS 规则。')
by['blk-00029'] = h3(d['blocks'][30]['en'], '运算顺序中括号的优先级')
by['para-00069'] = P(d['blocks'][31]['en'], '正确应用运算顺序规则准确计算下列各题：')
by['blk-00031'] = Q(d['blocks'][32]['en'], '正确应用运算顺序规则准确计算：8 − (25 − 2²) / 7。')
by['para-00078'] = P(d['blocks'][33]['en'], '注意，可以有多组括号，也可以括号套括号。当一组括号位于另一组括号内部时，先算最内层，再逐层向外计算。')
by['blk-00033'] = h3(d['blocks'][34]['en'], '运算顺序中的最内层括号')
by['para-00080'] = P(d['blocks'][35]['en'], '正确应用运算顺序规则准确计算下列各题：')
by['blk-00035'] = Q(d['blocks'][36]['en'], '正确应用运算顺序规则准确计算：(8 − 6)² × 100 − ((48 / 6 − 3)² − 4 × 7)。')
by['blk-00037'] = h3(d['blocks'][37]['en'], '检验你的理解')
by['blk-00039'] = Q(d['blocks'][38]['en'], '哪种运算的优先级最高？')
by['blk-00041'] = Q(d['blocks'][39]['en'], '指数与加法，哪一个先执行？')
by['blk-00043'] = Q(d['blocks'][40]['en'], '计算 2 × 3² − 5 × 8。')
by['blk-00045'] = Q(d['blocks'][41]['en'], '用什么表示某些运算应不按顺序执行？')
by['blk-00047'] = Q(d['blocks'][42]['en'], '计算 (4 − 3)² + 27 × 8² ÷ 6²。')
by['blk-00049'] = h3(d['blocks'][43]['en'], '3.3 节习题')
EX = {
 44: '在运算顺序中，哪些运算的优先级最低？',
 45: '若一个表达式中有多个运算具有相同优先级，应按什么顺序执行？',
 46: '在运算顺序中，哪些运算具有相同的优先级？',
 47: '完成所有括号内的运算后，接下来应执行哪些运算？',
}
for i, zh in EX.items():
    by[d['blocks'][i]['id']] = Q(d['blocks'][i]['en'], zh)
for i in range(48, 84):
    by[d['blocks'][i]['id']] = d['blocks'][i]['en']
save(S, '3.3 运算顺序', by)
