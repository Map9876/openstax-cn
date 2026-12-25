# -*- coding: utf-8 -*-
"""D12-047 shared helpers for algebra-1 chapter 5 pages."""
import json, os, re

ROOT = '/workspace'
BOOK = 'algebra-1'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '5-3-4-match-expressions-and-tables-with-situations': '5.3.4 将表达式和表格与情境配对',
    '5-3-5-describe-mathematically-changes-in-growth': '5.3.5 用数学语言描述增长的变化',
    '5-3-6-practice': '5.3.6 练习',
    '5-3-7-lesson-summary': '5.3.7 课程小结',
    '5-4-0-lesson-overview': '5.4.0 课程概览',
    '5-4-1-exponent-rules': '5.4.1 指数法则',
    '5-4-2-zero-exponent-rule': '5.4.2 零指数法则',
    '5-4-3-exponential-change-the-growth-factor': '5.4.3 指数变化：增长因子',
    '5-4-4-graphing-exponential-expressions': '5.4.4 绘制指数表达式的图象',
    '5-4-5-interpret-the-growth-factor-of-the-equation': '5.4.5 解释方程中的增长因子',
    '5-4-6-practice': '5.4.6 练习',
    '5-4-7-lesson-summary': '5.4.7 课程小结',
}

PHRASES = {
#    'Warm Up': '热身',
#    'Activity': '活动',
#    'Cool Down': '收尾活动',
#    'Checking In': '自我检测',
#    'Self Check': '自我检测',
    'Additional Resources': '补充资源',
    'Addition Resources': '补充资源',
    'Are you ready for more?': '想进一步挑战吗？',
    'Lesson Overview': '课程概览',
    'Lesson Summary': '课程小结',
#    'Practice': '练习',
    'Video: Matching Verbal Situations to Expressions and Tables': '视频：将文字情境与表达式和表格配对',
    'Multiple Representations Verbal Scenario': '多种表示：文字情境',
    'Zero as an Exponent': '零作为指数',
    'Identifying the Constant Ratio of the Exponential Function': '确定指数函数的常数比',
    'Defining Exponential Growth': '指数增长的定义',
    'Graphing Exponential Functions': '绘制指数函数的图象',
    'In this lesson, you learned how to:': '本课中，你学习了如何：',
    'When you finish this lesson, you will be able to:': '学完本课后，你将能够：',
    'Here are the activities that helped you reach those goals:': '以下活动帮助你达成了这些目标：',
    'After these activities, you completed the following practice :': '在这些活动之后，你完成了以下练习：',
    'Here are the activities that will help you reach those goals:': '以下活动将帮助你达成这些目标：',
    "After that, you'll practice and review .": '之后，你将练习与复习。',
    'Complete the following questions to practice the skills you have learned in this lesson.': '完成下列问题，练习本课所学的技能。',
    'Compare growth patterns using calculations and graphs.': '利用计算和图象比较增长模式。',
    'Use words and expressions to describe patterns in tables of values.': '用文字和表达式描述数值表中的模式。',
    'Write expressions and create tables of values to represent them using descriptions of linear and exponential relationships.': '根据线性关系与指数关系的描述写出表达式并制作数值表。',
    'Begin making connections between linear and exponential growth and the real world (especially financially).': '开始建立线性增长、指数增长与现实世界（尤其是财务情境）之间的联系。',
    'Explain the connections between an equation and a graph that represents exponential growth.': '解释表示指数增长的方程与图象之间的联系。',
    'Write and interpret an equation that represents exponential growth.': '写出并解释表示指数增长的方程。',
    'In this lesson, you will learn about equations that represent exponential growth and the growth factor or constant ratio in an exponential function. You will apply this knowledge in a real-world activity about the growth of bacteria.': '本课中，你将学习表示指数增长的方程，以及指数函数中的增长因子（即常数比），并把这些知识运用于关于细菌增长的真实情境活动。',
    'Find the value of ': '求出 ',
    ' that makes the equation true.': ' 的值，使该方程成立。',
    'The tables show the cat population on two islands over several years. Describe mathematically, as precisely as you\n  can, how the cat population on each island is changing.': '这些表格显示了两个岛屿上几年间猫的数量。请尽可能精确地用数学语言描述每个岛屿上猫的数量是如何变化的。',
    'Here are verbal descriptions of two situations, followed by tables and expressions that could help answer one of the questions in the situations.': '下面是两种情境的文字描述，随后给出的表格和表达式可帮助回答情境中的某个问题。',
    'Situation 1: A person has 80 followers on social media. The number of followers triples each year. How many\n    followers will she have after 4 years?': '情境 1：某人在社交媒体上有 80 名关注者，关注者人数每年变为原来的三倍。4 年后她将有多少名关注者？',
    'Situation 2: A tank contains 80 gallons of water and is getting filled at a rate of 3 gallons per minute. How\n    many gallons of water will be in the tank after 4 minutes?': '情境 2：一个水箱中有 80 加仑水，正以每分钟 3 加仑的速度注水。4 分钟后水箱里将有多少加仑水？',
    'Use the descriptions of Situation 1 and Situation 2 to help you answer questions 1 – 6. Be prepared to explain how the table or expression answers the question.': '借助情境 1 和情境 2 的描述回答问题 1–6。准备好说明表格或表达式是如何回答问题的。',
    'Which situation best describes the following table?': '下列哪个情境最能描述下面的表格？',
    'Watch the following video to learn more about matching verbal representations of a function with tables and expressions.': '观看下面的视频，进一步学习如何把函数的文字表示与表格和表达式配对。',
    'Which of the following is ': '下列哪一项',
#    ' NOT': '不',
    ' an example of a way to represent a chain of stores that currently has 4 stores but plans to double the number of stores they have each year for the next 5 years?': '是表示某连锁店的一种方式？该连锁店目前有 4 家门店，计划在未来 5 年内每年把门店数量翻一番。',
    'A food company currently has 5 convenience stores. It is considering two plans for expanding its chain of stores.': '一家食品公司目前有 5 家便利店，正考虑两种扩大连锁规模的方案。',
    'Plan A: Open 20 new stores each year.': '方案 A：每年新开 20 家门店。',
    'Plan B: Double the number of stores each year.': '方案 B：每年把门店数量翻一番。',
    'How many stores will there be after 5 years under each plan?': '按每种方案，5 年后会有多少家门店？',
    'Match each representation (a table or an expression) with one situation. Be prepared to explain how the table or expression answers the question.': '把每种表示（表格或表达式）与其中一个情境配对。准备好说明表格或表达式是如何回答问题的。',
    'To determine which options go with which scenario, you first need to analyze each scenario.': '要确定哪些选项对应哪种情境，首先需要分析每种情境。',
    'Let’s look at Plan A.': '我们来看方案 A。',
    'Let’s look at Plan B.': '我们来看方案 B。',
    'Therefore, Plan A is options 1, 5, and 6, and Plan B is options 2, 3, and 4.': '因此，方案 A 对应选项 1、5、6，方案 B 对应选项 2、3、4。',
    'Represent the following scenario as a table and as two different mathematical expressions:': '用表格和两个不同的数学表达式表示下面的情境：',
    'A tank contains 80 gallons of water and is getting filled at a rate of 3 gallons per minute. How many gallons of water will be in the tank after 4 minutes?': '一个水箱中有 80 加仑水，正以每分钟 3 加仑的速度注水。4 分钟后水箱里将有多少加仑水？',
    'Which expression equals ': '下列哪个表达式等于 ',
    'Which of the following statements are true? ': '下列哪些说法正确？',
#    'Select two': '选出两项',
#    ' that apply.': '。',
    'Investment A has a higher initial balance than investment B.': '投资 A 的初始余额高于投资 B。',
    'Investment A has a common ratio.': '投资 A 有常数比。',
    'Investment B has a common ratio.': '投资 B 有常数比。',
    'Investment A is growing by the same number of dollars each year.': '投资 A 每年增加相同数量的美元。',
    'Investment B is growing by the same number of dollars each year.': '投资 B 每年增加相同数量的美元。',
    'After 12 years, investment B will result in more money.': '12 年后，投资 B 的钱更多。',
    'If there are ': '若某个月有 ',
    ' ants in one month, which expression represents how many ants there will be one month later?': ' 只蚂蚁，哪个表达式表示一个月后会有多少只蚂蚁？',
    'A swimming pool contains 500 gallons of water. A hose is turned on, and it fills the pool at a rate of 24 gallons per minute. Which expression represents the amount of water in the pool, in gallons, after 8 minutes?': '一个游泳池中有 500 加仑水。打开水管后，它以每分钟 24 加仑的速度向池中注水。哪个表达式表示 8 分钟后池中的水量（单位：加仑）？',
    'The population of a city is 100,000. It doubles each decade for 5 decades. ': '一座城市的人口为 100,000，每十年翻一番，共持续 5 个十年。',
    'Select the two': '选出两个',
    ' expressions that represent the population of the city after 5 decades.': '表示 5 个十年后该城市人口的表达式。',
    'Bank account C starts with $10 and doubles each week. Bank account D starts with $1,000 and grows by $500 each week. When will account C contain more money than account D?': '银行账户 C 以 10 美元起存，每周翻一番；银行账户 D 以 1,000 美元起存，每周增加 500 美元。什么时候账户 C 里的钱会比账户 D 多？',
    'Account C will contain more money than account D after 10 weeks.': '10 周后，账户 C 的钱会比账户 D 多。',
    'Account C will contain more money than account D after 7 weeks.': '7 周后，账户 C 的钱会比账户 D 多。',
    'Account C will never contain more money than account D.': '账户 C 的钱永远不会比账户 D 多。',
    'Account C will contain more money than account D after 2 weeks.': '2 周后，账户 C 的钱会比账户 D 多。',
    'Complete the table by entering the values for a, b, and c below the table. Take\n          advantage of any patterns you notice.': '填写表格，并在表格下方写出 a、b、c 的值。利用你发现的任何规律。',
#    'Why is ': '为什么 ',
#    ', but ': ' 都等于 1，而 ',
    ' is not\n          the same as ': ' 与 ',
#    '?': ' 不相同？',
    'Answering this question will help us understand the ': '回答这个问题有助于我们理解',
    ' zero exponent rule': '零指数法则',
    'Exponents in general represent repeated multiplication, much like\n          multiplication represents repeated addition. Let’s use that understanding to evaluate ': '一般地，指数表示重复乘法，正如乘法表示重复加法。利用这一理解来计算 ',
    '8 and 125 are obviously very different, but the method to get to each\n          answer was the same. If we rewrite it as a table, we can work backward to understand how ': '8 和 125 显然大不相同，但得到各自结果的方法是一样的。若把它改写成表格，就可以倒推理解为什么 ',
    ' are\n          both 1.': ' 都等于 1。',
#    'Using ': '利用 ',
    ' and\n          filling in the parts we have found results in Table 1:': ' 并填入已求出的部分，得到表 1：',
    'Repeating that process for ': '对 ',
    ' results in Table 2:': ' 重复这一过程，得到表 2：',
    'Since exponents represent repeated multiplication in both tables,\n          additional terms are found by multiplying again by the base. What if we worked backward?\n          If you multiply to move to the right in the table, you can divide by the common ratio to\n          work backward. Start with the 8, and work backward to fill in the table:': '由于两张表中的指数都表示重复乘法，后续各项都由前一项再乘以底数得到。如果倒过来推呢？在表中向右移动是乘，那么倒推时就可以除以常数比。从 8 开始，倒推填完表格：',
    'Repeat the process for Table 2:': '对表 2 重复这一过程：',
    'After you have worked backward in each table, you will see that ': '在两张表中分别倒推之后，你会发现 ',
    ' both\n          equal 1. When 1 is the exponent, your answer is the same as the common ratio, so when you\n          divide by the common ratio, you end up with 1 as your answer every time. This is an\n          important rule that can save a lot of time.': ' 都等于 1。当指数为 1 时，结果等于常数比，所以除以常数比时每次都会得到 1。这是一条能节省大量时间的重要法则。',
    'Find the value of each of the following:': '求出下列各式的值：',
    'In an exponential function, the output is multiplied by the same factor every time the input increases by one. The multiplier is called the growth factor .': '在指数函数中，输入每增加 1，输出就乘以同一个因数。这个乘数称为增长因子。',
    'In an exponential function, the output is multiplied by the same factor every time the input increases by one. The multiplier is called the growth factor.': '在指数函数中，输入每增加 1，输出就乘以同一个因数。这个乘数称为增长因子。',
    'In a biology lab, 500 bacteria reproduce by splitting. Every hour, on the hour, each bacterium splits into two bacteria. Fill in the table by writing an expression to show the number of bacteria after each hour.': '在生物实验室里，500 个细菌通过分裂繁殖。每小时整点时，每个细菌分裂成两个细菌。填写表格，写出表示每小时后细菌数量的表达式。',
    'Which equation relates ': '哪个方程把',
    ', the number of\n              bacteria, to ': '（细菌数量）与 ',
    ', the number of\n              hours?': '（小时数）联系起来？',
    'The population of a city is 100,000. It doubles each decade. Write an equation ': '一座城市的人口为 100,000，每十年翻一番。写出一个方程 ',
    ' that relates the population to ': '，把人口与 ',
    ', time in decades.': '（以十年为单位的时间）联系起来。',
    'What is the constant ratio (also called the growth factor) of the exponential function shown in the table? Rewrite each term to show the initial value and repeated use of the constant ratio.': '表中所示指数函数的常数比（也称增长因子）是多少？把每一项改写，以显示初始值以及常数比的重复使用。',
    'Because the output of exponential functions increases very rapidly,\n          the term “exponential growth” is often used in everyday language to describe anything that\n          grows or increases rapidly. However, exponential growth can be defined more precisely in a\n          mathematical sense. If the growth rate is proportional to the amount present, the function\n          models exponential growth.': '由于指数函数的输出增长非常迅速，日常语言中常用“指数增长”来形容任何快速增长或增加的事物。不过，指数增长在数学上有更精确的定义：如果增长率与现有量成正比，该函数就刻画了指数增长。',
    'A function that models ': '刻画',
    ' grows by a rate proportional to the amount present. For any real number ': '的函数按与现有量成正比的速率增长。对任意实数 ',
    ' and any positive real\n          numbers ': ' 以及任意正实数 ',
#    ' such that ': ' 且满足 ',
    ', an exponential growth\n          function has the form': '，指数增长函数具有以下形式：',
#    'where': '其中',
    ' is the initial or\n          starting value of the function.': ' 是函数的初始值或起始值。',
    ' is the growth\n          factor or growth multiplier per unit ': ' 是每单位 ',
    'The initial or starting value of the function is 4, because that is\n          when the value of ': '函数的初始值为 4，因为此时 ',
#    ' is 0.': ' 的值为 0。',
    'The constant ratio, ': '常数比 ',
    ', would be 3, since every value\n          in the table is 3 times the previous term.': ' 为 3，因为表中每一项都是前一项的 3 倍。',
    'What is the constant ratio of the following exponential function?': '下列指数函数的常数比是多少？',
    'Use the graphing tool or technology outside the course. Refer back to\n        your work in the table in activity 5.4.3: Exponential Change: The Growth Factor, where ': '使用绘图工具或课程之外的技术。回顾活动 5.4.3《指数变化：增长因子》中表格的结果，其中 ',
    '. Use that\n        information and the given coordinate planes to graph the following using the Desmos tool\n        below.': '。利用这些信息和给定的坐标平面，借助下面的 Desmos 工具画出下列图象。',
    'Use the equation ': '利用方程 ',
    ' to answer\n        questions 1 – 7': ' 回答问题 1–7',
#    'Graph ': '画出 ',
#    '.': ' 的图象。',
    'When graphing any function, it often helps to start with a table. The table should always contain a minimum of 3 to 5 entries. The more information you have, the easier it is to sketch the graph. The information below is generic and applies to the graph of most exponential growth functions.': '绘制任何函数的图象时，通常先从表格入手会很有帮助。表格至少应包含 3 到 5 项。信息越多，越容易勾勒出图象。下面的信息是通用性质，适用于大多数指数增长函数的图象。',
    'This information can be used to create a graph and connect the points with a smooth curve.': '利用这些信息可以作出图象，并用光滑曲线连接各点。',
    'Once a table of values is created, plot each of the points on a coordinate plane, remembering that exponential functions are more of a smooth curve. It is possible that your points don’t fit on the graph you have created, but they can be useful to “see” your graph continue off the coordinate plane.': '列出数值表后，把各点描在坐标平面上，记住指数函数的图象更像一条光滑曲线。有些点可能落在你所画的坐标系之外，但它们有助于“想象”图象如何延伸出坐标平面。',
    'An asymptote is a line or curve that a function approaches but does\n          not intersect or touch. In other words, as the input values of a function approach a\n          certain value or tend towards infinity or negative infinity, the function values get\n          arbitrarily close to the asymptote without actually crossing it. Asymptotes can provide\n          valuable information about the behavior of a function and can help in understanding its\n          limits and range.': '渐近线是函数无限接近但不相交、不接触的直线或曲线。换句话说，当函数的输入值趋近某个值或趋于无穷大、负无穷大时，函数值可以任意接近渐近线，却实际上不会穿过它。渐近线能提供有关函数性态的重要信息，有助于理解函数的极限和值域。',
    'Since equation ': '由于方程 ',
    ' represents an exponential function, we determine the asymptote of this function by\n          considering the behavior of the function as ': ' 表示指数函数，我们通过考察当 ',
    ' approaches positive or negative\n          infinity.': ' 趋于正无穷或负无穷时函数的性态，来确定该函数的渐近线。',
#    'As ': '当 ',
    ' approaches positive infinity,\n          the values of ': ' 趋于正无穷时，',
    ' will\n          grow exponentially larger. There is no upper bound, and the function increases without\n          bound as ': ' 的值将按指数规律无限增大。没有上界，随着 ',
    ' increases. Therefore, there is\n          no horizontal asymptote in the positive direction.': ' 增大，函数无界增长。因此，在正方向上没有水平渐近线。',
    'Similarly, as ': '类似地，当 ',
    ' approaches negative infinity,\n          the values of ': ' 趋于负无穷时，',
    ' will\n          become very small but never reach zero. In this case, there is also no horizontal\n          asymptote in the negative direction.': ' 的值会变得非常小，但永远不会等于零。此时，在负方向上也没有水平渐近线。',
    'Therefore, the function ': '因此，函数 ',
    ' does\n          not have a horizontal asymptote in either direction. The graph of the function will\n          continue to increase, ': ' 在两个方向上都没有水平渐近线。随着 ',
    ', indefinitely as ': '',
    ', indefinitely as ': '，',
    ' increases or decreases.': ' 增大或减小，图象将持续上升、延伸出坐标平面，永无止境。',
    'Which expression is equal to ': '下列哪个表达式等于 ',
    'Select three ': '选出三个',
    'expressions that are equivalent to ': '与 ',
#    '.': ' 等价的表达式。',
    'Choose an equation that relates ': '选择一个方程，把 ',
    ', the value of the bond, to ': '（债券价值）与 ',
    ', the number of decades since the bond was bought.': '（自购买债券以来经过的十年数）联系起来。',
    'How many turtles are in the population when it is first measured?': '首次测量时，海龟种群中有多少只海龟？',
    'Use the following information to answer questions 11 and 12.': '利用以下信息回答问题 11 和 12。',
    'Bank Account A starts with $5,000 and grows by $1,000 each week. ': '银行账户 A 以 5,000 美元起存，每周增加 1,000 美元。',
    'Bank Account B starts with $1 and doubles each week': '银行账户 B 以 1 美元起存，每周翻一番',
    'Which account has more money after one week?': '一周后哪个账户的钱更多？',
    'Bank Account A': '银行账户 A',
    'Bank Account B': '银行账户 B',
    '5.3.1: Creating a Pictorial Representation of Exponential Growth': '5.3.1：用图示表示指数增长',
    '5.3.2: Exploring Different Growth Patterns': '5.3.2：探索不同的增长模式',
    '5.3.3: Compare and Contrast Two Pattern': '5.3.3：比较与对照两种模式',
    '5.3.4: Match Expressions and Tables with Situations': '5.3.4：将表达式和表格与情境配对',
    '5.3.5: Describe Mathematically Changes in Growth': '5.3.5：用数学语言描述增长的变化',
    '5.3.6: Practice': '5.3.6：练习',
    '5.4.1: Exponent Rules': '5.4.1：指数法则',
    '5.4.2: Zero Exponent Rule': '5.4.2：零指数法则',
    '5.4.3: Exponential Change: The Growth Factor': '5.4.3：指数变化：增长因子',
    '5.4.4: Graphing Exponential Expressions': '5.4.4：绘制指数表达式的图象',
    '5.4.5: Interpret the Growth Factor of the Equation': '5.4.5：解释方程中的增长因子',
    '5.4.6: Practice': '5.4.6：练习',
    '5.4.7: Lesson Summary': '5.4.7：课程小结',
}

def clean(h):
    h = re.sub(r'<!--[\s\S]*?-->', ' ', h)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def sub_text(html, mapping):
    if not mapping:
        return html
    pat = re.compile('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)))
    out, i = [], 0
    for m in re.finditer(r'<[^>]+>', html):
        if m.start() > i:
            out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    if i < len(html):
        out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:]))
    return ''.join(out)

def rep(en, pairs):
    for a, b in pairs:
        assert a in en, 'missing segment: ' + repr(a)
        en = en.replace(a, b, 1)
    return en

def math_parts(html):
    return re.findall(r'<span class="os-math-in-para">.*?</span>', html, re.S)

def setup(d, slug):
    tzh = TITLES[slug]
    suffix = tzh.split(' ', 1)[-1] if ' ' in tzh and tzh[0].isdigit() else tzh
    simple = {k: v for k, v in PHRASES.items() if '<' not in k and k not in (' and ', '.', '?', ':', ', but ', ' that apply.', ' and', 'NOT', ', indefinitely as ', ' and ')}
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>'
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + suffix + x.group(3), h)
            b['zh'] = re.sub(r'(<span class="os-divider">)([\s\S]*?)(</span>)', r'\1 \3', b['zh'])
        elif i == 'blk-00001':
            b['zh'] = re.sub(r'(•\s*)([^\n<]+)', lambda x: x.group(1) + suffix, h)
        elif h.strip().startswith('<h'):
            key = clean(h)
            if key in PHRASES:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                 lambda x, z=PHRASES[key]: x.group(1) + z + x.group(3), h)
            elif 'os-subtitle-label' in h:
                m = re.search(r'<span class="os-subtitle-label">([\s\S]*?)</span>', h)
                if m and m.group(1) in PHRASES:
                    b['zh'] = h.replace(m.group(1), PHRASES[m.group(1)])
        if not b['zh']:
            b['zh'] = sub_text(h, simple)
    return {b['id']: b for b in d['blocks']}

def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))

def save(slug, d, title_zh=None):
    tzh = title_zh or TITLES[slug]
    for b in d['blocks']:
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
