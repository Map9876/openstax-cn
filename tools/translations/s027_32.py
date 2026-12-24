# -*- coding: utf-8 -*-
from s027_core import finish
import re
from s027_core import load, save, tr, fig_caps, polish, fix_punct, audit

slug = '3-2-neurotransmitters-made-from-amino-acids'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {}
z['title-3-2-neurotransmitters-made-from-amino-acids'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">3.2 由氨基酸合成的神经递质</span></h2>'
z['page_be308c74-7592-46df-a8c0-7cea647c4c11_titlecreatedbycookbook'] = B['page_be308c74-7592-46df-a8c0-7cea647c4c11_titlecreatedbycookbook'].replace('>Neurotransmitters Made from Amino Acids<', '>由氨基酸合成的神经递质<')
z['blk-00001'] = '<h3 data-type="title">学习目标</h3>'
z['para-00001'] = '<p id="para-00001">学完本节后，你应能够：</p>'
z['list-00001'] = B['list-00001'].replace('>Identify the neurotransmitters produced from amino acids in the diet<', '>识别由膳食氨基酸生成的神经递质<').replace('>Describe the similarities and differences in the ways these neurotransmitters are produced, inactivated, and utilized to control behavior<', '>描述这些神经递质在合成、灭活及控制行为方面的异同<')
z['blk-00003'] = '<h3 data-type="title">多巴胺、去甲肾上腺素与肾上腺素</h3>'
z['para-00002'] = '<p id="para-00002">多巴胺（常缩写为 DA）、去甲肾上腺素（常缩写为 NE）和肾上腺素由同一种膳食氨基酸前体——酪氨酸——依次合成。去甲肾上腺素和肾上腺素有时也被称为 noradrenaline 与 adrenaline，产生它们的神经元则称为去甲肾上腺素能神经元与肾上腺素能神经元。理解这三种神经递质的生成、储存、释放及受体相互作用的生化步骤序列，使神经药理学家能够设计出增强或抑制特定过程的药物，以治疗神经系统与精神疾病。</p>'
z['blk-00005'] = '<h4 data-type="title">合成</h4>'
z['para-00003'] = tr(B['para-00003'], [
    ('Tyrosine is actively transported from the blood across the blood-brain barrier (Step 1 of ', '酪氨酸经主动转运从血液穿过血脑屏障（'),
    ('Tyrosine is utilized by all the cells in the brain for a variety of purposes, not just for making these neurotransmitters.', '脑内所有细胞都利用酪氨酸完成多种功能，并不仅仅用于合成这些神经递质。'),
    ('Dopamine, norepinephrine, and epinephrine neurons produce a series of enzymes that convert tyrosine into each of these neurotransmitters.', '多巴胺、去甲肾上腺素和肾上腺素神经元产生一系列酶，将酪氨酸逐步转化为各自对应的神经递质。'),
    ('The process begins inside the cytoplasm of the neuron with the conversion of tyrosine into L-DOPA by the addition of a hydroxy molecule to the benzene ring via the enzyme tyrosine hydroxylase (Step 2 of ', '该过程始于神经元细胞质内：在酪氨酸羟化酶的作用下，酪氨酸苯环上加一个羟基，转化为 L-DOPA（'),
    ('This enzyme requires the presence of iron ions to function properly.', '该酶需要铁离子存在才能正常发挥作用。'),
    ('This enzyme does not work well in humans with severe anemia who have difficulty absorbing enough iron from their diet.', '在因膳食铁吸收不足而患严重贫血的人体内，该酶功能不佳。'),
    ('Severe anemia is typically associated with feelings of depression and mental fatigue.', '严重贫血常伴随抑郁感与精神疲劳。'),
    ('These symptoms offer insight into the role of these neurotransmitters in normal brain function.', '这些症状为了解这些神经递质在正常脑功能中的作用提供了线索。'),
    ('>Figure 3.6<', '>图 3.6<'), ('aria-label="View Figure 3.6"', 'aria-label="查看图 3.6"'),
])
z['Image-3.07.1'] = fig_caps(B['Image-3.07.1'], [
    ('Figure 3.6', '图 3.6'),
], '上图：突触前末梢及邻近血管示意图，末梢内显示正文所述的酶与分子反应步骤。下图：从 L-酪氨酸经 L-DOPA、多巴胺、去甲肾上腺素到肾上腺素的化学转化级联，并标出正文所述的降解多巴胺与去甲肾上腺素的酶。')
z['para-00004'] = tr(B['para-00004'], [
    ('L-DOPA is converted into dopamine by the removal of a molecule of carbon dioxide via the enzyme ', 'L-DOPA 在'),
    ('aromatic amino acid decarboxylase', '芳香族氨基酸脱羧酶'),
    (' , also called DOPA decarboxylase (Step 3 of ', '（也称 DOPA 脱羧酶）作用下脱去一分子二氧化碳，转化为多巴胺（'),
    ('This enzyme is extremely efficient, which may explain why brain levels of L-DOPA tend to be very low and why providing exogenous L-DOPA to patients who lack sufficient dopamine—such as in patients with Parkinson’s disease—leads to a dramatic increase in the production of dopamine.', '该酶效率极高，这或许解释了为何脑内 L-DOPA 水平通常很低，以及为何给多巴胺不足的患者（如帕金森病患者）外源性补充 L-DOPA 会使多巴胺产量显著增加。'),
    ('After synthesis, the dopamine is transported into a synaptic vesicle and stored until it is released from the axonal terminal (Step 4 of ', '合成后，多巴胺被转运到突触囊泡中储存，直至从轴突末梢释放（'),
    ('>Figure 3.6<', '>图 3.6<'), ('aria-label="View Figure 3.6"', 'aria-label="查看图 3.6"'),
])
z['para-00005'] = tr(B['para-00005'], [
    ('In norepinephrine and epinephrine neurons, once dopamine is transported into the vesicle, it can be converted to norepinephrine by the vesicular enzyme, ', '在去甲肾上腺素和肾上腺素神经元中，多巴胺一旦被转运入囊泡，便可在囊泡酶'),
    ('dopamine-beta-hydroxylase', '多巴胺 β-羟化酶'),
    (' (Step 5 of ', '）作用下转化为去甲肾上腺素（'),
    ('In addition to dopamine-beta-hydroxylase, the vesicles contain copper . Copper is required for dopamine-beta-hydroxylase to function appropriately.', '除多巴胺 β-羟化酶外，囊泡中还含有铜；铜是多巴胺 β-羟化酶正常发挥功能所必需的。'),
    ('>Figure 3.6<', '>图 3.6<'), ('aria-label="View Figure 3.6"', 'aria-label="查看图 3.6"'),
])
z['blk-00007'] = '<h4 data-type="title">储存多巴胺、去甲肾上腺素与肾上腺素的囊泡</h4>'
z['blk-00009'] = '<h4 data-type="title">受体</h4>'
z['para-00008'] = '<p id="para-00008">神经递质通过在细胞间移动并附着于靶细胞上的特异受体来传递信息。神经递质与受体结合后，会在靶细胞中触发某种反应。即使针对同一种神经递质，受体也有多种不同类型，分布各异，产生独特的突触后效应。去甲肾上腺素主要与三类 G 蛋白偶联受体结合：广泛分布于全脑的 α1、α2 和 β 受体。肾上腺素同样能刺激所有肾上腺素能受体，包括 α 和 β 亚型。</p>'
z['para-00070'] = tr(B['para-00070'], [
    ('Dopamine binds to five different types of receptors, labelled D1-D5.', '多巴胺与五种不同类型的受体结合，分别标记为 D1–D5。'),
    ('Receptors have different, but often overlapping, functions.', '这些受体功能各异，但常有重叠。'),
    ('Figure 3.7 shows two different dopamine receptors that act via G-protein-linked receptors: one activates the enzyme adenylyl cyclase while the other inactivates this enzyme.', '图 3.7 展示了两种通过 G 蛋白偶联受体起作用的多巴胺受体：一种激活腺苷酸环化酶，另一种则抑制该酶。'),
    ('>Figure 3.7<', '>图 3.7<'), ('aria-label="View Figure 3.7"', 'aria-label="查看图 3.7"'),
])
z['Image-3.25'] = fig_caps(B['Image-3.25'], [
    ('Figure 3.7', '图 3.7'), ('Dopamine receptors', '多巴胺受体'),
], '细胞膜中嵌有多巴胺受体的示意图。图中同时显示 D1 样与 D2 样受体及其偶联的 G 蛋白；膜上还显示腺苷酸环化酶，D1 受体为“+”、D2 受体为“−”；ATP 在腺苷酸环化酶作用下转化为 cAMP。')
z['blk-00011'] = '<h4 data-type="title">多巴胺、去甲肾上腺素与肾上腺素的灭活</h4>'
z['blk-00013'] = '<h4 data-type="title">多巴胺、去甲肾上腺素与肾上腺素的功能</h4>'
z['para-00011'] = tr(B['para-00011'], [
    ('The functions of dopamine and norepinephrine depend entirely on the function of the structures in which they are located.', '多巴胺与去甲肾上腺素的功能完全取决于它们所在结构的功能。'),
    ('Consider the basal ganglia, a collection of nuclei that are responsible for producing normal movement (see ', '以基底神经节为例，它是一组负责产生正常运动的神经核团（参见'),
    ('>Chapter 10 Motor Control<', '>第 10 章 运动控制<'),
    ('aria-label="Go to Chapter 10 Motor Control"', 'aria-label="前往第 10 章 运动控制"'),
    ('The level of the neurotransmitter dopamine in these nuclei is one hundred times higher than in the surrounding brain regions.', '这些核团中多巴胺的含量比周围脑区高一百倍。'),
    ('Therefore, scientists have concluded that dopamine within the basal ganglia is involved in the control of movement.', '因此，科学家推断基底神经节中的多巴胺参与运动控制。'),
    ('Furthermore, if we expose your brain to a drug that impairs the function of dopamine or the neurons that produce and release it, then your ability to move will be impaired.', '此外，若让大脑接触损害多巴胺功能或损害产生、释放多巴胺的神经元的药物，运动能力就会受损。'),
    ('However, it would be incorrect to assume that dopamine is only involved with movement—it is not.', '然而，认为多巴胺只与运动有关是错误的——事实并非如此。'),
    ('You can also find dopamine in the retina of your eye and in your hypothalamus, structures that have nothing to do with movement.', '在视网膜和下丘脑中也能找到多巴胺，而这些结构与运动无关。'),
    ('The nucleus accumbens receives an input of dopamine axonal projections that originate in the midbrain.', '伏隔核接受来自中脑的多巴胺轴突投射。'),
    ('Drugs that enhance the release of dopamine in the nucleus accumbens induce considerable motor stimulation always toward the rewarding stimulus.', '增强伏隔核多巴胺释放的药物会引起显著的运动兴奋，且总是朝向奖赏刺激。'),
    ('Thus, dopamine sometimes has mixed actions that influence movement.', '因此，多巴胺有时对运动具有混合作用。'),
    ('The multiple roles played by dopamine in the brain have contributed to difficulty in developing drugs to treat specific psychological and neurological conditions due to unintended effects on other brain circuits that use the same neurotransmitter.', '多巴胺在脑中承担多重角色，加之药物可能对同样使用该神经递质的其他神经回路产生非预期影响，使得针对特定心理和神经系统疾病开发药物变得困难。'),
])
z['para-00012'] = '<p id="para-00012">与多巴胺类似，去甲肾上腺素也影响多个脑系统的功能。它存在于海马——一个对形成新记忆至关重要的结构——因此去甲肾上腺素会影响记忆的形成。然而，去甲肾上腺素在与记忆形成无关的其他脑区也发挥作用。要点在于：并不存在某种专一、独特的“多巴胺功能”，也不存在完全独立的“去甲肾上腺素功能”。神经递质所在脑区决定了它的功能，而非神经递质本身。这一点适用于所有神经递质。事实上，神经递质在不同脑区表现出复杂多样的作用，我们很少能对其在脑功能中的角色作出单一而普适的陈述。</p>'
z['para-00013'] = '<p id="para-00013">我们对多巴胺和去甲肾上腺素了解甚多，主要是因为已发现许多能改变其功能的药物和营养物质。去甲肾上腺素是觉醒及伴随觉醒增强的行为的主要基础；多巴胺则与运动控制、意识的某些方面、激素释放、视觉图像处理和奖赏体验密切相关。</p>'
z['para-00014'] = tr(B['para-00014'], [
    ('In humans, almost all norepinephrine neurons are located within a region called the locus coeruleus (Latin for “blue area” due to the presence of so many copper ions) that lies in the floor of the 4th ventricle (', '在人类中，几乎所有去甲肾上腺素神经元都位于第四脑室底部一个称为蓝斑的区域（因含大量铜离子而呈蓝色，拉丁语意为“蓝色区域”）（'),
    ('>Figure 3.8<', '>图 3.8<'), ('aria-label="View Figure 3.8"', 'aria-label="查看图 3.8"'),
])
z['Image-3.32'] = fig_caps(B['Image-3.32'], [
    ('Figure 3.8', '图 3.8'), ('Norepinephrine system anatomy', '去甲肾上腺素系统解剖'),
], '人脑示意图，显示去甲肾上腺素投射网络遍布皮层、小脑并向下延伸至脊髓；胞体集中于脑干（蓝斑）。')
z['para-00015'] = '<p id="para-00015">该区域名称的由来与这些神经元将铜富集于色素聚合物神经黑色素中有关。神经黑色素由前体 L-DOPA 合成。虽然铜是合成去甲肾上腺素所必需的，但蓝斑中的铜浓度远超神经递质合成所需。遗憾的是，这种金属的存在使这些神经元易受氧气损伤，导致氧化应激，对其构成特有风险。蓝斑中的去甲肾上腺素神经元投射至全脑，且大多为单侧投射。它们弥散而广泛地投射到几乎全部脑区，使其能够影响觉醒水平及行为的几乎所有方面。</p>'
z['para-00016'] = tr(B['para-00016'], [
    ('Dopamine neurons are more numerous (by about five times) than norepinephrine neurons.', '多巴胺神经元的数量比去甲肾上腺素神经元多（约五倍）。'),
    ('However, they do not project as widely throughout the brain.', '但它们的投射范围不如后者广泛。'),
    ('Instead, these neurons, which originate in the ventral midbrain, send axonal projections forward primarily into basal ganglia and frontal lobes (', '相反，这些起源于中脑腹侧的神经元，其轴突主要向前投射至基底神经节和额叶（'),
    ('>Figure 3.9<', '>图 3.9<'), ('aria-label="View Figure 3.9"', 'aria-label="查看图 3.9"'),
])
z['Image-3.33'] = fig_caps(B['Image-3.33'], [
    ('Figure 3.9', '图 3.9'), ('Dopamine system anatomy', '多巴胺系统解剖'),
], '人脑示意图，显示多巴胺投射网络遍布皮层并向下延伸至脊髓；胞体集中于脑干（黑质与腹侧被盖区）。')
z['para-00017'] = '<p id="para-00017">一条主要的多巴胺通路起源于黑质（因该区域将铁富集于神经黑色素中而呈深色）。神经黑色素中铁的氧化（即你所知的生锈过程）在很大程度上导致多巴胺神经元对氧气脆弱。多巴胺神经元易受氧影响，或许与其在植物中原本作为抗氧化剂的作用有关；在氧化应激下，多巴胺分子可能牺牲自身分子完整性。由于环境中存在多种毒素（主要是杀虫剂），以及线粒体氧化代谢所必需的氧气，这些神经元会随年龄增长逐渐丢失。在当今美国，罹患帕金森病的最大风险是在接触农药的乡村环境中长大（Tanner 等，2011）。</p>'
z['para-00018'] = tr(B['para-00018'], [
    ('Another pair of dopamine pathways originates in a region of the midbrain near the substantia nigra and ascends upward into the brain.', '另两条多巴胺通路起源于黑质附近的中脑区域，并向上投射入脑。'),
    ('One pathway projects to the limbic system, brain regions that are associated with the control of emotion.', '一条通路投射至边缘系统，即与情绪控制相关的脑区。'),
    ('The other dopamine pathway projects to the frontal lobes and may play a critical role in the generation of pleasure and consciousness.', '另一条多巴胺通路投射至额叶，可能在愉悦感与意识的产生中起关键作用。'),
    ('For more than 50 years, scientists have speculated that both too little and too much activity in these pathways underlies the symptoms associated with psychosis (see ', '50 多年来，科学家一直推测这些通路活动过弱或过强都是精神病性症状的基础（参见'),
    ('>Chapter 19 Attention and Executive Function<', '>第 19 章 注意与执行功能<'),
    ('aria-label="Go to Chapter 19 Attention and Executive Function"', 'aria-label="前往第 19 章 注意与执行功能"'),
    ('Currently, though, dysfunction of dopamine neurons is no longer considered the direct cause of psychosis.', '不过目前，多巴胺神经元功能失常已不再被视为精神病的直接病因。'),
    ('Instead, some recent studies suggest that dysfunction of glutamate NMDA receptors also play a role (Dong et al., 2023).', '相反，近期一些研究提示谷氨酸 NMDA 受体功能失常也起作用（Dong 等，2023）。'),
])
z['para-00019'] = '<p id="para-00019">一般而言，在健康人群中，多巴胺与去甲肾上腺素的产生不易受膳食补充剂影响，但会因营养缺乏而受到负面影响。原因是合成 pathway 中的第一个酶——酪氨酸羟化酶——是合成途径的限速步骤。例如，摄入更多酪氨酸并不会促使该酶产生更多多巴胺。</p>'
z['blk-00015'] = '<h3 data-type="title">5-羟色胺</h3>'
z['para-00022'] = '<p id="para-00022">本节将描述 5-羟色胺（常缩写为 5HT）的生命周期与功能。</p>'
z['blk-00017'] = '<h4 data-type="title">合成</h4>'
z['para-00023'] = tr(B['para-00023'], [
    ('The neurotransmitter serotonin is built from a molecule of the amino acid tryptophan.', '神经递质 5-羟色胺由氨基酸色氨酸分子构建而成。'),
    ('Tryptophan is actively transported across the blood-brain barrier (step 1 in ', '色氨酸经主动转运穿过血脑屏障（'),
    ('Tryptophan is utilized by all the cells in the brain to produce proteins for a variety of purposes that have nothing to do with neurotransmission.', '脑内所有细胞都利用色氨酸合成用于多种与神经传递无关用途的蛋白质。'),
    ('Serotonin neurons produce a series of enzymes that convert a small percentage (less than one tenth of one percent) of the tryptophan absorbed by the brain into serotonin.', '5-羟色胺神经元产生一系列酶，将脑吸收的色氨酸中很小一部分（不到千分之一）转化为 5-羟色胺。'),
    ('The process begins inside the cytoplasm of the serotonin neuron with the conversion of tryptophan into 5-hydroxytryptophan by the addition of a hydroxy molecule to the benzene ring via the enzyme tryptophan hydroxylase (step 2 in ', '该过程始于 5-羟色胺神经元细胞质内：在色氨酸羟化酶作用下，色氨酸苯环加一个羟基转化为 5-羟色氨酸（'),
    ('This enzyme is the rate-limiting step in the production of serotonin (Fernstrom, 2013).', '该酶是 5-羟色胺合成的限速步骤（Fernstrom，2013）。'),
    ('Unlike tyrosine hydroxylase, which is close to saturated with tyrosine under normal conditions, tryptophan hydroxylase is only half saturated with tryptophan (Young and Gauthier, 1981).', '与正常条件下几乎被酪氨酸饱和的酪氨酸羟化酶不同，色氨酸羟化酶仅被色氨酸半饱和（Young 与 Gauthier，1981）。'),
    ('Therefore, the entry of additional dietary tryptophan into the brain will lead to the production of more serotonin.', '因此，更多膳食色氨酸进入脑内会促使生成更多 5-羟色胺。'),
    ('Next, also occurring in the cytoplasm, 5-hydroxytryptophan is converted into serotonin by the removal of a carbon dioxide molecule via the enzyme aromatic amino acid decarboxylase, also often called 5-hydroxy-tryptophan decarboxylase (step 3 in ', '随后同样在细胞质中，5-羟色氨酸在芳香族氨基酸脱羧酶（也常称 5-羟色氨酸脱羧酶）作用下脱去一分子二氧化碳，转化为 5-羟色胺（'),
    ('Notice that the production of serotonin involves the same two chemical reactions, the addition of a hydroxy molecule and removal of a carbon dioxide molecule, that were used to produce the neurotransmitters dopamine and norepinephrine.', '注意，5-羟色胺的合成涉及与多巴胺、去甲肾上腺素合成相同的两个化学反应：加羟基与脱羧基。'),
    ('The enzymes involved are also genetically similar to each other and likely evolved from genetic duplication.', '所涉及的酶在基因上也彼此相似，很可能由基因复制演化而来。'),
    ('>Figure 3.10<', '>图 3.10<'), ('aria-label="View Figure 3.10"', 'aria-label="查看图 3.10"'),
])
z['para-00024'] = tr(B['para-00024'], [
    ('Once produced in the cytoplasm, serotonin can either be stored in synaptic vesicles and released a fashion similar to dopamine and norepinephrine, or, despite having a positive charge, can cross cell membranes through a diffusion-like process (step 4 in ', '在细胞质中生成后，5-羟色胺既可储存于突触囊泡并以类似多巴胺、去甲肾上腺素的方式释放，也可虽带正电荷却通过类似扩散的过程穿过细胞膜（'),
    ('Multiple low-affinity, high-capacity, sodium-independent transporters, widely expressed in the brain, allow the carrier-mediated diffusion of serotonin into forebrain neurons.', '脑内广泛表达多种低亲和力、高容量、非钠依赖性转运体，使 5-羟色胺得以经载体介导扩散进入前脑神经元。'),
    ('The amount of serotonin crossing cell membranes through this mechanism under physiological conditions is considerable (Andrews et al., 2022).', '在生理条件下，经此机制穿过细胞膜的 5-羟色胺数量相当可观（Andrews 等，2022）。'),
    ('>Figure 3.10<', '>图 3.10<'), ('aria-label="View Figure 3.10"', 'aria-label="查看图 3.10"'),
])
z['Image-3.08'] = fig_caps(B['Image-3.08'], [
    ('Figure 3.10', '图 3.10'), ('Serotonin synthesis', '5-羟色胺的合成'),
], '上图：突触前末梢及邻近血管示意图，末梢内显示正文所述的酶与分子反应步骤。下图：从 L-色氨酸经 5-羟基-L-色氨酸到 5-羟色胺的化学合成级联，以及 5-羟色胺的降解，标出正文所述步骤。')
z['blk-00019'] = '<h4 data-type="title">受体</h4>'
z['para-00025'] = '<p id="para-00025">5-羟色胺是自然界最古老信号分子之一。香蕉、单细胞草履虫、昆虫和人类都能合成它。最早的原始 5-羟色胺受体与视网膜中的视紫红质蛋白相关，可能早在近十亿年前就已出现，很可能早于乙酰胆碱、多巴胺或去甲肾上腺素的出现。在此后的演化中，5-羟色胺受体分化为一个庞大而多样的蛋白家族，彼此同源性常低于 25%。这段漫长的演化史解释了为何 5-羟色胺在全脑承担多种角色，包括攻击、食欲、性行为、睡眠、情绪和认知功能等行为。</p>'
z['para-00026'] = tr(B['para-00026'], [
    ('There are many different serotonin receptors in the brain and body (', '脑和体内存在多种不同的 5-羟色胺受体（'),
    ('It is difficult to assign a specific function to each receptor; once again, it depends on where the receptor is located, and the nature of the biochemical mechanisms activated by the receptor.', '很难为每种受体指定特定功能； again，这取决于受体的位置以及受体所激活的生化机制的性质。'),
    ('>Table 3.1<', '>表 3.1<'), ('aria-label="View Table 3.1"', 'aria-label="查看表 3.1"'),
])
z['blk-00021'] = tr(B['blk-00021'], [
    ('>Receptor<', '>受体亚型<'), ('>Subtypes<', '>'),
    ('>Signaling<', '>信号转导机制<'), ('>Mechanism<', '>'),
    ('>Distribution<', '>分布<'), ('>Effects<', '>效应<'),
    ('>Raphe nuclei, hippocampus<', '>中缝核、海马<'),
    ('>Regulates sleep, feeding, and anxiety<', '>调节睡眠、进食与焦虑<'),
    ('>Substantia nigra, globus pallidus, basal ganglia<', '>黑质、苍白球、基底神经节<'),
    ('>Neronal inhibition, behavioral changes<', '>神经元抑制、行为改变<'),
    ('>Brain<', '>脑<'), ('>Vasoconstriction<', '>血管收缩<'),
    ('>Cortex, hippocampus<', '>皮层、海马<'), ('>Memory<', '>记忆<'),
    ('>Globus pallidus, putamen<', '>苍白球、壳核<'), ('>Anxiety<', '>焦虑<'),
    ('>Platelets, cerebral cortex<', '>血小板、大脑皮层<'), ('>Cellular excitation, muscle contraction<', '>细胞兴奋、肌肉收缩<'),
    ('>Stomach<', '>胃<'), ('>Appetite<', '>食欲<'),
    ('>Hippocampus, substantia nigra<', '>海马、黑质<'),
    ('>Area postrema, enteric nerves<', '>最后区、肠神经<'), ('>Vomiting<', '>呕吐<'),
    ('>Cortex, smooth muscle<', '>皮层、平滑肌<'), ('>Gut motility<', '>胃肠动力<'),
    ('>Locomotion, sleep<', '>运动、睡眠<'), ('>Cognition, learning<', '>认知、学习<'),
])
z['blk-00023'] = '<h4 data-type="title">5-羟色胺的灭活</h4>'
z['blk-00025'] = '<h4 data-type="title">5-羟色胺的功能</h4>'
z['para-00029'] = '<p id="para-00029">要理解 5-羟色胺在脑中的作用，应先考虑全身。体内 5-羟色胺总量的 90% 存在于肠道神经元中；约 8% 存在于血液中，定位于血小板与肥大细胞内；事实上，5-羟色胺最初是在血清中发现的，并被确定对血管系统具有紧张性（即收缩）作用——因此得名“血清素”。约 2% 存在于松果体，它位于颅骨内但不被视为脑的一部分。其余 0.5% 才存在于脑中。含 5-羟色胺神经元的核团在人类脑中的解剖位置与其他脊椎或无脊椎动物脑大致相同，这提示其用途在演化上的保守性（Berger 与 Gray，2009）。尽管脑中 5-羟色胺神经元相对稀少，改变 5-羟色胺功能的药物仍能深刻改变你体验周围世界的方式。5-羟色胺调节多种活动，包括行为、情绪、记忆和胃肠道稳态。</p>'
z['para-00030'] = tr(B['para-00030'], [
    ('Neurons that produce and release serotonin in the brain are organized into a series of nuclei that lie in a chain along the midline, or seam, of the brainstem; these are called the Raphe nuclei (raphe means “seam” in Latin) (', '脑内产生并释放 5-羟色胺的神经元组成一系列核团，沿脑干中线（或“缝隙”）排成一列，称为中缝核（raphe 在拉丁语中意为“缝”）（'),
    ('>Figure 3.10<', '>图 3.10<'), ('aria-label="View Figure 3.10"', 'aria-label="查看图 3.10"'),
])
z['Image-3.34'] = fig_caps(B['Image-3.34'], [
    ('Figure 3.11', '图 3.11'), ('Serotonin system anatomy', '5-羟色胺系统解剖'),
], '人脑示意图，显示 5-羟色胺投射网络遍布皮层、小脑并向下延伸至脊髓；胞体集中于脑干（中缝核）。')
z['para-00031'] = '<p id="para-00031">这些神经元的轴突投射到脑的每个部位，其中一些轴突与小血管形成突触连接。5-羟色胺控制与其功能相关脑区的血液供应。另一组 5-羟色胺神经元向下投射至脊髓，参与自主神经系统及传入痛觉信号的控制。</p>'
z['para-00032'] = tr(B['para-00032'], [
    ('If you were able to insert a recording device into the major raphe nuclei and “listen” to the activity of your serotonin neurons, you would discover that they have a regular, slow spontaneous level of activity that varies little while you are awake.', '如果你能将记录装置插入主要中缝核，“聆听”5-羟色胺神经元的活动，会发现清醒时它们具有规律、缓慢的自发活动水平，变化很小。'),
    ('When you fall asleep, the activity of these neurons slows.', '入睡后，这些神经元的活动减慢。'),
    ('When you start to dream, these neurons temporarily cease their activity (see ', '开始做梦时，这些神经元会暂时停止活动（参见'),
    ('>Chapter 15 Biological Rhythms and Sleep<', '>第 15 章 生物节律与睡眠<'),
    ('aria-label="Go to Chapter 15 Biological Rhythms and Sleep"', 'aria-label="前往第 15 章 生物节律与睡眠"'),
])
z['blk-00027'] = '<h3 data-type="title">神经肽</h3>'
z['para-00034'] = '<p id="para-00034">神经肽类神经递质可以很小，仅由四五个氨基酸串连而成；也可以很大，含数百个氨基酸折叠成复杂的三维结构。产生并释放这些神经肽的神经元遍布全脑。神经肽也可与乙酰胆碱、多巴胺和 5-羟色胺等经典神经递质一起由同一神经元释放。释放哪一种神经递质取决于神经元的放电频率；放电越快，越易释放神经肽。</p>'
z['blk-00029'] = '<h4 data-type="title">合成</h4>'
z['para-00035'] = tr(B['para-00035'], [
    ('Neuropeptide neurotransmitters are synthesized via a complicated, time consuming (about two to four weeks), and energy-demanding process of reading the DNA code to produce mRNA that can be translated into a long string of amino acids (step 1 in ', '神经肽类神经递质通过复杂、耗时（约两到四周）且耗能的过程合成：读取 DNA 编码产生 mRNA，再翻译成一条长氨基酸链（'),
    ('The process utilizes the rough endoplasmic reticulum and Golgi apparatus where the long string of amino acids, called a pre-pro-peptide at this point, is converted enzymatically into intermediate shorter versions called pro-peptides, until finally being enzymatically converted into an active neuropeptide that is then packaged in synaptic vesicles that are transported down the axon to await release (step 2 in ', '该过程利用粗面内质网和高尔基体；此时称为前原肽的长氨基酸链被酶加工为较短的中间体（原肽），最终被酶转化为有活性的神经肽，再包装进突触囊泡，沿轴突运输以等待释放（'),
    ('>Figure 3.12<', '>图 3.12<'), ('aria-label="View Figure 3.12"', 'aria-label="查看图 3.12"'),
])
z['Image-3.22'] = fig_caps(B['Image-3.22'], [
    ('Figure 3.12', '图 3.12'), ('Synthesis of neuropeptides', '神经肽的合成'),
], '人脑示意图，显示 5-羟色胺投射网络遍布皮层、小脑并向下延伸至脊髓；胞体集中于脑干（中缝核）。')
z['blk-00031'] = '<h4 data-type="title">内啡肽</h4>'
z['para-00037'] = tr(B['para-00037'], [
    ('Endorphins are one of 4 families of endogenous opioids (thus, their name): endorphins, enkephalins, dynorphins, and endomorphins.', '内啡肽是内源性阿片类物质的四个家族之一（故得名）：内啡肽、脑啡肽、强啡肽和内吗啡肽。'),
    ('Three of the most studied are shown in ', '研究最多的三种列于'),
    ('>Table 3.2<', '>表 3.2<'), ('aria-label="View Table 3.2"', 'aria-label="查看表 3.2"'),
])
z['blk-00033'] = tr(B['blk-00033'], [
    ('>Family<', '>家族<'), ('>Precursors<', '>前体<'), ('>Peptides<', '>肽<'), ('>Receptors<', '>受体<'),
    ('>Endorphins<', '>内啡肽<'), ('>Proopiomelanocortin (POMC)<', '>阿片促黑素细胞皮质素原（POMC）<'),
    ('>α-Endorphin<', '>α-内啡肽<'), ('>β-Endorphin<', '>β-内啡肽<'), ('>γ-Endorphin<', '>γ-内啡肽<'),
    ('>μ-Opioid<', '>μ-阿片受体<'), ('>Enkephalins<', '>脑啡肽<'), ('>Proenkephalin (PENK)<', '>脑啡肽原（PENK）<'),
    ('>Met-Enkephalin<', '>甲硫氨酸脑啡肽<'), ('>Leu-Enkephalin<', '>亮氨酸脑啡肽<'),
    ('>Δ-Opioid<', '>δ-阿片受体<'), ('>Dynorphins<', '>强啡肽<'), ('>Prodynorphins (PDYN)<', '>强啡肽原（PDYN）<'),
    ('>Dynorphin A<', '>强啡肽 A<'), ('>Dynorphin B<', '>强啡肽 B<'),
    ('>α-Neoendorphin<', '>α-新内啡肽<'), ('>β-Neoendorphin<', '>β-新内啡肽<'),
    ('>κ-Opioid<', '>κ-阿片受体<'),
])
z['blk-00035'] = '<h4 data-type="title">催产素</h4>'
z['para-00040'] = tr(B['para-00040'], [
    ('Oxytocin is a neuropeptide that is synthesized in magnocellular neurons in the paraventricular and supraoptic nuclei of the hypothalamus.', '催产素是一种在下丘脑室旁核与视上核的大细胞神经元中合成的神经肽。'),
    ('It is synthesized as a large inactive precursor protein and progressively hydrolyzed into smaller fragments and stored in a vesicle.', '它先合成为无活性的大分子前体蛋白，再逐步水解为较小片段并储存于囊泡中。'),
    ('Oxytocin neurons send axons into the posterior pituitary gland as well as throughout the limbic system, olfactory bulb, nucleus accumbens (the brain’s principal pleasure center), brainstem (to regulate pain), and cortex (', '催产素神经元将轴突伸入垂体后叶，并广泛分布于边缘系统、嗅球、伏隔核（脑的主要愉悦中枢）、脑干（调节疼痛）及皮层（'),
    ('Oxytocin receptors are G-protein-linked and are found on the presynaptic and postsynaptic membranes.', '催产素受体为 G 蛋白偶联受体，存在于突触前膜与突触后膜。'),
    ('Oxytocin also acts partially on vasopressin receptors, which complicates understanding its functions.', '催产素也部分作用于血管加压素受体，这使理解其功能更为复杂。'),
    ('It also indirectly modulates neurogenesis (the birth of new neurons) and synaptic plasticity via these receptors.', '它还可经这些受体间接调节神经发生（新神经元的产生）与突触可塑性。'),
    ('>Figure 3.13<', '>图 3.13<'), ('aria-label="View Figure 3.13"', 'aria-label="查看图 3.13"'),
])
z['para-00041'] = tr(B['para-00041'], [
    ('Oxytocin has several behavioral functions.', '催产素具有多种行为功能。'),
    ('In highly social animals, oxytocin, supported by actions of the endocannabinoid system (discussed in ', '在高度群居的动物中，催产素在内源性大麻素系统（参见'),
    ('>3.3 Neurotransmitters Made from Fats<', '>3.3 由脂肪合成的神经递质<'),
    ('aria-label="Go to 3.3 Neurotransmitters Made from Fats"', 'aria-label="前往 3.3 由脂肪合成的神经递质"'),
    ('), intensifies social attachment by conveying the social salience of environmental stimuli.', '）的协同作用下，通过传递环境刺激的社会显著性来增强社会依恋。'),
    ('Elevated levels of oxytocin via intranasal administration have been linked to a range of cognitive and behavioral effects including within-group conformity, trust, affiliation, and cooperation.', '经鼻给药升高催产素水平与一系列认知和行为效应相关，包括群体内从众、信任、亲和与合作。'),
    ('Oxytocin also promotes aggression toward threatening out-group rivals and may underlie aspects of racism (Zhang et al.,2019).', '催产素还会促进对具有威胁性的外群体对手的攻击，并可能构成某些种族主义行为的基础（Zhang 等，2019）。'),
    ('It appears to play a role in stimulating bonding between mother and child.', '它似乎在促进母婴联结中起作用。'),
    ('Other studies have linked exposure to oxytocin with reduced social anxiety.', '其他研究将催产素暴露与社交焦虑降低联系起来。'),
    ('Despite the many popular claims, there is no evidence that oxytocin has an aphrodisiac effect.', '尽管流传着许多说法，并无证据表明催产素具有春药效果。'),
    ('Experiments with human couples sniffing oxytocin have not shown any increased tendency to fall in love.', '让人类伴侣嗅吸催产素的实验并未显示坠入爱河的倾向增加。'),
])
z['Image-3.19'] = fig_caps(B['Image-3.19'], [
    ('Figure 3.13', '图 3.13'), ('Oxytocin networks', '催产素网络'),
], '下丘脑与垂体示意图。显示室旁核（PVN）与视上核（SON）中的神经元向垂体后叶投射，将催产素释放入血流，同时也向皮层与边缘系统投射。左上角缩小图显示这些结构在全脑中的大致位置。步骤：1）PVN 与 SON 的大细胞神经元表达催产素；2）催产素蛋白由胞体运至轴突末梢；3）经垂体后叶轴突末梢释放入血流；4）催产素亦在边缘系统与皮层广泛释放。')
z['blk-00037'] = '<h3 data-type="title">谷氨酸与 GABA</h3>'
z['para-00042'] = tr(B['para-00042'], [
    ('These two amino acids are utilized by more neurons as a neurotransmitter than any other.', '作为神经递质，这两种氨基酸被神经元使用的范围比任何其他物质都广。'),
    ('Glutamate is the principal producer of excitation while GABA (gamma-amino butyric acid) is the principal producer of inhibition.', '谷氨酸是兴奋的主要来源，而 GABA（γ-氨基丁酸）是抑制的主要来源。'),
    ('The lifecycle of glutamate is shown in ', '谷氨酸的生命周期见图'),
    ('The lifecycle of GABA is shown in ', 'GABA 的生命周期见图'),
    ('Because these lifecycles overlap substantially, we will discuss them in tandem.', '由于两者生命周期高度重叠，我们将一并讨论。'),
    ('>Figure 3.14<', '>图 3.14<'), ('>Figure 3.15<', '>图 3.15<'),
    ('aria-label="View Figure 3.14"', 'aria-label="查看图 3.14"'), ('aria-label="View Figure 3.15"', 'aria-label="查看图 3.15"'),
])
z['Image-3.12'] = fig_caps(B['Image-3.12'], [
    ('Figure 3.14', '图 3.14'), ('Glutamate lifecycle', '谷氨酸的生命周期'),
], '突触示意图，显示正文所述谷氨酸生命周期各步骤；图中还画有血管及紧邻突触间隙的星形胶质细胞突起。')
z['Image-3.14'] = fig_caps(B['Image-3.14'], [
    ('Figure 3.15', '图 3.15'), ('GABA lifecycle', 'GABA 的生命周期'),
], '突触示意图，显示正文所述 GABA 生命周期各步骤；图中还画有血管及紧邻突触间隙的星形胶质细胞突起。')
z['blk-00039'] = '<h4 data-type="title">合成</h4>'
z['blk-00041'] = '<h4 data-type="title">受体</h4>'
z['para-00044'] = tr(B['para-00044'], [
    ('Glutamate signaling activates a family of receptors consisting of metabotropic glutamate receptors and ionotropic glutamate receptors (', '谷氨酸信号激活一个受体家族，包括代谢型谷氨酸受体与离子型谷氨酸受体（'),
    ('Three of these receptors are ligand-gated ionotropic channels: ', '其中三种为配体门控离子型通道：'),
    ('NMDA receptors', 'NMDA 受体'), ('AMPA receptors', 'AMPA 受体'), ('kainate receptors', '红藻氨酸受体'),
    ('These glutamate receptors were named after the agonists that activate them: NMDA (N-methyl-d-aspartate), AMPA (α-amino-3-hydroxyl-5-methyl-4-isoxazole-propionate), and kainic acid.', '这些谷氨酸受体以激活它们的激动剂命名：NMDA（N-甲基-D-天冬氨酸）、AMPA（α-氨基-3-羟基-5-甲基-4-异噁唑丙酸）和红藻氨酸。'),
    ('These ionotropic glutamate receptors are nonselective cation channels; they will allow the passage of Na+ and K+, and small amounts of Ca2+.', '这些离子型谷氨酸受体是非选择性阳离子通道，允许 Na⁺、K⁺ 及少量 Ca²⁺ 通过。'),
    ('AMPA, kainate, and NMDA receptor activation always produce excitatory postsynaptic responses.', 'AMPA、红藻氨酸和 NMDA 受体的激活总是产生兴奋性突触后反应。'),
    ('All three of these ionotropic receptors are formed from the association of several protein subunits.', '这三种离子型受体均由多个蛋白亚基组装而成。'),
    ('The metabotropic glutamate receptor, in contrast, is formed from a single protein and functions as a G-protein linked receptor that provides a mechanism for glutamate to modulate cell excitability and synaptic transmission via second messenger signaling pathways.', '相比之下，代谢型谷氨酸受体由单一蛋白构成，作为 G 蛋白偶联受体，通过第二信使信号通路使谷氨酸得以调节细胞兴奋性与突触传递。'),
    ('>Figure 3.16<', '>图 3.16<'), ('aria-label="View Figure 3.16"', 'aria-label="查看图 3.16"'),
])
z['Image-3.28'] = fig_caps(B['Image-3.28'], [
    ('Figure 3.16', '图 3.16'), ('Glutamate receptors', '谷氨酸受体'),
], '三部分示意图：1）细胞膜中的离子型受体结合谷氨酸，让 Na⁺ 进入细胞；2）细胞膜中的离子型受体结合谷氨酸，让 Na⁺ 与 Ca²⁺ 进入细胞；3）细胞膜中的 G 蛋白偶联受体结合谷氨酸，激活 G 蛋白进而打开邻近离子通道；图中显示离子可能流入或流出细胞。')
z['para-00045'] = tr(B['para-00045'], [
    ('GABA receptors are divided into GABA-A and GABA-B (', 'GABA 受体分为 GABA-A 与 GABA-B（'),
    ('Recently a GABA-C receptor was defined.', '近来又确定了 GABA-C 受体。'),
    ('Less is known about its function, but it appears, based on its sequence homology and structure, to have evolved from the nicotinic acetylcholine receptor (see ', '人们对其功能了解较少，但依据序列同源性与结构，它似乎由烟碱型乙酰胆碱受体演化而来（参见'),
    ('>3.3 Neurotransmitters Made from Fats<', '>3.3 由脂肪合成的神经递质<'),
    ('aria-label="Go to 3.3 Neurotransmitters Made from Fats"', 'aria-label="前往 3.3 由脂肪合成的神经递质"'),
    ('GABA-A is a fast-acting ligand-gated ion channel/inotropic receptor.', 'GABA-A 是快速作用的配体门控离子通道（离子型受体）。'),
    ('The binding of GABA opens an ion pore to allow negatively charged chloride ions to move across the cell membrane into the cell, increasing the resting negative potential inside the cell.', 'GABA 结合后打开离子孔，使带负电的氯离子跨膜进入细胞，增强细胞内静息负电位。'),
    ('This is also known as hyperpolarization.', '这也称为超极化。'),
    ('GABA-A receptors are located throughout the central nervous system with a high concentration in the limbic system and cortex.', 'GABA-A 受体分布于整个中枢神经系统，在边缘系统和皮层浓度较高。'),
    ('>Figure 3.17<', '>图 3.17<'), ('aria-label="View Figure 3.17"', 'aria-label="查看图 3.17"'),
])
z['para-00046'] = '<p id="para-00046">GABA-B 受体是 G 蛋白偶联受体，可导致钾通道开放，使正离子顺着浓度梯度外流，从而引起细胞膜超极化。腺苷酸环化酶也被激活，进而阻止钙离子进入；这一作用抑制突触前释放其他神经递质。GABA-B 受体是慢作用的突触抑制受体，存在于皮层与丘脑传出通路中。</p>'
z['Image-3.15'] = fig_caps(B['Image-3.15'], [
    ('Figure 3.17', '图 3.17'), ('GABA receptors', 'GABA 受体'),
], '两部分示意图：1）细胞膜中开放的离子型通道，结合 GABA 后 Cl⁻ 内流；2）细胞膜中的 G 蛋白偶联通道，结合 GABA 后激活的 G 蛋白作用于邻近离子通道，该通道开放使 K⁺ 外流。')
z['blk-00043'] = '<h4 data-type="title">谷氨酸与 GABA 的灭活</h4>'
z['para-00047'] = tr(B['para-00047'], [
    ('After interacting with their respective protein receptors in the synaptic space (Step 5 in both ', '在突触间隙与各自蛋白受体相互作用后（'),
    ('), released glutamate needs to be inactivated quickly, otherwise it may overstimulate the post-synaptic neuron and cause local degeneration.', '），释放的谷氨酸需要迅速灭活，否则可能过度刺激突触后神经元并造成局部变性。'),
    ('Fortunately, there are highly efficient transporters, called excitatory amino acid transporters (EAAT), that remove the glutamate in the synapse into astrocytes.', '所幸存在高效的转运体，称为兴奋性氨基酸转运体（EAAT），可将突触中的谷氨酸转运至星形胶质细胞。'),
    ('Inside astrocytes, glutamate is converted into glutamine before being released into the extracellular space via the sodium-coupled neutral amino acid transporter (SNAT) (Step 6 and 7 in ', '在星形胶质细胞内，谷氨酸转化为谷氨酰胺，再经钠偶联中性氨基酸转运体（SNAT）释放到细胞外间隙（'),
    ('The extracellular glutamine is now available for re-use by glutamate neurons.', '细胞外谷氨酰胺随后可供谷氨酸神经元再利用。'),
    ('>Figure 3.14<', '>图 3.14<'), ('>Figure 3.15<', '>图 3.15<'),
    ('aria-label="View Figure 3.14"', 'aria-label="查看图 3.14"'), ('aria-label="View Figure 3.15"', 'aria-label="查看图 3.15"'),
])
z['blk-00045'] = '<h4 data-type="title">GABA 与谷氨酸的功能</h4>'
z['para-00049'] = '<p id="para-00049">释放 GABA 与谷氨酸的神经元密集分布于全脑。它们倾向于竞争性发挥作用，以维持兴奋与抑制的平衡。由于钾离子持续泄漏，神经元会自发产生动作电位。大脑利用这一倾向，主要通过 GABA 介导的抑制来处理信息。</p>'
z['para-00050'] = tr(B['para-00050'], [
    ('Glutamate neurotransmission is critical for probably the most important physiological process in the brain: learning.', '谷氨酸神经传递对脑中可能最重要的生理过程——学习——至关重要。'),
    ('This process is mediated through a two-step process shown in ', '该过程通过'),
    ('that begins with the glutamate-induced depolarization of the post-synaptic membrane via the activation of the AMPA ionotropic receptors.', '所示的两步过程实现：首先，谷氨酸激活 AMPA 离子型受体，引起突触后膜去极化。'),
    ('At resting membrane potentials, external magnesium (Mg2+) ions enter the NMDAR channel and bind tightly, preventing the influx of any ions.', '在静息膜电位下，细胞外镁离子（Mg²⁺）进入 NMDAR 通道并紧密结合，阻止任何离子内流。'),
    ('Mg2+ ions are present at millimolar concentrations in the external milieu of neurons, while intracellular Mg2+ concentrations are in the micromolar range, resulting in a net inward driving force for Mg2+ ions at negative membrane potentials.', '神经元外环境中 Mg²⁺ 浓度为毫摩尔级，而细胞内为微摩尔级，因此在负膜电位下 Mg²⁺ 存在净向内的驱动力。'),
    ('A depolarization of sufficient amplitude and duration by activation of nearby AMPA receptors is required to dislodge the Mg2+ ions from the channel, thereby allowing the influx of sodium and calcium ions.', '需要邻近 AMPA 受体激活产生足够幅度与持续时间的去极化，才能将 Mg²⁺ 从通道中逐出，从而允许钠离子和钙离子内流。'),
    ('The increase in intracellular calcium ion concentration activates a complex cascade of biochemical changes that ultimately involve the genes of the neuron and that may change how the neuron behaves for the rest of your life.', '细胞内钙离子浓度升高会激活复杂的生化变化级联，最终涉及神经元基因，并可能改变该神经元余生的行为方式。'),
    ('This process underlies the brain’s ability to learn (see ', '这一过程是大脑学习能力的基础（参见'),
    ('>Chapter 18 Learning and Memory<', '>第 18 章 学习与记忆<'),
    ('aria-label="Go to Chapter 18 Learning and Memory"', 'aria-label="前往第 18 章 学习与记忆"'),
    ('>Figure 3.18<', '>图 3.18<'), ('aria-label="View Figure 3.18"', 'aria-label="查看图 3.18"'),
])
z['Image-3.13'] = fig_caps(B['Image-3.13'], [
    ('Figure 3.18', '图 3.18'), ('AMPA and NMDA functional interaction', 'AMPA 与 NMDA 的功能相互作用'),
], '三部分示意图：1）细胞膜中嵌有 AMPA 与 NMDA 两种离子型受体；细胞外 Na⁺ 与 Ca²⁺ 丰富，膜外带正电、膜内带负电；谷氨酸结合两个通道，但仅 AMPA 开放使 Na⁺ 内流，NMDA 离子孔中央有 Mg²⁺。2）NMDA 通道附近膜内变正、膜外变负，Mg²⁺ 正离开 NMDA 离子孔。3）Na⁺ 与 Ca²⁺ 经开放的 NMDA 通道内流。')
z['blk-00047'] = '<h3 data-type="title">组胺</h3>'
z['para-00052'] = tr(B['para-00052'], [
    ('Histamine neurons originate from the tuberomamillary nucleus of the posterior hypothalamus and send projections throughout the brain (', '组胺神经元起源于下丘脑后部的结节乳头体核，投射遍布全脑（'),
    ('>Figure 3.19<', '>图 3.19<'), ('aria-label="View Figure 3.19"', 'aria-label="查看图 3.19"'),
])
z['Image-3.36'] = fig_caps(B['Image-3.36'], [
    ('Figure 3.19', '图 3.19'), ('Histamine system anatomy', '组胺系统解剖'),
], '人脑示意图，显示组胺投射网络遍布皮层；胞体位于下丘脑结节乳头体核。')
z['para-00053'] = '<p id="para-00053">组胺影响觉醒、垂体激素分泌的调控、进食抑制及认知功能。我之所以纳入这一神经递质的讨论，是因为它是众多非处方药的作用靶点，而这些药物常常被滥用。</p>'
z['blk-00049'] = '<h4 data-type="title">合成</h4>'
z['blk-00051'] = '<h4 data-type="title">受体</h4>'
z['para-00055'] = tr(B['para-00055'], [
    ('Histamine binds to G protein-coupled receptors, designated H1 through H4 (step 5 in ', '组胺与标记为 H1 至 H4 的 G 蛋白偶联受体结合（'),
    ('The H1 and H2 receptors produce neuronal depolarization.', 'H1 与 H2 受体引起神经元去极化。'),
    ('The H3 receptor functions as an auto-receptor; it downregulates release of histamine, norepinephrine, acetylcholine, and serotonin (step 6 in ', 'H3 受体作为自身受体发挥作用，下调组胺、去甲肾上腺素、乙酰胆碱和 5-羟色胺的释放（'),
    ('>Figure 3.20<', '>图 3.20<'), ('aria-label="View Figure 3.20"', 'aria-label="查看图 3.20"'),
])
z['Image-3.16'] = fig_caps(B['Image-3.16'], [
    ('Figure 3.20', '图 3.20'), ('Histamine life cycle', '组胺的生命周期'),
], '突触示意图，显示正文所述组胺生命周期各步骤，并画有血管。步骤：1）组氨酸从食物吸收，跨血脑屏障进入神经元；2）组氨酸脱羧酶将组氨酸转化为组胺；3）组胺被转运入囊泡；4）动作电位到达引起突触间隙释放神经递质；5）组胺结合突触后代谢型受体 H1、H2，产生 EPSP；6）组胺结合突触前代谢型 H3 受体，向突触前神经元发出信号以停止递质合成和/或乙酰胆碱、多巴胺、去甲肾上腺素与 5-羟色胺的释放。')
z['blk-00053'] = '<h4 data-type="title">灭活</h4>'
z['blk-00055'] = '<h4 data-type="title">组胺的功能</h4>'


# Direct full Chinese translations for markup-heavy paragraphs
z['para-00003'] = '<p id="para-00003">酪氨酸经主动转运从血液穿过血脑屏障（步骤 1，见图 3.6）。脑内所有细胞都利用酪氨酸完成多种功能，并不仅仅用于合成这些神经递质。多巴胺、去甲肾上腺素和肾上腺素神经元产生一系列酶，将酪氨酸逐步转化为各自对应的神经递质。该过程始于神经元细胞质内：在<span data-type="term" id="term-00002" group-by="t">酪氨酸羟化酶</span>作用下，酪氨酸苯环加上一个羟基转化为 L-DOPA（步骤 2，见图 3.6）。该酶需要铁离子存在才能正常发挥作用。在因膳食铁吸收不足而患严重<span data-type="term" id="term-00003" group-by="a">贫血</span>的人体内，该酶功能不佳。严重贫血常伴随抑郁感与精神疲劳。这些症状为了解这些神经递质在正常脑功能中的作用提供了线索。</p>'
z['para-00004'] = '<p id="para-00004">L-DOPA 在<span data-type="term" id="term-00004" group-by="a">芳香族氨基酸脱羧酶</span>（也称 DOPA 脱羧酶）作用下脱去一分子二氧化碳，转化为多巴胺（步骤 3，见图 3.6）。该酶效率极高，这或许解释了为何脑内 L-DOPA 水平通常很低，以及为何给多巴胺不足的患者（如帕金森病患者）外源性补充 L-DOPA 会使多巴胺产量显著增加。合成后，多巴胺被转运到突触囊泡中储存，直至从轴突末梢释放（步骤 4，见图 3.6）。</p>'
z['para-00005'] = '<p id="para-00005">在去甲肾上腺素和肾上腺素神经元中，多巴胺一旦被转运入囊泡，便可在囊泡酶<span data-type="term" id="term-00005" group-by="d">多巴胺 β-羟化酶</span>作用下转化为去甲肾上腺素（步骤 5，见图 3.6）。除多巴胺 β-羟化酶外，囊泡中还含有<span data-type="term" id="term-00006" group-by="c">铜</span>；铜是多巴胺 β-羟化酶正常发挥功能所必需的。</p>'
z['para-00070'] = '<p id="para-00070">多巴胺与五种不同类型的受体结合，分别标记为 D1–D5。这些受体功能各异，但常有重叠。图 3.7 展示了两种通过 G 蛋白偶联受体起作用的多巴胺受体：一种激活腺苷酸环化酶，另一种则抑制该酶。</p>'
z['para-00023'] = '<p id="para-00023">神经递质 5-羟色胺由氨基酸色氨酸分子构建而成。色氨酸经主动转运穿过血脑屏障（步骤 1，见图 3.10）。脑内所有细胞都利用色氨酸合成用于多种与神经传递无关用途的蛋白质。5-羟色胺神经元产生一系列酶，将脑吸收的色氨酸中很小一部分（不到千分之一）转化为 5-羟色胺。该过程始于 5-羟色胺神经元细胞质内：在色氨酸羟化酶作用下，色氨酸苯环加一个羟基转化为 5-羟色氨酸（步骤 2，见图 3.10）。该酶是 5-羟色胺合成的限速步骤（Fernstrom，2013）。与正常条件下几乎被酪氨酸饱和的酪氨酸羟化酶不同，色氨酸羟化酶仅被色氨酸半饱和（Young 与 Gauthier，1981）。因此，更多膳食色氨酸进入脑内会促使生成更多 5-羟色胺。随后同样在细胞质中，5-羟色氨酸在芳香族氨基酸脱羧酶（也常称 5-羟色氨酸脱羧酶）作用下脱去一分子二氧化碳，转化为 5-羟色胺（步骤 3，见图 3.10）。注意，5-羟色胺的合成涉及与多巴胺、去甲肾上腺素合成相同的两个化学反应：加羟基与脱羧基。所涉及的酶在基因上也彼此相似，很可能由基因复制演化而来。</p>'
z['para-00024'] = '<p id="para-00024">在细胞质中生成后，5-羟色胺既可储存于突触囊泡并以类似多巴胺、去甲肾上腺素的方式释放，也可虽带正电荷却通过类似扩散的过程穿过细胞膜（步骤 4，见图 3.10）。脑内广泛表达多种低亲和力、高容量、非钠依赖性转运体，使 5-羟色胺得以经载体介导扩散进入前脑神经元。在生理条件下，经此机制穿过细胞膜的 5-羟色胺数量相当可观（Andrews 等，2022）。</p>'
z['para-00035'] = '<p id="para-00035">神经肽类神经递质通过复杂、耗时（约两到四周）且耗能的过程合成：读取 DNA 编码产生 mRNA，再翻译成一条长氨基酸链（步骤 1，见图 3.12）。该过程利用粗面内质网和高尔基体；此时称为前原肽的长氨基酸链被酶加工为较短的中间体（原肽），最终被酶转化为有活性的神经肽，再包装进突触囊泡，沿轴突运输以等待释放（步骤 2，见图 3.12）。</p>'
z['para-00044'] = '<p id="para-00044">谷氨酸信号激活一个受体家族，包括代谢型谷氨酸受体与离子型谷氨酸受体（图 3.16）。其中三种为配体门控离子型通道：<span data-type="term" id="term-00026" group-by="N">NMDA 受体</span>、<span data-type="term" id="term-00027" group-by="A">AMPA 受体</span>或<span data-type="term" id="term-00028" group-by="k">红藻氨酸受体</span>。这些谷氨酸受体以激活它们的激动剂命名：NMDA（N-甲基-D-天冬氨酸）、AMPA（α-氨基-3-羟基-5-甲基-4-异噁唑丙酸）和红藻氨酸。这些离子型谷氨酸受体是非选择性阳离子通道，允许 Na⁺、K⁺ 及少量 Ca²⁺ 通过。AMPA、红藻氨酸和 NMDA 受体的激活总是产生兴奋性突触后反应。这三种离子型受体均由多个蛋白亚基组装而成。相比之下，代谢型谷氨酸受体由单一蛋白构成，作为 G 蛋白偶联受体，通过第二信使信号通路使谷氨酸得以调节细胞兴奋性与突触传递。</p>'
z['para-00047'] = '<p id="para-00047">在突触间隙与各自蛋白受体相互作用后（图 3.14 与图 3.15 的步骤 5），释放的谷氨酸需要迅速灭活，否则可能过度刺激突触后神经元并造成局部变性。所幸存在高效的转运体，称为<span data-type="term" id="term-00022" group-by="e">兴奋性氨基酸转运体</span>（EAAT），可将突触中的谷氨酸转运至星形胶质细胞。在星形胶质细胞内，谷氨酸转化为谷氨酰胺，再经钠偶联中性氨基酸转运体（SNAT）释放到细胞外间隙（图 3.14 步骤 6 与 7）。细胞外谷氨酰胺随后可供谷氨酸神经元再利用。</p>'
z['para-00052'] = '<p id="para-00052"><span data-type="term" id="term-00023" group-by="H">组胺</span>神经元起源于下丘脑后部的结节乳头体核，投射遍布全脑（图 3.19）。</p>'
z['para-00050'] = '<p id="para-00050">谷氨酸神经传递对脑中可能最重要的生理过程——学习——至关重要。该过程通过图 3.18 所示的两步过程实现：首先，谷氨酸激活 AMPA 离子型受体，引起突触后膜去极化。在静息膜电位下，细胞外镁离子（Mg²⁺）进入 NMDAR 通道并紧密结合，阻止任何离子内流。神经元外环境中 Mg²⁺ 浓度为毫摩尔级，而细胞内为微摩尔级，因此在负膜电位下 Mg²⁺ 存在净向内的驱动力。需要邻近 AMPA 受体激活产生足够幅度与持续时间的去极化，才能将 Mg²⁺ 从通道中逐出，从而允许钠离子和钙离子内流。细胞内钙离子浓度升高会激活复杂的生化变化级联，最终涉及神经元基因，并可能改变该神经元余生的行为方式。这一过程是大脑学习能力的基础（参见第 18 章 学习与记忆）。</p>'
z['para-00018'] = '<p id="para-00018">另两条多巴胺通路起源于黑质附近的中脑区域，并向上投射入脑。一条通路投射至边缘系统，即与情绪控制相关的脑区。另一条多巴胺通路投射至额叶，可能在愉悦感与意识的产生中起关键作用。50 多年来，科学家一直推测这些通路活动过弱或过强都是精神病性症状的基础（参见<a href="19-introduction" class="autogenerated-content" aria-label="前往第 19 章 注意与执行功能" data-page-slug="19-introduction" data-page-uuid="2e87460b-22e8-4d33-9b7a-83e3ec7c47ff" data-page-fragment="">第 19 章 注意与执行功能</a>）。不过目前，多巴胺神经元功能失常已不再被视为精神病的直接病因。相反，近期一些研究提示谷氨酸 NMDA 受体功能失常也起作用（Dong 等，2023）。</p>'
z['para-00032'] = '<p id="para-00032">如果你能将记录装置插入主要中缝核，“聆听”5-羟色胺神经元的活动，会发现清醒时它们具有规律、缓慢的自发活动水平，变化很小。入睡后，这些神经元的活动减慢。开始做梦时，这些神经元会暂时停止活动（参见<a href="15-introduction" class="autogenerated-content" aria-label="前往第 15 章 生物节律与睡眠" data-page-slug="15-introduction" data-page-uuid="" data-page-fragment="">第 15 章 生物节律与睡眠</a>）。</p>'
z['para-00041'] = '<p id="para-00041">催产素具有多种行为功能。在高度群居的动物中，催产素在内源性大麻素系统（参见<a href="3-3-neurotransmitters-made-from-fats" class="autogenerated-content" aria-label="前往 3.3 由脂肪合成的神经递质" data-page-slug="3-3-neurotransmitters-made-from-fats" data-page-uuid="ef2462f9-e378-41fb-aff3-3ce7134e33d2" data-page-fragment="">3.3 由脂肪合成的神经递质</a>）的协同作用下，通过传递环境刺激的社会显著性来增强社会依恋。经鼻给药升高催产素水平与一系列认知和行为效应相关，包括群体内从众、信任、亲和与合作。催产素还会促进对具有威胁性的外群体对手的攻击，并可能构成某些种族主义行为的基础（Zhang 等，2019）。它似乎在促进母婴联结中起作用。其他研究将催产素暴露与社交焦虑降低联系起来。尽管流传着许多说法，并无证据表明催产素具有春药效果。让人类伴侣嗅吸催产素的实验并未显示坠入爱河的倾向增加。</p>'
z['para-00045'] = '<p id="para-00045">GABA 受体分为 GABA-A 与 GABA-B（图 3.17）。近来又确定了 GABA-C 受体。人们对其功能了解较少，但依据序列同源性与结构，它似乎由烟碱型乙酰胆碱受体演化而来（参见 3.3 由脂肪合成的神经递质）。GABA-A 是快速作用的配体门控离子通道（离子型受体）。GABA 结合后打开离子孔，使带负电的氯离子跨膜进入细胞，增强细胞内静息负电位。这也称为超极化。GABA-A 受体分布于整个中枢神经系统，在边缘系统和皮层浓度较高。</p>'

overrides = {
  'para-00003': [('>Figure 3.6<', '>图 3.6<'), ('（Step 1 of ', '（图 3.6 步骤 1'), ('（Step 2 of ', '（图 3.6 步骤 2')],
  'para-00004': [('>Figure 3.6<', '>图 3.6<'), ('（Step 3 of ', '（图 3.6 步骤 3'), ('（Step 4 of ', '（图 3.6 步骤 4')],
  'para-00005': [('>Figure 3.6<', '>图 3.6<'), ('（Step 5 of ', '（图 3.6 步骤 5')],
  'para-00070': [('>Figure 3.7<', '>图 3.7<')],
  'para-00011': [('>Chapter 10 Motor Control<', '>第 10 章 运动控制<')],
  'para-00018': [('>Chapter 19 Attention and Executive Function<', '>第 19 章 注意与执行功能<')],
  'para-00023': [('>Figure 3.10<', '>图 3.10<'), ('（step 1 in ', '（'), ('（step 2 in ', '（'), ('（step 3 in ', '（')],
  'para-00024': [('>Figure 3.10<', '>图 3.10<'), ('（step 4 in ', '（')],
  'para-00026': [('；同样，', '；这同样')],
  'para-00032': [('>Chapter 15 Biological Rhythms and Sleep<', '>第 15 章 生物节律与睡眠<')],
  'para-00035': [('>Figure 3.12<', '>图 3.12<'), ('（step 1 in ', '（'), ('（step 2 in ', '（')],
  'para-00037': [('>Table 3.2<', '>表 3.2<')],
  'para-00040': [('>Figure 3.13<', '>图 3.13<')],
  'para-00041': [('>3.3 Neurotransmitters Made from Fats<', '>3.3 由脂肪合成的神经递质<')],
  'para-00042': [('>Figure 3.14<', '>图 3.14<'), ('>Figure 3.15<', '>图 3.15<')],
  'para-00044': [('>Figure 3.16<', '>图 3.16<'), ('>NMDA 受体</span>，<span data-type="term" id="term-00027" group-by="A">AMPA 受体</span>, 或 <span data-type="term" id="term-00028" group-by="k">红藻氨酸受体</span>', '>NMDA 受体</span>、<span data-type="term" id="term-00027" group-by="A">AMPA 受体</span>或<span data-type="term" id="term-00028" group-by="k">红藻氨酸受体</span>')],
  'para-00045': [('>Figure 3.17<', '>图 3.17<'), ('>3.3 Neurotransmitters Made from Fats<', '>3.3 由脂肪合成的神经递质<')],
  'para-00047': [('>Figure 3.14<', '>图 3.14<'), ('>Figure 3.15<', '>图 3.15<'), ('（Step 5 in both ', '（'), ('（Step 6 and 7 in ', '（')],
  'para-00050': [('>Figure 3.18<', '>图 3.18<'), ('>Chapter 18 Learning and Memory<', '>第 18 章 学习与记忆<')],
  'para-00052': [('>Figure 3.19<', '>图 3.19<')],
  'para-00055': [('>Figure 3.20<', '>图 3.20<'), ('（step 5 in ', '（'), ('（step 6 in ', '（')],
  'para-00019': [('合成途径中的第一个酶', '合成途径中的第一个酶')],
}
table_map = {
  'blk-00021': [
    ('Receptor<span data-type="newline"><br></span>Subtypes', '受体亚型'), ('Signaling<span data-type="newline"><br></span>Mechanism', '信号转导机制'),
    ('Distribution', '分布'), ('Effects', '效应'),
    ('Raphe nuclei, hippocampus', '中缝核、海马'), ('Regulates sleep, feeding, and anxiety', '调节睡眠、进食与焦虑'),
    ('Substantia nigra, globus pallidus, basal ganglia', '黑质、苍白球、基底神经节'), ('Neronal inhibition, behavioral changes', '神经元抑制、行为改变'),
    ('Brain', '脑'), ('Vasoconstriction', '血管收缩'),
    ('Cortex, hippocampus', '皮层、海马'), ('Memory', '记忆'),
    ('Globus pallidus, putamen', '苍白球、壳核'), ('Anxiety', '焦虑'),
    ('Platelets, cerebral cortex', '血小板、大脑皮层'), ('Cellular excitation, muscle contraction', '细胞兴奋、肌肉收缩'),
    ('Stomach', '胃'), ('Appetite', '食欲'),
    ('Hippocampus, substantia nigra', '海马、黑质'),
    ('Area postrema, enteric nerves', '最后区、肠神经'), ('Vomiting', '呕吐'),
    ('Cortex, smooth muscle', '皮层、平滑肌'), ('Gut motility', '胃肠动力'),
    ('Locomotion, sleep', '运动、睡眠'), ('Cognition, learning', '认知、学习'),
  ],
  'blk-00033': [
    ('Family', '家族'), ('Precursors', '前体'), ('Peptides', '肽'), ('Receptors', '受体'),
    ('Endorphins', '内啡肽'), ('Proopiomelanocortin<span data-type="newline"><br></span>(POMC)', '阿片促黑素细胞皮质素原（POMC）'),
    ('α-Endorphin', 'α-内啡肽'), ('β-Endorphin', 'β-内啡肽'), ('γ-Endorphin', 'γ-内啡肽'),
    ('μ-Opioid', 'μ-阿片受体'), ('Enkephalins', '脑啡肽'), ('Proenkephalin<span data-type="newline"><br></span>(PENK)', '脑啡肽原（PENK）'),
    ('Met-Enkephalin', '甲硫氨酸脑啡肽'), ('Leu-Enkephalin', '亮氨酸脑啡肽'),
    ('Δ-Opioid<span data-type="newline"><br></span> μ-Opioid', 'δ-阿片受体、μ-阿片受体'),
    ('Dynorphins', '强啡肽'), ('Prodynorphins<span data-type="newline"><br></span>(PDYN)', '强啡肽原（PDYN）'),
    ('Dynorphin A', '强啡肽 A'), ('Dynorphin B', '强啡肽 B'),
    ('α-Neoendorphin', 'α-新内啡肽'), ('β-Neoendorphin', 'β-新内啡肽'), ('κ-Opioid', 'κ-阿片受体'),
  ],
}
zz = finish(z, d, overrides, table_map)

for k, ps in {
  'blk-00021': [('Anxiety, vasoconstriction', '焦虑、血管收缩'), ('Na<sup>+</sup>-K<sup>+</sup> ion channel', 'Na⁺-K⁺ 离子通道')],
  'blk-00033': [('β-Endorphin', 'β-内啡肽'), ('γ-Endorphin', 'γ-内啡肽'), ('Leu-Enkephalin', '亮氨酸脑啡肽'), ('Dynorphin B', '强啡肽 B'), ('α-Neoendorphin', 'α-新内啡肽'), ('β-Neoendorphin', 'β-新内啡肽')],
}.items():
    for a, b in ps:
        zz[k] = zz[k].replace(a, b)
save(slug, '3.2 由氨基酸合成的神经递质', zz)
