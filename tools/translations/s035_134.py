# -*- coding: utf-8 -*-
from s035_core import load, save, tr, fig, auto_figs, finish, audit, nodes

slug = '13-4-mood-and-emotional-disorders-associated-with-depression'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}

Z = {
 'title-13-4-mood-and-emotional-disorders-associated-with-depression': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">13.4 与抑郁相关的心境及情绪障碍</span></h2>',
 'page_dcf73417-a6e9-4caf-bd9f-6a833ff207b7_titlecreatedbycookbook': '''<h2 data-type="document-title" id="page_dcf73417-a6e9-4caf-bd9f-6a833ff207b7_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">13.4</span>
<span class="os-divider"> </span>
<span data-type="" itemprop="" class="os-text">与抑郁相关的心境及情绪障碍</span></h2>''',
 'blk-00001': '<h3 data-type="title">学习目标</h3>',
 'para-00001': '<p id="para-00001">学完本节后，你应能够：</p>',
 'list-00001': nodes(B['list-00001'], ['13.4.1', '概述目前关于心境障碍病因的认识。', '13.4.2', '厘清抑郁背后各异且相互重叠的神经环路。', '13.4.3', '理解当前治疗抑郁症状之疗法的起源。']),
 'para-00002': nodes(B['para-00002'], [
   '我们已了解杏仁核、下丘脑、脑岛、前扣带回与前额叶皮层在情绪调节中的关键作用。情绪障碍之所以难以治疗，是因为这些结构中任一处、或更常见的是它们之间的相互连接发生故障，都可能引发严重的行为紊乱。涉及焦虑或抑郁的心境障碍，许多症状包含由下丘脑支配的趋近与对抗行为的剧烈改变。下丘脑功能受杏仁核强投射的调控。这些输入活动低下会导致与抑郁相关的特征性症状，其详见',
   '《精神障碍诊断与统计手册》',
   '（DSM）。DSM 是心理学家与精神科医生用于诊断精神障碍患者的手册。抑郁症状表现为食欲、性欲、动机、睡眠与交感自主神经活动下降。这些对抗行为的紊乱还伴随更高层次的认知功能失调，导致忧虑增多、强迫性焦虑、悲伤、无望、易怒以及社交退缩。帕佩兹环路中的皮层区域为我们对环境的思考与感受增添了一层更高阶的认知主观评价。该环路的紊乱可能约束杏仁核与下丘脑，使其无法恰当调节作为情绪障碍靶点的对抗与趋近行为。区分抑郁或焦虑等精神障碍与人人都会自然经历的恐惧或悲伤变化的一个变量，是情绪紊乱在个体内实际持续的时间。例如，DSM 中抑郁诊断要求上述身体与思维紊乱持续一致地超过两周。本节将探讨我们日益加深的抑郁神经环路认识。']),
 'blk-00003': '<h3 data-type="title">神经化学失衡作为抑郁的成因</h3>',
 'para-00003': '<p id="para-00003">与该疾病相关的内部心理与生理变化，可能源于对不幸环境事件的极端反应，也可能是内源性或内部性质。可致抑郁的环境事件包括孤独、创伤经历、哀伤、恋爱受挫、长期应激，或因失业导致的社会地位与等级丧失。抑郁的内源性因素涉及调节去甲肾上腺素、5-羟色胺或谷氨酸等神经递质的神经环路中可识别的化学失衡。</p>',
 'para-00004': nodes(B['para-00004'], [
   '促使科学家考察神经递质在抑郁中作用的最初线索之一，来自 20 世纪 50 年代纽约史泰登岛 Sea View 医院患者的观察（综述见 López-Muñoz、Alamo、Juckel 与 Assion，2007）。这些患者因被诊断出高度传染且致命的结核病而被迫入住疗养院。可以想见，鉴于疾病之严重、因强制隔离而与亲友分离、以及被收治于疗养院而丧失工作与事业，患者会陷入极度抑郁。患者接受',
   '异丙肼',
   '（iproniazid）治疗，因其对呼吸系统有强效作用且能提升中枢神经系统活动。这些作用通过抑制',
   '单胺氧化酶（MAO）',
   '、阻止神经递质去甲肾上腺素的酶促降解而实现。MAO 酶负责在动作电位后破坏释放入突触间隙、随后被重新摄取回细胞的残余',
   '去甲肾上腺素',
   '。抑制 MAO 使去甲肾上腺素水平升高，而它是激活杏仁核、下丘脑、海马及帕佩兹环路中其他若干唤醒相关结构的强效递质。令人惊讶的是，接受 MAO 抑制剂异丙肼治疗的患者被描述为在走廊里跳舞、始终处于「派对心境」、频繁欣快，尽管他们肺部因结核病布满空洞且对这种致命疾病毫无治愈希望。这一有效的改善心境药物因对肝脏的毒性作用很快被停用，人们遂开始寻找新型抗抑郁药。']),
 'para-00005': nodes(B['para-00005'], [
   '对异丙肼疗效的进一步理解，促使研究者考察一类新的 MAO 抑制药物，即',
   '三环类抗抑郁药',
   '。20 世纪 50 与 60 年代，研究者通过给猴与兔注射利血平，在实验室中实验性再现抑郁的临床征象（Sandler，1990）。利血平会破坏轴突突触囊泡内的去甲肾上腺素分子。给予三环类抗抑郁药',
   '丙咪嗪',
   '（imipramine）能极有效地逆转利血平所致抑郁，使动物恢复健康感。后续研究揭示，MAO 抑制也提高了脑内神经递质 5-羟色胺的浓度，这一发现成为发现',
   '选择性 5-羟色胺再摄取抑制剂',
   '（SSRI）类药物的基础。']),
 'para-00006': nodes(B['para-00006'], [
   'SSRI 通过阻断 5-羟色胺能突触处 5-羟色胺的再摄取而发挥作用（',
   '图 13.19',
   '）（见',
   '第 14 章 精神药理学',
   '）。这种阻断使 5-羟色胺在突触中蓄积，从而增强突触后受体的激活。']),
 'para-00007': '<p id="para-00007">最广为人知的 SSRI 是百忧解（Prozac），不过该类中的其他化合物如帕罗西汀（Paxil）与舍曲林（Zoloft）在缓解抑郁症状方面同样有效。所有这些 SSRI 均在不直接作用于去甲肾上腺素的情况下提高脑内 5-羟色胺水平。</p>',
 'para-00008': nodes(B['para-00008'], [
   '恢复脑内去甲肾上腺素与 5-羟色胺浓度的不足确实能缓解抑郁症状，但这些变化本身并非导致这一破坏性心境障碍的唯一元凶。回顾',
   '第 3 章 基础神经化学',
   '：5-羟色胺能与去甲肾上腺素能轴突主要起源于分立的脑干核团（中缝核与蓝斑）（',
   '图 13.20',
   '）。它们的轴突广泛投射至全脑，在帕佩兹环路的许多脑区以及可调节帕佩兹环路的前额叶结构中释放神经递质。']),
 'blk-00005': '<h3 data-type="title">前额叶皮层功能障碍作为抑郁的成因</h3>',
 'para-00010': nodes(B['para-00010'], [
   '威斯康星大学的 Michael Koenigs 报告了两例不寻常的个案，为帕佩兹环路中情绪相关脑结构内抑郁的可能来源提供了答案。两项独立个案分别涉及一名女性与一名男性，他们试图以枪击（Koenigs、Huey、Calamia、Raymont、Tranel 与 Grafman，2008）和弩箭（Ellenbogen、Hurford、Liebeskind、Neimark 与 Weiss，2005）自伤头部自杀。两次自杀未遂，患者均康复。两名患者的伤口均对两侧半球的腹内侧前额叶皮层（包括眶额皮层）造成严重损伤，但保留了背外侧前额叶皮层（枪伤位置见',
   '图 13.21',
   '中红圈）。']),
 'para-00011': nodes(B['para-00011'], [
   '令人惊讶的是，该女性康复后报告完全没有任何悲伤感或自杀念头。她的个人陈述得到男友与临床医生的证实：所有人都注意到她完全没有抑郁症状，其心境障碍在受伤后实质上已痊愈。另一名造成该区域相似损伤的男性，据报告对自己脑损伤后的新状态「',
   '不合时宜地愉快且完全漠不关心',
   '」。这些发现共同指向腹内侧前额叶皮层可能是忧郁、病态与抑郁症状的产生源，并凸显了临床医生可借以缓解该病症状的一个关键脑区。']),
 'para-00012': '<p id="para-00012">请花片刻思考这一发现所含意义之重大。首先，抑郁的严重程度与强度如此之高，以至于两人都有意识地选择死亡，以摆脱继续生活在如此致残的情绪状态之中。这一决定也揭示他们所经历的症状并非轻度或中度抑郁，而是往往对心理治疗或抗抑郁药物无反应的深沉且持续不断的重症类型。所幸这些个案的结果，使科学家与临床医生得以缩小范围，锁定脑中单一区域作为解开该病之谜的功能失调关键。</p>',
 'para-00013': nodes(B['para-00013'], [
   '尽管这两例个案引人注目，却无法证明腹内侧前额叶皮层的丧失直接导致了患者心境改善。为提供更确凿的证据，Michael Koenigs 团队于 2008 年开展了一项更正式的实证研究，以检验腹内侧前额叶皮层活动异常是否促成抑郁常见的异常情绪症状。Koenigs 发起了一项大规模研究，纳入来自越战头部损伤研究登记处与爱荷华大学认知神经科学分部患者登记处的被试。他们只选取那些可证实因越战穿透性头伤、或爱荷华州居民因卒中、事故或手术导致腹内侧前额叶皮层或背外侧前额叶皮层损伤的个体。研究采用',
   '贝克抑郁量表（BDI）',
   '评估两组脑损伤被试的抑郁严重程度。BDI 量表中，8 分及以下表示「无抑郁或轻度抑郁」，而「重度抑郁」以高于 20 分为界。Koenigs 团队不仅重复了个案研究中的观察——腹内侧前额叶皮层损伤可缓解抑郁，还发现背外侧前额叶皮层损伤实际上会加重与该病相关的症状。']),
 'para-00014': nodes(B['para-00014'], [
   '该研究的总体结果见（',
   '图 13.22',
   '）。']),
 'para-00015': nodes(B['para-00015'], [
   '值得注意的是，几乎 100% 的腹内侧前额叶皮层损伤被试在 BDI 上被评定为几乎无抑郁或轻度抑郁。相反，超过 75% 的背外侧前额叶皮层损伤被试表现出对应 BDI 量表高抑郁水平的症状。',
   '图 13.22',
   '中的图表更全面地描述了 BDI 所评估的「认知／情感」与「躯体」或身体性抑郁症状群。请注意，双侧腹内侧前额叶皮层损伤被试在大多数类别中均无评分；而双侧背外侧前额叶皮层损伤者则相反，病理症状评分显著更高。本研究另一项重要发现是：腹内侧前额叶皮层损伤所致的行为后果，使这些个体比正常健康对照（即无损伤组）更不易抑郁。']),
 'para-00016': nodes(B['para-00016'], [
   '那么，如何将这些个案轶事与本研究发现，同你对皮层结构如何促成情绪发展的理解整合起来？回顾前文可知，伴随负性情绪的一系列生理变化，是通过腹内侧前额叶皮层对导水管周围灰质、下丘脑与杏仁核的自上而下控制加以协调的。因此，该区域受损很可能减弱这些患者面对情绪刺激时的生理反应类型——在正常个体中，这类刺激会引发负性心境。腹内侧前额叶皮层还与自我觉察及自我反思相关，该区损伤会导致自我洞察力丧失，表现为负性情感减少，以及体验羞耻、内疚、尴尬、后悔、自我厌弃甚至悲伤等负性情绪的能力减弱（Fitzgerald，2003）。因此，腹内侧前额叶皮层损伤可能通过钝化自我觉察与自我反思而减轻抑郁症状（Beer、John、Scabini 与 Knight，2006），这与',
   '图 13.22',
   '所示腹内侧前额叶皮层损伤被试对这些情绪反应的自评水平一致。']),
 'para-00018': nodes(B['para-00018'], [
   '海伦·梅伯格（Helen Mayberg）博士是最早将',
   '深部脑刺激（DBS）',
   '用作替代疗法、以缓解长期药物或心理治疗无效的持续性抑郁患者心境障碍的先驱之一（Mayberg，2009）（见',
   '方法：深部脑刺激',
   '）。她是采用慢性间歇性 DBS 靶向',
   '25 区（胼胝体下扣带回，SCC）',
   '的共同发明人，该方案现已授权给雅培制药公司（Abbott Laboratories）。SCC 及 25 区周围神经束是脑中的「情绪枢纽」，因为它们通过',
   '图 13.23',
   '右上纤维束成像图中所示的众多白质或神经通路，将负性、不悦与悲伤情绪内容的加工传递给其他脑区（Vogt，2005）。这些重要连接把颞叶结构、海马、杏仁核与内侧前额叶皮层中的情绪加工产物传至情绪环路的其他区域（Harnett、Ference、Knight 与 Knight，2020）。']),
 'para-00021': nodes(B['para-00021'], [
   '多项报告指出抑郁患者 25 区存在代谢亢进与',
   '活动过度',
   '，这促使梅伯格博士着手研究该区。其他研究显示，在药物治疗成功、抑郁症状改善的患者中，25 区活动恢复正常（即降低）（综述见 Mayberg，2009）。对已知在抑郁中异常亢奋的区域再施加 DBS 刺激，看似有悖直觉。然而梅伯格博士推断，刺激 SCC 下方穿行的白质纤维通路，可重启或重置 SCC 的过度活动。DBS 通常会提高给定区域神经元活动，但当刺激作用于含抑制性神经递质 GABA 的大量神经元时，效果恰好相反。激活 SCC 周围这批抑制性神经元，可降低该区持续活动，并纠正或重新平衡 SCC 经',
   '图 13.23',
   '所示神经束投射至其他情绪加工区的过度信号。']),
 'para-00022': nodes(B['para-00022'], [
   '关于梅伯格博士发现的详尽描述与访谈，见于 Sanjay Gupta 博士主持的「CNN Presents」专题，以及 Emily Underwood 在《科学》杂志发表的「News Focus」文章（Underwood，2013）。这些报道描述了梅伯格博士在埃默里大学为患者 Edi Guyton 夫人实施的首批成功 DBS 手术（',
   'https://openstax.org/r/Neuro13Gupta',
   '）。对 Guyton 夫人的访谈揭示，在 DBS 之前她无法微笑、无法快乐，甚至无法向他人表达自己的感受，这导致她大学期间曾割腕自杀。尽管接受了心理治疗与药物治疗，这一状态仍持续 40 余年，并又有两次自杀尝试。Guyton 夫人同意接受手术，植入电极以刺激 SCC 周围神经纤维。']),
 'para-00023': nodes(B['para-00023'], [
   '图 13.23',
   '',
   '左下方的 X 光片展示了电极植入的位置。接受此类手术的患者保持清醒，仅轻度镇静，以便外科医生在 25 区初次刺激前、中、后分析其心理与情绪状态。当 Guyton 夫人在刺激前用 1（感觉相当好）至 10（非常抑郁）的量表评定感受时，她给出了 8 分（8＝极度痛苦）。一旦 DBS 电极开启、向 25 区输送电脉冲，她便说：「我几乎笑了；我已经很久没这样做了。」刺激还让她想到与孙女 Susan 一起玩耍，尽管她表示这种感受此前从未有过——本质上，她以为那些感受早已消失。Linda Patterson 是梅伯格博士的另一位患者，术后也提到：「我感觉到了这辈子最好的状态，能够体验喜悦、欢欣，以及那种如置身另一个世界般的安宁满足感。」']),
}
Z.update(auto_figs(d, {
 'Image-13.38': 'SSRI 作用机制',
 'Image-13.37': '5-羟色胺能与去甲肾上腺素能系统',
 'Image-13.29': '自杀未遂后 vmPFC 的损伤',
 'Image-13.30': 'vmPFC 与 dlPFC 损伤患者的抑郁严重程度',
 'Image-13.31': '海伦·梅伯格的工作',
}, {
 'Image-13.30': [('Graphs from Koenigs M, Huey ED, Calamia M, Raymont V, Tranel D, Grafman J. Distinct regions of prefrontal cortex mediate resistance and vulnerability to depression. J Neurosci. 2008 Nov 19;28(47):12341-8. Copyright 2008 Society for Neuroscience. ', '图取自 Koenigs M、Huey ED、Calamia M、Raymont V、Tranel D、Grafman J，《前额叶皮层不同区域介导对抑郁的抵抗与易感性》，《神经科学杂志》2008 年 11 月 19 日；28(47)：12341-8。Copyright 2008 神经科学学会。')],
 'Image-13.29': [('An attempt at suicide with a gunshot wound that damaged the ventromedial PFC in both hemispheres but spared the dorsolateral PFC. The patient reported absolutely no feelings of sadness or suicidal thoughts after recovering. Image credits: Gunshot image from Koenigs M, Huey ED, Calamia M, Raymont V, Tranel D, Grafman J. Distinct regions of prefrontal cortex mediate resistance and vulnerability to depression. J Neurosci. 2008 Nov 19;28(47):12341-8. Copyright 2008 Society for Neuroscience. ',
                  '一次枪击自杀未遂损伤了两侧半球的腹内侧前额叶皮层，但保留了背外侧前额叶皮层。患者康复后报告完全没有任何悲伤感或自杀念头。图片来源：枪伤图取自 Koenigs M、Huey ED、Calamia M、Raymont V、Tranel D、Grafman J，《前额叶皮层不同区域介导对抑郁的抵抗与易感性》，《神经科学杂志》2008 年 11 月 19 日；28(47)：12341-8。Copyright 2008 神经科学学会。')],
 'Image-13.30': [('Graphs from Koenigs M, Huey ED, Calamia M, Raymont V, Tranel D, Grafman J. Distinct regions of prefrontal cortex mediate resistance and vulnerability to depression. J Neurosci. 2008 Nov 19;28(47):12341-8. Copyright 2008 Society for Neuroscience. ',
                  '图取自 Koenigs M、Huey ED、Calamia M、Raymont V、Tranel D、Grafman J，《前额叶皮层不同区域介导对抑郁的抵抗与易感性》，《神经科学杂志》2008 年 11 月 19 日；28(47)：12341-8。Copyright 2008 神经科学学会。')],
 'Image-13.31': [('Image of Helen Mayberg from Heiden P, Pieczewski J and Andrade P (2022) Women in Neuromodulation: Innovative Contributions to Stereotactic and Functional Neurosurgery. Front. Hum. Neurosci. 15:756039. doi: 10.3389/fnhum.2021.756039. CC BY 4.0. Image of tractography courtesy of Wald, L.Reproduced with permission. Image of DBS probes in a braincourtesy of Helen Mayberg, MD. Icahn Scool of Medicine Mount Sinai. Reproduced with permission.',
                  'Helen Mayberg 照片取自 Heiden P、Pieczewski J 与 Andrade P（2022）《神经调控中的女性：立体定向与功能神经外科的创新贡献》，《人类神经科学前沿》15：756039，doi: 10.3389/fnhum.2021.756039，CC BY 4.0。纤维束成像图由 Wald, L. 提供，经许可转载。脑内 DBS 电极图由 Helen Mayberg 医学博士（西奈山伊坎医学院）提供，经许可转载。')],
}, {
 'Image-13.38': '突触前末梢示意图。左示正常功能（神经递质释放并与突触后细胞上的 G 蛋白偶联受体结合，随后被突触前细胞再摄取）；右示 SSRI 阻断再摄取泵，神经递质在突触间隙蓄积。',
 'Image-13.37': '显示中缝核 5-羟色胺能神经元与蓝斑去甲肾上腺素能神经元起源及投射的脑图。',
 'Image-13.29': '脑影像显示腹内侧前额叶皮层应有位置出现大片空白，另附突出显示该区的人类脑卡通示意图。',
 'Image-13.30': '上左：显示腹内侧与背外侧前额叶皮层位置的两幅脑示意图。上右：4 种损伤条件（无损伤、非前额叶、vmPFC、背侧前额叶）下个体比例的柱状图，按低、中、高贝克抑郁量表评分分列。下：12 项以上具体症状的平均抑郁严重度评分点图，显示 vmPFC、背侧前额叶、非前额叶与无脑损伤组的数据点。',
 'Image-13.31': '左上：微笑女性照片。右上：从一焦点向外延伸彩色纤维束的脑影像。左下：显示脑内电极的人类头部 X 光片。右下：患者引语截图。',
}))
assert set(Z) == set(b['id'] for b in d['blocks'])
save(slug, '13.4 与抑郁相关的心境及情绪障碍', finish(Z))
audit(slug)
