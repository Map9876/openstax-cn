# -*- coding: utf-8 -*-
"""18.11 卤素：逐块整段中文重写（保留标签与 MathML）。"""
import json, sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from b52_helpers import tr_fig

slug='18-11-occurrence-preparation-and-properties-of-halogens'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
zh={
 'title-'+slug: '<h2 data-type="document-title"><span class="os-number">18</span> <span class="os-text">18.11 卤素的存在、制备与性质</span></h2>',
 'abstract-1': '<p>学完本节后，你将能够：</p>',
 'abstract-2': '<ul><li>描述卤素的制备、性质与用途</li><li>描述卤素化合物的性质、制备与用途</li></ul>',
 'page_8868d0bc-22c9-4dff-abcd-28ed4c40aae2_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_8868d0bc-22c9-4dff-abcd-28ed4c40aae2_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">18.11</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">卤素的存在、制备与性质</span></h2>',
 'para-00001': '<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001': '<ul id="list-00001"><li>描述卤素的制备、性质与用途</li>\n<li>描述卤素化合物的性质、制备与用途</li></ul>',
}
def setp(bid, *sentences):
    """按英文句号切分原块文本节点，逐句替换为对应中文并保留标签与公式。"""
    en=by[bid]
    parts=re.split(r'(<[^>]+>)', en)
    # 收集所有非空文本节点，按句号拆分
    nodes=[p for p in parts if not p.startswith('<') and p.strip()]
    segs=[]
    for p in nodes:
        for s in re.split(r'(?<=\.)\s+', p.strip()):
            if s.strip(): segs.append(s.strip())
    assert len(segs)==len(sentences), (bid, len(segs), len(sentences), segs[:3])
    it=iter(sentences)
    out=[]
    for p in parts:
        if p.startswith('<') or not p.strip():
            out.append(p)
        else:
            ss=[x.strip() for x in re.split(r'(?<=\.)\s+', p.strip()) if x.strip()]
            repl=' '.join(next(it) for _ in ss)
            out.append(repl)
    zh[bid]=''.join(out)

# 用显式整块替换更稳妥：按英文片段逐句替换（含跨标签的公式片段）
def P(bid, pairs):
    s=by[bid]
    for a,b in pairs:
        if a not in s: raise AssertionError((bid, a[:80], s[:120]))
        s=s.replace(a,b)
    zh[bid]=s

P('fs-idp88544400', [
 ('The elements in group 17 are the halogens.', '第 17 族元素是卤素。'),
 ('These are the elements fluorine, chlorine, bromine, iodine, and astatine.', '包括氟、氯、溴、碘和砹。'),
 ('These elements are too reactive to occur freely in nature, but their compounds are widely distributed.', '这些元素反应性太强，自然界中不以游离态存在，但其化合物分布广泛。'),
 ('Chlorides are the most abundant; although fluorides, bromides, and iodides are less common, they are reasonably available.', '氯化物最丰富；氟化物、溴化物和碘化物虽较少见，但也相当易得。'),
 ('In this section, we will examine the occurrence, preparation, and properties of halogens.', '本节先讨论卤素的存在、制备与性质。'),
 ('Next, we will examine halogen compounds with the representative metals followed by an examination of the interhalogens.', '接着讨论卤素与代表性金属形成的化合物，再介绍卤素互化物。'),
 ('This section will conclude with some applications of halogens.', '最后以卤素的一些应用收尾。'),
])
zh['blk-00001']='<h3 data-type="title">存在与制备</h3>'
P('fs-idm11606784', [
 ('All of the halogens occur in seawater as halide ions.', '所有卤素均以卤离子形式存在于海水中。'),
 ('The concentration of the chloride ion is 0.54 <em data-effect="italics">M</em>; that of the other halides is less than 10<sup>–4</sup> <em data-effect="italics">M</em>.',
  '氯离子浓度为 0.54 <em data-effect="italics">M</em>，其他卤离子低于 10<sup>–4</sup> <em data-effect="italics">M</em>。'),
 ('Fluoride also occurs in minerals such as CaF<sub>2</sub>, Ca(PO<sub>4</sub>)<sub>3</sub>F, and Na<sub>3</sub>AlF<sub>6</sub>.',
  '氟还存在于 CaF<sub>2</sub>、Ca(PO<sub>4</sub>)<sub>3</sub>F 和 Na<sub>3</sub>AlF<sub>6</sub> 等矿物中。'),
 ('Chloride also occurs in the Great Salt Lake and the Dead Sea, and in extensive salt beds that contain NaCl, KCl, or MgCl<sub>2</sub>.',
  '氯也存在于大盐湖、死海以及含 NaCl、KCl 或 MgCl<sub>2</sub> 的广阔盐层中。'),
 ('Part of the chlorine in your body is present as hydrochloric acid, which is a component of stomach acid.',
  '人体中的一部分氯以盐酸形式存在，盐酸是胃酸的组分。'),
 ('Bromine compounds occur in the Dead Sea and underground brines.', '溴化合物存在于死海和地下卤水中。'),
 ('Iodine compounds are found in small quantities in Chile saltpeter, underground brines, and sea kelp.',
  '碘化合物少量存在于智利硝石、地下卤水和海带中。'),
 ('Iodine is essential to the function of the thyroid gland.', '碘对甲状腺功能不可或缺。'),
])
P('fs-idp21138960', [
 ('The best sources of halogens (except iodine) are halide salts.', '卤素（碘除外）的最佳来源是卤化物盐。'),
 ('It is possible to oxidize the halide ions to free diatomic halogen molecules by various methods, depending on the ease of oxidation of the halide ion.',
  '可依卤离子被氧化的难易程度，用多种方法将其氧化为游离的双原子卤素分子。'),
 ('Fluoride is the most difficult to oxidize, whereas iodide is the easiest.', '氟离子最难氧化，碘离子最易氧化。'),
])
P('fs-idm125605584', [
 ('The major method for preparing fluorine is electrolytic oxidation.', '制备氟的主要方法是电解氧化。'),
 ('The most common electrolysis procedure is to use a molten mixture of potassium hydrogen fluoride, KHF<sub>2</sub>, and anhydrous hydrogen fluoride.',
  '最常用的电解法使用氟氢化钾 KHF<sub>2</sub> 与无水氟化氢的熔融混合物。'),
 ('Electrolysis causes HF to decompose, forming fluorine gas at the anode and hydrogen at the cathode.',
  '电解使 HF 分解，在阳极生成氟气，在阴极生成氢气。'),
 ('It is necessary to keep the two gases separated to prevent their explosive recombination to reform hydrogen fluoride.',
  '必须使两种气体隔开，以防爆炸性重新化合生成氟化氢。'),
])
P('fs-idm16552608', [
 ('Most commercial chlorine comes from the electrolysis of the chloride ion in aqueous solutions of sodium chloride; this is the chlor-alkali process discussed previously.',
  '商业氯主要来自氯化钠水溶液中氯离子的电解，即前述氯碱法。'),
 ('Chlorine is also a product of the electrolytic production of metals such as sodium, calcium, and magnesium from their fused chlorides.',
  '电解熔融氯化物制取钠、钙、镁等金属时也副产氯气。'),
 ('It is also possible to prepare chlorine by the chemical oxidation of the chloride ion in acid solution with strong oxidizing agents such as manganese dioxide (MnO<sub>2</sub>) or sodium dichromate (Na<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>).',
  '也可用二氧化锰 MnO<sub>2</sub> 或重铬酸钠 Na<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> 等强氧化剂在酸性溶液中化学氧化氯离子制氯。'),
 ('The reaction with manganese dioxide is:', '与二氧化锰的反应为：'),
])
P('fs-idp30169840', [('The commercial preparation of bromine involves the oxidation of bromide ion by chlorine:', '工业上用氯气氧化溴离子制备溴：')])
P('fs-idm62537296', [
 ('Chlorine is a stronger oxidizing agent than bromine.', '氯是比溴更强的氧化剂。'),
 ('This method is important for the production of essentially all domestic bromine.', '这一方法几乎支撑了全部国产溴的生产。'),
])
P('fs-idp93873520', [
 ('Some iodine comes from the oxidation of iodine chloride, ICl, or iodic acid, HlO<sub>3</sub>.',
  '部分碘来自氧化氯化碘 ICl 或碘酸 HIO<sub>3</sub>。'),
 ('The commercial preparation of iodine utilizes the reduction of sodium iodate, NaIO<sub>3,</sub> an impurity in deposits of Chile saltpeter, with sodium hydrogen sulfite:',
  '工业上用亚硫酸氢钠还原智利硝石矿藏中的杂质碘酸钠 NaIO<sub>3</sub> 制备碘：'),
])
zh['blk-00003']='<h3 data-type="title">卤素的性质</h3>'
P('fs-idm48830656', [
 ('Fluorine is a pale yellow gas, chlorine is a greenish-yellow gas, bromine is a deep reddish-brown liquid, and iodine is a grayish-black crystalline solid.',
  '氟是淡黄色气体，氯是黄绿色气体，溴是深红棕色液体，碘是灰黑色晶体固体。'),
 ('Liquid bromine has a high vapor pressure, and the reddish vapor is readily visible in ',
  '液溴蒸气压高，红棕色蒸气在'),
 ('Figure 18.60', '图 18.60'),
 (' Iodine crystals have a noticeable vapor pressure.', '中清晰可见。碘晶体也有明显的蒸气压。'),
 ('When gently heated, these crystals sublime and form a beautiful deep violet vapor.', '轻轻加热即升华，形成美丽的深紫色蒸气。'),
])
zh['CNX_Chem_18_11_Gases']=tr_fig(by['CNX_Chem_18_11_Gases'],
 '氯是淡黄绿色气体（左），溴蒸气呈深橙色（中），碘蒸气呈紫色（右）。（氟反应性极强，危险，不宜操作。）（来源：Sahar Atwa）',
 '三只密封玻璃瓶：左瓶盛淡黄色气体和无色液体，中瓶盛橙色气体与固体，右瓶盛紫色气体与固体。')
P('fs-idp30544480', [
 ('Bromine is only slightly soluble in water, but it is miscible in all proportions in less polar (or nonpolar) solvents such as chloroform, carbon tetrachloride, and carbon disulfide, forming solutions that vary from yellow to reddish-brown, depending on the concentration.',
  '溴在水中仅微溶，但与氯仿、四氯化碳、二硫化碳等弱极性（或非极性）溶剂以任意比例互溶，依浓度不同形成黄色至红棕色溶液。'),
])
P('fs-idm83258560', [
 ('Iodine is soluble in chloroform, carbon tetrachloride, carbon disulfide, and many hydrocarbons, giving violet solutions of I<sub>2</sub> molecules.',
  '碘溶于氯仿、四氯化碳、二硫化碳及许多烃类，形成 I<sub>2</sub> 分子的紫色溶液。'),
 ('Iodine dissolves only slightly in water, giving brown solutions.', '碘在水中仅微溶，形成棕色溶液。'),
 ('It is quite soluble in aqueous solutions of iodides, with which it forms brown solutions.',
  '碘在碘化物水溶液中溶解度较大，也形成棕色溶液。'),
 ('These brown solutions result because iodine molecules have empty valence <em data-effect="italics">d</em> orbitals and can act as weak Lewis acids towards the iodide ion.',
  '这些棕色溶液源于碘分子具有空的价 <em data-effect="italics">d</em> 轨道，可对碘离子表现为弱路易斯酸。'),
 ('The equation for the reversible reaction of iodine (Lewis acid) with the iodide ion (Lewis base) to form triiodide ion, ',
  '碘（路易斯酸）与碘离子（路易斯碱）可逆反应生成三碘离子 '),
 (' is:', ' 的方程式为：'),
])
P('fs-idm71841200', [
 ('The easier it is to oxidize the halide ion, the more difficult it is for the halogen to act as an oxidizing agent.',
  '卤离子越易被氧化，相应卤素作为氧化剂就越困难。'),
 ('Fluorine generally oxidizes an element to its highest oxidation state, whereas the heavier halogens may not.',
  '氟通常将元素氧化至最高氧化态，而较重的卤素未必如此。'),
 ('For example, when excess fluorine reacts with sulfur, SF<sub>6</sub> forms.', '例如过量氟与硫反应生成 SF<sub>6</sub>。'),
 ('Chlorine gives SCl<sub>2</sub> and bromine, S<sub>2</sub>Br<sub>2</sub>.', '氯生成 SCl<sub>2</sub>，溴生成 S<sub>2</sub>Br<sub>2</sub>。'),
 ('Iodine does not react with sulfur.', '碘不与硫反应。'),
])
P('fs-idm119894736', [
 ('Fluorine is the most powerful oxidizing agent of the known elements.', '氟是已知元素中最强的氧化剂。'),
 ('It spontaneously oxidizes most other elements; therefore, the reverse reaction, the oxidation of fluorides, is very difficult to accomplish.',
  '它能自发氧化大多数其他元素，因此逆反应（氧化氟化物）极难实现。'),
 ('Fluorine reacts directly and forms binary fluorides with all of the elements except the lighter noble gases (He, Ne, and Ar).',
  '除较轻的稀有气体（He、Ne、Ar）外，氟与所有元素直接反应生成二元氟化物。'),
 ('Fluorine is such a strong oxidizing agent that many substances ignite on contact with it.',
  '氟氧化性极强，许多物质接触即着火。'),
 ('Drops of water inflame in fluorine and form O<sub>2</sub>, OF<sub>2</sub>, H<sub>2</sub>O<sub>2</sub>, O<sub>3</sub>, and HF.',
  '水滴在氟中会燃烧，生成 O<sub>2</sub>、OF<sub>2</sub>、H<sub>2</sub>O<sub>2</sub>、O<sub>3</sub> 和 HF。'),
 ('Wood and asbestos ignite and burn in fluorine gas.', '木材和石棉在氟气中着火燃烧。'),
 ('Most hot metals burn vigorously in fluorine.', '大多数热金属在氟中剧烈燃烧。'),
 ('However, it is possible to handle fluorine in copper, iron, or nickel containers because an adherent film of the fluoride salt passivates their surfaces.',
  '不过可用铜、铁或镍容器盛装氟，因为表面形成的致密氟化物膜使其钝化。'),
 ('Fluorine is the only element that reacts directly with the noble gas xenon.', '氟是唯一能与稀有气体氙直接反应的元素。'),
])
P('fs-idm27649840', [
 ('Although it is a strong oxidizing agent, chlorine is less active than fluorine.', '氯虽是强氧化剂，但活性低于氟。'),
 ('Mixing chlorine and hydrogen in the dark makes the reaction between them to be imperceptibly slow.', '在暗处混合氯与氢，反应慢到难以察觉。'),
 ('Exposure of the mixture to light causes the two to react explosively.', '混合物受光照则爆炸反应。'),
 ('Chlorine is also less active towards metals than fluorine, and oxidation reactions usually require higher temperatures.',
  '氯对金属的活性也低于氟，氧化反应通常需要更高温度。'),
 ('Molten sodium ignites in chlorine.', '熔融钠在氯中着火。'),
 ('Chlorine attacks most nonmetals (C, N<sub>2</sub>, and O<sub>2</sub> are notable exceptions), forming covalent molecular compounds.',
  '氯可侵蚀大多数非金属（C、N<sub>2</sub>、O<sub>2</sub> 是明显例外），形成共价分子化合物。'),
 ('Chlorine generally reacts with compounds that contain only carbon and hydrogen (hydrocarbons) by adding to multiple bonds or by substitution.',
  '氯与仅含碳氢的化合物（烃）反应通常通过加成到多重键或取代反应进行。'),
])
P('fs-idp102709104', [('In cold water, chlorine undergoes a disproportionation reaction:', '在冷水中，氯发生歧化反应：')])
P('fs-idp93944416', [
 ('Half the chlorine atoms oxidize to the 1+ oxidation state (hypochlorous acid), and the other half reduce to the 1− oxidation state (chloride ion).',
  '一半氯原子被氧化为 +1 氧化态（次氯酸），另一半被还原为 −1 氧化态（氯离子）。'),
 ('This disproportionation is incomplete, so chlorine water is an equilibrium mixture of chlorine molecules, hypochlorous acid molecules, hydronium ions, and chloride ions.',
  '该歧化不完全，因此氯水是氯分子、次氯酸分子、水合氢离子和氯离子的平衡混合物。'),
 ('When exposed to light, this solution undergoes a photochemical decomposition:', '受光照时，该溶液发生光化学分解：'),
])
P('fs-idm72954880', [
 ('The nonmetal chlorine is more electronegative than any other element except fluorine, oxygen, and nitrogen.',
  '非金属氯的电负性高于除氟、氧、氮外的所有元素。'),
 ('In general, very electronegative elements are good oxidizing agents; therefore, we would expect elemental chlorine to oxidize all of the other elements except for these three (and the nonreactive noble gases).',
  '一般电负性很大的元素都是良好氧化剂，因此预计单质氯能氧化除这三种元素（以及惰性稀有气体）外的所有其他元素。'),
 ('Its oxidizing property, in fact, is responsible for its principal use.', '事实上，其氧化性正是主要用途所在。'),
 ('For example, phosphorus(V) chloride, an important intermediate in the preparation of insecticides and chemical weapons, is manufactured by oxidizing the phosphorus with chlorine:',
  '例如制备杀虫剂和化学武器的重要中间体五氯化磷，即用氯氧化磷制得：'),
])
P('fs-idp74013808', [('A great deal of chlorine is also used to oxidize, and thus to destroy, organic or biological materials in water purification and in bleaching.', '大量氯还用于氧化破坏有机或生物物质，应用于水净化和漂白。')])
P('fs-idp135635584', [('The chemical properties of bromine are similar to those of chlorine, although bromine is the weaker oxidizing agent and its reactivity is less than that of chlorine.', '溴的化学性质与氯相似，但氧化性较弱，反应活性低于氯。')])
P('fs-idm71712560', [
 ('Iodine is the least reactive of the halogens.', '碘是卤素中反应性最弱的。'),
 ('It is the weakest oxidizing agent, and the iodide ion is the most easily oxidized halide ion.',
  '它是最弱的氧化剂，而碘离子是最易被氧化的卤离子。'),
 ('Iodine reacts with metals, but heating is often required.', '碘与金属反应通常需要加热。'),
 ('It does not oxidize other halide ions.', '它不能氧化其他卤离子。'),
])
zh['blk-00005']='<h3 data-type="title">代表性金属的卤化物</h3>'
P('fs-idp13779456', [
 ('Thousands of salts of the representative metals have been prepared.', '已制得数千种代表性金属的盐。'),
 ('The binary halides are an important subclass of salts.', '二元卤化物是盐类中重要的一类。'),
 ('A salt is an ionic compound composed of cations and anions, other than hydroxide or oxide ions.',
  '盐是由阳离子与阴离子（氢氧根或氧离子除外）组成的离子化合物。'),
 ('In general, it is possible to prepare these salts from the metals or from oxides, hydroxides, or carbonates.',
  '一般可由金属或由氧化物、氢氧化物、碳酸盐制备这些盐。'),
 ('We will illustrate the general types of reactions for preparing salts through reactions used to prepare binary halides.',
  '下面以制备二元卤化物的反应说明制备盐的一般反应类型。'),
])
P('fs-idp78956208', [
 ('The binary compounds of a metal with the halogens are the ', '金属与卤素形成的二元化合物称为'),
 ('halides', '卤化物'),
 ('Most binary 卤化物 are ionic.', '多数二元卤化物为离子型。'),
 ('However, mercury, the elements of group 13 with oxidation states of 3+, tin(IV), and lead(IV) form covalent binary 卤化物.',
  '但汞、呈 +3 氧化态的第 13 族元素、锡(IV)和铅(IV)形成共价型二元卤化物。'),
])
P('fs-idm99323744', [
 ('The direct reaction of a metal and a halogen produce the halide of the metal.', '金属与卤素直接反应生成金属卤化物。'),
 ('Examples of these oxidation-reduction reactions include:', '此类氧化还原反应的例子包括：'),
])
P('fs-idm67915760', [
 ('If a metal can exhibit two oxidation states, it may be necessary to control the stoichiometry in order to obtain the halide with the lower oxidation state.',
  '若金属可呈两种氧化态，为得到较低氧化态的卤化物，可能需要控制化学计量比。'),
 ('For example, preparation of tin(II) chloride requires a 1:1 ratio of Sn to Cl<sub>2</sub>, whereas preparation of tin(IV) chloride requires a 1:2 ratio:',
  '例如制备氯化锡(II)需 Sn 与 Cl<sub>2</sub> 为 1:1，而制备氯化锡(IV)需 1:2：'),
])
P('fs-idm69190672', [
 ('The active representative metals—those that are easier to oxidize than hydrogen—react with gaseous hydrogen halides to produce metal halides and hydrogen.',
  '活泼的代表性金属（比氢更易被氧化者）与气态卤化氢反应生成金属卤化物和氢气。'),
 ('The reaction of zinc with hydrogen fluoride is:', '锌与氟化氢的反应为：'),
])
P('fs-idp79545648', [
 ('The active representative metals also react with solutions of hydrogen halides to form hydrogen and solutions of the corresponding halides.',
  '活泼的代表性金属也与氢卤酸溶液反应生成氢气和相应卤化物溶液。'),
 ('Examples of such reactions include:', '此类反应的例子包括：'),
])
P('fs-idm72711872', [
 ('Hydroxides, carbonates, and some oxides react with solutions of the hydrogen halides to form solutions of halide salts.',
  '氢氧化物、碳酸盐及部分氧化物与氢卤酸溶液反应生成卤化物盐溶液。'),
 ('It is possible to prepare additional salts by the reaction of these hydroxides, carbonates, and oxides with aqueous solution of other acids:',
  '这些氢氧化物、碳酸盐和氧化物与其他酸的水溶液反应还可制得其他盐：'),
])
P('fs-idm12706304', [
 ('A few halides and many of the other salts of the representative metals are insoluble.', '少数卤化物及许多其他代表性金属盐不溶。'),
 ('It is possible to prepare these insoluble salts by metathesis reactions that occur when solutions of soluble salts are mixed (see ',
  '混合可溶性盐溶液时发生复分解反应，可制得这些不溶盐（见'),
 ('Figure 18.61', '图 18.61'),
 ('). Metathesis reactions are examined in the chapter on the stoichiometry of chemical reactions.', '）。复分解反应将在化学反应计量学一章中讨论。'),
])
zh['CNX_Chem_18_11_PercipHgI2']=tr_fig(by['CNX_Chem_18_11_PercipHgI2'],
 '混合 KI 与 Hg(NO<sub>3</sub>)<sub>2</sub> 溶液生成固态 HgI<sub>2</sub>。（来源：Sahar Atwa）',
 '图中显示三个带盖瓶子和一个碗：第一瓶盛澄清液体，第二瓶盛约四分之三满的同样澄清液体，第三瓶盛红色或粉红色液体，碗中盛红色或粉红色固体。')
P('fs-idm16247664', [
 ('Several halides occur in large quantities in nature.', '若干卤化物在自然界中大量存在。'),
 ('The ocean and underground brines contain many halides.', '海洋和地下卤水含有多种卤化物。'),
 ('For example, magnesium chloride in the ocean is the source of magnesium ions used in the production of magnesium.',
  '例如海洋中的氯化镁是生产金属镁所需镁离子的来源。'),
 ('Large underground deposits of sodium chloride, like the salt mine shown in ', '大型地下氯化钠矿藏，如'),
 ('Figure 18.62', '图 18.62'),
 (', occur in many parts of the world.', '所示的盐矿，遍布世界许多地区。'),
 (' These deposits serve as the source of sodium and chlorine in almost all other compounds containing these elements.',
  '这些矿藏提供了几乎全部其他含钠、含氯化合物所需的钠和氯。'),
 ('The chlor-alkali process is one example.', '氯碱法即为一例。'),
])
zh['CNX_Chem_18_11_SaltMine']=tr_fig(by['CNX_Chem_18_11_SaltMine'],
 '地下氯化钠矿藏遍布全球，常被开采。图示波兰克沃达瓦盐矿中的一条巷道。（来源：Jarek Zok）',
 '矿井巷道照片。')
zh['blk-00007']='<h3 data-type="title">卤素互化物</h3>'
zh['fs-idm123500464'] = '<p id="fs-idm123500464">由两种或多种不同卤素形成的化合物称为<span data-type="term" id="term-00002" group-by="i">卤素互化物</span>。卤素互化物分子由一个较重的卤素原子以单键与奇数个较轻卤素原子相连构成。IF<sub>3</sub>、IF<sub>5</sub> 和 IF<sub>7</sub> 的结构示于<a href="18-11-occurrence-preparation-and-properties-of-halogens#CNX_Chem_18_11_IF3IF5IF7" class="autogenerated-content" aria-label="查看图 18.63">图 18.63</a>。其他卤素互化物均由相应卤素单质反应生成，其分子式列于<a href="18-11-occurrence-preparation-and-properties-of-halogens#fs-idm73111648" class="autogenerated-content" aria-label="查看表 18.3">表 18.3</a>。</p>'
zh['CNX_Chem_18_11_IF3IF5IF7']=tr_fig(by['CNX_Chem_18_11_IF3IF5IF7'],
 'IF<sub>3</sub> 为 T 形（左），IF<sub>5</sub> 为四方锥形（中），IF<sub>7</sub> 为五角双锥形（右）。',
 '三个球棍模型：左侧标为 IF₃，紫色标“I”的原子连三个绿色“F”原子并带两对孤对电子；中间标为 IF₅，碘原子连五个氟原子并带一对孤对电子；右侧标为 IF₇，碘原子连七个氟原子。')
P('fs-idm127930720', [
 ('Note from ', '由'),
 ('Table 18.3', '表 18.3'),
 (' that fluorine is able to oxidize iodine to its maximum oxidation state, 7+, whereas bromine and chlorine, which are more difficult to oxidize, achieve only the 5+-oxidation state.',
  '可见氟能将碘氧化至最高氧化态 +7，而较难被氧化的溴和氯只能达到 +5 氧化态。'),
 ('A 7+-oxidation state is the limit for the halogens.', '+7 是卤素氧化态的上限。'),
 ('Because smaller halogens are grouped about a larger one, the maximum number of smaller atoms possible increases as the radius of the larger atom increases.',
  '由于较小卤素原子围绕较大卤素原子排布，较大原子半径越大，可容纳的小原子数越多。'),
 ('Many of these compounds are unstable, and most are extremely reactive.', '其中许多化合物不稳定，多数反应性极强。'),
 ('The interhalogens react like their component halides; halogen fluorides, for example, are stronger oxidizing agents than are halogen chlorides.',
  '卤素互化物的反应类似其组分卤化物；例如卤素氟化物的氧化性强于卤素氯化物。'),
])
P('fs-idm19980944', [
 ('The ionic polyhalides of the alkali metals, such as KI<sub>3</sub>, KICl<sub>2</sub>, KICl<sub>4</sub>, CsIBr<sub>2</sub>, and CsBrCl<sub>2</sub>, which contain an anion composed of at least three halogen atoms, are closely related to the interhalogens.',
  '碱金属的离子型多卤化物（如 KI<sub>3</sub>、KICl<sub>2</sub>、KICl<sub>4</sub>、CsIBr<sub>2</sub> 和 CsBrCl<sub>2</sub>）含有至少由三个卤原子组成的阴离子，与卤素互化物密切相关。'),
 ('As seen previously, the formation of the polyhalide anion ', '如前所述，多卤阴离子 '),
 (' is responsible for the solubility of iodine in aqueous solutions containing an iodide ion.', ' 的形成使碘得以溶于含碘离子的水溶液。'),
])
tab=by['fs-idm73111648']
for a,b in [
 ('This table has four columns and seven rows.', '本表有四列七行。'),
 ('The first row is a header row, and it labels each column, ', '第一行为表头，各列标注：'),
 ('“Y X,” “Y X subscript 3,” “Y X subscript 5,” “Y X subscript 7.”', '“YX”“YX₃”“YX₅”“YX₇”。'),
 ('Under the “Y X” column are the following: ', '“YX”列依次为：'),
 ('Under the “Y X subscript 3” column are the following: ', '“YX₃”列依次为：'),
 ('Under the column “Y X subscript 5,” are the following: ', '“YX₅”列依次为：'),
 ('Under the column “Y X subscript 7,” are three blank rows; ', '“YX₇”列前三行为空；'),
 ('; and two blank rows.', '；其余两行为空。'),
 (' and the final row is empty.', '，最后一行为空。'),
 ('; a blank row; ', '；一空行；'),
 ('; and another blank row.', '；另一空行。'),
 ('; and two blank rows.', '；以及两个空行。'),
]:
    tab=tab.replace(a,b)
zh['fs-idm73111648']=tab
zh['blk-00009']='<h3 data-type="title">应用</h3>'
P('fs-idm83294896', [
 ('The fluoride ion and fluorine compounds have many important uses.', '氟离子和氟化合物有许多重要用途。'),
 ('Compounds of carbon, hydrogen, and fluorine are replacing Freons (compounds of carbon, chlorine, and fluorine) as refrigerants.',
  '碳、氢、氟化合物正替代氟利昂（碳、氯、氟化合物）用作制冷剂。'),
 ('Teflon is a polymer composed of –CF<sub>2</sub>CF<sub>2</sub>– units.', '特氟龙是由 –CF<sub>2</sub>CF<sub>2</sub>– 单元组成的聚合物。'),
 ('Fluoride ion is added to water supplies and to some toothpastes as SnF<sub>2</sub> or NaF to fight tooth decay.',
  '氟离子以 SnF<sub>2</sub> 或 NaF 形式加入饮用水和部分牙膏以防治龋齿。'),
 ('Fluoride partially converts teeth from Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>(OH) into Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>F.',
  '氟使牙齿中的 Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>(OH) 部分转化为 Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>F。'),
])
P('fs-idm85520736', [
 ('Chlorine is important to bleach wood pulp and cotton cloth.', '氯对漂白木浆和棉布十分重要。'),
 ('The chlorine reacts with water to form hypochlorous acid, which oxidizes colored substances to colorless ones.',
  '氯与水反应生成次氯酸，将有色物质氧化为无色物质。'),
 ('Large quantities of chlorine are important in chlorinating hydrocarbons (replacing hydrogen with chlorine) to produce compounds such as tetrachloride (CCl<sub>4</sub>), chloroform (CHCl<sub>3</sub>), and ethyl chloride (C<sub>2</sub>H<sub>5</sub>Cl), and in the production of polyvinyl chloride (PVC) and other polymers.',
  '大量氯用于烃的氯化（以氯取代氢），生产四氯化碳 CCl<sub>4</sub>、氯仿 CHCl<sub>3</sub>、氯乙烷 C<sub>2</sub>H<sub>5</sub>Cl 等化合物，以及聚氯乙烯（PVC）等聚合物。'),
 ('Chlorine is also important to kill the bacteria in community water supplies.', '氯还用于杀灭公共供水中的细菌。'),
])
P('fs-idm8160688', [
 ('Bromine is important in the production of certain dyes, and sodium and potassium bromides are used as sedatives.',
  '溴用于生产某些染料，溴化钠和溴化钾用作镇静剂。'),
 ('At one time, light-sensitive silver bromide was a component of photographic film.', '感光溴化银曾是照相胶片的组分。'),
])
ids=[b['id'] for b in d['blocks']]
assert set(ids)==set(zh), (set(ids)-set(zh), set(zh)-set(ids))
save(slug,'卤素的存在、制备与性质',zh)
