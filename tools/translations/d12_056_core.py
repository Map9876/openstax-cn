# -*- coding: utf-8 -*-
"""D12-056 shared helpers: translate prose text nodes while preserving MathML/HTML markup."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '6-applying-an-area-model-to-polynomials': '把面积模型应用于多项式',
    '6-1-0-lesson-overview': '6.1.0 课程概览',
    '6-1-1-understanding-polynomials': '6.1.1 理解多项式',
    '6-1-2-adding-and-subtracting-polynomials': '6.1.2 多项式的加减',
    '6-1-3-evaluating-a-polynomial-function-for-a-given-value': '6.1.3 求多项式函数在给定值处的函数值',
    '6-1-4-adding-and-subtracting-polynomial-functions': '6.1.4 多项式函数的加减',
    '6-1-5-reviewing-polynomial-addition-and-subtraction': '6.1.5 复习多项式的加减',
    '6-1-6-practice': '6.1.6 练习',
    '6-1-7-lesson-summary': '6.1.7 课程小结',
    '6-2-0-lesson-overview': '6.2.0 课程概览',
    '6-2-1-multiplying-monomials': '6.2.1 单项式相乘',
    '6-2-2-multiplying-binomials': '6.2.2 二项式相乘',
}

# 通用短语（长句优先匹配）
GLOBAL = [
    ('In this activity, whenever you see 💬, stop and share your responses with your partner. If you have different responses, try to come to a consensus.',
     '在本活动中，每当你看到 💬，请停下来与同伴分享你的回答。如果两人的回答不同，试着达成共识。'),
    ('Polynomials are frequently used in calculating physics problems and other real-world situations involving projectiles and the motion of objects. Mastering the polynomial operations in this unit will help you in future studies.',
     '多项式常用于计算物理问题以及涉及抛射体和物体运动的其他现实情境。掌握本单元中的多项式运算将有助于今后的学习。'),
    ('Here are the activities that will help you reach those goals:', '以下活动将帮助你达成这些目标：'),
    ('Here are the activities that helped you reach those goals:', '以下活动帮助你达成了这些目标：'),
    ('When you finish this lesson, you will be able to:', '学完本课后，你将能够：'),
    ('In this lesson, you learned how to:', '本课中，你学习了如何：'),
    ('After that, you’ll', '之后，你将进行'),
    ('After these activities, you completed the following', '在这些活动之后，你完成了以下'),
    ('Let’s look at some examples.', '我们来看几个例子。'),
    ('The following is a step-by-step breakdown.', '下面给出分步详解。'),
    ('Additional Resources', '补充资源'),
    ('Self Check', '自我检测'),
    ('Lesson Overview', '课程概览'),
    ('Lesson Summary', '课程小结'),
    ('Checking In', '自我检测'),
    ('Practice', '练习'),
    ('Activity', '活动'),
    ('Warm Up', '热身'),
    ('Cool Down', '收尾活动'),
    ('Extension', '拓展'),
    ('Are you ready for more?', '还想继续挑战吗？'),
    ('Try It:', '试一试：'),
    ('Example ', '例 '),
    ('Step 1 - ', '第 1 步 — '),
    ('Step 2 - ', '第 2 步 — '),
    ('Step 3 - ', '第 3 步 — '),
    ('Step 4 - ', '第 4 步 — '),
    ('Step 5 - ', '第 5 步 — '),
    ('Step 1', '第 1 步'),
    ('Step 2', '第 2 步'),
    ('Step 3', '第 3 步'),
    ('Step 4', '第 4 步'),
    ('Step 5', '第 5 步'),
    ('practice and review', '练习与复习'),
    ('practice', '练习'),
    (' Combining like terms.', ' 合并同类项。'),
    ('Combine like terms.', '合并同类项。'),
    ('Remove the parentheses.', '去括号。'),
    ('Simplify.', '化简。'),
    ('Multiply.', '乘法计算。'),
    ('Substitute', '代入'),
    ('Substitute ', '代入 '),
    ('practice and review', '练习与复习'),
]# 精确文本节点翻译映射（不含 MathML 标签）
EXACT = {
    # 6.1.0 / 6.1.7 / 6.2.0 titles & labels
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
    # 6.1.0 prose
    ('In this lesson, you will review what you have learned about polynomials to classify them into like terms to solve addition and subtraction problems. You will solve addition and subtraction problems using polynomial functions. You will be able to compare your work by evaluating these functions and solutions for given values.'):
        '本课中，你将复习所学的多项式知识，把同类项归类以解决加减问题。你将利用多项式函数解决加减问题，并通过对这些函数和结果代入给定值求值来核对自己所做的事情。',
    ('In this lesson, you will multiply different types of polynomials. You will learn methods to multiply binomials by other binomials. You will learn different methods to multiply polynomials by other polynomials, including using polynomial functions.'):
        '本课中，你将计算不同类型多项式的乘法。你将学习二项式与二项式相乘的方法，以及多项式与多项式相乘的不同方法，包括利用多项式函数进行乘法。',
    # 6.1.1
    ('A '): '一个 ',
    (' is an algebraic expression with exactly one term: '): '是恰好含有一项的代数式：',
    (' is an algebraic expression with exactly two terms: '): '是恰好含有两项的代数式：',
    (' is an algebraic expression with exactly three terms: '): '是恰好含有三项的代数式：',
    ('monomial'): '单项式',
    ('binomial'): '二项式',
    ('trinomial'): '三项式',
    ('Monomials, binomials, and trinomials are all different types of polynomials. A '):
        '单项式、二项式和三项式都是不同类型的多项式。',
    (' is a monomial or two or more monomials combined by addition or subtraction.'):
        '是单项式，或通过加法或减法把两个及两个以上单项式合并而成的式子。',
    ('polynomial'): '多项式',
    ('degree of a polynomial'): '多项式的次数',
    ('The '): '',
    (' is the highest degree of all its terms.'): '是其所有项中次数最高者的次数。',
    ('Examine the following expressions and use them to answer questions 1 – 6.'):
        '观察下列代数式，并用它们回答第 1—6 题。',
    # 6.1.2
    'We will solve these two problems as a class.': '我们将全班一起解决这两道题。',
    '1. Do these terms have the same variables with the same exponents? Explain your answer.':
     '1. 这些项的变量相同且指数也相同吗？说明你的答案。',
    '2. Add the terms together: ': '2. 把这些项相加：',
    '. What is the sum?': '。和是多少？',
    ('In problems 3 – 7, simplify the monomial addition and subtraction problems on your own.'):
        '第 3—7 题请独立完成单项式的加减化简。',
    ('In problems 9 - 14, simplify the polynomial addition and subtraction problems on your own.'):
        '第 9—14 题请独立完成多项式的加减化简。',
    'Adding and Subtracting Monomials': '单项式的加减',
    'Adding and Subtracting Polynomials': '多项式的加减',
    ('We have learned how to simplify expressions by combining like terms. Remember, like terms must have the same variables with the same exponent. Since monomials are terms, adding and subtracting monomials is the same as combining like terms. If the monomials are like terms, we just combine them by adding or subtracting the coefficients. Remember that like terms must have the same variables with the same exponents.'):
        '我们已经学过如何通过合并同类项来化简代数式。记住，同类项必须含有相同的变量且各变量的指数也相同。由于单项式就是项，单项式的加减与合并同类项是一回事。如果这些单项式是同类项，只需将它们的系数相加或减即可。请记住，同类项必须具有相同的变量及相同的指数。',
    'These terms have the same variables and the same exponents:': '这些项具有相同的变量和相同的指数：',
    'So we can add the monomials:': '因此我们可以把这些单项式相加：',
    ('The variables and exponents of the monomials do not change when we add or subtract them.'):
        '对单项式进行加减时，变量及其指数都不会改变。',
    ('We can think of adding and subtracting polynomials as just adding and subtracting a series of monomials. Look for the like terms—those with the same variables and the same exponent. The Commutative Property allows us to rearrange the terms to put like terms together.'):
        '我们可以把多项式的加减看作一系列单项式的加减。找出同类项——即变量相同且指数也相同的项。交换律允许我们重新排列各项，把同类项放在一起。',
    'Find the sum:': '求和：',
    'Find the difference:': '求差：',
    ('Find the sum and difference. If necessary, be careful with the signs as you distribute while subtracting the polynomials.'):
        '求和与差。必要时，在多项式相减进行分配时要特别注意符号。',
    ('Step 1 - Identify like terms by finding those with the same variable and same exponent.'):
        '第 1 步 — 找出变量相同且指数也相同的项，以识别同类项。',
    'Step 1 - Identify like terms.': '第 1 步 — 找出同类项。',
    ('Step 2 - Use the Commutative Property to rearrange like terms together. Be sure to take the appropriate sign with each term'):
        '第 2 步 — 利用交换律把同类项重新排列在一起。务必让每一项带上正确的符号',
    'Step 2 - Rearrange like terms together.': '第 2 步 — 把同类项重新排列在一起。',
    ('Remember to distribute the subtraction to all terms in the second polymnomial.'):
        '记住要把减号分配给第二个多项式中的每一项。',
    'Step 3 - Combine like terms.': '第 3 步 — 合并同类项。',
    'Step 1 - Combine like terms.': '第 1 步 — 合并同类项。',
    # 6.1.3
    'Evaluate each function for': '求下列各函数在',
    'For the function': '对于函数',
    ', find': '，求',
    ('A polynomial function is a function whose range values are defined by a polynomial. For example,'):
        '多项式函数是指函数值由多项式给出的函数。例如，',
    ' are polynomial functions because': '都是多项式函数，因为',
    ' are polynomials.': '都是多项式。',
    ('To evaluate a polynomial function, we will substitute the given value for the variable and then simplify using the order of operations.'):
        '求多项式函数的值时，先把给定值代入变量，再按运算顺序化简。',
    'The following is a step-by-step breakdown.': '下面给出分步详解。',
    ', substitute': '，把',
    ' for': ' 代入 ',
    'Step 2 - Simplify the exponents.': '第 2 步 — 化简乘方。',
    'Step 3 - Multiply.': '第 3 步 — 进行乘法运算。',
    'Step 4 - Simplify.': '第 4 步 — 化简。',
    'Try It: Evaluating a Polynomial Function for a Given Value': '试一试：求多项式函数在给定值处的函数值',
    'Evaluating a Polynomial Function for a Given Value': '求多项式函数在给定值处的函数值',
    # 6.1.4
    'Add the polynomial functions. Evaluate the sum for each given value.':
     '把多项式函数相加，并对每个给定值求所得和函数的值。',
    'Adding and Subtracting Polynomial Functions': '多项式函数的加减',
    ('Just as polynomials can be added and subtracted, polynomial functions can also be added and subtracted.'):
        '正如多项式可以做加减运算一样，多项式函数也可以做加减运算。',
    'For the functions': '对于函数',
    'For functions': '对于函数',
    'Step 1 - Substitute': '第 1 步 — 代入',
    'Step 2 - Rewrite without the parentheses.': '第 2 步 — 去掉括号重写。',
    'Step 3 - Put like terms together.': '第 3 步 — 把同类项放在一起。',
    'Step 4 - Combine like terms.': '第 4 步 — 合并同类项。',
    'In part (a), we found': '在第 (a) 部分，我们求出了',
    ', and now are asked to find': '，现在要求出',
    'Step 1 - To find': '第 1 步 — 为求出',
    'substitute': '代入',
    'Step 2 - Simplify.': '第 2 步 — 化简。',
    'Notice that we could have found': '注意，我们也可以先分别求出',
    ' by first finding the values of': ' 的值，方法为先求',
    ' separately and then adding the results.': '，再把结果相加。',
    'Step 1 - Find': '第 1 步 — 求',
    'Step 2 - Find': '第 2 步 — 求',
    'Step 3 - Find': '第 3 步 — 求',
    'Step 4 - Substitute': '第 4 步 — 代入',
    ' and ': ' 和 ',
    '.': '。',
    # 6.1.5
    ('Draw a tic-tac-toe board on an extra sheet of paper. Use the polynomial functions shown here for the activity.'):
        '在另一张纸上画一个井字棋棋盘。本活动使用此处给出的多项式函数。',
    'For each polynomial problem below, place an': '对下面每道多项式题目，在井字棋棋盘上对应正确答案的位置画一个',
    (' on your tic-tac-toe board corresponding to the location of its matching solution.'):
        '。',
    # 6.1.6
    ('Complete the following questions to practice the skills you have learned in this lesson.'):
        '完成下列问题，练习本课所学的技能。',
    ('Use the following polynomial functions to answer questions 6 – 10.'):
        '利用下列多项式函数回答第 6—10 题。',
    # 6.1.7
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'After these activities, you completed the following': '在这些活动之后，你完成了以下',
    ('In this activity, you classified different types of polynomials. You also found the degree of different polynomials.'):
        '在本活动中，你对不同类型的多项式进行了分类，并求出了不同多项式的次数。',
    ('In this activity, you added and subtracted different types of polynomials by grouping like terms.'):
        '在本活动中，你通过把同类项分组，完成了不同类型多项式的加减。',
    ('In this activity, you substituted given values into various polynomial functions and simplified to find solutions.'):
        '在本活动中，你把给定值代入各种多项式函数并化简求值。',
    ('In this activity, you used the skills learned in previous activities to add and subtract polynomial functions. You were able to compare your work by evaluating the original and new polynomial functions using the same value.'):
        '在本活动中，你运用前面活动中学到的技能进行多项式函数的加减，并通过对原函数与新函数代入同一个值求值来核对自己所做的事情。',
    ('In this activity, you reviewed all of the skills you learned adding and subtracting polynomials to solve a tic-tac-toe puzzle.'):
        '在本活动中，你复习了所学的所有多项式加减技能，用以完成一个井字棋谜题。',
    # 6.2.1
    ('Since monomials are algebraic expressions, we can use the properties of exponents to multiply monomials.'):
        '由于单项式是代数式，我们可以利用指数性质来进行单项式相乘。',
    ('Multiplying a polynomial by a monomial is done by applying the Distributive Property of Multiplication over Addition.'):
        '多项式与单项式相乘，可通过乘法对加法的分配律来完成。',
    'Find the product of each expression.': '求下列各式的乘积。',
    # 6.2.2
    'The binomials in the expression': '表达式中的两个二项式',
    (' are solved three different ways in the table. Describe how the two binomials are being multiplied.'):
        '在表中用三种不同方法求解。请描述这两个二项式是如何相乘的。',
    ('The video below can also help break down solutions if you find yourself stuck.'):
        '如果你遇到卡壳，下面的视频也可以帮助分解解题步骤。',
    'Problem Animation: Multiplying Binomials Using Algebra Tiles': '问题动画：用代数瓷砖计算二项式相乘',
    'Multiply each binomial.': '计算下列各二项式的乘积。',
    'Multiplying Binomials Using the Distributive Property': '用分配律计算二项式相乘',
    ('Just like there are different ways to represent multiplication of numbers, there are several different ways to represent how to multiply a binomial times a binomial using the Distributive Property of Multiplication over Addition.'):
        '正如数的乘法有多种表示方法一样，利用乘法对加法的分配律计算二项式与二项式相乘也有若干不同的表示方式。',
    'Distribute to multiply the binomials.': '用分配律展开并计算二项式的乘积。',
    'Step 1 - Distribute the binomial': '第 1 步 — 分配二项式',
    'Step 2 - Now, distribute the individual terms.': '第 2 步 — 接着把各项分别分配相乘。',
    'Step 2 - Distribute the individual terms.': '第 2 步 — 把各项分别分配相乘。',
    'Multiplying Binomials Using the FOIL Method': '用 FOIL 法计算二项式相乘',
    ('If you multiply binomials often enough, you may notice a pattern. Notice that the first term in the result is the product of the'):
        '如果经常计算二项式相乘，你可能会发现一个规律：结果中的第一项是两个二项式中',
    ('first'): '首',
    (' terms in each binomial. The second and third terms are the product of multiplying the two'):
        '项的乘积。第二项和第三项分别是两个',
    ('outer'): '外',
    (' terms and then the two'): '项相乘以及两个',
    ('inner'): '内',
    (' terms. And the last term results from multiplying the two'): '项相乘的乘积，而最后一项则是两个',
    ('last'): '末',
    ' terms.': '项相乘所得。',
    ('We abbreviate “First, Outer, Inner, Last” as FOIL. The letters stand for “First, Outer, Inner, Last.” We use this as another way to multiply binomials. The word FOIL is easy to remember and ensures we find all four products.'):
        '我们把“首、外、内、末”（First, Outer, Inner, Last）缩写为 FOIL。这几个字母分别代表“首项、外项、内项、末项”。我们用它作为计算二项式相乘的另一种方法。FOIL 这个词便于记忆，并能确保我们找全四个乘积。',
    'Let’s multiply': '我们用两种方法计算',
    ' using both methods.': ' 的乘积。',
    ('We summarize the steps of the FOIL method below. The FOIL method only applies to multiplying binomials, not other polynomials!'):
        '下面总结 FOIL 法的步骤。注意，FOIL 法只适用于二项式相乘，不适用于其他多项式！',
    'Step 1 - Multiply the First terms.': '第 1 步 — 首项相乘。',
    'Step 2 - Multiply the Outer terms.': '第 2 步 — 外项相乘。',
    'Step 3 - Multiply the Inner terms.': '第 3 步 — 内项相乘。',
    'Step 4 - Multiply the Last terms.': '第 4 步 — 末项相乘。',
    'Step 5 - Combine like terms, when possible.': '第 5 步 — 如可能，合并同类项。',
    'Step 5 - Combine like terms.': '第 5 步 — 合并同类项。',
    ('When you multiply by the FOIL method, drawing the arrows will help your brain focus on the pattern and make it easier to apply.'):
        '用 FOIL 法计算时，画出箭头有助于把注意力集中在该规律上，从而更容易运用。',
    ('Now we will review examples where we use the FOIL pattern to multiply two binomials.'):
        '接下来我们看几个用 FOIL 规律计算两个二项式相乘的例子。',
    'Multiply the binomials using the FOIL method.': '用 FOIL 法计算下列二项式的乘积。',
    'Step 1 - Multiply the': '第 1 步 — 计算',
    ' terms.': '项相乘。',
    'Step 1 - Multiply the First terms,': '第 1 步 — 首项相乘，',
    'Step 2 - Multiply the Outer terms,': '第 2 步 — 外项相乘，',
    'Step 3 - Multiply the Inner terms,': '第 3 步 — 内项相乘，',
    'Step 4 - Multiply the Last terms,': '第 4 步 — 末项相乘，',
    'Multiplying Binomials Using Vertical Alignment': '用竖式对齐法计算二项式相乘',
    ('Another representation that works for all polynomials is Vertical Alignment. It is much like the method you use to multiply whole numbers. Look carefully at this example of multiplying two-digit numbers.'):
        '另一种适用于所有多项式的表示方法是竖式对齐法，它与整数乘法所用的方法非常相似。仔细观察下面这个两位数相乘的例子。',
    'Start by multiplying 23 by 6 to get 138.': '先用 23 乘 6 得到 138。',
    ('Next, multiply 23 by 4, lining up the partial product in the correct columns.'):
        '接着用 23 乘 4，把部分积对齐到正确的数位上。',
    ('Use a 0 as a place holder in the ones column because you will be multiplying by 4 tens.'):
        '在个位上用 0 占位，因为这里实际是用 4 个十去乘。',
    'Finally, add the partial products.': '最后，把各部分积相加。',
    'Multiply using Vertical Alignment:': '用竖式对齐法计算：',
    ' It does not matter which binomial goes on the top.': ' 哪个二项式写在上方都没有关系。',
    'Step 1 - Multiply': '第 1 步 — 用',
    ' by': ' 乘 ',
    'Step 2 - Multiply': '第 2 步 — 用',
    'Step 3 - Add like terms.': '第 3 步 — 合并同类项。',
    ('Notice the partial products are the same as the terms in the FOIL method.'):
        '注意，这些部分积与 FOIL 法中的各项是相同的。',
    ('We have now used three ways to multiply binomials. Be sure to practice each process, and try to decide which one you prefer.'):
        '至此我们已经用了三种方法计算二项式相乘。务必把每种过程都练习一遍，并试着判断自己更喜欢哪一种。',
    ('In questions 1 – 2, multiply the binomials using any of the methods described.'):
        '第 1—2 题请使用上述任意一种方法计算二项式的乘积。',
    'Multiplying Binomials': '二项式相乘',
    # 6-applying-an-area-model-to-polynomials
    'For questions 1 – 3, use the instructions below.': '第 1—3 题请使用下面的说明。',
    'Use the Variables Screen to answer the following questions.': '使用“变量”界面回答下列问题。',
    ('1. Play around with entering your own variable expressions, then answer the following.'):
        '1. 试着输入自己构造的变量表达式，然后回答下列问题。',
    ('a. In an area model, how do the partial products (interior numbers) get calculated?'):
        'a. 在面积模型中，部分积（内部数字）是如何计算出来的？',
    ('b. In an area model, how does the total area get calculated?'):
        'b. 在面积模型中，总面积是如何计算出来的？',
    ('c. How do the partial products relate to the total area of the area model?'):
        'c. 部分积与面积模型的总面积有什么关系？',
    '2. Use the sim to model': '2. 用模拟工具表示',
    '3. Use the sim to model': '3. 用模拟工具表示',
    ('. What is the total area of this rectangle? Represent the total area in multiple ways. 💬'):
        '。这个长方形的总面积是多少？用多种方式表示总面积。💬',
    '4. Challenge yourself to work through levels 1 - 4 of the': '4. 挑战自己，完成',
    'Game': '游戏',
    '!': '！',
    ('5. How is multiplying variable expressions using an area model similar to multiplying numbers using an area model?'):
        '5. 用面积模型计算变量表达式相乘，与用面积模型计算数相乘有哪些相似之处？',
    ('Challenge yourself to work backwards and factor an algebraic expression!'):
        '挑战自己，反向推导并分解一个代数式的因式！',
    'Applying an Area Model to Polynomials': '把面积模型应用于多项式',
}

# 整块替换（模板/标题行等）
BLOCK_OVERRIDES = {
    '6-1-0-lesson-overview': {
        'blk-00001': '6.1.0 • 课程概览',
        'para-00005': '<p id="para-00005">之后，你将进行<strong>练习与复习</strong>。</p>',
    },
    '6-2-0-lesson-overview': {
        'blk-00001': '6.2.0 • 课程概览',
        'para-00005': '<p id="para-00005">之后，你将进行<strong>练习与复习</strong>。</p>',
    },
    '6-1-1-understanding-polynomials': {
        'blk-00001': '6.1.1 • 理解多项式',
    },
    '6-1-2-adding-and-subtracting-polynomials': {
        'blk-00001': '6.1.2 • 多项式的加减',
    },
    '6-1-3-evaluating-a-polynomial-function-for-a-given-value': {
        'blk-00001': '6.1.3 • 求多项式函数在给定值处的函数值',
    },
    '6-1-4-adding-and-subtracting-polynomial-functions': {
        'blk-00001': '6.1.4 • 多项式函数的加减',
    },
    '6-1-5-reviewing-polynomial-addition-and-subtraction': {
        'blk-00001': '6.1.5 • 复习多项式的加减',
        'para-00003': '<p id="para-00003">对下面每道多项式题目，在井字棋棋盘上对应正确答案的位置画一个 <math alttext="X"><mi>X</mi></math>。</p>',
        'para-00005': '<p id="para-00005">对下面每道多项式题目，在井字棋棋盘上对应正确答案的位置画一个 <math alttext="O"><mi>O</mi></math>。</p>',
    },
    '6-1-6-practice': {
        'blk-00001': '6.1.6 • 练习',
    },
    '6-1-7-lesson-summary': {
        'blk-00001': '6.1.7 • 课程小结',
        'para-00003': '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>',
    },
    '6-2-1-multiplying-monomials': {
        'blk-00001': '6.2.1 • 单项式相乘',
    },
    '6-2-2-multiplying-binomials': {
        'blk-00001': '6.2.2 • 二项式相乘',
    },
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def translate_nodes(en, pairs):
    """Translate text nodes outside HTML tags; keep every tag/MathML byte-identical."""
    parts = re.split(r'(<[^>]+>)', en)
    out = []
    for p in parts:
        if p.startswith('<') or not p.strip():
            out.append(p)
            continue
        s = p
        for a, b in pairs:
            if a in s:
                s = s.replace(a, b)
        out.append(s)
    return ''.join(out)

def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))

def save(slug, d, title_zh=None, extra=None):
    tzh = title_zh or TITLES[slug]
    overrides = dict(BLOCK_OVERRIDES.get(slug, {}))
    if extra:
        overrides.update(extra)
    pairs = sorted(list(EXACT.items()) + list(GLOBAL), key=lambda x: -len(x[0]))
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i in overrides:
            b['zh'] = overrides[i]
        elif i.startswith('title-'):
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>'
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            suffix = tzh.split(' ', 1)[-1] if ' ' in tzh and tzh[0].isdigit() else tzh
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + suffix + x.group(3), h)
        elif h.strip().startswith('<h'):
            txt = clean(h)
            b['zh'] = translate_nodes(h, pairs)
        else:
            b['zh'] = translate_nodes(h, pairs)
        if b['zh']:
            b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = tzh
    d['status'] = 'translated'
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    missing = [b['id'] for b in d['blocks'] if not b['zh']]
    print(('OK ' if not missing else 'MISSING ') + slug + ': ' + str(len(d['blocks'])) + ' blocks' + ((' -> ' + ', '.join(missing)) if missing else ''))
    return not missing

def sync_counts():
    reg_path = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(reg_path, encoding='utf-8'))
    toc_path = os.path.join(ROOT, 'data/books/algebra-1/toc.json')
    toc = json.load(open(toc_path, encoding='utf-8'))
    count = len([f for f in os.listdir(TRS) if f.endswith('.json')])
    for b in reg['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = count
    toc['translated_pages'] = count
    with open(reg_path, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
    with open(toc_path, 'w', encoding='utf-8') as f:
        json.dump(toc, f, ensure_ascii=False, indent=2)
    print('translated_pages ->', count)
