# -*- coding: utf-8 -*-
"""D12-033 part C: 4.1.7, 4.2.0, 4.2.1, 4.2.2 + registry/toc counts."""
import sys, json
sys.path.insert(0, 'tools/translations')
from d12_033_core import *

def setp(B, k, zh):
    b = B[k]
    b['zh'] = zh if zh.startswith('<') else sub_text(b['en'], {re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip(): zh})

# --- 4-1-7-lesson-summary ---
d = load('4-1-7-lesson-summary')
setup(d, '4-1-7-lesson-summary')
B = {b['id']: b for b in d['blocks']}
M = {
 'para-00001': '<p id="para-00001">本课中，你学习了如何：</p>',
 'list-00001': '<ul id="list-00001">\n      <li>说明两个量之间的关系何时是函数。</li>\n      <li>识别函数中的自变量与因变量，并用文字和图象表示函数。</li>\n      <li>解释函数的描述与图象能告诉我们关于情境的哪些信息。</li></ul>',
 'para-00002': '<p id="para-00002">以下<strong>活动</strong>帮助你达成了这些目标：</p>',
 'list-00002': '''<ul id="list-00002">
      <li>4.1.1：通过推理对比两种关系 <ul id="list-00003">
          <li>本活动中，你考察了哪些关系表示函数，并了解了哪个量是哪个量的函数。</li>
        </ul></li>

      <li>4.1.2：用图象推理两个量之间的关系 <ul id="list-00004">
          <li>本活动中，你草绘了关于狗的活动图象，其中距离是时间的函数。</li>
          <li>4.1.2：自我检测</li>
          <li>4.1.2：补充资源</li>
        </ul></li>

      <li>4.1.3：考察关系与函数 <ul id="list-00005">
          <li>本活动中，你通过考察给定的输入与输出判断关系是否为函数。</li>
          <li>4.1.3：自我检测</li>
          <li>4.1.3：补充资源</li>
        </ul></li>

      <li>4.1.4：描述函数关系 <ul id="list-00006">
          <li>本活动中，你识别了函数关系中的自变量与因变量，并判断哪个变量是哪个变量的函数，从而对关系作出陈述。</li>
          <li>4.1.4：自我检测</li>
          <li>4.1.4：补充资源</li>
        </ul></li>
      <li>4.1.5：为两个变量之间的关系建模 <ul id="list-00007">
          <li>本活动中，你通过识别情境中的自变量与因变量、判断哪个变量是哪个变量的函数并草绘情境图象，总结了本课所学内容。</li>
        </ul></li></ul>''',
 'para-00003': '<p id="para-00003">在这些活动之后，你完成了以下<strong>练习</strong>：</p>',
 'list-00008': '<ul id="list-00008">\n      <li>4.1.6：练习</li></ul>',
}
for k, v in M.items():
    setp(B, k, v)
save('4-1-7-lesson-summary', d)

# --- 4-2-0-lesson-overview ---
d = load('4-2-0-lesson-overview')
setup(d, '4-2-0-lesson-overview')
B = {b['id']: b for b in d['blocks']}
M = {
 'para-00001': '<p id="para-00001">本课将向你介绍函数记号，它是一种更简洁、更精确地表示函数的方式。你还将学习输入与输出之间的关系。</p>',
 'list-00001': '<ul id="list-00001">\n  <li>用函数记号表示具有特定输入与输出的函数。</li>\n  <li>解释什么是函数记号以及它为何存在。</li>\n  <li>结合具体情境解释用函数记号写出的语句。</li>\n </ul>',
 'list-00002': '''<ul id="list-00002">
  <li>4.2.1：解读图象回答问题</li>
  <li>4.2.2：解读用函数记号写出的语句
    <ul id="list-00003">
      <li>4.2.2：自我检测</li>
      <li>4.2.2：补充资源</li>
    </ul>
 </li>
  <li>4.2.3：为每个输入找出唯一输出
    <ul id="list-00004">
      <li>4.2.3：自我检测</li>
      <li>4.2.3：补充资源</li>
    </ul>
 </li>
  <li>4.2.4：借助应用题理解函数记号</li></ul>''',
 'list-00005': '<ul id="list-00005">\n  <li>4.2.5：练习</li>\n  <li>4.2.6：课程小结</li></ul>',
}
for k, v in M.items():
    setp(B, k, v)
B['para-00003']['zh'] = '<p id="para-00003">以下<strong>活动</strong>将帮助你达成这些目标：</p>'
B['para-00004']['zh'] = '<p id="para-00004">之后，你将<strong>练习与复习</strong>。</p>'
save('4-2-0-lesson-overview', d)

# --- 4-2-1-interpreting-graphs-to-answer-questions ---
d = load('4-2-1-interpreting-graphs-to-answer-questions')
setup(d, '4-2-1-interpreting-graphs-to-answer-questions')
B = {b['id']: b for b in d['blocks']}
setp(B, 'para-00001', '<p id="para-00001">下面是你此前见过的一些情境的图象。每幅图表示狗与柱子的距离关于狗主人离店买东西以来时间的函数。距离以英尺计，时间以秒计。利用所给图象回答关于这三天的问题。</p>')
save('4-2-1-interpreting-graphs-to-answer-questions', d)

# --- 4-2-2-interpreting-statements-written-in-function-notation ---
d = load('4-2-2-interpreting-statements-written-in-function-notation')
setup(d, '4-2-2-interpreting-statements-written-in-function-notation')
B = {b['id']: b for b in d['blocks']}
M = {
 'para-00005': '<p id="para-00005">用<span data-type="term" class="glossary-tooltip" id="term-00001" group-by="f">函数记号</span>完成表格。</p>',
 'blk-00005': '<h4 data-type="title">视频：解读函数记号</h4>',
 'para-00056': '<p id="para-00056">观看以下视频，进一步了解函数记号。</p>',
 'blk-00009': '<h4 data-type="title">理解函数记号</h4>',
 'para-00058': '<p id="para-00058">\n          <strong>使用函数记号</strong></p>',
 'para-00059': '<p id="para-00059">一旦确定某个关系是函数，就需要把函数关系表示并定义出来，以便理解和使用，有时也便于将其编入计算机程序。表示函数的方式有很多种。一种标准的函数记号是便于处理函数的表示方法之一。</p>',
 'blk-00011': '<h4 data-type="title">函数记号</h4>',
 'para-00064': '<p id="para-00064" class="example-title"><strong>例：用函数记号表示一个月的天数</strong></p>',
 'para-00065': '<p id="para-00065">用函数记号表示一个函数，其输入是月份名称，输出是该月的天数（不考虑闰年）。</p>',
 'blk-00013': '<h4 data-type="title">分析</h4>',
 'blk-00015': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">理解函数记号</span></h4>',
 'para-00069': '<p id="para-00069">用函数记号把一头猪的体重 <span class="os-math-in-para"><math display="inline"><semantics><mrow>\n                <mrow>\n                  <mi>W</mi>\n                </mrow>\n              </mrow><annotation-xml encoding="MathML-Content"><mrow>\n                  <mi>W</mi>\n                </mrow></annotation-xml></semantics></math></span>（单位：磅）表示为其日龄 <span class="os-math-in-para"><math display="inline"><semantics><mrow>\n                <mrow>\n                  <mi>d</mi>\n                </mrow>\n              </mrow><annotation-xml encoding="MathML-Content"><mrow>\n                  <mi>d</mi>\n                </mrow></annotation-xml></semantics></math></span>（单位：天）的函数。</p>',
}
for k, v in M.items():
    setp(B, k, v)
# para-00060: translate prose around preserved math spans
z = B['para-00060']['en']
z = z.replace('To represent “height is a function of age,” we start by identifying\n          the descriptive variables ', '为了表示“身高是年龄的函数”，我们先确定描述性变量 ')
z = z.replace(' for height and ', '（表示身高）与 ')
z = z.replace(' for age. The letters ', '（表示年龄）。字母 ')
z = z.replace(' are often used to represent\n          functions, just as we use ', ' 常用于表示函数，就像我们用 ')
z = z.replace(' to represent numbers and ', ' 表示数，用 ')
z = z.replace(' to represent sets.', ' 表示集合。')
z = z.replace(', and ', '、').replace(' and ', '、').replace('</span>, ', '</span>、').replace('</span>,', '</span>、')
B['para-00060']['zh'] = z
# para-00061
z = B['para-00061']['en']
z = z.replace('Remember, we can use any letter to name the function; the notation ', '记住，我们可以用任意字母给函数命名；记号 ')
z = z.replace(' shows us that ', ' 表明 ').replace('</span>. The value ', '</span>。值 ')
z = z.replace(' depends on ', ' 依赖于 ')
z = z.replace(' must be put into the function ', ' 必须代入函数 ')
z = z.replace(' to get a result. The\n          parentheses indicate that age is input into the function; they do not indicate\n          multiplication.', ' 才能得到结果。括号表示把年龄作为输入代入函数，并不表示乘法。')
B['para-00061']['zh'] = z
# para-00063
z = B['para-00063']['en']
z = z.replace('The notation ', '记号 ').replace(' defines a\n          function named ', ' 定义了一个名为 ')
z = z.replace('. This is read as “', '的函数，读作“').replace(' is a function of ', ' 是 ')
z = z.replace('.” The letter ', ' 的函数”。字母 ')
z = z.replace(' represents the input value, or\n          independent variable. The letter ', ' 表示输入值，即自变量。字母 ')
z = z.replace(', represents\n          the output value, or dependent variable.', '，表示输出值，即因变量。').replace(', or ', '，或 ').replace('</span>, ', '</span>，')
B['para-00063']['zh'] = z.replace('的函数”。', '的函数”。')
# list-00001
B['list-00001']['zh'] = '''<ul id="list-00001">
          <li><math display="inline"><semantics><mrow>
              <mrow>
                <mi>h</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>h</mi>
              </mrow></annotation-xml></semantics></math> 是 <math display="inline"><semantics><mrow>
              <mrow>
                <mi>f</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>f</mi>
              </mrow></annotation-xml></semantics></math> 关于 <math display="inline"><semantics><mrow>
              <mrow>
                <mi>a</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>a</mi>
              </mrow></annotation-xml></semantics></math> 的值：我们给函数取名为 <math display="inline"><semantics><mrow>
              <mrow>
                <mi>f</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>f</mi>
              </mrow></annotation-xml></semantics></math>；身高是年龄的函数。</li>
          <li><math display="inline"><semantics><mrow>
              <mrow>
                <mi>h</mi>
                <mo>=</mo>
                <mi>f</mi>
                <mo stretchy="false">(</mo>
                <mi>a</mi>
                <mo stretchy="false">)</mo>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>h</mi>
                <mo>=</mo>
                <mi>f</mi>
                <mo stretchy="false">(</mo>
                <mi>a</mi>
                <mo stretchy="false">)</mo>
              </mrow></annotation-xml></semantics></math>：用括号表示函数的输入。</li>
          <li><math display="inline"><semantics><mrow>
              <mrow>
                <mi>f</mi>
                <mo stretchy="false">(</mo>
                <mi>a</mi>
                <mo stretchy="false">)</mo>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>f</mi>
                <mo stretchy="false">(</mo>
                <mi>a</mi>
                <mo stretchy="false">)</mo>
              </mrow></annotation-xml></semantics></math>：我们给函数取名为 <math display="inline"><semantics><mrow>
              <mrow>
                <mi>f</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>f</mi>
              </mrow></annotation-xml></semantics></math>；该表达式读作“<math display="inline"><semantics><mrow>
              <mrow>
                <mi>f</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>f</mi>
              </mrow></annotation-xml></semantics></math> 在 <math display="inline"><semantics><mrow>
              <mrow>
                <mi>a</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>a</mi>
              </mrow></annotation-xml></semantics></math> 处的值”（即“<math display="inline"><semantics><mrow>
              <mrow>
                <mi>f</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>f</mi>
              </mrow></annotation-xml></semantics></math> of <math display="inline"><semantics><mrow>
              <mrow>
                <mi>a</mi>
              </mrow>
            </mrow><annotation-xml encoding="MathML-Content"><mrow>
                <mi>a</mi>
              </mrow></annotation-xml></semantics></math>”）。</li></ul>'''
# para-00001: preserve math tags, translate prose
z = B['para-00001']['en']
z = z.replace('Let’s name the functions that relate the dog’s distance from the post\n        and the time since its owner left: function ', '我们把联系狗与柱子的距离和主人离开以来时间的函数分别命名为：第 1 天的函数 ')
z = z.replace(' for Day 1, function ', '，第 2 天的函数 ')
z = z.replace(' for Day 2, function ', '，第 3 天的函数 ')
z = z.replace(' for Day 3. The input of each function\n        is time in seconds, ', '。每个函数的输入都是时间（单位：秒），')
B['para-00001']['zh'] = z
save('4-2-2-interpreting-statements-written-in-function-notation', d)

# sync registry + toc translated_pages
reg_path = os.path.join(ROOT, 'data/registry/books.json')
reg = json.load(open(reg_path, encoding='utf-8'))
toc_path = os.path.join(ROOT, 'data/books/algebra-1/toc.json')
toc = json.load(open(toc_path, encoding='utf-8'))
tr_dir = TRS
count = len([f for f in os.listdir(tr_dir) if f.endswith('.json')])
for b in reg['books']:
    if b['slug'] == BOOK:
        b['translated_pages'] = count
toc['translated_pages'] = count
with open(reg_path, 'w', encoding='utf-8') as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
with open(toc_path, 'w', encoding='utf-8') as f:
    json.dump(toc, f, ensure_ascii=False, indent=2)
print('translated_pages ->', count)
