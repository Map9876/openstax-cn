# -*- coding: utf-8 -*-
from s027_core import load, save, tr, fig_caps, polish, fix_punct

slug = '3-1-general-neurochemistry-principles'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {}
z['title-3-1-general-neurochemistry-principles'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">3.1 神经化学的一般原理</span></h2>'
z['page_05131495-bc65-4ba7-9c31-5f274659afae_titlecreatedbycookbook'] = B['page_05131495-bc65-4ba7-9c31-5f274659afae_titlecreatedbycookbook'].replace('>General Neurochemistry Principles<', '>神经化学的一般原理<')
z['blk-00001'] = '<h3 data-type="title">学习目标</h3>'
z['para-00001'] = '<p id="para-00001">学完本节后，你应能够：</p>'
z['list-00001'] = B['list-00001'].replace('>Explain the basic mechanisms that neurons use to produce and release neurotransmitters<', '>解释神经元产生和释放神经递质的基本机制<').replace('>Describe the ways that neurotransmitters interact with receptors<', '>描述神经递质与受体相互作用的方式<')
z['para-00002'] = '<p id="para-00002">在以下几节中，你将学习脑化学的一般原理。神经元从饮食或自身神经元膜中获取营养物质，以产生支撑行为的<span data-type="term" id="term-00001" group-by="n">神经递质</span>。这些营养物质包括氨基酸、脂肪酸或糖分子，被摄入神经元或胶质细胞后，在酶的作用下生成神经递质，储存于囊泡中，随后在特定的细胞内信号触发下释放。神经元优先释放最近合成的神经递质分子，从而保证神经元之间的通信成功。</p>'
z['blk-00003'] = '<h3 data-type="title">神经元如何产生神经递质？</h3>'
z['para-00003'] = tr(B['para-00003'], [
    ('Neurotransmitters are produced inside neurons.', '神经递质在神经元内部合成。'),
    ('Their production depends upon the neuron obtaining an adequate supply of precursors from the blood.', '其合成依赖于神经元从血液中获得充足的前体物质。'),
    ('This is not as easy as it sounds.', '这并不像听上去那么容易。'),
    ('The production of neurotransmitters requires a variety of amino acids, sugar, fats, vitamins, and minerals.', '神经递质的合成需要多种氨基酸、糖、脂肪、维生素和矿物质。'),
    ('These nutrients float around in the blood after each meal.', '每次进餐后，这些营养物质便漂浮在血液中。'),
    ('Every cell in the body competes with the brain for access to these nutrients.', '全身每个细胞都在与大脑竞争这些营养物质。'),
    ('The brain is at a distinct disadvantage because it sits behind a firewall called the ', '大脑处于明显劣势，因为它位于一道名为'),
    ('<span data-type="term" id="term-00002" group-by="b">blood-brain barrier</span>', '<span data-type="term" id="term-00002" group-by="b">血脑屏障</span>'),
    (' (see ', '）的“防火墙”之后（参见'),
    ('>Chapter 1 Structure and Function of the Nervous System: Cells and Anatomy<', '>第 1 章 神经系统的结构与功能：细胞与解剖<'),
    ('aria-label="Go to Chapter 1 Structure and Function of the Nervous System: Cells and Anatomy"', 'aria-label="前往第 1 章 神经系统的结构与功能：细胞与解剖"'),
    ('However, fortunately, the blood-brain barrier possesses a variety of specialized transporting mechanisms that can actively transfer nutrients into the brain (Step 1 in ', '不过幸好，血脑屏障拥有多种专门的转运机制，能够主动将营养物质送入脑内（'),
    ('>Figure 3.3<', '>图 3.3<'),
    ('aria-label="View Figure 3.3"', 'aria-label="查看图 3.3"'),
    ('Once a nutrient crosses the blood-brain barrier it is usually transported to neurons with the assistance of ', '营养物质一旦穿过血脑屏障，通常在'),
    ('<span data-type="term" id="term-00003" group-by="a">astrocytes</span>.</p>', '<span data-type="term" id="term-00003" group-by="a">星形胶质细胞</span>的协助下被运送到神经元。</p>'),
])
z['Image-3.02'] = fig_caps(B['Image-3.02'], [
    ('Neurotransmitter lifecycle', '神经递质的生命周期'),
], '突触示意图，展示正文所述的神经递质生命周期各步骤；图中还画有血管及紧邻突触间隙的星形胶质细胞突起。')
z['para-00004'] = tr(B['para-00004'], [
    ('After an amino acid, fatty acid or sugar molecule is inside a neuron, it is generally acted upon by synthesizing ', '氨基酸、脂肪酸或糖分子进入神经元后，通常会受到合成'),
    ('<span data-type="term" id="term-00004" group-by="e">enzymes</span>', '<span data-type="term" id="term-00004" group-by="e">酶</span>'),
    (' (Step 2 in ', '的作用（'),
    ('>Figure 3.3<', '>图 3.3<'),
    ('aria-label="View Figure 3.3"', 'aria-label="查看图 3.3"'),
    ('Enzymes are proteins that help build, breakdown or otherwise modify substances in our cells.', '酶是帮助细胞内物质合成、分解或改性的蛋白质。'),
    ('The action of many of these enzymes uses metal ions as co-factors to assist with the conversion process.', '其中许多酶的作用需要金属离子作为辅助因子来协助转化过程。'),
    ('For example, neurons in the substantia nigra contain iron, neurons in the hippocampus contain zinc, neurons in the locus coeruleus contain copper, and neurons in the red nucleus contain cobalt.', '例如，黑质中的神经元含铁，海马中的神经元含锌，蓝斑中的神经元含铜，红核中的神经元含钴。'),
    ('The presence of these metals is critical for normal neurotransmitter metabolism.', '这些金属离子的存在对正常的神经递质代谢至关重要。'),
])
z['blk-00005'] = '<h3 data-type="title">神经递质如何储存与释放？</h3>'
z['para-00006'] = '<p id="para-00006">合成之后，大多数神经递质分子会被主动转运到<span data-type="term" id="term-00014" group-by="s">突触囊泡</span>中（步骤 3，见图 3.3）；这些囊泡是聚集在突触前末梢的极小球体，中心中空，一个典型突触囊泡可储存约 10,000 个神经递质分子，供神经元日后释放。神经元会关注神经递质的“保质期”，优先释放最新合成的分子，也就是说最先释放的是最新鲜的产物，以此保证神经元之间的通信成功。许多神经元能产生两种（很少为三种）不同的神经递质；每种分别储存在不同囊泡中，并彼此独立地释放。</p>'
z['para-00007'] = tr(B['para-00007'], [
    ('The arrival of the action potential at the end of the axon opens a group of voltage-dependent ', '动作电位到达轴突末梢时，会打开一组电压依赖性'),
    ('<span data-type="term" id="term-00015" group-by="c">calcium channels</span>', '<span data-type="term" id="term-00015" group-by="c">钙通道</span>'),
    (' that allows the entry of calcium ions (see ', '，使钙离子得以进入（参见'),
    ('>Chapter 2 Neurophysiology<', '>第 2 章 神经生理学<'),
    ('aria-label="Go to Chapter 2 Neurophysiology"', 'aria-label="前往第 2 章 神经生理学"'),
    ('The elevated intracellular concentration of calcium ions initiates the next step in the communication of one neuron with the next: A synaptic vesicle either merges into its cell wall (both are made of lipids so imagine two soap bubbles coming together), or opens a small pore into the neuronal membrane, and releases the neurotransmitter into the small space between neurons, called a ', '细胞内钙离子浓度升高，启动了神经元之间通信的下一步：突触囊泡要么与细胞膜融合（两者都由脂质构成，可以想象两个肥皂泡碰到一起），要么在神经元膜上打开一个小孔，将神经递质释放到神经元之间的狭小空间，即'),
    ('<span data-type="term" id="term-00016" group-by="s">synaptic cleft</span>', '<span data-type="term" id="term-00016" group-by="s">突触间隙</span>'),
    ('aria-label="View Figure 3.4"', 'aria-label="查看图 3.4"'),
    ('>Figure 3.4<', '>图 3.4<'),
    (' shows the process of vesicle fusion in more detail.', '更详细地展示了囊泡融合的过程。'),
    ('The junction at which two neurons communicate via the release of a neurotransmitter molecule is called a ', '两个神经元通过释放神经递质分子进行通信的连接部位称为'),
    ('<span data-type="term" id="term-00017" group-by="s">synapse</span>', '<span data-type="term" id="term-00017" group-by="s">突触</span>'),
    ('Because the synapse is such a small space, the concentration of neurotransmitter molecules in the synapse following release becomes very high for a brief period.', '由于突触空间极小，释放后突触中神经递质分子的浓度会在短时间内升得很高。'),
])
z['Image-3.03'] = fig_caps(B['Image-3.03'], [
    ('Vesicle fusion', '囊泡融合'),
], '四步示意图：1）充满神经递质的囊泡靠近突触前膜，囊泡与膜上均有停靠蛋白；2）囊泡贴近膜，停靠蛋白相互接触；3）Ca²⁺ 与停靠蛋白相互作用，膜进一步靠近囊泡；4）囊泡与膜融合，神经递质扩散进入突触间隙。')
z['blk-00007'] = '<h3 data-type="title">神经递质的突触后作用</h3>'
z['para-00008'] = tr(B['para-00008'], [
    ('<span data-type="term" id="term-00018" group-by="r">receptor</span>', '<span data-type="term" id="term-00018" group-by="r">受体</span>'),
    ('<span data-type="term" id="term-00019" group-by="I">Ionotropic receptors</span> are transmembrane molecules that can “open” or “close” a channel that would allow smaller particles to travel in and out of the cell.', '<span data-type="term" id="term-00019" group-by="I">离子型受体</span>是跨膜分子，能够“打开”或“关闭”允许较小粒子进出细胞的通道。'),
    ('Once released into the synapse, neurotransmitter molecules briefly interact or bind with a protein, called a ', '神经递质分子释放到突触后，会短暂地与一种称为'),
    (' that is (usually) located on the surface of the neuron on the other side of the synapse (step 5 in ', '的蛋白质相互作用或结合；该受体通常位于突触另一侧神经元表面（步骤 5，见'),
    ('These receptors are divided into two general types: either ionotropic or metabotropic receptors (', '这些受体大体分为两类：离子型受体与代谢型受体（'),
    ('Ionotropic receptors allow different kinds of ions to travel in and out of the cell.', '离子型受体允许不同种类的离子进出细胞。'),
    ('Ionotropic receptors are not opened (or closed) all the time.', '离子型受体并非始终处于开放（或关闭）状态。'),
    ('They are generally closed until another small molecule (called a ligand — in our case, a neurotransmitter) binds to the receptor.', '它们通常保持关闭，直到另一个小分子（称为配体；在这里即神经递质）与受体结合。'),
    ('As soon as the ligand binds to the receptor (step 1 in the left side of ', '配体一旦与受体结合（图 3.5 左侧步骤 1，见'),
    ('), the receptor changes conformation (the protein that makes up the channel changes shape), and, as they do so, they create a small opening that is big enough for ions to travel through (step 2 in the left side of ', '），受体便改变构象（构成通道的蛋白质改变形状），由此形成一个足以让离子通过的小开口（图 3.5 左侧步骤 2，见'),
    ('Therefore, ionotropic receptors are called “ligand-gated transmembrane ion channels”.', '因此，离子型受体被称为“配体门控跨膜离子通道”。'),
    ('The abrupt change in concentration of these ions induces secondary biochemical processes which may have either short-term or long-term consequences on the post-synaptic neuron’s behavior.', '这些离子浓度的骤然变化会诱发次级生化过程，可能对突触后神经元的行为产生短期或长期影响。'),
    ('>Figure 3.3<', '>图 3.3<'), ('>Figure 3.5<', '>图 3.5<'),
    ('aria-label="View Figure 3.3"', 'aria-label="查看图 3.3"'), ('aria-label="View Figure 3.5"', 'aria-label="查看图 3.5"'),
])
z['para-00009'] = tr(B['para-00009'], [
    ('Metabotropic receptors do not have a “channel” that opens or closes.', '代谢型受体没有可开闭的“通道”。'),
    ('Instead, they are linked to another small chemical called a “G-protein.”', '相反，它们与另一种名为“G 蛋白”的小分子化学物质相偶联。'),
    ('As soon as a ligand binds the metabotropic receptor (step 1 in the right side of ', '配体一旦与代谢型受体结合（图 3.5 右侧步骤 1，见'),
    ('), the receptor “activates” the G-protein (it basically changes the G-protein shape).', '），受体便“激活”G 蛋白（本质上是改变 G 蛋白的形状）。'),
    ('Once activated, the G-protein itself goes on and activates another molecule (step 2 in the right side of ', '激活后，G 蛋白继续激活另一个分子（图 3.5 右侧步骤 2，见'),
    ('This new molecule is called a “', '这个新分子称为“'),
    ('A secondary messenger is a chemical whose function is to go and activate other particles.', '第二信使是一种化学物质，其作用是去激活其他粒子。'),
    ('So far, this process is common to all metabotropic receptors.', '到目前为止，这一过程对所有代谢型受体都是共通的。'),
    ('What happens from there on is different for every metabotropic receptor.', '此后发生的过程则因每种代谢型受体而异。'),
    ('In some cases, the secondary messenger travel until it binds to and opens ion channels located somewhere else on the membrane (step 3 in the right side of ', '在某些情况下，第二信使会移动至膜上其他位置的离子通道，与其结合并将其打开（图 3.5 右侧步骤 3，见'),
    ('In some cases, the secondary messenger will go and activate other intermediate molecules inside the cell.', '在另一些情况下，第二信使会去激活细胞内的其他中间分子。'),
    ('The important thing to remember is that metabotropic receptors do not have ion channels, and binding of a ligand may or may not result in the opening of ion channels at different sites on the membrane.', '需要记住的关键是：代谢型受体本身不带离子通道，配体结合可能、也可能不会导致膜上其他位点的离子通道开放。'),
    ('But they will always activate a G-protein that will in turn activate secondary messengers.', '但它们必定会激活 G 蛋白，进而激活第二信使。'),
    ('<span data-type="term" id="term-00021" group-by="G">G-protein coupled receptors</span>', '<span data-type="term" id="term-00021" group-by="G">G 蛋白偶联受体</span>'),
    (' are a large group of evolutionarily related proteins that are very common in the brain and body; over eight hundred human genes are devoted to producing these proteins.', '是一大群在演化上相关的蛋白质，在脑和全身都很常见；人类有八百多个基因专门负责编码这些蛋白质。'),
    ('>Figure 3.5<', '>图 3.5<'), ('aria-label="View Figure 3.5"', 'aria-label="查看图 3.5"'),
])
z['Image-3.31'] = fig_caps(B['Image-3.31'], [
    ('Metabotropic vs ionotropic receptors', '代谢型受体与离子型受体'),
], '左侧：细胞膜中的配体门控离子通道示意图，神经递质与跨膜受体结合，打开受体通道，使离子跨膜流动。右侧：细胞膜中的 G 蛋白偶联受体示意图，神经递质与跨膜受体结合，激活 G 蛋白（效应蛋白）与第二信使，进而打开另一独立的离子通道，离子经该通道流动。')
z['blk-00009'] = '<h3 data-type="title">终止神经递质的作用</h3>'
z['para-00011'] = tr(B['para-00011'], [
    ('After most neurotransmitters are released into the synaptic cleft they need to be inactivated.', '大多数神经递质释放到突触间隙后需要被灭活。'),
    ('The primary mechanism for inactivation is ', '最主要的灭活机制是'),
    ('<span data-type="term" id="term-00022" group-by="r">reuptake</span>', '<span data-type="term" id="term-00022" group-by="r">重摄取</span>'),
    (' (step 7 in ', '（步骤 7，见'),
    ('>Figure 3.3<', '>图 3.3<'),
    ('aria-label="View Figure 3.3"', 'aria-label="查看图 3.3"'),
    ('Reuptake is the reabsorption of a neurotransmitter via a protein transporter located on the (pre-synaptic) membrane of the axon terminal.', '重摄取是指神经递质通过位于轴突末梢（突触前）膜上的蛋白质转运体被重新吸收。'),
    ('Reuptake allows for the recycling of neurotransmitters.', '重摄取使神经递质得以循环利用。'),
    ('Because neurotransmitter molecules are large and hydrophilic, they cannot simply diffuse through the membrane; this is why specific transporter proteins are necessary.', '由于神经递质分子较大且亲水，无法直接扩散穿过细胞膜，因此必须有特异的转运蛋白。'),
])
zz = polish({k: fix_punct(v) for k, v in z.items()}, d)
fixes = {
  'para-00003': [('（血脑屏障）的“防火墙”之后', '）的“防火墙”之后'), ('<span data-type="term" id="term-00003" group-by="a">星形胶质细胞</span>。', '<span data-type="term" id="term-00003" group-by="a">星形胶质细胞</span>的协助下被运送到神经元。')],
  'para-00007': [(' (step 4 ', '（步骤 4，见'), (' (step 3 ', '（步骤 3，见'), ('aria-label="前往 Chapter 2 Neurophysiology"', 'aria-label="前往第 2 章 神经生理学"'), ('</a>).', '</a>）。')],
  'para-00008': [('>受体</span>，的蛋白质', '>受体</span>的蛋白质'), ('>离子型受体</span> are transmembrane molecules that can “open” or “close” a channel that would allow smaller particles to travel in and out of the cell.', '>离子型受体</span>是跨膜分子，能够“打开”或“关闭”允许较小粒子进出细胞的通道。'), ('</a>).', '</a>）。')],
  'para-00009': [('>第二信使</span>.”', '>第二信使</span>”。'), ('</a>).', '</a>）。')],
  'para-00004': [('</a>).', '</a>）。')],
  'para-00006': [('</a>);', '</a>）；')],
  'para-00011': [('</a>).', '</a>）。')],
}
for k, ps in fixes.items():
    for a, b in ps:
        zz[k] = zz[k].replace(a, b)
save(slug, '3.1 神经化学的一般原理', zz)
