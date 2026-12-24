# -*- coding: utf-8 -*-
from s027_core import load, save, fig_caps, finish, audit

slug = '3-3-neurotransmitters-made-from-fats'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {}
z['title-3-3-neurotransmitters-made-from-fats'] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">3.3 由脂肪合成的神经递质</span></h2>'
z['page_ef2462f9-e378-41fb-aff3-3ce7134e33d2_titlecreatedbycookbook'] = B['page_ef2462f9-e378-41fb-aff3-3ce7134e33d2_titlecreatedbycookbook'].replace('>Neurotransmitters Made from Fats<', '>由脂肪合成的神经递质<')
z['blk-00001'] = '<h3 data-type="title">学习目标</h3>'
z['para-00001'] = '<p id="para-00001">学完本节后，你应能够：</p>'
z['list-00001'] = B['list-00001'].replace('>Describe how fat-derived neurotransmitters are produced and inactivated<', '>描述脂源性神经递质如何生成与灭活<').replace('>Define the function of each neurotransmitter discussed<', '>界定所讨论的每种神经递质的功能<')
z['para-00002'] = '<p id="para-00002">脑内含有两大类重要的神经递质，它们是具有生理活性的脂类化合物，称为内源性大麻素或前列腺素。两者利用相关的酶系统完成生成与灭活。第三类神经递质乙酰胆碱则由脂肪分子与乙酸根合成。这三种神经递质共同影响情绪、思维与疼痛体验。本节还将介绍神经类固醇——一类在脑内合成、能迅速调节神经元活性的特殊类固醇。</p>'
z['blk-00003'] = '<h3 data-type="title">内源性大麻素</h3>'
z['para-00003'] = '<p id="para-00003">本节将描述内源性大麻素的生命周期与功能。</p>'
z['blk-00005'] = '<h4 data-type="title">合成</h4>'
z['para-00004'] = '<p id="para-00004">目前研究最多的两种内源性大麻素神经递质（至少有七种）是<span data-type="term" id="term-00001" group-by="a">花生四烯酸乙醇胺（anandamide）</span>与<span data-type="term" id="term-00002" group-by="Symbols">2-AG（2-花生四烯酸甘油）</span>；脑内 2-AG 水平远高于 anandamide（Lu 与 Mackie，2016）。anandamide 与 2-AG 的生成、合成与释放在细胞内独立进行，提示突触后神经元可根据突触前信号类型有差别地动员 2-AG 或 anandamide。两者的合成均始于神经膜的磷脂成分（图 3.21）。首先生成二酰甘油（DAG），随后在二酰甘油脂肪酶（DAGL）作用下酶促转化为 2-AG。另一种膜磷脂转化为 N-花生四烯酰磷脂酰乙醇胺（NAPE），再经磷脂酶 D（PLD）酶促转化为 anandamide。</p>'
z['Image-3.11'] = fig_caps(B['Image-3.11'], [
    ('Figure 3.21', '图 3.21'), ('Synthesis of arachidonic acid and prostaglandins', '花生四烯酸与前列腺素的合成'),
], '化学合成示意图：NAPE 生成 anandamide，DAG 生成 2-AG；两者均经 FAAH 转化为花生四烯酸，再经 COX-1 与 COX-2 酶依次生成前列腺素 G2 与前列腺素 H2。')
z['para-00005'] = '<p id="para-00005">与迄今讨论的其他神经递质不同，这两种内源性大麻素并不储存在突触囊泡中。突触后神经元去极化使 Ca²⁺ 经电压门控通道内流，触发酶促从头生成并释放 anandamide 等内源性大麻素。生成后，它们以相反方向（逆行神经传递）穿过突触，寻找位于突触前一侧的受体（图 3.22）。</p>'
z['Image-3.10'] = fig_caps(B['Image-3.10'], [
    ('Figure 3.22', '图 3.22'), ('Retrograde neurotransmission', '逆行神经传递'),
], '突触示意图：在突触后神经递质结合后，逆行神经递质穿过突触后膜释放，与突触前受体结合。')
z['blk-00007'] = '<h4 data-type="title">受体</h4>'
z['para-00006'] = '<p id="para-00006">两类不同的内源性大麻素受体分布于全脑与全身。anandamide 与 CB1 受体结合最佳，而 2-AG 与 CB2 受体结合最佳（图 3.23）。</p>'
z['Image-3.27'] = fig_caps(B['Image-3.27'], [
    ('Figure 3.23', '图 3.23'), ('Function of endocannabinoid receptors', '内源性大麻素受体的功能'),
], '突触示意图，显示内源性大麻素生命周期步骤：1）神经递质释放激活突触后细胞；2）突触后激活启动 DAGLα 与 PLD，分别由前体 DAG 与 NAPE 合成 2-AG 与 anandamide；3）2-AG 与 anandamide 扩散穿过细胞膜与突触间隙，激活 CB1 受体；4）CB1 激活抑制突触前神经递质释放、Ca²⁺ 内流与 cAMP 生成，并促进 K⁺ 外流。')
z['blk-00009'] = '<h4 data-type="title">内源性大麻素的灭活</h4>'
z['blk-00011'] = '<h4 data-type="title">内源性大麻素的功能</h4>'
z['blk-00013'] = '<h3 data-type="title">前列腺素</h3>'
z['para-00010'] = '<p id="para-00010">本节将描述前列腺素的生命周期与功能。</p>'
z['blk-00015'] = '<h4 data-type="title">合成</h4>'
z['blk-00017'] = '<h4 data-type="title">前列腺素的功能</h4>'
z['blk-00019'] = '<h3 data-type="title">乙酰胆碱</h3>'
z['para-00013'] = '<p id="para-00013">本节将描述乙酰胆碱的生命周期与功能。</p>'
z['blk-00021'] = '<h4 data-type="title">合成</h4>'
z['para-00014'] = '<p id="para-00014"><span data-type="term" id="term-00012" group-by="A">乙酰胆碱</span>（常缩写为 ACh）由一分子乙酸转移到一分子胆碱上合成，而胆碱来自脂肪酸卵磷脂（图 3.24 步骤 1 与 2）。这一转化由胆碱乙酰转移酶催化（Picciotto 等，2012）。乙酰基来自糖分子（通常是葡萄糖），最初在线粒体内经过修饰。脑需要糖（通常以葡萄糖形式）才能正常运作。糖进入脑内后，只有极小部分膳食糖用于合成乙酰胆碱。脑通常拥有恒定而充足的胆碱供应。胆碱很容易从饮食中获得，例如鸡蛋和烘焙食品。尽管如此，许多保健品商店仍向轻信的顾客出售胆碱粉，声称多摄入胆碱能让大脑制造更多乙酰胆碱。鉴于乙酰胆碱在学习与记忆中的重要作用，这听起来很有吸引力。遗憾的是，它毫无事实依据。对成年人而言，大脑只对膳食胆碱缺乏作出反应，而不会因过量而增加合成。无论从饮食还是肝脏储存中，脑都有现成的胆碱来源，事实上即使在阿尔茨海默病患者中也从未出现胆碱缺乏。因此，额外摄入胆碱并不会促使大脑制造更多乙酰胆碱，只会导致你呼出一种带腐鱼味的气态副产物。胆碱补充剂非但不能提升认知能力，反而只会造成严重的口臭。</p>'
z['para-00015'] = '<p id="para-00015">乙酰胆碱生成后，被转运入突触囊泡（图 3.24 步骤 3）。响应动作电位，含乙酰胆碱的囊泡与轴突末梢突触前膜融合（图 3.24 步骤 4）。每个囊泡向突触释放约 10,000 个乙酰胆碱分子。其中一部分会与邻近神经元表面的蛋白受体结合（图 3.24 步骤 5）。最终，它们全部被某种酶灭活。</p>'
z['Image-3.05'] = fig_caps(B['Image-3.05'], [
    ('Figure 3.24', '图 3.24'), ('Acetylcholine lifecycle', '乙酰胆碱的生命周期'),
], '突触示意图，显示正文所述乙酰胆碱生命周期各步骤，并画有血管。步骤 6（正文未述）为 ACh 自身受体向突触前神经元发出信号，关闭 ACh 的合成与释放。')
z['blk-00023'] = '<h4 data-type="title">乙酰胆碱的灭活</h4>'
z['blk-00025'] = '<h4 data-type="title">受体</h4>'
z['para-00017'] = '<p id="para-00017">释放到突触后，神经递质乙酰胆碱可作用于两种截然不同的蛋白受体；与大多数受体一样，它们以最初用于研究它们的化合物命名——在这里即毒蕈碱与烟碱（图 3.25）。</p>'
z['Image-3.24'] = fig_caps(B['Image-3.24'], [
    ('Figure 3.25', '图 3.25'), ('ACh channels', '乙酰胆碱通道'),
], '两部分示意图：1）细胞膜中嵌有离子型受体，ACh 与关闭的受体结合使其开放，Na⁺ 经开放受体流入细胞；2）细胞膜中的 G 蛋白偶联受体结合 ACh，激活的 G 蛋白打开邻近离子通道，离子流入或流出细胞。')
z['blk-00027'] = '<h4 data-type="title">乙酰胆碱的功能</h4>'
z['para-00019'] = '<p id="para-00019">人脑内存在众多乙酰胆碱通路，影响皮层、海马及许多其他皮层下区域的功能（图 3.26）。</p>'
z['Image-3.37'] = fig_caps(B['Image-3.37'], [
    ('Figure 3.26', '图 3.26'), ('Acetylcholine system anatomy', '乙酰胆碱系统解剖'),
], '人脑示意图，显示乙酰胆碱投射网络遍布皮层；胞体集中于基底前脑。')
z['blk-00029'] = '<h3 data-type="title">神经科学史：奥托·勒维与神经科学的梦想</h3>'
z['blk-00031'] = '<h3 data-type="title">神经类固醇</h3>'

zz = finish(z, d)
zz['Image-3.10'] = zz['Image-3.10'].replace('>Retrograde neurotransmitters are not packaged in vesicles. Instead, they are released by the postsynaptic cell and signal on receptors on the presynaptic cell.<', '>逆行神经递质不包装在囊泡中；相反，它们由突触后细胞释放，作用于突触前细胞上的受体。<')
for k, v in zz.items():
    v = v.replace('>Figure 3.21<', '>图 3.21<').replace('>Figure 3.22<', '>图 3.22<').replace('>Figure 3.23<', '>图 3.23<')
    v = v.replace('>Figure 3.24<', '>图 3.24<').replace('>Figure 3.25<', '>图 3.25<').replace('>Figure 3.26<', '>图 3.26<')
    zz[k] = v
save(slug, '3.3 由脂肪合成的神经递质', zz)
