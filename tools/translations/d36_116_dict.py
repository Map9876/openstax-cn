# -*- coding: utf-8 -*-
"""D36-116 人工精译：Biology for AP® Courses 2e 第 4-7 章新增/修订块。"""
import html as H
import sys
sys.path.insert(0, 'tools/translations')
from d36_115_manual import STANDARDS_LABELS

SECTION_ZH = {}

TITLES = {
    '4-5-cytoskeleton': '4.5 细胞骨架',
    '4-6-connections-between-cells-and-cellular-activities': '4.6 细胞连接与细胞活动',
    '4-key-terms': '关键术语',
    '4-chapter-summary': '本章小结',
    '4-review-questions': '复习题',
    '4-critical-thinking-questions': '批判性思维题',
    '4-test-prep-for-ap-r-courses': 'AP® 课程备考',
    '4-science-practice-challenge-questions': '科学实践挑战题',
    '5-introduction': '引言',
    '5-1-components-and-structure': '5.1 质膜的组分与结构',
    '5-2-passive-transport': '5.2 被动运输',
    '5-3-active-transport': '5.3 主动运输',
    '5-4-bulk-transport': '5.4 批量运输',
    '5-key-terms': '关键术语',
    '5-chapter-summary': '本章小结',
    '5-review-questions': '复习题',
    '5-critical-thinking-questions': '批判性思维题',
    '5-test-prep-for-ap-r-courses': 'AP® 课程备考',
    '5-science-practice-challenge-questions': '科学实践挑战题',
    '6-introduction': '引言',
    '6-1-energy-and-metabolism': '6.1 能量与代谢',
    '6-2-potential-kinetic-free-and-activation-energy': '6.2 势能、动能、自由能与活化能',
    '6-3-the-laws-of-thermodynamics': '6.3 热力学定律',
    '6-4-atp-adenosine-triphosphate': '6.4 ATP：腺苷三磷酸',
    '6-5-enzymes': '6.5 酶',
    '6-key-terms': '关键术语',
    '6-chapter-summary': '本章小结',
    '6-review-questions': '复习题',
    '6-critical-thinking-questions': '批判性思维题',
    '6-test-prep-for-ap-r-courses': 'AP® 课程备考',
    '6-science-practice-challenge-questions': '科学实践挑战题',
    '7-introduction': '引言',
    '7-1-energy-in-living-systems': '7.1 生命系统中的能量',
    '7-2-glycolysis': '7.2 糖酵解',
    '7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle': '7.3 丙酮酸氧化与柠檬酸循环',
    '7-4-oxidative-phosphorylation': '7.4 氧化磷酸化',
}

# (slug, block id) -> 中文 HTML
BLOCKS = {
 ('4-5-cytoskeleton', 'fs-id1167067190079'):
  '<p id="fs-id1167067190079" class="ost-reading-discard">本节呈现的信息与突出实例支持《AP® 生物学课程与考试说明》第 4 单元和第 5 单元概述的主题。本节介绍的概念将在后续各节中详细探讨。</p>',
 ('4-5-cytoskeleton', 'blk-00005'):
  '<h3 class="os-title" data-type="title" data-label-parent="Teacher Support"><span class="os-title-label">教师支持</span></h3>',
 ('4-5-cytoskeleton', 'blk-00007'): '<h3 data-type="title">微丝</h3>',
 ('4-5-cytoskeleton', 'blk-00009'):
  '<h3 class="os-title" data-type="title" data-label-parent="Link to Learning"><span class="os-title-label">拓展学习</span></h3>',
 ('4-5-cytoskeleton', 'blk-00011'):
  '<div data-type="question-stem">人类免疫缺陷病毒（HIV）会感染并杀死白细胞。随着时间推移，这对人体的免疫系统会产生什么影响？</div>',
 ('4-5-cytoskeleton', 'blk-00013'):
  '<ol data-type="question-answers" type="a">\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">人体的免疫系统不会因此受到影响。</div>\n'
  '            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">白细胞减少后，人体的免疫系统将无法抵御细菌等病原体，这会增加 HIV 患者患病的风险。</div>\n'
  '            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">为了弥补这一损失，人体的免疫系统会产生更多的白细胞。</div>\n'
  '            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">为了补偿白细胞的减少，人体的免疫系统会更猛烈地攻击病原体。</div>\n'
  '            </li></ol>',
 ('4-5-cytoskeleton', 'blk-00015'): '<h3 data-type="title">中间丝</h3>',
 ('4-5-cytoskeleton', 'blk-00017'): '<h3 data-type="title">微管</h3>',
 ('4-5-cytoskeleton', 'blk-00019'): '<h4 data-type="title">鞭毛与纤毛</h4>',
 ('4-5-cytoskeleton', 'blk-00021'):
  '<h3 class="os-title" data-type="title" data-label-parent="Science Practice Connection for AP® Courses">\n'
  '  <span class="os-title-label">科学实践与 AP® 课程的联系</span></h3>',
 ('4-5-cytoskeleton', 'blk-00023'):
  '<h3 class="os-title" data-type="title">\n  <span class="os-title-label">想一想</span></h3>',
 ('4-5-cytoskeleton', 'blk-00025'):
  '<h3 class="os-title" data-type="title" data-label-parent="Teacher Support"><span class="os-title-label">教师支持</span></h3>',
 ('4-6-connections-between-cells-and-cellular-activities', 'fs-id1166851039386'):
  '<p id="fs-id1166851039386">「科学实践挑战题」包含本节的补充试题，帮助你备考 AP® 考试。</p>',

 # 图注精译（按图注文本匹配，保留 1e 已审校图注并精确更新变动项）
 'FIG|胞间连丝是相邻两个植物细胞细胞壁之间的通道。胞间连丝使物质能够从一个植物细胞的细胞质进入相邻细胞的细胞质。':
  '图 4.28 胞间连丝是相邻两个植物细胞细胞壁之间的通道。胞间连丝使物质能够从一个植物细胞的细胞质进入相邻细胞的细胞质。',
 'FIG|紧密连接在相邻的动物细胞之间形成防水的连接。蛋白质形成了紧密连接的黏附。（来源：Mariana Ruiz Villareal 修改）':
  '图 4.29 紧密连接在相邻的动物细胞之间形成防水的连接。蛋白质形成了紧密连接的黏附。（来源：Mariana Ruiz Villareal 修改）',
 'FIG|桥粒在细胞之间形成非常牢固的点状连接。钙黏蛋白与中间丝相连形成桥粒。（来源：Mariana Ruiz Villareal 修改）':
  '图 4.30 桥粒在细胞之间形成非常牢固的点状连接。钙黏蛋白与中间丝相连形成桥粒。（来源：Mariana Ruiz Villareal 修改）',
 'FIG|间隙连接是由蛋白质围成的孔道，允许水和小的分子在相邻的动物细胞之间通过。（来源：Mariana Ruiz Villareal 修改）':
  '图 4.31 间隙连接是由蛋白质围成的孔道，允许水和小的分子在相邻的动物细胞之间通过。（来源：Mariana Ruiz Villareal 修改）',
 'FIG|质膜的外表面与内表面并不相同。来源：Rao, A., Ryan, K., Fletcher, S., Hawkins, A. 与 Tag, A.，德州农工大学生物学系。':
  '图 5.7 质膜的外表面与内表面并不相同。来源：Rao, A., Ryan, K., Fletcher, S., Hawkins, A. 与 Tag, A.，德州农工大学生物学系。',
 'FIG|离子通道蛋白。离子通道蛋白受门控调节。关闭时，没有离子能够通过；通道打开时，特定的离子便通过通道扩散。通道蛋白具有高度专一性，只允许某一种离子或某一组离子通过。来源：Rao, A., Ryan, K., Tag, A. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 5.9 离子通道蛋白。离子通道蛋白受门控调节。关闭时，没有离子能够通过；通道打开时，特定的离子便通过通道扩散。通道蛋白具有高度专一性，只允许某一种离子或某一组离子通过。来源：Rao, A., Ryan, K., Tag, A. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|某些物质可借助载体蛋白顺浓度梯度跨过质膜。载体蛋白在转运分子跨膜时会改变形状。来源：Rao, A., Tag, A. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 5.10 某些物质可借助载体蛋白顺浓度梯度跨过质膜。载体蛋白在转运分子跨膜时会改变形状。来源：Rao, A., Tag, A. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|图示红细胞（RBC）所处的三种不同情形。左：红细胞置于低渗溶液中，周围液体的溶质浓度低于细胞内，水便涌入红细胞并导致细胞裂解。中：细胞内溶质浓度与周围液体相等（等渗），没有水的净移动进出细胞。右：红细胞置于高渗溶液中，周围液体的溶质浓度高于细胞内，水便流出细胞进入周围液体，导致红细胞皱缩。来源：Tag, A., Rao, A., Hawkins, A 与 Fletcher, S.，德州农工大学生物学系。':
  '图 5.12 图示红细胞（RBC）所处的三种不同情形。左：红细胞置于低渗溶液中，周围液体的溶质浓度低于细胞内，水便涌入红细胞并导致细胞裂解。中：细胞内溶质浓度与周围液体相等（等渗），没有水的净移动进出细胞。右：红细胞置于高渗溶液中，周围液体的溶质浓度高于细胞内，水便流出细胞进入周围液体，导致红细胞皱缩。来源：Tag, A., Rao, A., Hawkins, A 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|质子梯度为次级主动转运体提供能量。质子泵利用 ATP 驱动初级主动运输，建立质子（氢离子，H⁺）的电化学梯度。当质子经膜上协同转运蛋白顺浓度梯度回流时，该梯度使蔗糖得以逆其浓度梯度被协同转运。来源：Rao, A., Tag, A. 与 Ryan, K.，德州农工大学生物学系。':
  '图 5.17 质子梯度为次级主动转运体提供能量。质子泵利用 ATP 驱动初级主动运输，建立质子（氢离子，H⁺）的电化学梯度。当质子经膜上协同转运蛋白顺浓度梯度回流时，该梯度使蔗糖得以逆其浓度梯度被协同转运。来源：Rao, A., Tag, A. 与 Ryan, K.，德州农工大学生物学系。',
 'FIG|钠钾泵是初级主动运输的一个实例，逆浓度梯度跨膜转运钠离子和钾离子。能量由 ATP 水解提供。每泵出 3 个钠离子，便泵入 2 个钾离子，由此形成对活细胞至关重要的电化学梯度。来源：Rao, A., Ryan, K. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 5.19 钠钾泵是初级主动运输的一个实例，逆浓度梯度跨膜转运钠离子和钾离子。能量由 ATP 水解提供。每泵出 3 个钠离子，便泵入 2 个钾离子，由此形成对活细胞至关重要的电化学梯度。来源：Rao, A., Ryan, K. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|电化学梯度（Na⁺ 浓度——绿色）由初级主动运输产生。Na⁺ 梯度储存的能量用于驱动其他物质逆浓度梯度转运（葡萄糖——蓝色），这一过程称为协同运输或次级主动运输。来源：Rao, A., Ryan, K., Tag, A. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 5.20 电化学梯度（Na⁺ 浓度——绿色）由初级主动运输产生。Na⁺ 梯度储存的能量用于驱动其他物质逆浓度梯度转运（葡萄糖——蓝色），这一过程称为协同运输或次级主动运输。来源：Rao, A., Ryan, K., Tag, A. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|放能反应与吸能反应会引起吉布斯自由能（G）的变化。放能反应净释放能量，属于自发反应；吸能反应需要输入能量才能进行，属于非自发反应。两类反应在开始时都需要活化能。来源：Tag, A., Rao, A., Fletcher, S. 与 Ryan, A.，德州农工大学生物学系。':
  '图 6.9 放能反应与吸能反应会引起吉布斯自由能（G）的变化。放能反应净释放能量，属于自发反应；吸能反应需要输入能量才能进行，属于非自发反应。两类反应在开始时都需要活化能。来源：Tag, A., Rao, A., Fletcher, S. 与 Ryan, A.，德州农工大学生物学系。',
 'FIG|变构抑制剂改变酶的活性位点，使底物结合减少或无法结合。相比之下，变构激活剂改变酶的活性位点，使酶对底物的亲和力提高。来源：Rao, A., Hawkins, A., Fletcher, S. 与 Tag, A.，德州农工大学生物学系。':
  '图 6.18 变构抑制剂改变酶的活性位点，使底物结合减少或无法结合。相比之下，变构激活剂改变酶的活性位点，使酶对底物的亲和力提高。来源：Rao, A., Hawkins, A., Fletcher, S. 与 Tag, A.，德州农工大学生物学系。',
 'FIG|代谢通路是由多种酶催化的一系列反应。反馈抑制是指通路的终产物抑制上游步骤，这是细胞中重要的调控机制。图中中间产物为 A–D、酶为 1–5；终产物（此处为异亮氨酸）与苏氨酸脱氨酶的变构位点结合，阻止苏氨酸与活性位点结合，从而阻断该通路。异亮氨酸水平下降时，苏氨酸重新结合活性位点，通路恢复。来源：Rao, A., Ryan, K., Tag, A., Hawkins, A. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 6.21 代谢通路是由多种酶催化的一系列反应。反馈抑制是指通路的终产物抑制上游步骤，这是细胞中重要的调控机制。图中中间产物为 A–D、酶为 1–5；终产物（此处为异亮氨酸）与苏氨酸脱氨酶的变构位点结合，阻止苏氨酸与活性位点结合，从而阻断该通路。异亮氨酸水平下降时，苏氨酸重新结合活性位点，通路恢复。来源：Rao, A., Ryan, K., Tag, A., Hawkins, A. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|单个碳原子的氧化/还原各阶段。甲烷氧化为二氧化碳时，碳失去电子，同时伴随能量释放；二氧化碳还原为甲烷时获得电子，势能增加，并常伴随质子（H⁺）的加入。来源：Ryan, K., Rao, A. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 7.2 单个碳原子的氧化/还原各阶段。甲烷氧化为二氧化碳时，碳失去电子，同时伴随能量释放；二氧化碳还原为甲烷时获得电子，势能增加，并常伴随质子（H⁺）的加入。来源：Ryan, K., Rao, A. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|在磷酸化反应中，ATP 的 γ（第三个）磷酸基团被连接到蛋白质上。在底物水平磷酸化中，共价连接在另一分子上的磷酸基团被转移至 ADP 形成 ATP。来源：Rao, A., Ryan, K. 与 Fletcher, S.，德州农工大学生物学系。':
  '图 7.5 在磷酸化反应中，ATP 的 γ（第三个）磷酸基团被连接到蛋白质上。在底物水平磷酸化中，共价连接在另一分子上的磷酸基团被转移至 ADP 形成 ATP。来源：Rao, A., Ryan, K. 与 Fletcher, S.，德州农工大学生物学系。',
 'FIG|糖酵解始于能量投入阶段，需要 2 个 ATP 磷酸化起始的葡萄糖分子；随后 6 碳中间产物裂解为 2 个 3 碳糖分子。在能量回收阶段，每个 3 碳糖被氧化为丙酮酸，释放的能量用于形成 NADH 和 2 个 ATP。来源：Rao, A. 与 Ryan, K.，德州农工大学生物学系。':
  '图 7.7 糖酵解始于能量投入阶段，需要 2 个 ATP 磷酸化起始的葡萄糖分子；随后 6 碳中间产物裂解为 2 个 3 碳糖分子。在能量回收阶段，每个 3 碳糖被氧化为丙酮酸，释放的能量用于形成 NADH 和 2 个 ATP。来源：Rao, A. 与 Ryan, K.，德州农工大学生物学系。',
 'FIG|在氧化磷酸化中，电子传递链形成的 pH 梯度被 ATP 合酶用来合成 ATP。来源：Rao, A., Ryan, K., Fletcher, S. 与 Tag, A.，德州农工大学生物学系。':
  '图 7.15 在氧化磷酸化中，电子传递链形成的 pH 梯度被 ATP 合酶用来合成 ATP。来源：Rao, A., Ryan, K., Fletcher, S. 与 Tag, A.，德州农工大学生物学系。',
}
# 标准对齐表中的新单元格（按纯文本精确匹配）
CH_CHANGES = {
 '4-6-connections-between-cells-and-cellular-activities|fig-ch04-06-03': '图 4.29 紧密连接在相邻的动物细胞之间形成防水的连接。蛋白质形成了紧密连接的黏附。（来源：Mariana Ruiz Villareal 修改）',
 '4-6-connections-between-cells-and-cellular-activities|fig-ch04-06-05': '图 4.31 间隙连接是由蛋白质围成的孔道，允许水和小的分子在相邻的动物细胞之间通过。（来源：Mariana Ruiz Villareal 修改）',
 '5-1-components-and-structure|fig-ch05_01_01': '图 5.2 质膜的流动镶嵌模型把质膜描述为磷脂、胆固醇与蛋白质的流体组合。连接在脂质（糖脂）和蛋白质（糖蛋白）上的碳水化合物从膜朝外的一侧伸出。来源：Rao, A., Ryan, K., Fletcher, S., Hawkins, A. 与 Tag, A.，德州农工大学生物学系。',
 '5-3-active-transport|fig-ch05_03_02': '图 5.18 单向转运体携带一种分子或离子；同向转运体携带两种不同的分子或离子且方向相同；反向转运体携带两种不同的分子或离子且方向相反。（来源：Mariana Ruiz Villareal 修改）',
 '6-3-the-laws-of-thermodynamics|fs-id1167064877352': '图 6.8 所示为能量从一个系统转移到另一个系统、并由一种形式转化为另一种形式的两个实例。人类可将食物中的化学能（如这支冰淇淋蛋筒）转化为动能（骑自行车运动的能量）；植物可将来自太阳的电磁辐射（光能）转化为化学能。（致谢「冰淇淋」：修改自 Sharon Pruitt；致谢「自行车」：修改自 Cory Zanker）',
 '6-4-atp-adenosine-triphosphate|fs-id1167067148019': '图 6.12 ATP 是细胞的主要能量货币，其骨架为腺苷，并连接三个磷酸基团。',
 '6-4-atp-adenosine-triphosphate|fs-id1167066807541': '图 6.14 钠钾泵是能量偶联的实例：放能的 ATP 水解所提供的能量用于将钠离子与钾离子逆浓度梯度泵过细胞膜。',
 '6-5-enzymes|fs-id1167064994148': '图 6.16 酶降低反应的活化能，但不改变反应的自由能。',
 '6-5-enzymes|fig-ch06_05_02': '图 6.17 根据诱导契合模型，酶与底物在结合时都会发生动态的构象变化。酶使底物扭曲进入过渡态，从而提高反应速率。',
 '6-5-enzymes|fig-ch06_05_05': '你是否想过药物是如何研发出来的？（来源：Deborah Austin）',
 '6-5-enzymes|fig-ch06_05_06': '维生素是重要的辅酶或辅酶前体，是酶正常发挥功能所必需的。复合维生素胶囊通常含有多种维生素的不同配比混合物。',
 '7-1-energy-in-living-systems|fig-ch07_01_01': '图 7.3 电子载体的氧化态（NAD⁺）示于左侧，还原态（NADH）示于右侧。NADH 中的含氮碱基比 NAD⁺ 多一个氢离子和两个电子。',
 '7-1-energy-in-living-systems|fig-ch07_01_02': '图 7.4 ATP（腺苷三磷酸）有三个磷酸基团，可通过水解移除，生成 ADP（腺苷二磷酸）或 AMP（腺苷一磷酸）。磷酸基团上的负电荷相互排斥，因此需要能量才能将它们连接在一起，而键断裂时会释放能量。',
 '7-2-glycolysis|fig-ch07_02_01': '图 7.8 糖酵解的前半程消耗两个 ATP 分子用于磷酸化葡萄糖，随后将其裂解为两个三碳分子。',
 '7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle|fig-ch07_03_01': '图 7.11 进入线粒体基质后，多酶复合体将丙酮酸转化为乙酰辅酶 A，同时释放一分子二氧化碳并生成一分子 NADH。',
 '7-4-oxidative-phosphorylation|fig-ch07_04_01': '图 7.13 电子传递链是嵌入线粒体内膜的一系列电子转运蛋白，将电子从 NADH 与 FADH₂ 传递给氧分子；在此过程中，质子被从线粒体基质泵入膜间隙，氧被还原生成水。',
 '7-4-oxidative-phosphorylation|fig-ch07_04_02': '图 7.14 ATP 合酶是一种复杂的分子机器，利用质子（H⁺）梯度由 ADP 与无机磷酸（Pᵢ）合成 ATP。（来源：修改自 Klaus Hoffmeier）',
}

TABLE_CELLS = {
 '2. Energetics: Biological systems use energy and molecular building blocks to grow, reproduce, and maintain dynamic homeostasis.':
  '2. 能量学：生物系统利用能量与分子构件生长、繁殖并维持动态稳态。',
 'Big Idea': '大观念', 'Topic': '主题', 'Learning Objective': '学习目标',
 'Essential Knowledge': '必备知识', 'Science Practice': '科学实践',
 '2.3 Plasma Membrane': '2.3 质膜',
 '2.3.A Describe the roles of each of the components of the cell membrane in maintaining the internal environment of the cell.':
  '2.3.A 描述细胞膜各组分在维持细胞内部环境中的作用。',
 '2.3.A.1 Phospholipids have both hydrophilic and hydrophobic regions. The polar hydrophilic phosphate regions of the phospholipids are oriented toward the aqueous external or internal environment, while the nonpolar hydrophobic fatty acid regions face each other within the interior of the membrane.':
  '2.3.A.1 磷脂同时具有亲水区与疏水区。磷脂极性的亲水磷酸基团朝向水相的细胞外或细胞内环境，而非极性的疏水脂肪酸区则在膜内部彼此相对。',
 '2.3.A.2 Embedded proteins can be hydrophilic (with charged and polar side groups), hydrophobic (with nonpolar side groups), or both. i. Hydrophilic regions of the proteins are either inside the interior of the protein or exposed to the cytosol (cytoplasm). ii. Hydrophobic regions of the proteins make up the protein surface that interacts with the fatty acids in the interior membrane.':
  '2.3.A.2 嵌入膜中的蛋白质可以是亲水的（带电荷或极性侧基）、疏水的（带非极性侧基），或两者兼有。i. 蛋白质的亲水区位于蛋白质内部或暴露于细胞质溶胶（细胞质）。ii. 蛋白质的疏水区构成与膜内部脂肪酸相互作用的蛋白质表面。',
 '2.3.B Describe the fluid mosaic model of cell membranes.': '2.3.B 描述细胞膜的流动镶嵌模型。',
 '2.3.B.1 Plasma membranes consist of a structural framework of phospholipid molecules embedded with proteins, steroids (such as cholesterol in vertebrate animals), glycoproteins, and glycolipids. All of these can move around the surface of the cell within the membrane, as illustrated by the fluid mosaic model.':
  '2.3.B.1 质膜由磷脂分子构成结构骨架，其中镶嵌着蛋白质、类固醇（如脊椎动物中的胆固醇）、糖蛋白与糖脂。正如流动镶嵌模型所示，这些成分都可以在膜内沿细胞表面移动。',
 '2.4 Membrane Permeability': '2.4 膜通透性',
 '2.4.A.1 Plasma membranes separate the internal environment of the cell from the external environment. Selective permeability is the result of the plasma membrane having a hydrophobic interior.':
  '2.4.A.1 质膜将细胞内部环境与外部环境分隔开。选择透过性源于质膜内部具有疏水性。',
 '2.4.A.2 Small nonpolar molecules, including N 2 , O 2 , and CO 2 , freely pass across the membrane. Hydrophilic substances, such as large polar molecules and ions, move across the membrane through embedded channels and transport proteins.':
  '2.4.A.2 小的非极性分子（包括 N₂、O₂ 和 CO₂）可自由穿过膜。亲水性物质（如大的极性分子与离子）则借助嵌入的通道蛋白与转运蛋白跨膜。',
 '2.4.A.3 The nonpolar hydrocarbon tails of phospholipids prevent the movement of ions and polar molecules across the membrane. Small polar, uncharged molecules, like H 2 O or NH 3 (ammonia), pass through the membrane in small amounts.':
  '2.4.A.3 磷脂的非极性烃尾阻止离子与极性分子跨膜。小的极性不带电分子（如 H₂O 或 NH₃，氨）可少量通过膜。',
 '2.A Visual Representation-Describe characteristics of visual representations of biological concepts and processes.':
  '2.A 视觉表征——描述生物学概念与过程的视觉表征的特征。',
 '5.D Statistical Tests and Data Analysis- Use data to evaluate a hypothesis or prediction, including rejecting of failing to reject the null hypothesis.':
  '5.D 统计检验与数据分析——利用数据检验假说或预测，包括拒绝或未能拒绝零假设。',
 '2.5 Membrane Transport': '2.5 膜运输',
 '2.5.A Describe the mechanisms that organisms use to maintain solute and water balance.':
  '2.5.A 描述生物维持溶质与水分平衡的机制。',
 '2.5.A.1 The selective permeability of membranes allows for the formation of concentration gradients of solutes across the membrane.':
  '2.5.A.1 膜的选择透过性使溶质能够在膜两侧形成浓度梯度。',
 '2.5.A.2 Passive transport is the net movement of molecules from regions of high concentration to regions of low concentration without the direct input of metabolic energy.':
  '2.5.A.2 被动运输是指分子在没有代谢能量直接输入的情况下，从高浓度区域向低浓度区域的净移动。',
 '2.6 Facilitated Diffusion': '2.6 协助扩散',
 '2.6.A Explain how the structure of a molecule affects its ability to pass through the plasma membrane.':
  '2.6.A 解释分子的结构如何影响其穿过质膜的能力。',
 '2.6.A.1 Facilitated diffusion requires transport or channel proteins to enable the movement of charged ions across the membrane. i. Membranes may become polarized by the movement of ions across the membrane. ii Charged ions, including Na+ (sodium) and K+ (potassium) require channel proteins to move through the membrane.':
  '2.6.A.1 协助扩散需要转运蛋白或通道蛋白，使带电离子能够跨膜移动。i. 离子跨膜移动可使膜产生极化。ii. 带电离子（包括 Na⁺ 钠离子和 K⁺ 钾离子）需要通道蛋白才能穿过膜。',
 '2.6.A.2 Facilitated diffusion enables the movement of large polar molecules through membranes with no energy input. In this type of diffusion, substances move down the concentration gradient.':
  '2.6.A.2 协助扩散使大的极性分子无需能量输入即可穿过膜。在这种扩散中，物质顺浓度梯度移动。',
 '2.6.A.3 Aquaporins transport large quantities of water across membranes.':
  '2.6.A.3 水通道蛋白大量转运水分子跨膜。',
 '2.7 Tonicity and Osmoregulation': '2.7 渗透压与渗透调节',
 '2.7.A Explain how concentration gradients affect the movement of molecules across membranes.':
  '2.7.A 解释浓度梯度如何影响分子跨膜移动。',
 '2.7.A.1 External environments can be hypotonic, hypertonic, or isotonic to internal environments of cells. Movement of water can also be described as moving from hypotonic to hypertonic regions. Water moves by osmosis from regions of high water potential to regions of low water potential. Relevant Equation Water Potential Ψ = Ψ p + Ψ s where: Ψ p = pressure potential Ψ s = solute potential':
  '2.7.A.1 外部环境相对细胞内部环境可以是低渗、高渗或等渗的。水的移动也可描述为从低渗区域移向高渗区域。水通过渗透作用从水势高的区域移向水势低的区域。相关公式：水势 Ψ = Ψₚ + Ψₛ，其中 Ψₚ = 压力势，Ψₛ = 溶质势。',
 '2.7.B Explain how osmoregulatory mechanisms contribute to the health and survival of organisms.':
  '2.7.B 解释渗透调节机制如何有助于生物的健康与存活。',
 '2.7.B.1 Growth and homeostasis are maintained by the constant movement of molecules across membranes.':
  '2.7.B.1 生长与稳态依靠分子持续跨膜移动来维持。',
 '3.D Questions and Methods- Propose a new investigation based on an evaluation of the experimental design or evidence.':
  '3.D 问题与方法——在评价实验设计或证据的基础上提出新的研究方案。',
 '4.A Representing and Describing Data- Construct a graph to represent the data, including: x-y graphs (bar, histogram, line, log scale, dual y), scatter plot, box and whisker plot, and pie chart. The graph should include the following components: i. Type of graph appropriate for the data ii. Axis labeling, including appropriate units and legend iii. Scaling iv. Accurately plotted data (including error bars when appropriate) v. tend line (when appropriate)':
  '4.A 数据表征与描述——绘制图表表示数据，包括 x-y 图（柱状图、直方图、折线图、对数刻度、双 y 轴）、散点图、箱线图和饼图。图表应包含：i. 适合数据的图表类型；ii. 坐标轴标注（含适当单位与图例）；iii. 刻度；iv. 准确绘制的数据（适当时含误差棒）；v. 趋势线（适当时）。',
 '4.A Representing and Describing Data- Construct a graph to represent the data, including: x-y graphs (bar, histogram, line, log scale, dual y), scatter plot, box and whisker plot, and pie chart. The graph should include the following components: i. Type of graph appropriate for the data ii. Axis labeling, including appropriate units and legend iii. Scaling iv. Accurately plotted data (including error bars when appropriate) v. trend line (when appropriate)':
  '4.A 数据表征与描述——绘制图表表示数据，包括 x-y 图（柱状图、直方图、折线图、对数刻度、双 y 轴）、散点图、箱线图和饼图。图表应包含：i. 适合数据的图表类型；ii. 坐标轴标注（含适当单位与图例）；iii. 刻度；iv. 准确绘制的数据（适当时含误差棒）；v. 趋势线（适当时）。',
 '6.E Predict the causes of a change in, or disruption to, one of more components in a biological system.':
  '6.E 预测生物系统中一个或多个组分发生变化或受到破坏的原因。',
 '2.5.A.3 Active Transport requires the direct input of energy to move molecules. In some cases, active transport is utilized to move molecules from regions of low concentration to regions of high concentration.':
  '2.5.A.3 主动运输需要直接输入能量来转运分子。在某些情况下，主动运输用于将分子从低浓度区域移向高浓度区域。',
 '2.8 Mechanisms of Transport': '2.8 运输机制',
 '2.8.A.1 Metabolic energy (such as that from ATP) is required for active transport of molecules and ions across the membrane and to establish and maintain electrochemical gradients. i. Membrane proteins are necessary for active transport. ii. The Na+/K+ pump and ATPase contribute to the maintenance of the membrane potential.':
  '2.8.A.1 分子与离子的主动跨膜运输以及电化学梯度的建立与维持，都需要代谢能量（如来自 ATP 的能量）。i. 主动运输需要膜蛋白参与。ii. Na⁺/K⁺ 泵与 ATP 酶有助于维持膜电位。',
 '31.B Concept Explanation- Explain biological concepts and processes.':
  '31.B 概念解释——解释生物学概念与过程。',
 'Describe the processes that allow ions and other molecules to move across membranes.':
  '描述使离子与其他分子能够跨膜移动的过程。',
 '2.5.B Describe the mechanisms that organisms use to transport large molecules across the plasma membrane.':
  '2.5.B 描述生物将大分子运过质膜的机制。',
 '2.5.B.1 The processes of endocytosis and exocytosis require energy to move large substances or large amounts of substances into and out of cells. i. In endocytosis, the cell takes in large molecules and particulate matter by folding the plasma membrane in on itself and forming new (small) vesicles that engulf material from the external environment. ii. In exocytosis, internal vesicles release material from cells by fusing with the plasma membrane and secreting large molecules from the cell.':
  '2.5.B.1 胞吞与胞吐过程需要能量，以将大物质或大量物质运入和运出细胞。i. 在胞吞中，质膜向内折叠形成新的（小）囊泡，包裹来自外部环境的物质，从而摄入大分子与颗粒物质。ii. 在胞吐中，内部囊泡与质膜融合，将大分子分泌到细胞外。',
 '3.3 Cellular Energy': '3.3 细胞能量',
 '3.3.B Explain how shared, conserved, and fundamental processes and features support the concept of common ancestry for all organisms.':
  '3.3.B 解释共享、保守的基本过程与特征如何支持所有生物具有共同祖先的概念。',
 '3.3.B.1 Core metabolic pathways (e.g. glycolysis, oxidative phosphorylation) are conserved across currently recognized domains (Archaea, Bacteria, and Eukarya).':
  '3.3.B.1 核心代谢通路（如糖酵解、氧化磷酸化）在目前公认的各域（古菌域、细菌域与真核域）中都是保守的。',
 '6.C Argumentation- Provide reasoning to justify a claim by connecting evidence to biological theories.':
  '6.C 论证——通过将证据与生物学理论相联系，为某一论断提供推理依据。',
 '3.3.A.1 All living things require an input of energy. Exclusion Statement- Students will need to understand the concept of energy, but the equation for Gibbs free energy is beyond the scope of the AP ® Exam.':
  '3.3.A.1 所有生物都需要能量输入。排除说明：学生需要理解能量的概念，但吉布斯自由能的方程不在 AP® 考试范围内。',
 'A Describe the role of energy in living organisms.': '描述能量在生物体中的作用。',
 '3.3.A Describe the role of energy in living organisms.': '3.3.A 描述能量在生物体中的作用。',
 '3.3.A.1 All living things require an input of energy.': '3.3.A.1 所有生物都需要能量输入。',
 '3.3.A.2 Life requires a highly ordered system and does not violate the first and second laws of thermodynamics. i. Energy input must exceed energy loss to maintain order and to power cellular processes.':
  '3.3.A.2 生命需要一个高度有序的系统，且不违反热力学第一定律与第二定律。i. 能量输入必须超过能量损失，才能维持有序状态并驱动细胞过程。',
 '1B Concept Explanation- Explain biological concepts and processes.':
  '1B 概念解释——解释生物学概念与过程。',
 '1.B Concept Explanation- Explain biological concepts and processes.':
  '1.B 概念解释——解释生物学概念与过程。',
 '2.8.A Describe the processes that allow ions and other molecules to move across membranes.':
  '2.8.A 描述使离子与其他分子能够跨膜移动的过程。',
 '2.8.A.1 Metabolic energy (such as that from ATP) is required for active transport of molecules and ions across the membrane and to establish and maintain electrochemical gradients. ii. The Na+/K+ pump and ATPase contribute to the maintenance of the membrane potential.':
  '2.8.A.1 分子与离子的主动跨膜运输以及电化学梯度的建立与维持，都需要代谢能量（如来自 ATP 的能量）。ii. Na⁺/K⁺ 泵与 ATP 酶有助于维持膜电位。',
 '3.3.A.2 Life requires a highly ordered system and does not violate the first and second laws of thermodynamics. i. Energy input must exceed energy loss to maintain order and to power cellular processes. ii. Cellular processes that release energy may be coupled with cellular processes that require energy.':
  '3.3.A.2 生命需要一个高度有序的系统，且不违反热力学第一定律与第二定律。i. 能量输入必须超过能量损失，才能维持有序状态并驱动细胞过程。ii. 释放能量的细胞过程可与需要能量的细胞过程相偶联。',
 '3.1 Enzymes': '3.1 酶',
 '3.1.A Explain how enzymes affect the rate of biological reactions.': '3.1.A 解释酶如何影响生物反应的速率。',
 '3.1.A.1 The structure and function of enzymes contribute to the regulation of biological processes. Enzymes are proteins that are biological catalysts that facilitate chemical reactions in cells by lowering the activation energy.':
  '3.1.A.1 酶的结构与功能参与生物过程的调控。酶是蛋白质类的生物催化剂，通过降低活化能促进细胞中的化学反应。',
 '3.1.A.2 For an enzyme-mediated reaction to occur, the shape and charge of the substrate must be compatible with the active site of the enzyme. This is illustrated by the enzyme-substrate complex model.':
  '3.1.A.2 酶催化的反应要发生，底物的形状与电荷必须与酶的活性位点相匹配。这可用酶-底物复合体模型加以说明。',
 '3.2 Environmental Impacts on Enzyme Function': '3.2 环境对酶功能的影响',
 '3.2.A Explain how changes to the structure of an enzyme may affect its function.': '3.2.A 解释酶结构的改变如何影响其功能。',
 '3.2.A.1 Change to the molecular structure of a component in an enzymatic system may result in a change to its function or efficiency. i. Denaturation of proteins, such as enzymes, occurs when the protein structure is disrupted by a change in temperature, pH, or chemical environment, eliminating the ability to catalyze reactions. ii. Environmental temperatures and pH outside of the optimal range for a given enzyme will cause changes to its structure (by disrupting the hydrogen bonds), altering the efficiency with which it catalyzes reactions.':
  '3.2.A.1 酶系统中某一组分的分子结构发生变化，可能导致其功能或效率改变。i. 当温度、pH 或化学环境的变化破坏蛋白质（如酶）的结构时，就会发生变性，使其丧失催化反应的能力。ii. 环境温度与 pH 超出某一酶的最适范围时，会（通过破坏氢键）改变其结构，从而改变其催化效率。',
 '3.2.B Explain how the cellular environment affects enzyme activity.': '3.2.B 解释细胞环境如何影响酶活性。',
 '3.2.B.1 The relative concentrations of substrates and products determine how efficiently an enzymatic reaction proceeds.':
  '3.2.B.1 底物与产物的相对浓度决定酶促反应进行的效率。',
 '3.2.B.2 Higher environmental temperatures increase the average speed of movement of molecules in a solution, increasing the frequency of collisions between enzymes and substrates and therefore increasing the rate of reaction until the optimal temperature is achieved.':
  '3.2.B.2 较高的环境温度会提高溶液中分子的平均运动速度，增加酶与底物碰撞的频率，从而提高反应速率，直至达到最适温度。',
 '3.2.B.3 Competitive inhibitor molecules can bind reversibly to the active site of the enzyme. Noncompetitive inhibitors can bind to allosteric sites, changing the activity of the enzyme.':
  '3.2.B.3 竞争性抑制剂分子可可逆地结合到酶的活性位点；非竞争性抑制剂可结合到变构位点，改变酶的活性。',
 '3.3.A Describe the role of energy in living organisms': '3.3.A 描述能量在生物体中的作用',
 '3.3.A.3 Energy-related pathways in biological systems are sequential to allow for a more controlled transfer of energy. A product of a reaction in a metabolic pathway is typically the reactant for the subsequent step in the pathway.':
  '3.3.A.3 生物系统中与能量相关的通路是顺序进行的，以便更可控地传递能量。代谢通路中某一步反应的产物通常是下一步反应的反应物。',
 '3.C Questions and Methods- Identify experimental procedures that align with the question, including: i. Identifying dependent and independent variables. ii. Identifying appropriate controls iii. Justifying appropriate controls':
  '3.C 问题与方法——确定与问题相匹配的实验步骤，包括：i. 确定因变量与自变量；ii. 确定适当的对照；iii. 论证所选对照的合理性',
 '6C Argumentation- Provide reasoning to justify a claim by connecting evidence to biological theories.':
  '6C 论证——通过将证据与生物学理论相联系，为某一论断提供推理依据。',
 '6E Predict the causes of a change in, or disruption to, one or more components in a biological system.':
  '6E 预测生物系统中一个或多个组分发生变化或受到破坏的原因。',
 '3.5 Cellular Respiration': '3.5 细胞呼吸',
 '3.5.A Describe the processes and structural features of mitochondria that allow organisms to use energy stored in biological macromolecules.':
  '3.5.A 描述线粒体使生物能够利用生物大分子中储存能量的过程与结构特征。',
 '3.5.A.1 Cellular respiration uses energy from biological macromolecules to synthesize ATP. Respiration and fermentation are characteristics of all forms of life.':
  '3.5.A.1 细胞呼吸利用生物大分子中的能量合成 ATP。呼吸与发酵是一切生命形式的特征。',
 '3.5.A.2 Aerobic cellular respiration in eukaryotes involves a series of coordinated enzyme-catalyzed reactions that capture energy from biological macromolecules.':
  '3.5.A.2 真核生物的有氧细胞呼吸包括一系列协调的酶催化反应，从生物大分子中捕获能量。',
 '3.5.B Explain how cells obtain energy form biological macromolecules in order to power cellular functions. Exclusion Statement- Memorization of the steps in glycolysis and the Krebs cycle, and of the structures of the molecules and the names of the enzymes involved, is beyond the scope of this course and the AP ® Exam.':
  '3.5.B 解释细胞如何从生物大分子获取能量以驱动细胞功能。排除说明：记忆糖酵解与克雷布斯循环的具体步骤、分子结构及酶的名称，不在本课程与 AP® 考试范围内。',
 '3.5.B Explain how cells obtain energy from biological macromolecules in order to power cellular functions. Exclusion Statement- Memorization of the steps in glycolysis and the Krebs cycle, and of the structures of the molecules and the names of the enzymes involved, is beyond the scope of this course and the AP ® Exam.':
  '3.5.B 解释细胞如何从生物大分子获取能量以驱动细胞功能。排除说明：记忆糖酵解与克雷布斯循环的具体步骤、分子结构及酶的名称，不在本课程与 AP® 考试范围内。',
 '3.5.B.1 Glycolysis is a biochemical pathway that releases the energy in glucose molecules to form ATP (from ADP and inorganic phosphate), NADH (from NAD+), and pyruvate.':
  '3.5.B.1 糖酵解是一条生化通路，释放葡萄糖分子中的能量，生成 ATP（由 ADP 与无机磷酸形成）、NADH（由 NAD⁺ 形成）与丙酮酸。',
 '3.5.B.2 Pyruvate is transported from cytosol to the mitochondria where oxidation occurs. This process releases electron during the Krebs (citric acid) cycle, reducing NAD+ to NADH and FAD to FADH 2 .':
  '3.5.B.2 丙酮酸从细胞质溶胶转运至线粒体并在此发生氧化。在克雷布斯（柠檬酸）循环中，该过程释放电子，将 NAD⁺ 还原为 NADH、将 FAD 还原为 FADH₂。',
 '3.5.B.3 The Krebs cycle takes place in the mitochondrial matrix. During the Krebs cycle, carbon dioxide is released from organic intermediates, ATP is synthesized from ADP and inorganic phosphate, and electrons are transferred by the coenzymes NAD + and FAD.':
  '3.5.B.3 克雷布斯循环在线粒体基质中进行。循环过程中，有机中间产物释放二氧化碳，ADP 与无机磷酸合成 ATP，电子由辅酶 NAD⁺ 与 FAD 传递。',
 '3.5.B.4 Electrons extracted in glycolysis and Krebs cycle reactions are transferred by NADH and FADH 2 to the ETC in the inner mitochondrial membrane.':
  '3.5.B.4 糖酵解与克雷布斯循环中脱离出的电子，由 NADH 与 FADH₂ 传递给线粒体内膜上的电子传递链（ETC）。',
 '3.5.A.3 The ETC transfers electrons in a series of oxidation-reduction that establish an electrochemical gradient across membranes, i. In cellular respiration, electrons delivered by NADH and FADH2 are passed to a series of electron acceptors as they move toward the terminal electron acceptors, oxygen. Aerobic prokaryotes use oxygen as a terminal electron acceptor, while anaerobic prokaryotes use other molecules. ii. The transfer of electrons, through the ETC, is accompanied by the formation of a proton gradient across the inner mitochondrial membrane, with the membrane(s) separating a region of high proton concentration outside the membrane from a region of low proton concentration inside the membrane. The folding of the inner membrane increased the surface area, which allows for more ATP to be synthesized. In prokaryotes tha passage of electrons is accompanied by the movement of protons across the plasma membrane. iii. The flow of protons back through membrane-bound ATP synthase by chemiosmosis drives the formation of ATP from ADP and inorganic phosphate. This is known as oxidative phosphorylation in aerobic cellular respiration. Exclusion Statement- The full names of the specific electron carriers in the electron transport chain are beyond the scope of the AP ® Exam. Exclusion Statement- Specific steps, names of enzymes, and intermediates of the pathways for these processes are beyond the scope of this course and the AP ® Exam.':
  '3.5.A.3 电子传递链（ETC）通过一系列氧化还原反应传递电子，从而在膜两侧建立电化学梯度。i. 在细胞呼吸中，由 NADH 与 FADH₂ 提供的电子依次传递给一系列电子受体，最终传给终末电子受体氧。需氧原核生物以氧作为终末电子受体，厌氧原核生物则使用其他分子。ii. 电子经电子传递链传递的同时，在线粒体内膜两侧形成质子梯度：膜外侧质子浓度高，膜内侧质子浓度低。内膜折叠增大了表面积，从而可合成更多 ATP。在原核生物中，电子传递伴随着质子跨质膜的移动。iii. 质子经化学渗透通过膜结合的 ATP 合酶回流，驱动 ADP 与无机磷酸合成 ATP。这在有氧细胞呼吸中称为氧化磷酸化。排除说明：电子传递链中具体电子载体的全称不在 AP® 考试范围内；这些过程的具体步骤、酶的名称与中间产物不在本课程与 AP® 考试范围内。',
 '3.5.B.5 When electrons are transferred between molecules in a sequence of reaction as they pass through the ETC, an electrochemical gradient of protons (hydrogen ions) across the inner mitochondrial membrane is established. The pH inside the mitochondrial matrix is higher than in the intermembrane space.':
  '3.5.B.5 当电子在电子传递链中依次于分子间传递时，会在线粒体内膜两侧建立起质子（氢离子）电化学梯度。线粒体基质内的 pH 高于膜间隙。',
}

# 2e 中英文均变动（图号更新）的正文段落：人工精译，保留原有链接与术语标记
PARAS = {
 ('5-3-active-transport', 'fs-id1778201'):
  '<p id="fs-id1778201">主动运输在膜上的一项重要适应，是存在特定的载体蛋白或泵来促进物质转运：这类蛋白质或<span data-type="term" id="term-00006" group-by="t">转运蛋白</span>共有三种类型（<a href="5-3-active-transport#fig-ch05_03_02" class="autogenerated-content" aria-label="View Figure 5.18">图 5.18</a>）。<span data-type="term" id="term-00007" group-by="u">单向转运体</span>携带一种特定的离子或分子；<span data-type="term" id="term-00008" group-by="s">同向转运体</span>携带两种不同的离子或分子，且方向相同；<span data-type="term" id="term-00009" group-by="a">反向转运体</span>同样携带两种不同的离子或分子，但方向相反。所有这些转运蛋白也能转运葡萄糖等小的不带电有机分子。这三类载体蛋白也存在于协助扩散中，但在该过程中发挥作用不需要 ATP。主动运输泵的实例包括转运钠离子和钾离子的 Na<sup>+</sup>-K<sup>+</sup> ATP 酶，以及转运氢离子和钾离子的 H<sup>+</sup>-K<sup>+</sup> ATP 酶，二者都是反向转运载体蛋白。另外两种载体蛋白是 Ca<sup>2+</sup> ATP 酶与 H<sup>+</sup> ATP 酶，分别只转运钙离子与只转运氢离子，二者都是泵。</p>',
 ('5-3-active-transport', 'fs-id1472126'):
  '<p id="fs-id1472126">次级主动运输利用钠离子的动能，将其他化合物逆其浓度梯度带入细胞。由于初级主动运输过程使钠离子在质膜外积累，便形成了电化学梯度。若存在开放的通道蛋白，钠离子便会顺浓度梯度跨膜移动。这一移动会带动必须与同一转运蛋白结合的其他物质一同跨膜（<a href="5-3-active-transport#fig-ch05_03_04" class="autogenerated-content" aria-label="View Figure 5.20">图 5.20</a>）。许多氨基酸以及葡萄糖都以这种方式进入细胞。这一次级过程也用于在动植物细胞的线粒体中储存高能氢离子以生成 ATP。积累在储存氢离子中的势能，在离子涌过通道蛋白 ATP 合酶时转化为动能，并用于将 ADP 转化为 ATP。</p>',
 ('5-4-bulk-transport', 'fs-id1694237'):
  '<p id="fs-id1694237">吞噬作用（即「细胞进食」）是细胞摄入大颗粒（如细胞或相对较大的颗粒）的过程。例如，当微生物侵入人体时，一种称为中性粒细胞的白细胞会通过这一过程包围并吞噬入侵者，随后将其消灭（<a href="5-4-bulk-transport#fig-ch05_04_01" class="autogenerated-content" aria-label="View Figure 5.21">图 5.21</a>）。</p>',
 ('5-4-bulk-transport', 'fs-id2337777'):
  '<p id="fs-id2337777">胞吞的一种变体称为<span data-type="term" id="term-00003" group-by="p">胞饮作用</span>。其字面意思是「细胞饮用」，得名于当时人们假定细胞是有意识地摄入细胞外液。实际上，这一过程摄取的是细胞从细胞外液中需要的分子（包括水）。胞饮作用形成的囊泡比吞噬作用形成的小得多，且无需与溶酶体融合（<a href="5-4-bulk-transport#fig-ch05_04_02" class="autogenerated-content" aria-label="View Figure 5.22">图 5.22</a>）。</p>',
 ('5-4-bulk-transport', 'fs-id2163521'):
  '<p id="fs-id2163521">胞吞的一种靶向变体利用质膜上对特定物质具有特异结合亲和力的受体蛋白（<a href="5-4-bulk-transport#fig-ch05_04_03" class="autogenerated-content" aria-label="View Figure 5.23">图 5.23</a>）。</p>',
 ('5-4-bulk-transport', 'fs-id841051'):
  '<p id="fs-id841051">与物质进入细胞相反的过程是胞吐。<span data-type="term" id="term-00007" group-by="E">胞吐</span>与上述过程相反，其目的是将物质从细胞排出到细胞外液中。废物被膜包裹后与质膜内侧融合；这一融合在细胞外侧打开膜性包被，废物便被排入细胞外空间（<a href="5-4-bulk-transport#fig-ch05_04_04" class="autogenerated-content" aria-label="View Figure 5.24">图 5.24</a>）。细胞通过胞吐释放分子的其他实例，包括分泌细胞外基质蛋白，以及由突触囊泡将神经递质释放到突触间隙。</p>',
 ('6-3-the-laws-of-thermodynamics', 'fs-id1167066141726'):
  '<p id="fs-id1167066141726" class="ost-tag-lo-apbio-ch06-s03-lo01 ost-tag-lo-apbio-ch06-s03-lo02 ost-tag-lo-apbio-ch06-s03-aplo-2-1">一切物理系统都可以这样理解：生物体高度有序，需要持续输入能量才能维持在低熵状态。当生命系统摄入储能分子并通过化学反应将其转化时，由于没有任何反应是完全高效的，过程中会损失一部分可用能量；同时还会产生不能作为有用能量来源的废物与副产物。这一过程增加了系统周围环境的熵。由于所有能量转移都会损失一部分可用能量，热力学第二定律指出：每一次能量转移或转化都会增加宇宙的熵。尽管生物体高度有序并维持着低熵状态，但由于每次能量转移都伴随可用能量的损失，宇宙的总熵仍在不断增加。从本质上说，生物体是在与宇宙熵的持续上升进行一场持续不断、逆流而上的斗争。</p>',
 ('6-5-enzymes', 'fs-id1167065825541'):
  '<p id="fs-id1167065825541">许多酶若不与特定的非蛋白质辅助分子结合，就无法发挥最佳功能，甚至完全不能工作；这种结合可以是暂时的（通过离子键或氢键），也可以是永久的（通过更强的共价键）。两类辅助分子是<span data-type="term" id="term-00008" group-by="c">辅因子</span>与<span data-type="term" id="term-00009" group-by="c">辅酶</span>。与这些分子结合可促进相应酶形成最适构象并发挥功能。辅因子是无机离子，如铁离子（Fe²⁺）与镁离子（Mg²⁺）。需要金属离子作为辅因子的一个例子是合成 DNA 分子的酶——DNA 聚合酶，它需要结合锌离子（Zn²⁺）才能发挥作用。辅酶是有机辅助分子，基本原子结构由碳和氢构成，是酶发挥作用所必需的。辅酶最常见的来源是膳食中的维生素（<a href="6-5-enzymes#fig-ch06_05_06" class="autogenerated-content" aria-label="View Figure 6.20">图 6.20</a>）。有些维生素是辅酶的前体，另一些则直接作为辅酶。维生素 C 是多种参与构建重要结缔组织成分胶原蛋白的酶的辅酶。葡萄糖分解产能过程中的一个关键步骤，是由名为丙酮酸脱氢酶的多酶复合体催化。丙酮酸脱氢酶由若干酶组成，催化其特定反应实际需要一个辅因子（镁离子）和五种不同的有机辅酶。因此，酶的功能在一定程度上受各种辅因子与辅酶丰度的调控，而这些物质主要由大多数生物的膳食提供。</p>',
 ('7-1-energy-in-living-systems', 'fs-id1405882'):
  '<p id="fs-id1405882">在生命系统中，有一小类化合物充当电子穿梭体：它们在通路中的各化合物之间结合并携带高能电子。我们将讨论的主要电子载体来源于 B 族维生素，是核苷酸的衍生物。这些化合物很容易被还原（即接受电子）或氧化（失去电子）。烟酰胺腺嘌呤二核苷酸（NAD）（<a href="7-1-energy-in-living-systems#fig-ch07_01_01" class="autogenerated-content" aria-label="View Figure 7.3">图 7.3</a>）来源于维生素 B₃（烟酸）。NAD<sup>+</sup> 是该分子的氧化态；NADH 是其接受两个电子和一个质子（二者合起来相当于一个多带一个电子的氢原子）后的还原态。</p>',
 ('7-1-energy-in-living-systems', 'fs-id1595819'):
  '<p id="fs-id1595819">ATP 的核心是腺苷一磷酸（AMP）分子，由腺嘌呤与核糖及一个磷酸基团键合而成（<a href="7-1-energy-in-living-systems#fig-ch07_01_02" class="autogenerated-content" aria-label="View Figure 7.4">图 7.4</a>）。在该核心分子上再加一个磷酸基团便形成腺苷<u data-effect="underline">二</u>磷酸（ADP）；再加第三个磷酸基团则形成腺苷<u data-effect="underline">三</u>磷酸（ATP）。</p>',
 ('7-1-energy-in-living-systems', 'fs-id1451024'):
  '<p id="fs-id1451024">在葡萄糖分解过程中，ATP 通过两种机制生成。少数 ATP 分子是分解代谢通路中化学反应的直接产物（即由 ADP 再生而来）：从通路中的某个中间反应物上移除一个磷酸基团，反应释放的自由能用于将第三个磷酸基团加到可用的 ADP 分子上，生成 ATP（<a href="7-1-energy-in-living-systems#fig-ch07_01_03" class="autogenerated-content" aria-label="View Figure 7.5">图 7.5</a>）。这种非常直接的磷酸化方式称为<span data-type="term" id="term-00004" group-by="s">底物水平磷酸化</span>。</p>',
 ('7-1-energy-in-living-systems', 'fs-id2065719'):
  '<p id="fs-id2065719">然而，葡萄糖分解代谢中产生的大部分 ATP 来自一个复杂得多的过程——化学渗透，它发生在真核细胞的线粒体（<a href="7-1-energy-in-living-systems#fig-ch07_01_04" class="autogenerated-content" aria-label="View Figure 7.6">图 7.6</a>）或原核细胞的质膜上。<span data-type="term" id="term-00005" group-by="C">化学渗透</span>是细胞代谢中生成 ATP 的过程，产生葡萄糖分解代谢中 90% 的 ATP，也是光合作用光反应中利用太阳能的方式。由于有氧参与，借助化学渗透生成 ATP 的过程称为<span data-type="term" id="term-00006" group-by="o">氧化磷酸化</span>。</p>',
 ('7-2-glycolysis', 'fs-id2883758'):
  '<p id="fs-id2883758">步骤 1. 糖酵解的第一步（<a href="7-2-glycolysis#fig-ch07_02_01" class="autogenerated-content" aria-label="View Figure 7.8">图 7.8</a>）由己糖激酶催化，这是一种特异性较广的酶，可催化六碳糖的磷酸化。己糖激酶以 ATP 为磷酸来源磷酸化葡萄糖，生成活性更高的葡萄糖-6-磷酸。该反应阻止磷酸化葡萄糖继续与 GLUT 蛋白相互作用；由于带负电的磷酸基团使其无法穿过质膜的疏水内部，它也不能再离开细胞。</p>',
 ('7-2-glycolysis', 'fs-id2583910'):
  '<p id="fs-id2583910">步骤 6. 糖酵解的第六步（<a href="7-2-glycolysis#fig-ch07_02_02" class="autogenerated-content" aria-label="View Figure 7.9">图 7.9</a>）氧化糖分子（甘油醛-3-磷酸），提取高能电子，由电子载体 NAD<sup>+</sup> 接收并生成 NADH。随后再加上第二个磷酸基团使该糖磷酸化，生成 1,3-二磷酸甘油酸。注意，这第二个磷酸基团不需要额外消耗一个 ATP 分子。</p>',
 ('7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle', 'fs-id1640338'):
  '<p id="fs-id1640338">糖酵解的产物丙酮酸要进入下一条通路，必须先经历若干变化。这一转化包含三个步骤（<a href="7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle#fig-ch07_03_01" class="autogenerated-content" aria-label="View Figure 7.11">图 7.11</a>）。</p>',
 ('7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle', 'fs-id2750537'):
  '<p id="fs-id2750537">与丙酮酸转化为乙酰辅酶 A 一样，柠檬酸循环也在线粒体基质中进行。柠檬酸循环的酶几乎都是可溶的，唯一的例外是琥珀酸脱氢酶，它嵌入线粒体内膜。与糖酵解不同，柠檬酸循环是一个闭合环路：通路的最后一步会再生第一步所使用的化合物。循环的八个步骤是一系列氧化还原、脱水、水合与脱羧反应，产生两个二氧化碳分子、一个 GTP/ATP，以及还原态的 NADH 与 FADH<sub>2</sub>（<a href="7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle#fig-ch07_03_02" class="autogenerated-content" aria-label="View Figure 7.12">图 7.12</a>）。它被视为需氧通路，因为产生的 NADH 与 FADH<sub>2</sub> 必须把电子传递给系统中下一条利用氧的通路；若电子传递不发生，柠檬酸循环的氧化步骤也会停止。需注意，柠檬酸循环本身直接产生的 ATP 很少，也不直接消耗氧。</p>',
 ('7-4-oxidative-phosphorylation', 'fs-id1286890'):
  '<p id="fs-id1286890">电子传递链（<a href="7-4-oxidative-phosphorylation#fig-ch07_04_01" class="autogenerated-content" aria-label="View Figure 7.13">图 7.13</a>）是有氧呼吸的最后一个组成部分，也是葡萄糖代谢中唯一利用大气氧的部分。氧不断扩散进入植物；在动物体内，氧通过呼吸系统进入身体。电子传递是一系列氧化还原反应，类似接力赛或传递水桶的队列：电子迅速从一个组分传到下一个组分，直至链的终点，在那里将分子氧还原生成水。图中有四个由蛋白质组成的复合体，依次标记为 I 至 IV（<a href="7-4-oxidative-phosphorylation#fig-ch07_04_01" class="autogenerated-content" aria-label="View Figure 7.13">图 7.13</a>）；这四个复合体连同相关的可移动辅助电子载体，合称电子传递链。电子传递链以多个拷贝存在于真核生物的线粒体内膜和原核生物的质膜上。</p>',
 ('7-4-oxidative-phosphorylation', 'fs-id2645910'):
  '<p id="fs-id2645910">如果膜允许氢离子自由扩散，这些离子便会在电化学梯度驱动下倾向扩散回基质。回想一下，没有离子通道的帮助，许多离子无法穿过磷脂膜的非极性区域。同样，基质中的氢离子只能通过一种称为 ATP 合酶的整合膜蛋白穿过线粒体内膜（<a href="7-4-oxidative-phosphorylation#fig-ch07_04_02" class="autogenerated-content" aria-label="View Figure 7.14">图 7.14</a>）。这个复杂的蛋白质如同一台微型发电机，由顺电化学梯度穿过它的氢离子流驱动旋转。该分子机器部分结构的转动利用氢离子梯度的势能，促使磷酸基团加到 ADP 上形成 ATP。</p>',
 ('7-4-oxidative-phosphorylation', 'fs-id1473469'):
  '<p id="fs-id1473469">化学渗透（<a href="7-4-oxidative-phosphorylation#fig-ch07_04_03" class="autogenerated-content" aria-label="View Figure 7.15">图 7.15</a>）产生了有氧葡萄糖分解代谢中 90% 的 ATP；它也是光合作用光反应中通过光磷酸化利用太阳能的方式。如前所述，在线粒体中借助化学渗透生成 ATP 称为氧化磷酸化。这些反应的总体结果，是利用从氢原子上脱下的电子所携带的能量合成 ATP；这些氢原子原本属于葡萄糖分子。在通路的末端，电子用于将氧分子还原为氧离子，氧上多余的电子吸引周围介质中的氢离子（质子），从而生成水。</p>',
 ('7-4-oxidative-phosphorylation', 'fs-id1167063495906'):
  '<p id="fs-id1167063495906">美国大学理事会（College Board®）提供一项关于细胞呼吸的扩展实验探究，活动涉及植物种子的呼吸测定法。详见大学理事会的<sup>®</sup> <em data-effect="italics">AP Biology Investigative Labs: An Inquiry-Based Approach</em> 中的 <a href="https://openstax.org/l/32BioLab6" target="_blank" rel="noopener nofollow" aria-label="Go to Investigation 6">实验 6</a>。</p>',
}
