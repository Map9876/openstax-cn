# -*- coding: utf-8 -*-
"""S011 chapter review & chapter test (preserve MathML, translate prose)."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *
from s009_helpers import QP, QS
from s010_helpers import title2, hs

# ---------------- 5-chapter-review ----------------
slug = '5-chapter-review'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
z = {f'title-{slug}': title2(slug, '章节复习'),
     'blk-00001': '<h3 data-type="title">     <span class="os-text">章节复习</span></h3>',
     'blk-00003': '<h4 data-type="title">代数表达式</h4>'}
SIMPLE = {
 'blk-00005': '把代数式翻译成文字：',
 'blk-00007': '把文字翻译成代数式：',
 'blk-00009': '把英文短语翻译为表达式：健身房每节课收费 5.00 美元（<span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>c</mi></mrow><annotation-xml encoding="MathML-Content"><mi>c</mi></annotation-xml></semantics></math></span>），另收 20 美元会员费。',
 'blk-00011': '添加括号使下列等式成立：',
 'blk-00013': '当变量取给定值时，求值并化简：',
 'blk-00015': '对下列表达式进行指定的运算：',
 'blk-00017': '用一般策略解下列一元一次方程：',
 'blk-00019': '利用等式的性质解下列一元一次方程：',
 'blk-00021': '一根玉米售价 30 美分。构造一元一次方程并求买 23 根玉米需要多少钱。',
 'blk-00023': '判断下列方程是恰有一个解、无解还是有无穷多个解：',
 'blk-00025': '解公式：',
 'blk-00027': '在数轴上画出不等式的图像，并写出区间记号：',
 'blk-00029': '解不等式，在数轴上画出解的图像，并用区间记号写出解：',
 'blk-00031': '构造一元一次不等式求解该应用题：丹尼尔想在女朋友最喜欢的餐厅为她办生日聚会作为惊喜。每人晚餐费用为 42.75 美元（含小费和税），他的聚会预算为 500 美元。丹尼尔最多能邀请多少人参加聚会？',
 'blk-00033': '绿色弹珠与橙色弹珠的比是多少？',
 'blk-00035': '红色弹珠与蓝色弹珠的比是多少？',
 'blk-00037': '数量为奇数的弹珠总数与数量为偶数的弹珠总数之比是多少？',
 'blk-00039': '黑色弹珠与全部弹珠的比是多少？',
 'blk-00041': '解：',
 'blk-00043': '猫巴西尔体重 17 磅，从头部到尾部共长 24 英寸。在它出演的新电影《利爪》中，它被放大到 50 磅。按此比例，它会有多长？答案四舍五入到十分之一英寸。',
 'blk-00045': '对每个有序数对，判断：（1）该有序数对是否是方程的解？（2）该点是否在图中所示的直线上？',
 'blk-00047': '用描点法画出下列方程的图像：',
 'blk-00049': '判断每个有序数对是否是不等式的解：',
 'blk-00051': '写出图中以给定直线为边界线的不等式。',
 'blk-00053': '画出下列一元一次不等式的图像：',
 'blk-00055': '计算下列乘积：',
 'blk-00057': '因式分解：',
 'blk-00059': '画出下列一元二次方程的图像并列出其解：',
 'blk-00061': '用因式分解法解：',
 'blk-00063': '用平方根法解：',
 'blk-00065': '用求根公式解：',
 'blk-00067': '以初速度向上抛出的物体，在 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>t</mi></mrow><annotation-xml encoding="MathML-Content"><mi>t</mi></annotation-xml></semantics></math></span> 秒后的高度（英尺）由公式给出。一枚烟花以 130 英尺/秒的初速度向上发射，达到 260 英尺高度需要多少秒？四舍五入到十分之一秒。',
 'blk-00069': '在给定各点处求函数的值：',
 'blk-00071': '判断该关系是否表示函数：',
 'blk-00073': '判断下列映射是否表示函数：',
 'blk-00075': '判断该方程是否将 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math></span> 表示为 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math></span> 的函数：',
 'blk-00077': '用竖直线检验法判断该图像是否表示函数。',
 'blk-00079': '利用有序数对集合求定义域和值域。',
 'blk-00081': '利用所给图像求定义域和值域。',
 'blk-00083': '求图中直线的 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>x</mi></mrow><annotation-xml encoding="MathML-Content"><mi>x</mi></annotation-xml></semantics></math></span> 截距和 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math></span> 截距。',
 'blk-00085': '利用截距画出下列方程的图像：',
 'blk-00087': '求图中直线的斜率。',
 'blk-00089': '用斜率公式求经过 (2, 4) 与 (5, 7) 两点直线的斜率。',
 'blk-00091': '指出直线的斜率与 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math></span> 截距：',
 'blk-00093': '利用斜率与 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math></span> 截距画出直线：',
 'blk-00095': '用水量为 0 单位时，应支付多少钱？',
 'blk-00097': '用水量为 15 单位时，应支付多少钱？',
 'blk-00099': '解读该方程的斜率与 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>P</mi></mrow><annotation-xml encoding="MathML-Content"><mi>P</mi></annotation-xml></semantics></math></span> 截距。',
 'blk-00101': '画出该方程的图像。',
 'blk-00103': '判断 (0, 1) 和 (2, 3) 是否为给定方程组的解。',
 'blk-00105': '用图像法解下列方程组：',
 'blk-00107': '用代入法解下列方程组：',
 'blk-00109': '用消元法解下列方程组：',
 'blk-00111': '肯尼斯目前在 A 公司销售西装，底薪 22,000 美元，每售出一套另有 10 美元佣金。B 公司向他提供底薪 28,000 美元、每售出一套佣金 4 美元的职位。肯尼斯需要售出多少套西装，两种方案的总报酬才相等？',
 'blk-00113': '判断 (0, 0) 和 (2, 3) 是否为该不等式组的解。',
 'blk-00115': '判断 (0, 0) 和 (6, –8) 是否在图中阴影最深的区域内。',
 'blk-00117': '用图像法解下列二元一次不等式组：',
 'blk-00119': '写出刻画该情境的不等式组。',
 'blk-00121': '画出不等式组的图像。',
 'blk-00123': '她能吃 1 盎司切达干酪和 3 盎司帕玛森干酪吗？',
 'blk-00125': '她能吃 2 盎司切达干酪和 1 盎司帕玛森干酪吗？',
 'blk-00127': '求目标函数。',
 'blk-00129': '把约束条件写成不等式组。',
 'blk-00131': '不等式组的图像。',
 'blk-00133': '求目标函数在所画区域每个角点处的值。',
 'blk-00135': '为使利润最大，玩具制造商应各生产多少件玩具？',
}
for k, t in SIMPLE.items(): z[k] = QS(B[k], t)
for b in d['blocks']: z.setdefault(b['id'], b['en'])
save(slug, '章节复习', z)

# ---------------- 5-chapter-test ----------------
slug = '5-chapter-test'
d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
TEST = {
 'blk-00003': '对下列表达式进行指定的运算：',
 'blk-00005': '利用等式的性质解下列一元一次方程：',
 'blk-00007': '一枚邮票售价 55 美分。构造一元一次方程并求买 50 枚邮票需要多少钱。',
 'blk-00009': '解公式：',
 'blk-00011': '解不等式，在数轴上画出解的图像，并用区间记号写出解：',
 'blk-00013': '构造一元一次不等式求解该应用题：贝拉想请朋友们喝奶昔，每杯 4.75 美元（含小费和税），她的预算为 50 美元。贝拉最多能请多少位朋友喝奶昔？',
 'blk-00015': '比利时布鲁塞尔的著名雕像“小于连”高 24 英寸、重 37.5 磅；普通成年男性身高 69 英寸、体重 198 磅。“小于连”与普通男性成比例吗？',
 'blk-00017': '用描点法画出下列方程的图像：',
 'blk-00019': '画出下列一元一次不等式的图像：',
 'blk-00021': '画出下列一元二次方程的图像并列出其解：',
 'blk-00023': '用因式分解法解：',
 'blk-00025': '用求根公式解：',
 'blk-00027': '在给定各点处求函数的值：',
 'blk-00029': '用竖直线检验法判断所给图像是否表示函数。',
 'blk-00031': '利用所给图像求定义域和值域。',
 'blk-00033': '利用截距画出下列方程的图像：',
 'blk-00035': '用斜率公式求经过 (1, 4) 与 (3, 5) 两点直线的斜率。',
 'blk-00037': '指出直线的斜率与 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math></span> 截距：',
 'blk-00039': '利用斜率与 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>y</mi></mrow><annotation-xml encoding="MathML-Content"><mi>y</mi></annotation-xml></semantics></math></span> 截距画出直线：',
 'blk-00041': '求两个人的费用。',
 'blk-00043': '求五个人的费用。',
 'blk-00045': '解读该方程的斜率与 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mi>C</mi></mrow><annotation-xml encoding="MathML-Content"><mi>C</mi></annotation-xml></semantics></math></span> 截距。',
 'blk-00047': '画出该方程的图像。',
 'blk-00049': '用图像法解下列方程组：',
 'blk-00051': '用代入法解下列方程组：',
 'blk-00053': '用消元法解下列方程组：',
 'blk-00055': '安娜去电影院小卖部，买了 5 桶爆米花和 4 杯大苏打水，共付 60 美元。幕间休息时，伊莎贝尔也去小卖部，买了 1 桶爆米花和 2 杯大苏打水，共付 18 美元。一桶爆米花和一杯大苏打水各多少钱？',
 'blk-00057': '用图像法解下列二元一次不等式组：',
 'blk-00059': '写出刻画该情境的不等式组。',
 'blk-00061': '画出不等式组的图像。',
 'blk-00063': '她能卖 30 杯柠檬水和 10 个纸杯蛋糕并赚到 100 美元吗？',
 'blk-00065': '她能卖 20 杯柠檬水和 30 个纸杯蛋糕并赚到 100 美元吗？',
 'blk-00067': '求目标函数。',
 'blk-00069': '把约束条件写成不等式组。',
 'blk-00071': '不等式组的图像。',
 'blk-00073': '求目标函数在所画区域每个角点处的值。',
 'blk-00075': '为使利润最大，玩具制造商应各生产多少件玩具？',
}
z = {f'title-{slug}': title2(slug, '章节测试'),
     'blk-00001': '<h3 data-type="title">     <span class="os-text">章节测试</span></h3>'}
for k, t in TEST.items(): z[k] = QS(B[k], t)
for b in d['blocks']: z.setdefault(b['id'], b['en'])
save(slug, '章节测试', z)
