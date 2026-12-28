# -*- coding: utf-8 -*-
"""D36-122 科学实践挑战题逐段人工精译（2e 新增题与 1e 修订题）。"""
from d36_122_manual import SP_ALT_ZH

# 2e 深度修订/新增的 30 个段落（键为英文段落的规范化前缀）
PARAS = {
 'A. One observed effect of climate change is the shift toward earlier development in many insects.':
  'A. 气候变化的一个已观察到效应是许多昆虫的发育提前。假设植物发育时间不受变暖影响，若日本甲虫的种群高峰从 7 月中旬移至 6 月，请定量描述对产量的最坏可能后果。',
 'The expression of genes involved in seed development is temperature dependent, unlike the scenario suggested in part A.':
  '与 A 部分所设想的情形不同，参与种子发育的基因表达依赖温度。2015 年美国中部大豆—玉米生态区种植的大豆种子中，超过 90% 为抗除草剂的转基因「Roundup Ready」品种。',
 'B. Predict how the use of Roundup Ready seeds affects the selection of expression regulated in response to increasing temperature.':
  'B. 预测使用 Roundup Ready 种子如何影响随温度升高而调节的基因表达所受的选择。',
 'Roundup is an herbicide whose active chemical component is glyphosphate.':
  'Roundup 是一种除草剂，其活性化学成分为草甘膦。该分子干扰苯丙氨酸、酪氨酸与色氨酸的合成。通过导入农杆菌（<em data-effect="italics">Agrobacteria</em>）的基因，Roundup Ready 种子可在除草剂存在时合成这些氨基酸。',
 'C. Pose two scientific questions that must be considered to estimate the long-term effectiveness of this strategy for weed management.':
  'C. 提出两个必须考虑的科学问题，以评估这一杂草管理策略的长期有效性。',
 'By increasing the photosynthetic surface area, a plant increases the rate of capture of free energy.':
  '通过增大光合表面积，植物提高了捕获自由能的速率。每固定一个碳原子进入碳水化合物，就有 200 至 400 个水分子经气孔释放到大气中。可用一个简单的几何模型估算一棵树所需的最少叶片数，如图所示。',
 'A. Identify and justify the data needed to describe the relationship between the free energy captured and the water transpired by a tree with dimensions D, L, and W.':
  'A. 确定并论证描述尺寸为 D、L、W 的树所捕获自由能与蒸腾水量之间关系所需的数据。利用这些数据构建一个数学模型，表示蒸腾速率与自由能捕获速率的关系。',
 'The diversity of vascular plants decreases with increasing latitude.':
  '维管植物的多样性随纬度升高而降低。赤道生态系统的植物多样性高于更南或更北的生态系统。对此现象提出的多种解释之一是能量等价模型——随着自由能增加，种群中个体数增多，从而降低每个物种的灭绝率。',
 'B. Explain the relationship between free energy exchange and latitude that is the basis of the energy-equivalence model.':
  'B. 解释作为能量等价模型基础的自由能交换与纬度之间的关系。',
 'Shared ancestry is indicated by taxonomic classification in which a family of organisms contains many genera':
  '共同祖先可由分类学分类指示：一个科包含许多属，每个属内又有许多种。一项对可比纬度树木区系的调查（Latham 与 Ricklefs，<em data-effect="italics">Oikos</em>，67，1993）显示，东亚温带森林生态系统（729 种）与北美东部落叶林（158 种）虽然纬度相近，但物种数差异显著；两地的自由能输入也相近。',
 'C. Analyze these data to test the validity of the energy-equivalence model.':
  'C. 分析这些数据以检验能量等价模型的有效性。',
 'The evolution of vascular plants followed the colonization of terrestrial habitats by ancestors of':
  '维管植物的演化继绿藻（<em data-effect="italics">Chlorophyta</em>）祖先在泥盆纪（约始于 4 亿年前）定居陆地生境之后。该过程中三项最重要的结构创新是对水资源可利用性所施加选择压力的应答：1）角质层，即表皮上保水的蜡质覆盖物；2）气孔，即穿透角质层、水与二氧化碳得以进出的开口；3）维管系统，即水分得以运输的植物组织。',
 'Measurements of gases trapped in ice cores provide atmospheric concentrations of the distant':
  '冰芯中捕获气体的测量提供了远古及近期大气浓度的数据。生命必须适应环境变化。Woodward 检查了剑桥植物标本馆中若干树种的样本（<em data-effect="italics">Nature</em>，327，1987），以测定气孔指数（含气孔的表皮细胞百分比）。1720 年采集标本时，地球大气中的二氧化碳浓度为 225 ppm；研究进行的 1987 年为 340 ppm（2016 年为 370 ppm）。下表列出 Woodward 报告的部分结果。',
 'Teng and co-workers (PLoS ONE, 2009) followed the dependence of Arabidopsis':
  'Teng 及其同事（PLoS ONE，2009）追踪了十字花科维管植物拟南芥（<em data-effect="italics">Arabidopsis</em>）在一系列升高 CO₂ 浓度下连续 15 代的生长，发现每一代气孔密度均升高，但这种升高并不遗传。',
 'Engineer and co-workers (':
  'Engineer 及其同事（<em data-effect="italics">Nature</em>，513，2014）发现了一种气孔密度随 CO₂ 浓度升高而增大的拟南芥突变体。图中显示的是低 CO₂ 与高 CO₂ 条件下生长的植株中，决定气孔密度的表皮模式因子 2（EPF2）mRNA 某一组分的测量结果。',
 'A. Analyze these data in terms of the likelihood that the effect of carbon dioxide concentration on stomatal density':
  'A. 分析这些数据，判断 CO₂ 浓度对气孔密度的影响在多大程度上涉及 i）翻译水平、ii）转录后水平或 iii）基因型改变的负反馈。',
 'B. Changes in precipitation patterns are expected to accompany an increase in atmospheric carbon dioxide.':
  'B. 预计大气 CO₂ 增加将伴随降水格局变化。预测当已成熟数十年的树木突然遭受干旱胁迫时，森林会受到怎样的影响，并依据气孔密度与水分胁迫之间的正反馈或负反馈论证你的预测。',
 'In a favorable environment, trees continue to accumulate biomass and increase in height until the flow rate of water through the xylem':
  '在适宜环境中，树木不断积累生物量并长高，直至水分经木质部（将水分与矿物质由根运输至枝条的植物维管组织）的流速不再足以支撑叶片与大气界面处所需的负水势。此时树高达到上限，即使环境继续有利也不再增高。',
 'C. Describe a model of the evolution of xylem in trees in terms of selection under conditions of unlimited and limited water resources.':
  'C. 依据水资源 unlimited 与受限条件下的选择，描述树木木质部演化的模型。',
 'Olson and Rosell (':
  'Olson 与 Rosell（<em data-effect="italics">New Phytologist</em>，197，2013）研究了木质部直径究竟由水分可利用性决定，还是由树高（进而由茎直径）决定。其数据汇总及相应颜色拟合线如图所示。',
 'D. Analyze these data and summarize the pattern that addresses their question.':
  'D. 分析这些数据，总结能够回答其问题的规律。注：x 增大时，log(x) 也增大。',
 'A. Plants, like animals, have immune defenses that may involve cooperative interactions between organisms.':
  'A. 植物与动物一样具有免疫防御，可能涉及生物体之间的协同相互作用。请描述一个能解释这些行为的免疫应答模型。',
 'In plants, the first line of defense is the cell wall.':
  '在植物中，第一道防线是细胞壁，动物细胞缺乏这一保护屏障。脊椎动物对病原体的适应性免疫利用可在生物体内转运的特异性防御（如 T 细胞），并保留关于既往感染的信息（如 T 细胞受体）。与适应性免疫不同，植物的先天应答不涉及可移动的免疫细胞，也不具备记忆；此外，植物不能像动物那样通过行为躲避病原体。',
 'B. Describe contrasting models of defense strategies for plants and animals that express each of these differences in terms of these strategies:':
  'B. 描述植物与动物防御策略的对比模型，从以下策略角度体现上述各项差异：细胞边界、适应性与先天免疫、移动性防御细胞的缺失，以及行为回避的不可行性。',
 'Rapid restoration of cytoplasmic pH does not occur in the presence of ATPase inhibitors.':
  '在 ATP 酶抑制剂存在时，细胞质 pH 无法快速恢复。请构建一个解释，用细胞与细胞外环境之间氢离子（H⁺）交换的模型来说明维持稳态的机制。',
 'A. Based on these data, justify the claim that timing of the passage of food in the gastrointestinal tract is regulated by serotonin.':
  'A. 依据这些数据，论证「食物在胃肠道中通过的时机受血清素调控」这一论断。',
 "The effect of serotonin on smooth muscle is a clue but it doesn't provide a mechanism connecting stress to the symptoms of functional dyspepsia.":
  '血清素对平滑肌的作用只是一条线索，并未提供将压力与功能性消化不良症状联系起来的机制。所有两侧对称动物（包括人类）都能合成血清素，并在压力应答中释放血清素（Puglisi-Allegra 与 Andolini，<em data-effect="italics">Behavioral Brain Research</em>，277，2015）。植物也合成血清素以调控根系生长。',
 'B. Describe the role for serotonin that is indicated across domains.':
  'B. 描述跨生物界所显示的血清素的作用。',
 'C. Evaluate the effect that stress produces in serotonin production, the association of stress with functional dyspepsia':
  'C. 依据「血清素作为药物所产生负反馈」的证据，评价压力对血清素生成的影响、压力与功能性消化不良的关联，以及血清素在平滑肌细胞基因表达调控中的作用。',
 'D. Justify your evaluation of the stress and the role of serotonin as a response to the stress in the form of a feedback':
  'D. 以反馈环的形式论证你对压力及血清素作为压力应答之作用的评价。',
 'Quorum sensing coordinates bacterial expression, stimulating virulence factors, and behavior, inducing the formation of':
  '群体感应协调细菌基因表达，刺激毒力因子与行为，诱导生物膜形成，并涉及包括血清素在内的信号分子。',
 'E. Construct an explanation of the effect of serotonin as a treatment of functional dyspepsia.':
  'E. 构建解释，说明血清素作为功能性消化不良治疗手段的作用。',
}

# 图表/数据表中残留英文单元格
CELL_ZH = {
 'Tree Genus': '树木属',
 'CO<sub>2</sub> (ppm)': 'CO<sub>2</sub>（ppm）',
 'Stomatal Index (%)': '气孔指数（%）',
}
