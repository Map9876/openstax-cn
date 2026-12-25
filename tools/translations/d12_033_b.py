# -*- coding: utf-8 -*-
"""D12-033 part B: 4.1.3, 4.1.4, 4.1.5, 4.1.6."""
import sys
sys.path.insert(0, 'tools/translations')
from d12_033_core import *

def setp(B, k, zh):
    b = B[k]
    b['zh'] = zh if zh.startswith('<') else sub_text(b['en'], {re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip(): zh})

# --- 4-1-3-examining-relations-and-functions ---
d = load('4-1-3-examining-relations-and-functions')
setup(d, '4-1-3-examining-relations-and-functions')
B = {b['id']: b for b in d['blocks']}
M = {
 'para-00001': '<p id="para-00001"><span data-type="term" class="glossary-tooltip" id="term-00001" group-by="r">关系</span>是任意一组有序数对，<span class="os-math-in-para"><math display="inline"><semantics><mrow><mrow><mo stretchy="false">(</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo stretchy="false">)</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mo stretchy="false">(</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo stretchy="false">)</mo></mrow></annotation-xml></semantics></math></span>。</p>',
 'para-00002': '<p id="para-00002"><span data-type="term" class="glossary-tooltip" id="term-00002" group-by="f">函数</span>是一类特殊的关系，它把每个输入 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mrow><mi>x</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>x</mi></mrow></annotation-xml></semantics></math></span> 恰好对应到一个输出 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mrow><mi>y</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>y</mi></mrow></annotation-xml></semantics></math></span>。</p>',
 'para-00020': '<p id="para-00020">关系是有序数对的集合。每个有序数对的第一项构成输入集合，第二项构成输出集合。考虑下面的有序数对集合：每对中的第一个数是前五个自然数，第二个数是第一个数的两倍。</p>',
 'para-00025': '<p id="para-00025">现在考虑把“偶数”和“奇数”与前五个自然数联系起来的有序数对集合。它可写为</p>',
 'para-00026': '<p id="para-00026">{ (奇数,1),(偶数,2),(奇数,3),(偶数,4),(奇数,5) }</p>',
 'para-00028': '<p id="para-00028"><span data-type="term" class="glossary-tooltip" id="term-00008" group-by="m">映射</span>有时用来表示关系。箭头表示输入与输出之间的配对。</p>',
 'para-00029': '<p id="para-00029">下面是一些是函数与不是函数的关系。</p>',
 'blk-00011': '<h4 data-type="title">这个关系是函数吗？</h4>',
 'blk-00013': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">这个关系是函数吗？</span></h4>',
 'para-00032': '<p id="para-00032">下列关系是函数吗？解释你的答案。</p>',
}
for k, v in M.items():
    setp(B, k, v)
B['para-00021']['zh'] = B['para-00021']['en']
B['para-00022']['zh'] = B['para-00022']['en'].replace('The set of inputs is', '输入集合为').replace('. The set of outputs is', '。输出集合为')
# para-00023: term-span localization
B['para-00023']['zh'] = B['para-00023']['en'].replace('Each <span data-type="term" class="glossary-tooltip" id="term-00004" group-by="i">input</span> value is\n  the <span data-type="term" class="glossary-tooltip" id="term-00005" group-by="i">independent variable</span>, and is often labeled with the lowercase letter ', '每个<span data-type="term" class="glossary-tooltip" id="term-00004" group-by="i">输入</span>值是<span data-type="term" class="glossary-tooltip" id="term-00005" group-by="i">自变量</span>，通常用小写字母 ').replace('Each <span data-type="term" class="glossary-tooltip" id="term-00006" group-by="o">output</span> value, is the <span data-type="term" class="glossary-tooltip" id="term-00007" group-by="d">dependent variable</span>, and\n  is often labeled lowercase letter ', '每个<span data-type="term" class="glossary-tooltip" id="term-00006" group-by="o">输出</span>值是<span data-type="term" class="glossary-tooltip" id="term-00007" group-by="d">因变量</span>，通常用小写字母 ')
# para-00024: mostly math, translate prose around math
z = B['para-00024']['en']
z = z.replace('A function ', '函数 ').replace(' is a relation that assigns a single output to each input. In other words, no ', ' 是为每个输入指定唯一输出的关系。换言之，没有重复的 ')
z = z.replace('-values are repeated. For\n  our example that relates the first five natural numbers to numbers double their values, this relation is a function\n  because each input, {1,2,3,4,5}, is paired with exactly one output, {', ' 值重复。对于把前五个自然数与其两倍联系起来的例子，这个关系是函数，因为每个输入 {1,2,3,4,5} 都恰好对应一个输出，{')
B['para-00024']['zh'] = z
# para-00027
z = B['para-00027']['en']
z = z.replace('Notice that each input, {even,odd} is not paired with exactly one output, {', '注意，每个输入 {偶数,奇数} 并未恰好对应一个输出，{')
z = z.replace('}. For example, the term\n  “odd” corresponds to three output values, {1,3,5} and the term “even” corresponds to two\n  output values, {', '}。例如，“奇数”对应三个输出值 {1,3,5}，“偶数”对应两个输出值 {')
z = z.replace('}. This violates the definition of a function, so this relation is not a function.', '}。这违反了函数的定义，因此这个关系不是函数。')
B['para-00027']['zh'] = z
# blk-00005 question stem
z = B['blk-00005']['en'].replace('<p dir="ltr">Consider the two relations below. Which statement is true about both relations?</p>',
                                '<p dir="ltr">考察下面两个关系。关于这两个关系，哪一项陈述是正确的？</p>')
B['blk-00005']['zh'] = z
# blk-00007 answers
B['blk-00007']['zh'] = '''<ol data-type="question-answers" type="a">
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">两个关系都不是函数。</div>
                
            </li>
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">关系 b 是函数，但关系 a 不是函数。</div>
                
            </li>
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">关系 a 是函数，但关系 b 不是函数。</div>
                
            </li>
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">两个关系都是函数。</div>
                
            </li></ol>'''
# list-00002: translate English text while keeping math tags
z = B['list-00002']['en']
z = z.replace('This relationship is a function because each input is associated with a single output. Note that inputs ', '这个关系是函数，因为每个输入只对应一个输出。注意，输入 ')
z = z.replace(' both give output ', ' 都给出输出 ')
z = z.replace('This relationship is also a function. In this case, each input is associated with a single output.', '这个关系也是函数。在这种情况下，每个输入只对应一个输出。')
z = z.replace('This relationship is not a function because input ', '这个关系不是函数，因为输入 ')
z = z.replace(' is associated with two different outputs.', ' 对应两个不同的输出。')
B['list-00002']['zh'] = z
# list-00003
B['list-00003']['zh'] = '''<ol id="list-00003" class="os-raise-noindent">
          <li>找出输入值。</li>
          <li>找出输出值。</li>
          <li>如果每个输入值只对应一个输出值，就把该关系归为函数；若有任何输入值对应两个或更多输出，则不把它归为函数。</li></ol>'''
save('4-1-3-examining-relations-and-functions', d)

# --- 4-1-4-describing-functional-relationships ---
d = load('4-1-4-describing-functional-relationships')
setup(d, '4-1-4-describing-functional-relationships')
B = {b['id']: b for b in d['blocks']}
M = {
 'para-00001': '<p id="para-00001">在函数中，有两个量称为&nbsp;变量。<span data-type="term" class="glossary-tooltip" id="term-00001" group-by="i">自变量</span>是输入，而<span data-type="term" class="glossary-tooltip" id="term-00002" group-by="d">因变量</span>是输出。</p>',
 'para-00002': '<p id="para-00002">下面是本课某个情境中的两对量。每一对都具有可定义为函数的关系。</p>',
 'list-00001': '<ul id="list-00001">\n        <li>自主人离开后的时间（单位：秒）与狗吠叫的总次数</li>\n        <li>自主人离开后的时间（单位：秒）与狗等待期间走过的总距离（单位：英尺）</li></ul>',
 'para-00003': '<p id="para-00003">选择一对量，把它们的关系表示为一个函数。</p>',
 'blk-00005': '<div data-type="question-stem">Bryan 账户中未读邮件数为 100，每天增加 15 封未读邮件。关于这个关系，下列哪项正确？</div>',
 'blk-00007': '''<ol data-type="question-answers" type="a">
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">未读邮件数是新增未读邮件数的函数。</div>
                
            </li>
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">时间与邮件数之间不存在函数关系。</div>
                
            </li>
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">邮件数是天数（时间）的函数。</div>
                
            </li>
            <li data-type="question-answer" data-correctness="">
                <div data-type="answer-content">天数（时间）是邮件数的函数。</div>
                
            </li></ol>''',
 'blk-00011': '<h4 data-type="title">判断一个关系是否为函数</h4>',
 'blk-00013': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">判断一个关系是否为函数</span></h4>',
 'para-00022': '<p id="para-00022">函数是这样的关系：每个可能的输入值都恰好对应一个输出值。我们说“输出是输入的函数”。</p>',
 'list-00002': '<ol id="list-00002" class="os-raise-noindent">\n            <li>找出输入值。</li>\n            <li>找出输出值。</li>\n            <li>如果每个输入值只对应一个输出值，就把该关系归为函数；若有任何输入值对应两个或更多输出，则不把它归为函数。</li></ol>',
 'para-00025': '<p id="para-00025">下图所示的咖啡店菜单由商品及其价格构成。</p>',
 'para-00035': '<p id="para-00035">在某门数学课上，总百分制成绩对应一个平均绩点（GPA）。平均绩点是百分制成绩的函数吗？百分制成绩是平均绩点的函数吗？下表给出了一种可能的绩点换算规则。</p>',
 'para-00036': '<p id="para-00036"><strong>解答</strong></p>',
 'para-00037': '<p id="para-00037">对于任意获得的百分制成绩，都有一个对应的平均绩点，因此平均绩点是百分制成绩的函数。换言之，若输入百分制成绩，输出就是一个确定的平均绩点。</p>',
 'para-00038': '<p id="para-00038">在所给的评分制度中，一段百分制成绩区间对应同一个平均绩点。例如，平均绩点为 3.0 的学生，百分制成绩可能从 78 一直到 86 不等。因此，百分制成绩不是平均绩点的函数。</p>',
 'para-00039': '<p id="para-00039">下表按排名列出史上最伟大的五位棒球运动员。</p>',
 'para-00040': '<p id="para-00040">a. 排名是运动员姓名的函数吗？</p>',
 'para-00046': '<p id="para-00046">b. 运动员姓名是排名的函数吗？</p>',
}
for k, v in M.items():
    setp(B, k, v)
save('4-1-4-describing-functional-relationships', d)

# --- 4-1-5-modeling-relationships-between-two-variables ---
d = load('4-1-5-modeling-relationships-between-two-variables')
setup(d, '4-1-5-modeling-relationships-between-two-variables')
B = {b['id']: b for b in d['blocks']}
setp(B, 'para-00001', '<p id="para-00001">一位家长正用花园水管给年幼的孩子充一个小型充气泳池。泳池容量为 90 加仑。5 分钟后她关掉水龙头，但又把水管留在泳池里 3 分钟才收起来。</p>')
setp(B, 'para-00002', '<p id="para-00002">在这个情境中，泳池中的水量（加仑）与自家长开始注水以来的时间（分钟）之间的关系可视为一个函数。</p>')
save('4-1-5-modeling-relationships-between-two-variables', d)

# --- 4-1-6-practice ---
d = load('4-1-6-practice')
setup(d, '4-1-6-practice')
B = {b['id']: b for b in d['blocks']}
setp(B, 'para-00006', '<p id="para-00006"><strong>完成下列问题，练习本课所学的技能。</strong></p>')
save('4-1-6-practice', d)
