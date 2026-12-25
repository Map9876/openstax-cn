# -*- coding: utf-8 -*-
"""D12-056 translation driver: translate prose text nodes by block id, preserve all markup/MathML."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d12_056_core as C

# 全批次通用精确文本节点映射（仅在纯文本节点上匹配）
COMMON = {
    'Activity': '活动', 'Warm Up': '热身', 'Cool Down': '收尾活动',
    'Additional Resources': '补充资源', 'Self Check': '自我检测',
    'Lesson Overview': '课程概览', 'Lesson Summary': '课程小结',
    'Practice': '练习', 'Checking In': '自我检测', 'Extension': '拓展',
    'Are you ready for more?': '还想继续挑战吗？',
    'Example 1': '例 1', 'Example 2': '例 2', 'Example 3': '例 3',
    'Example 4': '例 4', 'Example 5': '例 5',
    'Here are the activities that will help you reach those goals:': '以下活动将帮助你达成这些目标：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'After that, you’ll': '之后，你将进行',
    'After these activities, you completed the following': '在这些活动之后，你完成了以下',
    'Let’s look at some examples.': '我们来看几个例子。',
    'The following is a step-by-step breakdown.': '下面给出分步详解。',
    'Adding and Subtracting Monomials': '单项式的加减',
    'Adding and Subtracting Polynomials': '多项式的加减',
    'Adding and Subtracting Polynomial Functions': '多项式函数的加减',
    'Evaluating a Polynomial Function for a Given Value': '求多项式函数在给定值处的函数值',
    'Try It: Evaluating a Polynomial Function for a Given Value': '试一试：求多项式函数在给定值处的函数值',
    'Multiplying Binomials': '二项式相乘',
    'Multiplying Binomials Using the Distributive Property': '用分配律计算二项式相乘',
    'Multiplying Binomials Using the FOIL Method': '用 FOIL 法计算二项式相乘',
    'Multiplying Binomials Using Vertical Alignment': '用竖式对齐法计算二项式相乘',
    'Step 1': '第 1 步',
    'Step 4 -': '第 4 步 —',
    'Step 2 -': '第 2 步 —', 'Step 2': '第 2 步', 'Step 3': '第 3 步',
    'Step 4': '第 4 步', 'Step 5': '第 5 步',
    '- Combine like terms.': '— 合并同类项。',
    '- Simplify the exponents.': '— 化简乘方。',
    '- Multiply.': '— 进行乘法运算。',
    '- Simplify.': '— 化简。',
    'Simplify.': '化简。',
    'Simplify the exponents.': '化简乘方。',
    '- Add like terms.': '— 合并同类项。',
    '- Substitute': '— 代入',
    '- Rewrite without the parentheses.': '— 去掉括号重写。',
    '- Put like terms together.': '— 把同类项放在一起。',
    'Combine like terms.': '合并同类项。',
    'Determine the degree of polynomials.': '确定多项式的次数。',
    'Add and subtract polynomials.': '进行多项式的加减。',
    'Evaluate a polynomial function for a given value.': '求多项式函数在给定值处的函数值。',
    'Add and subtract polynomial functions.': '进行多项式函数的加减。',
    'Multiply monomials.': '单项式相乘。',
    'Multiply a polynomial by a monomial.': '单项式与多项式相乘。',
    'Multiply binomials.': '二项式相乘。',
    'Multiply a polynomial by a polynomial.': '多项式与多项式相乘。',
    'Multiply special products.': '计算特殊乘积。',
    'Multiply polynomial functions.': '多项式函数相乘。',
    '6.1.1: Understanding Polynomials': '6.1.1：理解多项式',
    '6.1.2: Adding and Subtracting Polynomials': '6.1.2：多项式的加减',
    '6.1.2: Self Check': '6.1.2：自我检测',
    '6.1.2: Additional Resources': '6.1.2：补充资源',
    '6.1.3: Evaluating a Polynomial Function for a Given Value': '6.1.3：求多项式函数在给定值处的函数值',
    '6.1.3: Self Check': '6.1.3：自我检测',
    '6.1.3: Additional Resources': '6.1.3：补充资源',
    '6.1.4: Adding and Subtracting Polynomial Functions': '6.1.4：多项式函数的加减',
    '6.1.4: Self Check': '6.1.4：自我检测',
    '6.1.4: Additional Resources': '6.1.4：补充资源',
    '6.1.5: Reviewing Polynomial Addition and Subtraction': '6.1.5：复习多项式的加减',
    '6.1.6: Practice': '6.1.6：练习',
    '6.1.7: Lesson Summary': '6.1.7：课程小结',
    '6.2.1: Multiplying Monomials': '6.2.1：单项式相乘',
    '6.2.2: Multiplying Binomials': '6.2.2：二项式相乘',
    '6.2.2: Self Check': '6.2.2：自我检测',
    '6.2.2: Additional Resources': '6.2.2：补充资源',
    '6.2.3: Multiplying a Polynomial by a Polynomial': '6.2.3：多项式与多项式相乘',
    '6.2.3: Self Check': '6.2.3：自我检测',
    '6.2.3: Additional Resources': '6.2.3：补充资源',
    '6.2.4: Multiplying Special Products': '6.2.4：计算特殊乘积',
    '6.2.4: Self Check': '6.2.4：自我检测',
    '6.2.4: Additional Resources': '6.2.4：补充资源',
    '6.2.5: Multiplying Polynomial Functions': '6.2.5：多项式函数相乘',
    '6.2.6: Practice': '6.2.6：练习',
    '6.2.7: Lesson Summary': '6.2.7：课程小结',
}

# 每个块：{block_id: [中文文本节点列表]}（与英文文本节点数一致；MathML/标签保持原样）
BLOCKS = {
'6-applying-an-area-model-to-polynomials': {
 'blk-00001': ['把面积模型应用于多项式'],
 'para-00002': ['在本活动中，每当你看到 💬，请停下来与同伴分享你的回答。如果两人的回答不同，试着达成共识。'],
 'para-00003': ['第 1—3 题请使用下面的说明。'],
 'para-00005': ['使用“', '变量', '”界面回答下列问题。'],
 'para-00006': ['1. 试着输入自己构造的变量表达式，然后回答下列问题。'],
 'para-00004': ['a. 在面积模型中，部分积（内部数字）是如何计算出来的？'],
 'para-00012': ['b. 在面积模型中，总面积是如何计算出来的？'],
 'para-00013': ['c. 部分积与面积模型的总面积有什么关系？'],
 'para-00007': ['2. 用模拟工具表示 6(x+8)。这个长方形的总面积是多少？用多种方式表示总面积。💬'],
 'para-00008': ['3. 用模拟工具表示', '。这个长方形的总面积是多少？用多种方式表示总面积。💬'],
 'para-00009': ['4. 挑战自己，完成', '的第 1—4 关！'],
 'para-00010': ['5. 用面积模型计算变量表达式相乘，与用面积模型计算数相乘有哪些相似之处？'],
 'blk-00003': ['拓展'],
 'para-00011': ['挑战自己，反向推导并分解一个代数式的因式！'],
},
'6-1-0-lesson-overview': {
 'blk-00001': ['6.1.0 • 课程概览'],
 'para-00001': ['本课中，你将复习所学的多项式知识，把同类项归类以解决加减问题。你将利用多项式函数解决加减问题，并通过对这些函数和结果代入给定值求值来核对自己所做的事情。'],
 'para-00002': ['多项式常用于计算物理问题以及涉及抛射体和物体运动的其他现实情境。掌握本单元中的多项式运算将有助于今后的学习。'],
 'para-00003': ['学完本课后，你将能够：'],
 'para-00004': ['以下', '活动', '将帮助你达成这些目标：'],
 'para-00005': ['之后，你将进行', '练习与复习'],
},
'6-1-1-understanding-polynomials': {
 'blk-00001': ['6.1.1 • 理解多项式'],
 'para-00002': ['单项式', '是恰好含有一项的代数式：'],
 'para-00003': ['二项式', '是恰好含有两项的代数式：'],
 'para-00004': ['三项式', '是恰好含有三项的代数式：'],
 'para-00005': ['单项式、二项式和三项式都是不同类型的多项式。', '多项式', '是单项式，或通过加法或减法把两个及两个以上单项式合并而成的式子。'],
 'para-00006': ['', '多项式的次数', '是其所有项中次数最高者的次数。'],
 'para-00001': ['观察下列代数式，并用它们回答第 1—6 题。'],
},
'6-1-2-adding-and-subtracting-polynomials': {
 'blk-00001': ['6.1.2 • 多项式的加减'],
 'para-00001': ['我们将全班一起解决这两道题。'],
 'para-00002': ['1. 这些项的变量相同且指数也相同吗？说明你的答案。'],
 'para-00006': ['2. 把这些项相加：', '。和是多少？'],
 'para-00010': ['第 3—7 题请独立完成单项式的加减化简。'],
 'para-00034': ['第 9—14 题请独立完成多项式的加减化简。'],
 'para-00073': ['我们已经学过如何通过合并同类项来化简代数式。记住，同类项必须含有相同的变量且各变量的指数也相同。由于单项式就是项，单项式的加减与合并同类项是一回事。如果这些单项式是同类项，只需将它们的系数相加或减即可。请记住，同类项必须具有相同的变量及相同的指数。'],
 'para-00074': ['这些项具有相同的变量和相同的指数：'],
 'para-00075': ['因此我们可以把这些单项式相加：'],
 'para-00076': ['对单项式进行加减时，变量及其指数都不会改变。'],
 'para-00093': ['我们可以把多项式的加减看作一系列单项式的加减。找出同类项——即变量相同且指数也相同的项。交换律允许我们重新排列各项，把同类项放在一起。'],
 'para-00094': ['我们来看几个例子。'],
 'para-00096': ['求和：'],
 'para-00097': ['第 1 步', ' — 找出变量相同且指数也相同的项，以识别同类项。'],
 'para-00099': ['第 2 步', ' — 利用交换律把同类项重新排列在一起。务必让每一项带上正确的符号'],
 'para-00104': ['求和：'],
 'para-00105': ['第 1 步', ' — 找出同类项。'],
 'para-00108': ['第 2 步', ' — 利用交换律把同类项重新排列在一起。务必让每一项带上正确的符号 (+/−)。'],
 'para-00113': ['求和：'],
 'para-00114': ['第 1 步', ' — 找出同类项。'],
 'para-00116': ['第 2 步', ' — 把同类项重新排列在一起。'],
 'para-00120': ['求差：'],
 'para-00121': ['第 1 步', ' — 找出同类项。'],
 'para-00123': ['第 2 步', ' — 把同类项重新排列在一起。'],
 'para-00124': ['记住要把减号分配给第二个多项式中的每一项。'],
 'para-00129': ['求差：'],
 'para-00130': ['第 1 步', ' — 找出同类项。'],
 'para-00132': ['第 2 步', ' — 把同类项重新排列在一起。'],
 'para-00136': ['求和与差。必要时，在多项式相减进行分配时要特别注意符号。'],
},
'6-1-3-evaluating-a-polynomial-function-for-a-given-value': {
 'blk-00001': ['6.1.3 • 求多项式函数在给定值处的函数值'],
 'para-00001': ['求下列各函数在', ', 和'],
 'blk-00005': ['对于函数', ', 求'],
 'para-00025': ['多项式函数', '是指函数值由多项式给出的函数。例如，', '和', '都是多项式函数，因为', '和', '都是多项式。'],
 'para-00026': ['求多项式函数的值时，先把给定值代入变量，再按运算顺序化简。'],
 'para-00027': ['我们来看几个例子。'],
 'para-00028': ['对于函数', ', 求：'],
 'para-00029': ['下面给出分步详解。'],
 'para-00030': ['第 1 步', ' — 为求出', ', 把', '代入'],
 'para-00038': ['第 1 步 — ', '为求出', ', 把', '代入'],
 'para-00046': ['第 1 步', ' — 为求出', ', 把', '代入'],
 'para-00054': ['对于函数', ', 求：'],
},
'6-1-4-adding-and-subtracting-polynomial-functions': {
 'blk-00001': ['6.1.4 • 多项式函数的加减'],
 'para-00001': ['把多项式函数相加，并对每个给定值求所得和函数的值。'],
 'para-00036': ['正如多项式可以做加减运算一样，多项式函数也可以做加减运算。'],
 'para-00038': ['我们来看几个例子。'],
 'para-00039': ['对于函数', '和', ', 求：'],
 'para-00040': ['下面给出分步详解。'],
 'para-00041': ['第 1 步 — ', '代入'],
 'para-00042': ['和'],
 'para-00043': ['第 1 步', ' — 去掉括号重写。'],
 'para-00045': ['第 3 步', ' — 把同类项放在一起。'],
 'para-00047': ['第 4 步', ' — 合并同类项。'],
 'para-00049': ['在第 (a) 部分，我们求出了', ', 现在要求出'],
 'para-00050': ['第 1 步', ' — 为求出', ', 代入'],
 'para-00052': ['第 2 步', ' — 化简。'],
 'para-00054': ['注意，我们也可以先分别求出', '的值，方法为先求', '和', '，再把结果相加。'],
 'para-00055': ['第 1 步', ' — 求'],
 'para-00057': ['第 2 步', ' — 求'],
 'para-00059': ['第 3 步', ' — 求'],
 'para-00061': ['第 4 步', ' — 代入', '和'],
 'para-00063': ['第 1 步 — ', '代入'],
 'para-00064': ['和'],
 'para-00065': ['第 2 步', ' — 去掉括号重写。'],
 'para-00067': ['第 3 步', ' — 把同类项放在一起。'],
 'para-00069': ['第 4 步 — ', '合并同类项。'],
 'para-00071': ['第 1 步', ' — 为求出', ', 代入'],
 'para-00073': ['第 2 步', ' — 化简。'],
 'para-00075': ['对于函数', '和', ', 求：'],
},
'6-1-5-reviewing-polynomial-addition-and-subtraction': {
 'blk-00001': ['6.1.5 • 复习多项式的加减'],
 'para-00001': ['在另一张纸上画一个井字棋棋盘。本活动使用此处给出的多项式函数。'],
 'para-00003': ['对下面每道多项式题目，在井字棋棋盘上对应正确答案的位置画一个', '。'],
 'para-00005': ['对下面每道多项式题目，在井字棋棋盘上对应正确答案的位置画一个', '。'],
},
'6-1-6-practice': {
 'blk-00001': ['6.1.6 • 练习'],
 'para-00003': ['完成下列问题，练习本课所学的技能。'],
 'blk-00021': ['利用下列多项式函数回答第 6—10 题。'],
},
'6-1-7-lesson-summary': {
 'blk-00001': ['6.1.7 • 课程小结'],
 'para-00001': ['本课中，你学习了如何：'],
 'para-00002': ['以下', '活动', '帮助你达成了这些目标：'],
 'para-00003': ['在这些活动之后，你完成了以下', '练习'],
 'list-00002': [
   '6.1.1：理解多项式', '在本活动中，你对不同类型的多项式进行了分类，并求出了不同多项式的次数。',
   '6.1.2：多项式的加减', '在本活动中，你通过把同类项分组，完成了不同类型多项式的加减。',
   '6.1.2：自我检测', '6.1.2：补充资源',
   '6.1.3：求多项式函数在给定值处的函数值', '在本活动中，你把给定值代入各种多项式函数并化简求值。',
   '6.1.3：自我检测', '6.1.3：补充资源',
   '6.1.4：多项式函数的加减', '在本活动中，你运用前面活动中学到的技能进行多项式函数的加减，并通过对原函数与新函数代入同一个值求值来核对自己所做的事情。',
   '6.1.4：自我检测', '6.1.4：补充资源',
   '6.1.5：复习多项式的加减', '在本活动中，你复习了所学的所有多项式加减技能，用以完成一个井字棋谜题。'
 ],
},
'6-2-0-lesson-overview': {
 'blk-00001': ['6.2.0 • 课程概览'],
 'para-00001': ['本课中，你将计算不同类型多项式的乘法。你将学习二项式与二项式相乘的方法，以及多项式与多项式相乘的不同方法，包括利用多项式函数进行乘法。'],
 'para-00002': ['多项式常用于计算物理问题以及涉及抛射体和物体运动的其他现实情境。掌握本单元中的多项式运算将有助于今后的学习。'],
 'para-00003': ['学完本课后，你将能够：'],
 'para-00004': ['以下', '活动', '将帮助你达成这些目标：'],
 'para-00005': ['之后，你将进行', '练习与复习'],
},
'6-2-1-multiplying-monomials': {
 'blk-00001': ['6.2.1 • 单项式相乘'],
 'para-00002': ['由于单项式是代数式，我们可以利用指数性质来进行单项式相乘。'],
 'para-00017': ['多项式与单项式相乘，可通过乘法对加法的分配律来完成。'],
 'para-00018': ['求下列各式的乘积。'],
},
'6-2-2-multiplying-binomials': {
 'blk-00001': ['6.2.2 • 二项式相乘'],
 'para-00001': ['表达式', '中的两个二项式在表中用三种不同方法求解。请描述这两个二项式是如何相乘的。'],
 'para-00049': ['如果你遇到卡壳，下面的视频也可以帮助分解解题步骤。'],
 'para-00076': ['问题动画：用代数瓷砖计算二项式相乘'],
 'para-00050': ['计算下列各二项式的乘积。'],
 'para-00071': ['正如数的乘法有多种表示方法一样，利用乘法对加法的分配律计算二项式与二项式相乘也有若干不同的表示方式。'],
 'para-00072': ['用分配律展开并计算二项式的乘积。'],
 'para-00075': ['第 1 步', ' — 分配二项式'],
 'para-00077': ['第 2 步', ' — 接着把各项分别分配相乘。'],
 'para-00079': ['第 3 步', ' — 合并同类项。'],
 'para-00083': ['第 1 步', ' — 分配二项式'],
 'para-00085': ['第 2 步', ' — 把各项分别分配相乘。'],
 'para-00087': ['第 3 步', ' — 合并同类项。'],
 'para-00089': ['如果经常计算二项式相乘，你可能会发现一个规律：结果中的第一项是两个二项式中', '首', '项的乘积。第二项和第三项分别是两个', '外', '项相乘以及两个', '内', '项相乘的乘积，而最后一项则是两个', '末', '项相乘所得。'],
 'para-00090': ['我们把“首、外、内、末”（First, Outer, Inner, Last）缩写为 FOIL。这几个字母分别代表“首项、外项、内项、末项”。我们用它作为计算二项式相乘的另一种方法。FOIL 这个词便于记忆，并能确保我们找全四个乘积。'],
 'para-00091': ['我们用两种方法计算', '的乘积。'],
 'para-00093': ['下面总结 FOIL 法的步骤。注意，FOIL 法只适用于二项式相乘，不适用于其他多项式！'],
 'para-00095': ['第 1 步', ' — 计算', '首', '项相乘。'],
 'para-00096': ['第 2 步', ' — 计算', '外', '项相乘。'],
 'para-00097': ['第 3 步', ' — 计算', '内', '项相乘。'],
 'para-00098': ['第 4 步', ' — 计算', '末', '项相乘。'],
 'para-00099': ['第 5 步', ' — 如可能，合并同类项。'],
 'para-00101': ['用 FOIL 法计算时，画出箭头有助于把注意力集中在该规律上，从而更容易运用。'],
 'para-00102': ['接下来我们看几个用 FOIL 规律计算两个二项式相乘的例子。'],
 'para-00103': ['用 FOIL 法计算下列二项式的乘积。'],
 'para-00106': ['第 1 步', ' — 计算', '相乘。'],
 'para-00108': ['第 2 步', ' — 计算', '相乘。'],
 'para-00110': ['第 3 步', ' — 计算', '相乘。'],
 'para-00112': ['第 4 步', ' — 计算', '相乘。'],
 'para-00114': ['第 5 步', ' — 合并同类项。'],
 'para-00119': ['第 1 步', ' — 计算', '首项相乘，', ''],
 'para-00121': ['第 2 步', ' — 计算', '外项相乘，', ''],
 'para-00123': ['第 3 步', ' — 计算', '内项相乘，', ''],
 'para-00125': ['第 4 步', ' — 计算', '末项相乘，', ''],
 'para-00127': ['第 5 步', ' — 合并同类项。'],
 'para-00129': ['另一种适用于所有多项式的表示方法是竖式对齐法，它与整数乘法所用的方法非常相似。仔细观察下面这个两位数相乘的例子。'],
 'para-00131': ['先用 23 乘 6 得到 138。'],
 'para-00024': ['接着用 23 乘 4，把部分积对齐到正确的数位上。'],
 'para-00025': ['在个位上用 0 占位，因为这里实际是用 4 个十去乘。'],
 'para-00132': ['最后，把各部分积相加。'],
 'para-00134': ['用竖式对齐法计算：', '。哪个二项式写在上方都没有关系。'],
 'para-00135': ['第 1 步', ' — 用', '乘'],
 'para-00136': ['第 2 步', ' — 用', '乘'],
 'para-00137': ['第 3 步', ' — 合并同类项。'],
 'para-00138': ['注意，这些部分积与 FOIL 法中的各项是相同的。'],
 'para-00140': ['至此我们已经用了三种方法计算二项式相乘。务必把每种过程都练习一遍，并试着判断自己更喜欢哪一种。'],
 'para-00141': ['第 1—2 题请使用上述任意一种方法计算二项式的乘积。'],
},
}

def nodes_of(h):
    return [p for p in re.split(r'(<[^>]+>)', h) if p and not p.startswith('<') and p.strip()]

def prose_indices(h):
    """Only text nodes containing English prose (>=2 consecutive letters), not MathML digits/operators."""
    return [i for i, p in enumerate(re.split(r'(<[^>]+>)', h))
            if p and not p.startswith('<') and p.strip() and re.search(r'[A-Za-z]{2}', p)]

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

POST = {
 '6-1-1-understanding-polynomials': {
   'para-00002': ('>A ', '>一个 '),
   'para-00003': ('>A ', '>一个 '),
   'para-00004': ('>A ', '>一个 '),
 },
}

def apply(slug, d):
    bmap = BLOCKS[slug]
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i in bmap:
            zs = bmap[i]
            parts = re.split(r'(<[^>]+>)', h)
            pis = [j for j, p in enumerate(parts) if p and not p.startswith('<') and p.strip() and re.search(r'[A-Za-z]{2}', p)]
            # &nbsp; spacer nodes count as prose by regex; exclude them
            pis = [j for j in pis if 'nbsp' not in parts[j]]
            assert len(zs) == len(pis), (slug, i, 'count', len(zs), len(pis), [norm(parts[j])[:70] for j in pis])
            for j, z in zip(pis, zs):
                parts[j] = z
            b['zh'] = ''.join(parts)
            continue
        # 标题与章节标签
        if i.startswith('title-'):
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + C.TITLES[slug] + '</span></h2>'
            continue
        if i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            suffix = C.TITLES[slug].split(' ', 1)[-1] if ' ' in C.TITLES[slug] and C.TITLES[slug][0].isdigit() else C.TITLES[slug]
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + suffix + x.group(3), h)
            continue
        # 默认：仅替换通用英文文本节点
        parts = re.split(r'(<[^>]+>)', h)
        for j in prose_indices(h):
            key = norm(parts[j])
            if key in COMMON:
                parts[j] = COMMON[key]
        b['zh'] = ''.join(parts)
    for bid, (a, b) in POST.get(slug, {}).items():
        for blk in d['blocks']:
            if blk['id'] == bid:
                assert a in blk['zh']
                blk['zh'] = blk['zh'].replace(a, b, 1)
    d['title']['zh'] = C.TITLES[slug]
    d['status'] = 'translated'
    for b in d['blocks']:
        b['text_zh'] = C.clean(b['zh'])
    with open(os.path.join(C.PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(C.TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    # 输出残留英文块供核对
    residual = []
    for b in d['blocks']:
        en_nodes = [norm(re.sub(r'<[^>]+>', '', x)) for x in re.findall(r'>([^>]+)<|<([^>]+)>.*', '') ] if False else []
        en_nodes = [norm(b['en'].split('>')[0])] if False else [norm(x) for x in nodes_of(b['en']) if re.search(r'[A-Za-z]{3}', x) and 'nbsp' not in x]
        zh_nodes = [norm(x) for x in nodes_of(b['zh']) if re.search(r'[A-Za-z]{3}', x) and 'nbsp' not in x]
        if en_nodes and zh_nodes:
            residual.append((b['id'], en_nodes[:3], zh_nodes[:3]))
    print(f"{'OK ' if not residual else 'CHECK'} {slug}: {len(d['blocks'])} blocks, {len(residual)} residual")
    for r in residual:
        print('   ', r[0], 'EN:', r[1], 'ZH:', r[2])
    return residual

if __name__ == '__main__':
    allres = []
    for slug in C.TITLES:
        d = C.load(slug)
        allres += [(slug,)+x for x in apply(slug, d)]
    C.sync_counts()
    print('TOTAL RESIDUAL:', len(allres))
