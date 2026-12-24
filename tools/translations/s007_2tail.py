# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *

S = '2-key-terms'
d = load(S)
by = head(S, '', '关键术语') | {'blk-00001': '<h3 data-type="title">\n    <span class="os-text">关键术语</span></h3>'}
G = {
 'list-00020': ['逻辑', '逻辑命题', '真值', '符号形式', '逻辑命题的否定', '量词', '前提', '结论', '归纳逻辑论证'],
 'list-00014': ['复合命题', '联结词', '合取', '析取', '条件命题', '假设', '结论', '双条件命题', '联结词的优先次序'],
 'list-000140': ['真值表', '乘法原理', '有效的'],
 'list-00010': ['逻辑等价', '重言式', '否命题', '逆命题', '逆否命题'],
 'list-000100': ['布尔逻辑', '条件命题的否定'],
 'list-00011': ['可靠的', '谬误', '演绎论证', '分离律', '否定后件律', '条件论证的链式法则'],
}
for k, items in G.items(): by[k] = O(d['blocks'][[b['id'] for b in d['blocks']].index(k)]['en'], items)
save(S, '关键术语', by)

S = '2-key-concepts'
d = load(S)
by = head(S, '', '核心概念') | {'blk-00001': '<h3 data-type="title">\n    <span class="os-text">核心概念</span></h3>'}
by['list-00018'] = O(d['blocks'][2]['en'], [
 '逻辑命题具有完整句子的形式，其断言可被判定为真或假。',
 '逻辑命题用小写字母以符号形式表示。',
 '逻辑命题的否定与原命题具有相反的真值。',
 '能够完成以下任务：',
 '判断一个句子是否表示逻辑命题；',
 '在文字表述与符号形式之间互译逻辑命题；',
 '对逻辑命题取否定，包括含有', '“所有”“有些”“没有”', '等量词的逻辑命题。',
])
by['list-00011'] = N(d['blocks'][3]['en'], [
 ('Logical connectives are used', '逻辑联结词用于借助'),
 ('and, or, and if …, then', '“与”“或”“如果……那么”'),
 ('.', '等词语构成复合逻辑命题。'),
 ('A conjunction is a compound', '合取是用“and”或“but”将两个命题组合而成的复合逻辑命题。若两个独立分句分别用'),
 ('p', 'p'), ('p', ''), (' and ', '和'), ('q', 'q'), ('q', ''),
 (', respectively, then the conjunction is ', '表示，则合取写作 '),
 ('p', 'p'), ('∧', '∧'), ('q', 'q'), ('p', ''), ('∧', ''), ('q', ''),
 ('. For the conjunction to be true', '。合取为真当且仅当'),
 ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (' must be true.', '都为真。'),
 ('A disjunction joins two logical', '析取用“或”这一联结词连接两个逻辑命题。在逻辑中，“或”是相容的：'),
 ('or', '“或”'), (' connective. In, logic ', ''), ('or', '“或”'),
 (' is inclusive. For an ', ''), ('or', '“或”'),
 (' statement to be true at least one', '命题为真只需至少一个命题为真，但两者同时为真也可以。'),
 ('A conditional statement has the form', '条件命题的形式为“如果'),
 ('p', 'p'), ('p', ''), (', then ', '，那么'), ('q', 'q'), ('q', ''),
 (', where ', '，其中'), ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (' are logical statements. The only time', '为逻辑命题。条件命题为假的唯一情形是'),
 ('p', 'p'), ('p', ''), (' is true, and ', '为真而'), ('q', 'q'), ('q', ''),
 (' is false.', '为假。'),
 ('The biconditional statement is formed', '双条件命题使用“当且仅当”这一联结词构成；要使双条件命题为真，'),
 ('if and only if', '“当且仅当”'), ('if and only if', ''),
 (' for the biconditional statement to be true', ''),
 ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (', must match. If ', '的真值必须相同：若'), ('p', 'p'), ('p', ''),
 (' is true then ', '为真则'), ('q', 'q'), ('q', ''),
 (' must be true, if ', '必为真，若'), ('p', 'p'), ('p', ''),
 (' is false, then ', '为假则'), ('q', 'q'), ('q', ''),
 (' must be false.', '必为假。'),
 ('Translate compound statements', '在文字表述与符号形式之间互译复合命题。'),
 ('Connective', '联结词'), ('Symbol', '符号'), ('Name', '名称'),
 ('and', 'and / but'), ('but', ''), ('∧', '∧'), ('∧', ''), ('conjunction', '合取'),
 ('or', 'or'), ('∨', '∨'), ('∨', ''), ('disjunction, inclusive or', '析取、相容或'),
 ('not', 'not'), ('~', '~'), ('negation', '否定'),
 ('if ', 'if …, then / implies'), ('…', ''), ('…', ''), (', then', ''),
 ('→', '→'), ('→', ''), ('conditional, implication', '条件、蕴含'),
 ('if and only if', 'if and only if'), ('↔', '↔'), ('↔', ''), ('biconditional', '双条件'),
 ('The dominance of connectives explains', '联结词的优先次序（dominance）规定了含多个联结词的复合逻辑命题应按何种顺序解释。'),
 ('The dominance of connectives should', '联结词的优先次序应按以下顺序应用：'),
 ('Parentheses', '括号'), ('Negations', '否定'), ('Disjunctions/Conjunctions', '析取／合取（从左到右）'),
 ('Conditionals', '条件'), ('Biconditionals', '双条件'),
 ('Figure ', '图 '), ('2.18', '2.18'),
])
by['list-00015'] = N(d['blocks'][4]['en'], [
 ('Determine the true values', '确定含有否定、合取与析取的逻辑命题的真值。'),
 ('The negation of a logical statement has', '逻辑命题的否定与原命题具有相反的真值。'),
 ('A conjunction is true when both', '当'), ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (' are true, otherwise it is false.', '都为真时合取为真，否则为假。'),
 ('A disjunction is false when both', '当'), ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (' are false, otherwise it is true.', '都为假时析取为假，否则为真。'),
 ('Know how to construct a truth table', '掌握如何构造含否定、合取与析取的真值表，并应用联结词的优先次序来确定复合逻辑命题的真值。'),
 ('Negation', '否定'), ('Conjunction (AND)', '合取（AND）'), ('Disjunction (OR)', '析取（OR）'),
 ('p', 'p'), ('p', ''), ('~', '~'), ('p', 'p'), ('~', ''), ('p', ''),
 ('p', 'p'), ('p', ''), ('q', 'q'), ('q', ''), ('p', 'p'), ('∧', '∧'), ('q', 'q'), ('p', ''), ('∧', ''), ('q', ''),
 ('p', 'p'), ('p', ''), ('q', 'q'), ('q', ''), ('p', 'p'), ('∨', '∨'), ('q', 'q'), ('p', ''), ('∨', ''), ('q', ''),
 ('T', 'T'), ('F', 'F'), ('T', 'T'), ('T', 'T'), ('T', 'T'), ('T', 'T'), ('T', 'T'), ('T', 'T'), ('F', 'F'), ('T', 'T'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('T', 'T'), ('F', 'F'), ('T', 'T'), ('F', 'F'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('T', 'T'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('F', 'F'), ('F', 'F'), ('F', 'F'), ('F', 'F'),
 ('A logical statement is valid', '若逻辑命题恒为真，则称其有效。掌握如何构造复合命题的真值表，并用它判断含否定、合取与析取的复合命题是否有效。'),
])
by['list-000110'] = N(d['blocks'][5]['en'], [
 ('The conditional statement, if', '条件命题“如果'), ('p', 'p'), ('p', ''), (' then ', '，那么'), ('q', 'q'), ('q', ''),
 (', is like a contract. The only time', '”就像一份契约。它唯一为假的情形是契约被打破，即'),
 ('p', 'p'), ('p', ''), (' is true, and ', '为真而'), ('q', 'q'), ('q', ''), (' is false.', '为假。'),
 ('Conditional', '条件'), ('p', 'p'), ('p', ''), ('q', 'q'), ('q', ''),
 ('p', 'p'), ('→', '→'), ('q', 'q'), ('p', ''), ('→', ''), ('q', ''),
 ('T', 'T'), ('T', 'T'), ('T', 'T'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('F', 'F'), ('T', 'T'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('T', 'T'),
 ('The biconditional statement,', '双条件命题“'), ('p', 'p'), ('p', ''), (' if and only if ', ' 当且仅当 '), ('q', 'q'), ('q', ''),
 (', it true whenever', '”在'), ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (' have matching true values, otherwise it', '真值相同时为真，否则为假。'),
 ('Biconditional', '双条件'), ('p', 'p'), ('p', ''), ('q', 'q'), ('q', ''),
 ('p', 'p'), ('↔', '↔'), ('q', 'q'), ('p', ''), ('↔', ''), ('q', ''),
 ('T', 'T'), ('T', 'T'), ('T', 'T'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('F', 'F'), ('T', 'T'), ('F', 'F'), ('F', 'F'), ('F', 'F'), ('T', 'T'),
 ('Know how to construct truth tables', '掌握如何构造含条件命题与双条件命题的真值表。'),
 ('Use truth tables to analyze', '利用真值表分析条件命题与双条件命题并判断其有效性。'),
])
by['list-000111'] = N(d['blocks'][6]['en'], [
 ('Two statements', '若双条件命题'), ('p', 'p'), ('p', ''), (' and ', '与'), ('q', 'q'), ('q', ''),
 (' are logically equivalent if', '是有效论证，即其真值表最后一列全为真，则称两个命题'),
 ('p', 'p'), ('↔', '↔'), ('q', 'q'), ('p', ''), ('↔', ''), ('q', ''),
 (' is a valid argument. That is, the last', ''),
 ('p', 'p'), ('↔', '↔'), ('q', 'q'), ('p', ''), ('↔', ''), ('q', ''),
 (' is a tautology. Symbolically,', '是重言式。符号上，'), ('p', 'p'), ('p', ''),
 (' is logically equivalent to', '与'), ('q', 'q'), ('q', ''),
 (' is written as:', '逻辑等价记作'), ('p', 'p'), ('≡', '≡'), ('q', 'q'), ('.', '。'), ('p', ''), ('≡', ''), ('q', ''), ('.', ''),
 ('A logical statement is a tautology', '若逻辑命题恒为真，则称其为重言式。'),
 ('To be valid a local argument', '逻辑论证要有效，必须是重言式，即恒为真。'),
 ('Know the variations of the conditional', '掌握条件命题的各种变形，能确定其真值并用它们构造命题。'),
])
by['list-00012'] = N(d['blocks'][7]['en'], [
 ('The converse of a conditional', '条件命题“如果'), ('p', 'p'), ('p', ''), (' then ', '，那么'), ('q', 'q'), ('q', ''),
 (', is the statement formed by', '”的逆命题（converse）是通过交换假设与结论得到的命题，即“如果'),
 ('q', 'q'), ('q', ''), (' then ', '，那么'), ('p', 'p'), ('p', ''), ('.', '”。'),
 ('The inverse of a conditional', '条件命题的否命题（inverse）是通过同时否定其假设与结论得到的命题。'),
 ('The contrapositive negates', '逆否命题（contrapositive）则同时否定并交换假设与结论。'),
 ('Conditional', '条件命题'), ('Contrapositive', '逆否命题'), ('Converse', '逆命题'), ('Inverse', '否命题'),
] + [(x, x) for x in ['p','p','q','q','~','p','~','p','~','q','~','q','p','→','q','p','→','q','~','q','→','~','p','~','q','→','~','p','q','→','p','q','→','p','~','p','→','~','q','~','p','→','~','q']] + [(x, x) for x in ['T','T','F','F','T','T','T','T','T','F','F','T','F','F','T','T','F','T','T','F','T','T','F','F','F','F','T','T','T','T','T','T']] + [
 ('The conditional statement is logically', '条件命题与其逆否命题逻辑等价。'),
 ('The converse is logically equivalent', '逆命题与否命题逻辑等价。'),
 ('Know how to construct and use', '掌握如何构造并使用真值表判断命题之间是否逻辑等价。'),
])
by['list-000112'] = N(d['blocks'][8]['en'], [
 ('De Morgan’s Law for the negation of a disjunction', '析取否定的德摩根律指出：'),
 ('~', '~'), ('(', '('), ('p', 'p'), ('∨', '∨'), ('q', 'q'), (')', ')'),
 ('~', ''), ('(', ''), ('p', ''), ('∨', ''), ('q', ''), (')', ''),
 (' is logically equivalent to', '逻辑等价于 '),
 ('~', '~'), ('p', 'p'), ('∧', '∧'), ('~', '~'), ('q', 'q'), ('.', '。'),
 ('~', ''), ('p', ''), ('∧', ''), ('~', ''), ('q', ''), ('.', ''),
 ('De Morgan’s Law The negation of a conjunction', '合取否定的德摩根律指出：'),
 ('~', '~'), ('(', '('), ('p', 'p'), ('∧', '∧'), ('q', 'q'), (')', ')'), ('≡', '≡'),
 ('~', '~'), ('p', 'p'), ('∨', '∨'), ('~', '~'), ('q', 'q'), ('.', '。'),
 ('~', ''), ('(', ''), ('p', ''), ('∧', ''), ('q', ''), (')', ''), ('≡', ''), ('~', ''), ('p', ''), ('∨', ''), ('~', ''), ('q', ''), ('.', ''),
 ('Use De Morgan’s Laws', '运用德摩根律对合取与析取取否定。'),
 ('The negation of a conditional statement,', '条件命题“如果'), ('p', 'p'), ('p', ''), (' then ', '，那么'), ('q', 'q'), ('q', ''),
 (' is logically equivalent to the statement', '”的否定逻辑等价于“'),
 ('p', 'p'), ('p', ''), (' and not ', '且非'), ('q', 'q'), ('q', ''),
 ('. Use this property', '”。利用这一性质写出条件命题的否定。'),
 ('Use truth tables to evaluate', '利用真值表验证德摩根律。'),
])
def syms(vals):
    return [(x, x) for x in vals]

by['list-000122'] = N(d['blocks'][9]['en'], [
 ('A logical argument uses', '逻辑论证用一系列事实或前提来证明结论或主张。若结论由前提推出，则该论证有效；若论证有效且所有前提均为真，则它是可靠的。'),
 ('The law of detachment is', '分离律是一种有效的条件论证形式：若条件命题 '),
] + syms(['p','→','q','p','→','q']) + [
 ('is true and the hypothesis,', ' 为真且假设 '),
 ('p', 'p'), ('p', ''), (' is true, then the conclusion ', ' 为真，则结论 '),
 ('q', 'q'), ('q', ''), (' must also be true.', ' 也必为真。'),
 ('Law of Detachment', '分离律'), ('Premise:', '前提：'),
] + syms(['p','→','q','p','→','q']) + [
 ('Premise:', '前提：'), ('p', 'p'), ('p', ''), ('Conclusion:', '结论：'),
] + syms(['∴','q','∴','q']) + [
 ('Know how to apply the law of detachment', '掌握如何应用分离律由一对命题确定结论。'),
 ('The', ''), ('law of denying the consequent', '否定后件律'),
 ('is a valid form of', '是一种有效的条件论证形式：若条件命题 '),
] + syms(['p','→','q','p','→','q']) + [
 ('is true and the negation of the conclusion', ' 为真且结论的否定 '),
] + syms(['~','q','~','q']) + [
 (' is true, then the negation of the hypothesis', ' 为真，则假设的否定 '),
] + syms(['~','p','~','p']) + [
 (' must also be true.', ' 也必为真。'),
 ('Law of Denying the Consequent', '否定后件律'), ('Premise:', '前提：'),
] + syms(['p','→','q','p','→','q']) + [
 ('Premise:', '前提：'),
] + syms(['~','q','~','q']) + [
 ('Conclusion:', '结论：'),
] + syms(['∴','~','p','∴','~','p']) + [
 ('Know how to apply the law of denying', '掌握如何应用否定后件律由一对命题确定结论。'),
 ('The chain rule for conditional arguments', '条件论证的链式法则是一种有效的条件论证形式：若论证的前提形如 '),
] + syms(['p','→','q','p','→','q']) + [
 ('and', '与'),
] + syms(['q','→','r','q','→','r']) + [
 (', then it follows that', '，则可推出 '),
] + syms(['p','→','r']) + [
 ('.', '。'), ('p', ''), ('→', ''), ('r', ''), ('.', ''),
 ('Chain Rule for Conditional Arguments', '条件论证的链式法则'), ('Premise:', '前提：'),
] + syms(['p','→','q','p','→','q']) + [
 ('Premise:', '前提：'),
] + syms(['q','→','r','q','→','r']) + [
 ('Conclusion:', '结论：'),
] + syms(['∴','p','→','r','∴','p','→','r']) + [
 ('Know how to apply the chain rule', '掌握如何应用链式法则由一对真命题推出有效结论。'),
])
save(S, '核心概念', by)

S = '2-videos'
d = load(S)
by = head(S, '', '视频') | {'blk-00001': '<h3 data-type="title">\n    <span class="os-text">视频</span></h3>'}
V = {
 'list-00021': ['逻辑第 1A 部分：逻辑命题与量词'],
 'list-00016': ['逻辑第 1B 部分：复合命题、联结词与符号'],
 'list-00017': ['逻辑第 2 部分：合取的真值：“AND”命题为真还是为假？', '逻辑第 3 部分：析取的真值：“OR”命题为真还是为假？', '逻辑第 4 部分：含“and”“or”“not”的复合命题的真值', '逻辑第 5 部分：什么是真值表？如何构造真值表？', '逻辑第 6 部分：真值表及行列标题的设置'],
 'list-00012': ['逻辑第 8 部分：条件命题与重言式', '逻辑第 11B 部分：双条件命题与逻辑真值规则小结', '逻辑第 13 部分：用真值表判断论证是否有效'],
 'list-00013': ['逻辑第 14 部分：常见论证形式，如肯定前件式与否定后件式'],
}
for k, items in V.items():
    en = d['blocks'][[b['id'] for b in d['blocks']].index(k)]['en']
    by[k] = O(en, items)
    # translate aria-label="Go to ..." too
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', by[k])
    out = []
    for (a, inner, c), (_, en_inner, _), zh in zip(lis, re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', en), items):
        al = re.search(r'aria-label="Go to ([^"]+)"', en_inner)
        if al:
            inner = inner.replace(f'aria-label="Go to {al.group(1)}"', f'aria-label="前往 {zh}"')
        out.append(a + inner + c)
    wrap = re.match(r'^(\s*<ul\b[^>]*>)([\s\S]*)(</ul>\s*)$', by[k])
    by[k] = wrap.group(1) + ''.join(out) + wrap.group(3)
save(S, '视频', by)

S = '2-projects'
d = load(S)
by = head(S, '', '项目') | {'blk-00001': '<h3 data-type="title">\n    <span class="os-text">项目</span></h3>'}
by['blk-00003'] = '<h4 data-type="title">逻辑门</h4>'
by['para-00056'] = P(d['blocks'][3]['en'], '逻辑门是所有数字电路的基础。')
by['list-00008'] = O(d['blocks'][4]['en'], [
 '查阅并记录下列术语：逻辑门、或门（OR gate）、与门（AND gate）和非门（NOT gate）。',
 '至少使用与门、或门、非门中的两种，画出与非门（NAND）、或非门（NOR）和异或门（XOR）的电路图。',
 '数字电路用 1 表示真或接通，用 0 表示假或断开。请用 0 和 1 列出与非门、或非门和异或门所有可能情形的真值表。',
 '用真值表说明异或（XOR）与双条件命题之间的关系。',
])
by['blk-00005'] = '<h4 data-type="title">逻辑谬误</h4>'
by['para-00066'] = P(d['blocks'][6]['en'], '谬误是指错误或具有欺骗性的逻辑论证。')
by['list-00009'] = O(d['blocks'][7]['en'], [
 '从下列 named 谬误中任选五种，查阅并记录其结构：轻率概括、有限选择、虚假原因、诉诸大众、诉诸情感、诉诸权威、人身攻击、赌徒破产、滑坡谬误和循环论证。',
 '制作一份演示文稿，重点介绍上一题中研究的五种谬误之一。演示必须包括：一张引言幻灯片，写明该谬误的名称及其论证形式或结构；第二张幻灯片给出该谬误在广告、政治漫画、时事或新闻文章中的实例；第三张幻灯片解释为什么该实例是该谬误的典型代表；最后一张幻灯片列出所引用材料的出处。不得使用教科书作为参考资料。',
])
by['list-00009'] = by['list-00009'].replace('从下列 named 谬误中', '从下列著名谬误中')
by['blk-00007'] = '<h4 data-type="title">逻辑相关职业</h4>'
by['para-00072'] = P(d['blocks'][9]['en'], '律师、数学家和计算机程序员只是需要具备逻辑知识的部分职业。')
by['list-00010'] = O(d['blocks'][10]['en'], [
 '你对什么职业感兴趣？研究逻辑知识如何应用于你所选定的研究领域。然后，为你想申请的本领域职位写一封求职信。在信中说明你的逻辑知识如何使你胜任所申请的职位。如果你认为逻辑对你所选的职业并不重要，请另找一个逻辑为其核心要素的职位，并假设自己正在为该工作写求职信来完成本项目。',
])
save(S, '项目', by)
