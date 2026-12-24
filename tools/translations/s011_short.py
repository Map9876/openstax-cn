# -*- coding: utf-8 -*-
"""S011 short pages: chapter summary, key terms, key concepts, videos, formula review, projects, 6-introduction."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *
from s009_helpers import QS
from s010_helpers import title2, cook

# ---------------- 5-chapter-summary (OpenStax has no chapter summary page for ch5; aligned with 4-chapter-summary) ----------------
slug = '5-chapter-summary'
d = {'book': BOOK, 'slug': slug, 'title': {'en': 'Chapter Summary', 'zh': '本章小结'},
     'chapter': '', 'chapter_title': '5 Algebra', 'unit': None,
     'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}', 'status': 'draft',
     'blocks': [
       {'id': f'title-{slug}', 'tag': 'h2', 'en': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Chapter Summary</span></h2>', 'zh': '', 'text_en': 'Chapter Summary', 'text_zh': ''},
       {'id': 'blk-00001', 'tag': 'p', 'en': '<p>Chapter 5 Algebra: Summary of algebraic expressions, linear equations and inequalities, ratios and proportions, graphing, quadratic equations, functions, systems of linear equations and inequalities, and linear programming.</p>', 'zh': '', 'text_en': 'Chapter 5 Algebra: Summary of algebraic expressions, linear equations and inequalities, ratios and proportions, graphing, quadratic equations, functions, systems of linear equations and inequalities, and linear programming.', 'text_zh': ''}]}
json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
save(slug, '本章小结', {
 f'title-{slug}': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">本章小结</span></h2>',
 'blk-00001': '<p>第 5 章 代数：代数表达式、一元一次方程与不等式、比与比例、图像、一元二次方程、函数、二元一次方程组与不等式组，以及线性规划小结。</p>'})


def li_pgm(en, items):
    """Translate each <li> prose outside <math> preserving MathML."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2))
    assert len(lis) == len(items), (len(lis), len(items))
    out = [m.group(1)]
    for (a, inner, c), zh in zip(lis, items):
        if isinstance(zh, str): zh = [zh]
        out.append(a + text_nodes_math(inner, zh) + c)
    out.append(m.group(3))
    return ''.join(out)

def text_nodes_math(en, zh_texts):
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) == len(zh_texts), (len(idx), len(zh_texts), [parts[i][:60] for i in idx])
    for i, t in zip(idx, zh_texts):
        parts[i] = t
    return strip_empty_markup(''.join(parts))

# ---------------- 5-key-terms ----------------
slug = '5-key-terms'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
TERMS = {
 'list-00017': ['变量', '常量', '表达式', '方程', '等号', '项', '系数', '同类项', '分配律'],
 'list-00004': ['一元一次方程'],
 'list-00003': ['一元一次不等式', '一元一次不等式的加法与减法性质', '一元一次不等式的乘法与除法性质'],
 'list-000042': ['比', '比例', '比例常数', '比例尺', '构造比', '解比例', '利用比例解决缩放问题'],
 'list-00013': ['有序数对', '原点', '坐标轴上的点', '二元一次方程', '一次方程的标准形式', '解', '二元一次不等式', '一元一次不等式的解', '边界线'],
 'list-00002': ['单项式', '多项式', '二项式', '三项式', '一元二次方程', '零乘积性质'],
 'list-00012': ['关系', '定义域', '函数', '映射', '竖直线检验法'],
 'list-00011': ['直线的截距', '斜率', '斜截式'],
 'list-00010': ['二元一次方程组', '方程组的解', '矛盾方程', '恒等方程', '重合直线', '相容的二元一次方程组', '不相容的二元一次方程组'],
 'list-00006': ['二元一次不等式组'],
 'list-000024': ['线性规划', '目标函数', '约束条件'],
}
z = {f'title-{slug}': title2(slug, '关键术语'),
     'blk-00001': '<h3 data-type="title">\n    <span class="os-text">关键术语</span></h3>'}
for k, items in TERMS.items(): z[k] = LI(B[k], items)
save(slug, '关键术语', z)

# ---------------- 5-key-concepts ----------------
slug = '5-key-concepts'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
CONCEPTS = {
 'list-00018': [
   '代数很有用，因为它使我们能够用表达式建立现实生活情境的模型，从而理解这些情境。',
   '代数表达式是代数的基础构件。由代数表达式可以构造代数方程。',
   '代数表达式常利用四种算术运算进行化简与求值。'],
 'list-00005': [
   '解一元一次方程，就是求出在给定条件下方程中变量所代表的值。',
   '解一元一次方程时，通常有一个解；但一元一次方程也可能无解，或有无限多个解。'],
 'list-00004': [
   '当某种情境下可能的值（答案）很多，或确切值（答案）未知但已知其落在某个可能值范围内时，可以使用不等式。',
   '一元一次不等式可以用数轴或区间记号表示。'],
 'list-000052': [
   '比是两个数的比较。两个数 <math display="inline"><semantics><mrow><mi>a</mi></mrow><annotation-xml encoding="MathML-Content"><mi>a</mi></annotation-xml></semantics></math> 与 <math display="inline"><semantics><mrow><mi>b</mi></mrow><annotation-xml encoding="MathML-Content"><mi>b</mi></annotation-xml></semantics></math> 的比可写作：<math display="inline"><semantics><mrow><mi>a</mi></mrow><annotation-xml encoding="MathML-Content"><mi>a</mi></annotation-xml></semantics></math> 比 <math display="inline"><semantics><mrow><mi>b</mi></mrow><annotation-xml encoding="MathML-Content"><mi>b</mi></annotation-xml></semantics></math>，或 <math display="inline"><semantics><mrow><mi>a</mi></mrow><annotation-xml encoding="MathML-Content"><mi>a</mi></annotation-xml></semantics></math>:<math display="inline"><semantics><mrow><mi>b</mi></mrow><annotation-xml encoding="MathML-Content"><mi>b</mi></annotation-xml></semantics></math>，或分数 <math display="inline"><semantics><mrow><mi>a</mi></mrow><annotation-xml encoding="MathML-Content"><mi>a</mi></annotation-xml></semantics></math>/<math display="inline"><semantics><mrow><mi>b</mi></mrow><annotation-xml encoding="MathML-Content"><mi>b</mi></annotation-xml></semantics></math>。',
   '所有分数都是比，但并非所有比都是分数。比可作部分与部分、部分与整体以及整体与部分的比较；分数只作部分与整体的比较。',
   '当两个比相等时，称它们成比例，或互成比例。',
   '列出比例式使我们能够求解许多已知四个值中三个值的实际问题。'],
 'list-00014': [
   '二元一次方程可以在直角坐标系中用图像表示。',
   '解二元一次方程组意味着求两条直线相交的点。有三种可能：两直线恰好交于一点；两直线不相交（平行）；或两直线处处重合（同一条直线）。',
   '解二元一次不等式组意味着找出一个可能答案的区域。该区域内的每一点都使两个不等式同时成立。',
   '描点是帮助画二元一次方程与二元一次不等式图像的标准方法。'],
 'list-00003': [
   '一元二次方程是最高次幂（次数）为二的代数方程。',
   '解一元二次方程，就是求出代入变量后能使方程等于零的值。',
   '任何一元二次方程可能有两个、一个或没有解。',
   '解一元二次方程有多种方法，包括因式分解法、图像法、平方根法和求根公式法。'],
 'list-00013': [
   '关系是有序数对 <math display="inline"><semantics><mrow><mrow><mrow><mo>(</mo><mrow><mi>x</mi><mo>,</mo><mi>y</mi></mrow><mo>)</mo></mrow></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mrow><mo>(</mo><mrow><mi>x</mi><mo>,</mo><mi>y</mi></mrow><mo>)</mo></mrow></mrow></annotation-xml></semantics></math> 的任意集合。集合中所有 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 值构成定义域，所有 <math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math> 值构成值域。',
   '若定义域中每个 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 值都恰好对应值域中的一个元素，则该关系是函数。值域中的一个 <math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math> 值可以对应多个 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 值，但每个 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 值只能对应一个 <math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math> 值。',
   '对于函数 <math display="inline"><semantics><mrow><mrow><mi>y</mi><mo>=</mo><mi>f</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>,</mo><mi>f</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>y</mi><mo>=</mo><mi>f</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow><mo>,</mo><mi>f</mi></mrow></annotation-xml></semantics></math> 是函数名，<math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 是定义域值的变量，<math display="inline"><semantics><mrow><mrow><mi>y</mi><mo>=</mo><mi>f</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>y</mi><mo>=</mo><mi>f</mi><mrow><mo>(</mo><mi>x</mi><mo>)</mo></mrow></mrow></annotation-xml></semantics></math> 是值域值的变量。',
   '竖直线检验法是对关系的图像进行的一种检验，用以判断它是否为函数。'],
 'list-00012': [
   '每个一次函数都可以用唯一一条直线在图像上表示，该直线显示方程的所有解。',
   '直线图像与 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 轴和 <math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math> 轴的交点称为直线的截距。',
   '大多数直线各有一个 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 截距和一个 <math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math> 截距。只有竖直直线（无 <math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math> 截距）或水平直线（无 <math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math> 截距）不会同时具有两个截距。注意：竖直直线不是函数，而水平直线是函数。',
   '由于任意两点确定一条直线，只要知道两个截距，就能画出任意一次函数的图像。',
   '一次函数的斜率是竖直变化量与水平变化量之比，常称为 <math display="inline"><semantics><mrow><mrow><mfrac><mrow><mi>r</mi><mi>i</mi><mi>s</mi><mi>e</mi></mrow><mrow><mi>r</mi><mi>u</mi><mi>n</mi></mrow></mfrac></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mfrac><mrow><mi>r</mi><mi>i</mi><mi>s</mi><mi>e</mi></mrow><mrow><mi>r</mi><mi>u</mi><mi>n</mi></mrow></mfrac></mrow></annotation-xml></semantics></math>（上升量除以水平量）。',
   '求一次函数斜率的公式为 <math display="inline"><semantics><mrow><mrow><mfrac><mrow><msub><mi>y</mi><mn>2</mn></msub><mo>−</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mrow><msub><mi>x</mi><mn>2</mn></msub><mo>−</mo><msub><mi>x</mi><mn>1</mn></msub></mrow></mfrac><mo>,</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mfrac><mrow><msub><mi>y</mi><mn>2</mn></msub><mo>−</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mrow><msub><mi>x</mi><mn>2</mn></msub><mo>−</mo><msub><mi>x</mi><mn>1</mn></msub></mrow></mfrac><mo>,</mo></mrow></annotation-xml></semantics></math>，其中 <math display="inline"><semantics><mrow><mrow><mrow><mo>(</mo><mrow><msub><mi>x</mi><mn>1</mn></msub><mo>,</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mo>)</mo></mrow></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mrow><mo>(</mo><mrow><msub><mi>x</mi><mn>1</mn></msub><mo>,</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mo>)</mo></mrow></mrow></annotation-xml></semantics></math> 与 <math display="inline"><semantics><mrow><mrow><mrow><mo>(</mo><mrow><msub><mi>x</mi><mn>2</mn></msub><mo>,</mo><msub><mi>y</mi><mn>2</mn></msub></mrow><mo>)</mo></mrow></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mrow><mo>(</mo><mrow><msub><mi>x</mi><mn>2</mn></msub><mo>,</mo><msub><mi>y</mi><mn>2</mn></msub></mrow><mo>)</mo></mrow></mrow></annotation-xml></semantics></math> 为该一次函数图像上的任意两点。'],
 'list-00011': [
   '解二元一次方程组，就是求两条直线相交的一个或多个点。',
   '两条直线可以交于一点；若平行则无交点；若方程相同则处处相交。',
   '二元一次方程组可用图像法、代入法或消元法求解。'],
 'list-00007': [
   '解二元一次不等式组，就是找出使所有不等式同时成立的点的区域。',
   '解二元一次不等式组时，可先画出与不等式对应的方程的图像，再“检验”点，看该点的坐标是否使不等式成立。'],
 'list-000034': [
   '线性规划是一种数学方法，用于求解在线性函数受各种约束限制时求最大值或最小值的问题。',
   '目标函数是含两个或更多变量的线性函数，描述需要最大化或最小化的量。',
   '在线性规划中，约束条件是影响目标函数最大值或最小值的限制。',
   '通过建立目标函数与约束条件，可以构造线性系统并用线性规划求解。'],
}
z = {f'title-{slug}': title2(slug, '关键概念'),
     'blk-00001': '<h3 data-type="title">\n    <span class="os-text">关键概念</span></h3>'}
for k, items in CONCEPTS.items(): z[k] = LI(B[k], items)
save(slug, '关键概念', z)

# ---------------- 5-videos ----------------
slug = '5-videos'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
VIDEOS = {
 'list-00020': [('Q&amp;A: Why We Teach Algebra', '问答：我们为什么要教代数')],
 'list-00003': [('Solving for a Variable in an Equation', '在方程中解出某个变量')],
 'list-00015': [('Graphing Linear Inequalities in Two Variables', '二元一次不等式的图像')],
 'list-00004': [('Factoring with the Box Method (Area Model)', '用方框法（面积模型）因式分解'),
                ('Solving Quadratics with the Zero Property', '利用零乘积性质解二次方程'),
                ('Solving Quadratics with the Quadratic Formula', '利用求根公式解二次方程')],
 'list-00014': [('Relations and Functions', '关系与函数'),
                ('Domain and Range on Graphs', '图像上的定义域与值域')],
 'list-00012': [('Practice with Solving Applications of Systems of Equations', '方程组应用题求解练习'),
                ('Applications of Systems of Linear Equations', '二元一次方程组的应用')],
 'list-00008': [('Solving Systems of Linear Inequalities by Graphing', '用图像法解二元一次不等式组'),
                ('Systems of Linear Inequalities', '二元一次不等式组')],
}
def video_li(en, pairs):
    out = en
    for a, b in pairs:
        out = out.replace('aria-label="Go to ' + a + '"', 'aria-label="前往 ' + b + '"').replace('aria-label="前往 ' + b + '"', 'aria-label="前往 ' + b + '"')
        out = out.replace('>' + a + '</a>', '>' + b + '</a>').replace('> ' + a + '</a>', '>' + b + '</a>')
    return out
z = {f'title-{slug}': title2(slug, '视频'),
     'blk-00001': '<h3 data-type="title">\n    <span class="os-text">视频</span></h3>'}
for k, pairs in VIDEOS.items():
    for a, b in pairs:
        assert a in B[k], (k, a)
    z[k] = video_li(B[k], pairs)
save(slug, '视频', z)

# ---------------- 5-formula-review ----------------
slug = '5-formula-review'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
z = {f'title-{slug}': title2(slug, '公式复习'),
     'blk-00001': '<h3 data-type="title">\n    <span class="os-text">公式复习</span></h3>'}
z['list-00019'] = li_pgm(B['list-00019'], ['分配律：'])
z['list-00005'] = li_pgm(B['list-00005'], [
  ['对任意数 ', '、', '、', '，若 ', '，则 ', ' 且 ', '。'],
  ['对任意数 ', '、', '、', '，若 ', '，则 ', ' 且 ', '。'],
  ['对任意数 ', '、', '、', '，', '乘以或除以正数：<span data-type="newline"><br></span>若 ', ' 且 ', '，则 ', ' 且 ', '；<span data-type="newline"><br></span>若 ', ' 且 ', '，则 ', ' 且 ', '。<span data-type="newline"><br></span>乘以或除以负数：', '<span data-type="newline"><br></span>若 ', ' 且 ', '，则 ', ' 且 ', '；<span data-type="newline"><br></span>若 ', ' 且 ', '，则 ', ' 且 ', '。']])
z['list-00013'] = li_pgm(B['list-00013'], [
  ['计算斜率 ', '，使用公式', '，', '，其中上升量（rise）表示竖直变化量，水平量（run）表示水平变化量。'],
  ['求两点 ', ' 与 ', ' 之间直线的斜率，使用公式']])
save(slug, '公式复习', z)

# ---------------- 5-projects ----------------
slug = '5-projects'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
z = {
 f'title-{slug}': title2(slug, '项目实践'),
 'blk-00001': '<h3 data-type="title">\n    <span class="os-text">项目实践</span></h3>',
 'blk-00003': '<h4 data-type="title">比与比例——比较价格，第 1 部分</h4>',
 'para-00152': P(B['para-00152'], '去你喜欢的咖啡店，了解同样大小的饮品在各店的价格。披萨也可以做类似比较。求出单位价格（即每盎司价格或每平方英寸价格）。例如，去你常去的咖啡店，查出所有大杯咖啡饮品的单位价格；或者去你喜欢的披萨店，按每平方英寸价格比较所有特大号披萨。写一份关于最划算选择的报告。'),
 'blk-00005': '<h4 data-type="title">比与比例——比较价格，第 2 部分</h4>',
 'para-00153': P(B['para-00153'], '不要比较不同但相同大小的饮品（或披萨）的价格，而是比较同一种饮品在不同容量下的单位价格。根据每盎司价格、每平方英寸价格等，找出最划算的购买方式。例如，比较当地商店出售的你最爱的软饮料在不同规格下的价格（如 12 盎司罐装、16 盎司瓶装、20 盎司瓶装、1 升瓶装及多包装），或去披萨店按每平方英寸披萨价格找出菜单上最划算的选项。写一份关于最划算选择的报告。'),
 'blk-00007': '<h4 data-type="title">二元一次不等式组——比较手机套餐</h4>',
 'para-00154': P(B['para-00154'], '访问不同手机运营商的网站，比较他们的套餐。写一份关于“最划算选择”的报告。“最划算”不一定等于“最便宜”。你需要考察各公司对通话分钟数的限制（约束条件）。各公司的信号覆盖范围有什么限制？它们是否良好覆盖你所在的地区？是否覆盖全美，或至少覆盖你将出行的区域？覆盖是 5G 还是更低代际？能否方便新增一部手机？能否把原号码带入该套餐？影响每个套餐的约束条件可能有很多。因此，你的任务不仅是根据费用，还要结合你认为重要的所有约束条件，判断哪个套餐最佳。'),
}
save(slug, '项目实践', z)

# ---------------- 6-introduction ----------------
slug = '6-introduction'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
outline = B['blk-00003']
CH6 = [
 ('6.1', '理解百分数', 'Understanding Percent'),
 ('6.2', '折扣、加价与销售税', 'Discounts, Markups, and Sales Tax'),
 ('6.3', '单利', 'Simple Interest'),
 ('6.4', '复利', 'Compound Interest'),
 ('6.5', '制定个人预算', 'Making a Personal Budget'),
 ('6.6', '储蓄方法', 'Methods of Savings'),
 ('6.7', '投资', 'Investments'),
 ('6.8', '贷款基础', 'The Basics of Loans'),
 ('6.9', '理解学生贷款', 'Understanding Student Loans'),
 ('6.10', '信用卡', 'Credit Cards'),
 ('6.11', '购车或租车', 'Buying or Leasing a Car'),
 ('6.12', '租房与购房', 'Renting and Homeownership'),
 ('6.13', '所得税', 'Income Tax'),
]
for num, zh, en in CH6:
    outline = outline.replace('aria-label="Go to Section ' + num + ' ' + en + '"', 'aria-label="前往 ' + num + ' ' + zh + '"')
    outline = outline.replace('class="os-text">' + en + '</span>', 'class="os-text">' + zh + '</span>')
z = {
 f'title-{slug}': title2(slug, '引言'),
 'fig-00001': F(B['fig-00001'],
   '财务健康有助于实现你的目标。（来源：改编自 Alabama Extension/Flickr 的“Budget and Bills”，公有领域）',
   '一张照片，包含计算器、水电账单、日历、记事本和笔。记事本顶部写着“预算”，下面列有住房、交通和水电等条目。'),
 'blk-00001': '<h2 class="os-title">本章大纲</h2>',
 'blk-00003': outline,
 'page_5bdb8eab-8339-43de-b130-b4a8cb8b8aca_titlecreatedbycookbook': cook('5bdb8eab-8339-43de-b130-b4a8cb8b8aca', B['page_5bdb8eab-8339-43de-b130-b4a8cb8b8aca_titlecreatedbycookbook'], '引言'),
 'para-00001': P(B['para-00001'], '理财是一个广泛而有时颇为复杂的话题。归根结底，个人理财既涉及管理债务，也涉及管理储蓄与投资。'),
 'para-00002': P(B['para-00002'], '2021 年，美国人均消费者债务余额为 96,371 美元，接近每人 10 万美元。而且只有不到 25% 的美国人没有负债。消费者债务可能包括住房抵押贷款、信用卡以及学生贷款。所有消费者都应考虑的一个关键问题是：如何管理债务而不致不堪重负。第一步是制定预算，它让我们看清收入，明确哪些负担得起、哪些负担不起。预算还意味着拨出一部分资金用于储蓄和投资，帮助我们实现短期与长期目标。'),
 'para-00003': P(B['para-00003'], '制定预算需要理解货币——债务与储蓄——如何运作。首先要理解百分数和利息，它们主导着债务与储蓄的大部分变化。有了这些理解，就可以从财务角度讨论买房、买车或产生信用卡债务等问题。与此同时，退休也终将到来。为退休做准备需要储蓄，而且越早储蓄越好。越早开始储蓄，复利的力量就越能充分显现。'),
}
save(slug, '引言', z)
