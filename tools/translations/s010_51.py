# -*- coding: utf-8 -*-
"""S010 section 5.1 Algebraic Expressions."""
import sys
sys.path.insert(0, 'tools/translations')
from s010_helpers import *

slug='5-1-algebraic-expressions'
d=load(slug); B={b['id']:b['en'] for b in d['blocks']}
H1 = {
 'blk-00001': '学习目标', 'blk-00003': '代数表达式与方程', 'blk-00007': '从代数式到文字表述',
 'blk-00017': '从文字表述到代数式', 'blk-00027': '从英语短语到代数式', 'blk-00037': '从英语句子到方程',
 'blk-00047': '变量的使用', 'blk-00049': '化简与求代数式的值', 'blk-00051': '利用运算顺序使数值等式成立',
 'blk-00061': '求代数式的值与化简', 'blk-00067': '代数式的运算', 'blk-00069': '代数式的加法',
 'blk-00073': '代数式的减法', 'blk-00077': '利用运算顺序化简表达式', 'blk-00089': '代数式的乘法',
 'blk-00093': '代数式的除法', 'blk-00097': '花拉子米', 'blk-00099': '检验理解', 'blk-00105': '5.1 节练习',
}
z={}
for k,v in H1.items(): z[k]=hs(B[k], v)
z['title-5-1-algebraic-expressions'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">5.1 代数表达式</span></h2>'
z['page_77faa27a-ccaf-48ac-bdcc-dff30d00d76e_titlecreatedbycookbook'] = cook('x', B['page_77faa27a-ccaf-48ac-bdcc-dff30d00d76e_titlecreatedbycookbook'], '5.1 代数表达式')
z['fig-00001'] = F(B['fig-00001'], '两名大学毕业生！', '两名大学毕业生')
z['fig-00002'] = F(B['fig-00002'], '花拉子米画像', '花拉子米')
z['para-00001'] = P(B['para-00001'], '完成本节学习后，你应能够：')
z['list-00001'] = LI(B['list-00001'], [
 '在文字表述与符号化的代数表达式、方程之间进行转换。',
 '化简并求代数式的值。', '代数式的加法与减法。', '代数式的乘法与除法。'])
z['para-00002'] = PGM(B['para-00002'], [
 ('Algebraic expressions', '<span data-type="term" id="term-00008" group-by="A">代数表达式</span>'),
 (None, '是代数的基础。数值表达式（也称算术表达式）如 '), (None, ' 只能表示一个数，而代数表达式如 '),
 (None, ' 可以表示许多不同的数。本节将介绍代数表达式、如何构造与化简它们，以及如何对它们进行算术运算。')])
z['para-00003'] = P(B['para-00003'], '哈维尔和亚塞妮娅生日在同一天，但出生年份不同。今年哈维尔 20 岁，亚塞妮娅 23 岁，所以亚塞妮娅比哈维尔大 3 岁。哈维尔 15 岁时，亚塞妮娅 18 岁；哈维尔 33 岁时，亚塞妮娅 36 岁。无论哈维尔几岁，亚塞妮娅的年龄总比他大 3 岁。')
z['para-00004'] = PGM(B['para-00004'], [
 ('In the language', '用代数的语言来说，哈维尔的年龄和亚塞妮娅的年龄是变量，而 3 是常数。年龄会变化，因此年龄是'),
 ('variable', '<span data-type="term" id="term-00006" group-by="v">变量</span>'),
 (None, '。两人相差的 3 岁始终不变，因此年龄差是'),
 ('constant', '<span data-type="term" id="term-00007" group-by="c">常数</span>'),
 (None, '。在代数中，用字母表示变量，最常用的字母是 '), (None, '、'), (None, '、'), (None, '、'), (None, '、'), (None, ' 和 '),
 (None, '。若用 '), (None, ' 表示哈维尔的年龄，则可以用 '), (None, ' 表示亚塞妮娅的年龄，如下表所示。')])
z['para-00005'] = PGM(B['para-00005'], [
 ('To write algebraically', '要用代数方式书写，除了数字和变量还需要一些符号。四种基本算术运算（加、减、乘、除）的符号，以及描述运算与结果的词语，汇总于'),
 ('Table 5.1', '表 5.1'), (None, '。')])
# table: translate prose nodes outside math, keep all math intact
def TN(en, mapping):
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(mapping), (len(idx), len(mapping))
    for i, t in zip(idx, mapping): parts[i] = t
    return ''.join(parts)
z['blk-00005'] = TN(B['blk-00005'], [
 '运算', '记号', '读作：', '结果是……',
 '加法', '加', '与', '的和',
 '减法', '减', '减', '与', '的差',
 '乘法', '•', ', (', ')(', '), (', ')', ',', '(', '),', ',', '乘', '与', '的积',
 '除法', '÷', ',', '/', '除以', '与', '的商'])
z['para-00007'] = P(B['para-00007'], '我们对两个数进行这些运算。在符号形式与文字表述之间互相转换时，要注意“的”（of）和“与”（and）这类词，它们有助于找出参与运算的数。')
z['list-00002'] = LI(B['list-00002'], [
 '5 与 3 的和，表示 5 加 3，写作 ', '9 与 2 的差，表示 9 减 2，写作 ',
 '4 与 8 的积，表示 4 乘 8，写作 ', '20 与 5 的商，表示 20 除以 5，写作 '])
# append math back into list-00002 and list-00003 etc. via O-style anchor replacement
def li_with_math(en, items):
    """items: list of (list of (anchor_or_None, zh)) for each li, applied to inner HTML with math preserved."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2))
    assert len(lis)==len(items), (len(lis), len(items))
    out=[m.group(1)]
    for (a, inner, c), anchors in zip(lis, items):
        out.append(a + PGM(inner, anchors) + c)
    out.append(m.group(3))
    return ''.join(out)
z['list-00002'] = li_with_math(B['list-00002'], [
 [('The', '5 与 3 的和'), ('sum', ''), ('of', ''), ('5', ''), (None, ''), ('3 means', '，表示 5 加 3，写作 '), (None, '。')],
 [('The', '9 与 2 的差'), ('difference', ''), ('of', ''), ('9', ''), (None, ''), ('2 means', '，表示 9 减 2，写作 '), (None, '。')],
 [('The', '4 与 8 的积'), ('product', ''), ('of', ''), ('4', ''), (None, ''), ('8 means', '，表示 4 乘 8，可写作 '), (None, '。')],
 [('The', '20 与 5 的商'), ('quotient', ''), ('of', ''), ('20', ''), (None, ''), ('5 means', '，表示 20 除以 5，可写作 '), (None, '。')],
])
z['para-00065'] = P(B['para-00065'], '把下列代数表达式由代数符号翻译成文字。')
z['list-00003'] = LI(B['list-00003'], ['12 加 14', '30 乘 5', '64 除以 8', 'x 减 y'])
z['blk-00009'] = QS(B['blk-00009'], '18 加 11')
z['blk-00011'] = QS(B['blk-00011'], '27 乘 9')
z['blk-00013'] = QS(B['blk-00013'], '84 除以 7')
z['blk-00015'] = QS(B['blk-00015'], 'p 减 q')
z['para-00066'] = P(B['para-00066'], '把下列短语翻译成代数表达式。')
z['list-00005'] = LI(B['list-00005'], ['47 与 19 的差', '72 除以 9', 'm 与 n 的和', '13 乘 7'])
z['blk-00019'] = QS(B['blk-00019'], '43 加 67')
z['blk-00021'] = QS(B['blk-00021'], '45 与 3 的积')
z['blk-00023'] = QS(B['blk-00023'], '45 与 3 的商')
z['blk-00025'] = QS(B['blk-00025'], '89 减 42')
z['para-00010'] = PGM(B['para-00010'], [
 ('What is the difference', '英语中短语与句子有什么区别？短语表达一个本身并不完整的意思，而句子则表达一个完整的陈述。“跑得很快”是短语，而“那名橄榄球运动员跑得很快”是句子。句子有主语和谓语。在代数中，我们有'),
 ('expressions', '<span data-type="term" id="term-00001" group-by="e">表达式</span>'),
 (None, '和方程。'), ('Example 5.1', '例 5.1'), (None, '和'), ('Example 5.2', '例 5.2'),
 (None, '使用的是表达式。表达式类似英语短语。注意这些英语短语没有动词，所以不构成完整句子。下表给出了一些表达式的例子，它们可以是数、变量，或用运算符号把数与变量组合起来。')])
z['para-00067'] = P(B['para-00067'], '把下列短语翻译成代数表达式。')
z['list-00007'] = li_with_math(B['list-00007'], [
 [('Seven', '比数 '), (None, ' 大 7 的数。')],
 [('A number', '数 '), (None, ' 与自身相乘。')],
 [('Six', '数 '), (None, ' 的 6 倍再加 2。')],
 [('The cost', '邮资为每个包裹固定 10 美分，另加每盎司 '), (None, ' 34 美分。')],
])
z['blk-00029'] = QS(B['blk-00029'], '比数 n 小 20 的数。（提示：有一个数 n，要求比它小 20 的数。）')
z['blk-00031'] = QS(B['blk-00031'], '给数 n 加 2，再乘以 6。')
z['blk-00033'] = QS(B['blk-00033'], '数 n 的三次幂减 5。')
z['blk-00035'] = QS(B['blk-00035'], '水管工按每小时 h 收费 60 美元，每项工作另收 40 美元固定费用。')
z['para-00012'] = PGM(B['para-00012'], [
 ('An', '<span data-type="term" id="term-00002" group-by="e">方程</span>'),
 (None, '是由'),
 (None, ''),
 ('equal sign', '<span data-type="term" id="term-00003" group-by="e">等号</span>'),
 (None, '（符号 =）连接起来的两个表达式。当两个量具有相同的值时，我们说它们相等，并用等号连接。把方程中符号所代表的词读出来，就得到英语中的一个完整句子；等号充当谓语。因此，'),
 (None, ' 读作“'), (None, ' 等于 '), (None, '”。下表给出了一些方程的例子。')])
z['para-00068'] = P(B['para-00068'], '把下列句子翻译成代数方程。')
z['list-00009'] = li_with_math(B['list-00009'], [
 [('Two', '2 乘 '), (None, ' 等于 6。')],
 [(None, ' 加 2 等于 '), (None, ' 的 3 倍。')],
 [('The quotient', '35 与 7 的商是 5。')],
 [('Sixty-seven', '67 减 '), (None, ' 等于 56。')],
])
z['blk-00039'] = QS(B['blk-00039'], '5 乘 y 等于 50。')
z['blk-00041'] = QS(B['blk-00041'], '数 n 的一半是 30。')
z['blk-00043'] = QS(B['blk-00043'], '数 n 的 3 倍与 7 的差是 2。')
z['blk-00045'] = QS(B['blk-00045'], '2 乘 x 加 7 等于 21。')
z['para-00015'] = PGM(B['para-00015'], [
 ('To', '要'), ('simplify an expression', '<span data-type="term" id="term-00009" group-by="s">化简表达式</span>'),
 (None, '，就要把所有能算的运算都算完。例如，化简 '),
 (None, ' 时，先算 '), (None, ' 得 8，再加 1 得 9。我们已经介绍了代数中使用的大多数符号和记号，但现在需要明确运算顺序。否则，同一个表达式可能有不同含义，并得出不同的值。考虑 '),
 (None, '。是先加还是先乘？会得到不同的答案吗？')])
z['para-00016'] = P(B['para-00016'], '早期数学家意识到，进行算术运算时需要确立一些准则，以保证每个人都得到相同的答案。这些准则称为运算顺序，列于下表中。')
z['para-00018'] = P(B['para-00018'], '添加括号，使下列等式成立。')
z['list-00011'] = LI(B['list-00011'], ['', '', '', ''])
z['blk-00053'] = QS(B['blk-00053'], '加括号使等式成立：24 − 17 − 6 = 13')
z['blk-00055'] = QS(B['blk-00055'], '加括号使等式成立：3 ⋅ 6 + 13 = 31')
z['blk-00057'] = QS(B['blk-00057'], '加括号使等式成立：12 − 6 ÷ 5 − 3 = 3')
z['blk-00059'] = QS(B['blk-00059'], '加括号使等式成立：5 ⋅ 3² + 5 = 70')
z['para-00022'] = P(B['para-00022'], '在上一个例子中，我们按照运算顺序化简了表达式。现在来求一些表达式的值——同样要遵循运算顺序。求表达式的值，就是把变量替换成给定的数后计算该表达式的值。')
z['list-00015'] = li_with_math(B['list-00015'], [
 [('Evaluate', '求 '), (None, ' 当 '), (None, ' 时的值。')],
 [('Evaluate', '求 '), (None, ' 当 '), (None, ' 时的值。')],
])
z['blk-00063'] = QS(B['blk-00063'], '当 x = 3 时，求 5x − 6 的值。')
z['blk-00065'] = QS(B['blk-00065'], '当 x = 3 时，求 x² − 6x + 3 的值。')
z['para-00024'] = PGM(B['para-00024'], [
 ('Algebraic expressions', '代数表达式由'), ('terms', '<span data-type="term" id="term-00004" group-by="t">项</span>'),
 (None, '组成。项是常数，或常数与一个或多个变量的乘积。项的例子有 7、'), (None, '、5'), (None, '、9'), (None, ' 和 '),
 (None, '。乘变量的常数称为'), ('coefficient', '<span data-type="term" id="term-00005" group-by="c">系数</span>'),
 (None, '。可以把系数看作变量前面的数。例如代数式 5'), (None, ' 的系数是 5，9'),
 (None, ' 的系数是 9。若变量前没有写出数字，则系数为 1，因为 '), (None, '。')])
z['para-00025'] = P(B['para-00025'], '有些项具有共同特征。当两项都是常数，或含有相同的变量和指数时，称它们为<strong>同类项</strong>。如果表达式中有同类项，可以通过合并同类项来化简：把系数相加，变量部分保持不变。')
z['blk-00071'] = QS(B['blk-00071'], '计算 (2x² − 4x + 5) + (3x² + x − 12)。')
z['blk-00075'] = QS(B['blk-00075'], '计算 (x² − 4x + 8) − (x² + 5x + 12)。')
z['para-00036'] = PGM(B['para-00036'], [
 ('Before looking', '在学习代数式乘法之前，先看'), ('Distributive Property', '<span data-type="term" id="term-00010" group-by="D">分配律</span>'),
 (None, '：求一个和的倍数时，先用这个数分别乘和中的每一项，再把各乘积相加。例如，'), (None, ' 也可以按 '),
 (None, ' 计算。若使用变量，则 '), (None, '。')])
z['para-00020'] = PGM(B['para-00020'], [
 ('We can extended', '可以把这个例子推广到 '), (None, '，也可以按 '), (None, ' 计算。若使用变量，则 '), (None, '。')])
z['para-00069'] = P(B['para-00069'], '化简下列各表达式。')
z['list-00013'] = LI(B['list-00013'], ['', '', '', '', ''])
z['blk-00079'] = QS(B['blk-00079'], '化简 2(y + 5)')
z['blk-00081'] = QS(B['blk-00081'], '化简 (−2)(a + b − 4)')
z['blk-00083'] = QS(B['blk-00083'], '化简 4²(47 − 40 + x)')
z['blk-00085'] = QS(B['blk-00085'], '化简 (18 ÷ 3)(x + 7 − 4)')
z['blk-00087'] = QS(B['blk-00087'], '化简 2(3a + 5) + (−3)(a + 2)')
z['blk-00091'] = QS(B['blk-00091'], '计算 (x − 4)(2x − 3)。')
z['blk-00095'] = QS(B['blk-00095'], '计算 (16x² + 4x − 8) ÷ (4)。')
z['para-00049'] = PGM(B['para-00049'], [
 ('In 2012', '2012 年，安德鲁·哈克（Andrew Hacker）在《'), ('New York Times Magazine', '纽约时报杂志'),
 ('suggesting', '》上发表评论文章，认为高中教代数是浪费时间。英国数学家基思·德夫林（Keith Devlin）应其斯坦福大学继续教育课程'),
 ('Stanford University', '“数学：让不可见之物可见”'),
 ('on iTunes', '（iTunes University）的学生之邀，对哈克的文章作出回应。德夫林认为，哈克暴露了他对代数究竟是什么的无知。')])
z['blk-00101'] = QS(B['blk-00101'], '已知两个代数表达式 (x + 2) 与 (x + y − 5)，结果为 x² + xy − 3x + 2y − 10。对这两个代数表达式进行了什么运算？')
z['blk-00103'] = QS(B['blk-00103'], '已知两个代数表达式 8x² − 9x + 6 与 6x，结果为 3x − 1.5 + 1/x。对这两个代数表达式进行了什么运算？')
z['blk-00107'] = QS(B['blk-00107'], '50 − 15')
z['blk-00109'] = QS(B['blk-00109'], '(10)(x)')
z['blk-00111'] = QS(B['blk-00111'], '2a − b')
z['blk-00113'] = QS(B['blk-00113'], '100 ÷ 33')
z['blk-00115'] = QS(B['blk-00115'], '3x + 5')
z['blk-00117'] = QS(B['blk-00117'], '15 除以 3。')
z['blk-00119'] = QS(B['blk-00119'], '13 与 13 的和。')
z['blk-00121'] = QS(B['blk-00121'], '120 减 12。')
z['blk-00123'] = QS(B['blk-00123'], '5 与 4 的积。')
z['blk-00125'] = QS(B['blk-00125'], 'x 的两倍与 5 的和。')
z['blk-00127'] = QS(B['blk-00127'], 'y 的 3 倍减 7。')
z['blk-00129'] = QS(B['blk-00129'], 'a 除以 2，再加 4。')
z['blk-00131'] = QS(B['blk-00131'], 'x 的平方减 3。')
z['blk-00133'] = QS(B['blk-00133'], '一家租车公司按每英里 m 收费 0.15 美元，另收 40 美元固定租金。')
z['blk-00135'] = QS(B['blk-00135'], '纽约市一家停车场首小时收费 20 美元，之后每小时 h 收费 5 美元。')
z['blk-00161'] = QS(B['blk-00161'], '亚塞妮娅比哈维尔大 3 岁。当哈维尔 18 岁时，亚塞妮娅几岁？')
z['blk-00163'] = QS(B['blk-00163'], '一家租车公司按每英里 m 收费 0.15 美元，另收 40 美元固定租金。若行驶 100 英里，租车费用是多少？')
z['blk-00165'] = QS(B['blk-00165'], '纽约市一家停车场首小时收费 20 美元，之后每小时 h 收费 5 美元。停车 10 小时需付多少钱？')
z['blk-00167'] = QS(B['blk-00167'], '计算 (4x − 9) + (x + 12)。')
z['blk-00169'] = QS(B['blk-00169'], '计算 (3x² + 2x + 1) + (x² − 2x + 2)。')
z['blk-00171'] = QS(B['blk-00171'], '计算 (4x − 9) − (−x + 2)。')
z['blk-00173'] = QS(B['blk-00173'], '计算 (3x² + 5x) − (x² − 3x + 11)。')
z['blk-00175'] = QS(B['blk-00175'], '计算 4(x + 2)。')
z['blk-00177'] = QS(B['blk-00177'], '计算 2(3x² − 2x + 1)。')
z['blk-00179'] = QS(B['blk-00179'], '计算 (3x)(x − 1)。')
z['blk-00181'] = QS(B['blk-00181'], '计算 (2x − 1)(x + 3)。')
z['blk-00183'] = QS(B['blk-00183'], '计算 (125x² + 35x − 5) ÷ (5)。')
z['blk-00185'] = QS(B['blk-00185'], '计算 (9x² + 18x − 27) ÷ (3x)。')
for b in d['blocks']: z.setdefault(b['id'], b['en'])
save(slug, '5.1 代数表达式', z)
