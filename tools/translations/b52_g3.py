# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from b52_helpers import tr, tr_fig, common

slug = '18-5-occurrence-preparation-and-compounds-of-hydrogen'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = common(slug, '18.5', '氢的存在、制备与化合物', '描述氢的性质、制备与化合物', '04b97d13-490d-4732-8eb9-221fe8062387')
zh['fs-idp110031408'] = tr(by['fs-idp110031408'], [
 ('Hydrogen is the most abundant element in the universe.', '氢是宇宙中含量最丰富的元素。'),
 ('The sun and other stars are composed largely of hydrogen.', '太阳及其他恒星主要由氢组成。'),
 ('Astronomers estimate that 90% of the atoms in the universe are hydrogen atoms.', '天文学家估计，宇宙中 90% 的原子是氢原子。'),
 ('Hydrogen is a component of more compounds than any other element.', '氢参与构成的化合物比任何其他元素都多。'),
 ('Water is the most abundant compound of hydrogen found on earth.', '水是地球上最常见的含氢化合物。'),
 ('Hydrogen is an important part of petroleum, many minerals, cellulose and starch, sugar, fats, oils, alcohols, acids, and thousands of other substances.', '氢也是石油、许多矿物、纤维素与淀粉、糖、脂类、油类、醇、酸以及数千种其他物质的重要组成部分。'),
])
zh['fs-idp106673632'] = tr(by['fs-idp106673632'], [
 ('At ordinary temperatures, hydrogen is a colorless, odorless, tasteless, and nonpoisonous gas consisting of the diatomic molecule H<sub>2</sub>.', '通常温度下，氢是由双原子分子 H<sub>2</sub> 组成的无色、无味、无臭、无毒气体。'),
 ('Hydrogen is composed of three isotopes, and unlike other elements, these isotopes have different names and chemical symbols: protium, <sup>1</sup>H, deuterium, <sup>2</sup>H (or “D”), and tritium <sup>3</sup>H (or “T”).', '氢有三种同位素，与其他元素不同的是，它们各有专名和化学符号：氕 <sup>1</sup>H、氘 <sup>2</sup>H（或“D”）和氚 <sup>3</sup>H（或“T”）。'),
 ('In a naturally occurring sample of hydrogen, there is one atom of deuterium for every 7000 H atoms and one atom of radioactive tritium for every 10<sup>18</sup> H atoms.', '在天然氢样品中，每 7000 个氢原子对应 1 个氘原子，每 10<sup>18</sup> 个氢原子对应 1 个放射性氚原子。'),
 ('The chemical properties of the different isotopes are very similar because they have identical electron structures, but they differ in some physical properties because of their differing atomic masses.', '不同同位素的化学性质非常相似，因为电子结构相同；但由于原子质量不同，某些物理性质存在差异。'),
 ('Elemental deuterium and tritium have lower vapor pressure than ordinary hydrogen.', '单质氘和氚的蒸气压低于普通氢。'),
 ('Consequently, when liquid hydrogen evaporates, the heavier isotopes are concentrated in the last portions to evaporate.', '因此液氢蒸发时，较重的同位素富集于最后蒸发的部分。'),
 ('Electrolysis of heavy water, D<sub>2</sub>O, yields deuterium.', '电解重水 D<sub>2</sub>O 可得氘。'),
 ('Most tritium originates from nuclear reactions.', '大部分氚来自核反应。'),
])
zh['blk-00001'] = '<h3 data-type="title">氢的制备</h3>'
zh['fs-idp109982400'] = tr(by['fs-idp109982400'], [
 ('Elemental hydrogen must be prepared from compounds by breaking chemical bonds.', '单质氢必须通过断裂化学键由化合物制得。'),
 ('The most common methods of preparing hydrogen follow.', '最常见的制氢方法如下。'),
])
zh['blk-00003'] = '<h4 data-type="title">由水蒸气与碳或烃制备</h4>'
zh['fs-idp53034112'] = tr(by['fs-idp53034112'], [
 ('Water is the cheapest and most abundant source of hydrogen.', '水是最廉价、最丰富的氢源。'),
 ('Passing steam over coke (an impure form of elemental carbon) at 1000 °C produces a mixture of carbon monoxide and hydrogen known as water gas:', '在 1000 °C 下使水蒸气通过焦炭（不纯的单质碳），得到一氧化碳与氢的混合物，称为水煤气：'),
])
zh['fs-idp58801168'] = tr(by['fs-idp58801168'], [
 ('Water gas is as an industrial fuel.', '水煤气可用作工业燃料。'),
 ('It is possible to produce additional hydrogen by mixing the water gas with steam in the presence of a catalyst to convert the CO to CO<sub>2</sub>.', '在催化剂存在下将水煤气与水蒸气混合，使 CO 转化为 CO<sub>2</sub>，可制得更多氢气。'),
 ('This reaction is the water gas shift reaction.', '该反应称为水煤气变换反应。'),
])
zh['fs-idp148628304'] = tr(by['fs-idp148628304'], [
 ('It is also possible to prepare a mixture of hydrogen and carbon monoxide by passing hydrocarbons from natural gas or petroleum and steam over a nickel-based catalyst.', '也可使天然气或石油中的烃与水蒸气通过镍基催化剂，制得氢与一氧化碳的混合气。'),
 ('Propane is an example of a hydrocarbon reactant:', '丙烷是烃类反应物的一个例子：'),
])
zh['blk-00005'] = '<h4 data-type="title">电解法</h4>'
zh['fs-idp79258016'] = tr(by['fs-idp79258016'], [
 ('Hydrogen forms when direct current electricity passes through water containing an electrolyte such as H<sub>2</sub>SO<sub>4</sub>, as illustrated in ', '直流电通过含 H<sub>2</sub>SO<sub>4</sub> 等电解质的水时生成氢，示于'),
 ('Figure 18.26', '图 18.26'),
 ('Bubbles of hydrogen form at the cathode, and oxygen evolves at the anode.', '阴极产生氢气泡，阳极析出氧气。'),
 ('The net reaction is:', '总反应为：'),
])
zh['CNX_Chem_18_05_Electrolys'] = tr_fig(by['CNX_Chem_18_05_Electrolys'],
 '电解水生成氢与氧。由于氢原子数是氧原子数的两倍，且两种元素均形成双原子分子，阴极产生的氢气体积是阳极产生氧气体积的两倍。',
 '示意图：一个烧杯盛有液体，其中浸有标出正负极的电池和两支试管。液体由向右箭头连到“水，2 H₂O(l)”的分子图（一个红原子与两个白原子组成的两个分子）；负极上方试管由箭头连到“氢，2 H₂(g)”的两对白原子；正极上方试管由箭头连到“氧，O₂(g)”的一对红原子。')
zh['blk-00007'] = '<h4 data-type="title">金属与酸的反应</h4>'
zh['fs-idp119542896'] = tr(by['fs-idp119542896'], [
 ('This is the most convenient laboratory method of producing hydrogen.', '这是实验室制取氢最简便的方法。'),
 ('Metals with lower reduction potentials reduce the hydrogen ion in dilute acids to produce hydrogen gas and metal salts.', '还原电位较低的金属可还原稀酸中的氢离子，生成氢气和金属盐。'),
 ('For example, as shown in ', '例如，如'),
 ('Figure 18.27', '图 18.27'),
 (', iron in dilute hydrochloric acid produces hydrogen gas and iron(II) chloride:', '所示，铁与稀盐酸反应生成氢气和氯化铁(II)：'),
])
zh['CNX_Chem_18_05_IronHCl'] = tr_fig(by['CNX_Chem_18_05_IronHCl'],
 '铁与酸反应生成氢。图示铁与盐酸的反应。（来源：Mark Ott）',
 '照片：烧杯中盛澄清无色液体，标为“HCl(aq)”；旁边是一只表面皿，上方滴管正向冒泡的液体中滴入液体，冒泡液体放出白色气体。')
zh['blk-00009'] = '<h4 data-type="title">离子型金属氢化物与水的反应</h4>'
zh['fs-idp172230192'] = tr(by['fs-idp172230192'], [
 ('It is possible to produce hydrogen from the reaction of hydrides of the active metals, which contain the very strongly basic H<sup>−</sup> anion, with water:', '活泼金属的氢化物含有强碱性 H<sup>−</sup> 阴离子，与水反应可制得氢气：'),
])
zh['blk-00011'] = '<h3 data-type="title">反应</h3>'
zh['fs-idp99527488'] = tr(by['fs-idp99527488'], [
 ('Under normal conditions, hydrogen is relatively inactive chemically, but when heated, it enters into many chemical reactions.', '通常条件下氢在化学上较不活泼，但加热时可参与许多化学反应。'),
])
zh['fs-idp151776640'] = tr(by['fs-idp151776640'], [
 ('Two thirds of the world’s hydrogen production is devoted to the manufacture of ammonia, which is a fertilizer and used in the manufacture of nitric acid.', '全球约三分之二的氢产量用于制造氨；氨既是肥料，也是制造硝酸的原料。'),
 ('Large quantities of hydrogen are also important in the process of ', '大量氢气在'),
 ('hydrogenation', '氢化'),
 (', discussed in the chapter on organic chemistry.', '过程中也很重要，该过程将在有机化学一章中讨论。'),
])
zh['fs-idp268499792'] = tr(by['fs-idp268499792'], [
 ('It is possible to use hydrogen as a nonpolluting fuel.', '氢可用作无污染燃料。'),
 ('The reaction of hydrogen with oxygen is a very exothermic reaction, releasing 286 kJ of energy per mole of water formed.', '氢与氧的反应强烈放热，每生成 1 mol 水释放 286 kJ 能量。'),
 ('Hydrogen burns without explosion under controlled conditions.', '在受控条件下氢可平稳燃烧而不爆炸。'),
 ('The oxygen-hydrogen torch, because of the high heat of combustion of hydrogen, can achieve temperatures up to 2800 °C.', '由于氢的燃烧热很高，氢氧焰温度可达 2800 °C。'),
 ('The hot flame of this torch is useful in cutting thick sheets of many metals.', '该火焰的高温可用于切割多种厚金属板。'),
 ('Liquid hydrogen is also an important rocket fuel (', '液氢也是重要的火箭燃料（'),
 ('Figure 18.28', '图 18.28'),
 (').', '）。'),
])
zh['CNX_Chem_18_05_LiqHliqO'] = tr_fig(by['CNX_Chem_18_05_LiqHliqO'],
 '在 2011 年机队退役前，航天飞机的三台主发动机使用液氢和液氧。大贮箱内的两个隔舱在发射前分别贮存这两种液体。（来源：“reynermedia”/Flickr）',
 '一枚正在升空的火箭。')
zh['fs-idp30011296'] = tr(by['fs-idp30011296'], [
 ('An uncombined hydrogen atom consists of a nucleus and one valence electron in the 1<em data-effect="italics">s</em> orbital.', '孤立的氢原子由一个原子核和处于 1<em data-effect="italics">s</em> 轨道的一个价电子组成。'),
 ('The <em data-effect="italics">n</em> = 1 valence shell has a capacity for two electrons, and hydrogen can rightfully occupy two locations in the periodic table.', '<em data-effect="italics">n</em> = 1 价层可容纳两个电子，因此氢在周期表中有理由占据两个位置。'),
 ('It is possible to consider hydrogen a group 1 element because hydrogen can lose an electron to form the cation, H<sup>+</sup>.', '氢可失去一个电子形成阳离子 H<sup>+</sup>，故可将其视为第 1 族元素。'),
 ('It is also possible to consider hydrogen to be a group 17 element because it needs only one electron to fill its valence orbital to form a hydride ion, H<sup>−</sup>, or it can share an electron to form a single, covalent bond.', '氢只需再得一个电子即可填满价轨道形成氢负离子 H<sup>−</sup>，或共用电子形成单共价键，故也可将其视为第 17 族元素。'),
 ('In reality, hydrogen is a unique element that almost deserves its own location in the periodic table.', '实际上氢是独一无二的元素，几乎应在周期表中独占一个位置。'),
])
zh['blk-00013'] = '<h4 data-type="title">与单质反应</h4>'
zh['fs-idp90253696'] = tr(by['fs-idp90253696'], [
 ('When heated, hydrogen reacts with the metals of group 1 and with Ca, Sr, and Ba (the more active metals in group 2).', '加热时，氢与第 1 族金属以及第 2 族中较活泼的 Ca、Sr、Ba 反应。'),
 ('The compounds formed are crystalline, ionic hydrides that contain the hydride anion, H<sup>−</sup>, a strong reducing agent and a strong base, which reacts vigorously with water and other acids to form hydrogen gas.', '生成的化合物是含氢负离子 H<sup>−</sup> 的晶态离子型氢化物；H<sup>−</sup> 是强还原剂和强碱，与水及其他酸剧烈反应生成氢气。'),
])
zh['fs-idp263935152'] = tr(by['fs-idp263935152'], [
 ('The reactions of hydrogen with nonmetals generally produce <em data-effect="italics">acidic</em> hydrogen compounds with hydrogen in the 1+ oxidation state.', '氢与非金属反应通常生成<em data-effect="italics">酸性</em>氢化物，其中氢呈 +1 氧化态。'),
 ('The reactions become more exothermic and vigorous as the electronegativity of the nonmetal increases.', '随着非金属电负性增大，反应放热更多、更剧烈。'),
 ('Hydrogen reacts with nitrogen and sulfur only when heated, but it reacts explosively with fluorine (forming HF) and, under some conditions, with chlorine (forming HCl).', '氢只在加热时与氮、硫反应，但与氟反应会爆炸（生成 HF），在某些条件下与氯反应（生成 HCl）也会爆炸。'),
 ('A mixture of hydrogen and oxygen explodes if ignited.', '氢氧混合气一经点燃即爆炸。'),
 ('Because of the explosive nature of the reaction, it is necessary to exercise caution when handling hydrogen (or any other combustible gas) to avoid the formation of an explosive mixture in a confined space.', '鉴于反应的爆炸性，操作氢（或任何其他可燃气体）时必须谨慎，避免在密闭空间形成爆炸性混合物。'),
 ('Although most hydrides of the nonmetals are acidic, ammonia and phosphine (PH<sub>3</sub>) are very, very weak acids and generally function as bases.', '尽管大多数非金属氢化物呈酸性，氨和膦（PH<sub>3</sub>）却是极弱的酸，通常表现为碱。'),
 ('There is a summary of these reactions of hydrogen with the elements in ', '氢与各单质反应的总结见'),
 ('Table 18.1', '表 18.1'),
 ('.', '。'),
])
zh['fs-idp87200896'] = tr(by['fs-idp87200896'], [
 ('This table has two columns and seven rows.', '本表有两列七行。'),
 ('The first row is a header row and it labels each column, “General Equation” and “Comments.”', '第一行为表头，标注“通式”和“说明”。'),
 ('Under the “General Equation” column are the following equations: ', '“通式”列列出以下方程式：'),
 ('Under the “Comments” column are the following: ', '“说明”列列出以下内容：'),
 ('“ionic hydrides with group 1 and C a, S r, and B a,” nothing, “requires high pressure and temperature; low yield,” “exothermic and potentially explosive,” “requires heating; low yield,” and “X equals F, C l, B r, and I; explosive with F subscript 2; low yield with I subscript 2.”', '“与第 1 族及 Ca、Sr、Ba 形成离子型氢化物”、空白、“需高温高压；产率低”、“放热且可能爆炸”、“需加热；产率低”、“X = F、Cl、Br、I；与 F₂ 反应 explosive；与 I₂ 反应产率低”。'),
 ('General Equation', '通式'),
 ('Comments', '说明'),
 ('ionic hydrides with group 1 and Ca, Sr, and Ba', '与第 1 族及 Ca、Sr、Ba 形成离子型氢化物'),
 ('requires high pressure and temperature; low yield', '需高温高压；产率低'),
 ('exothermic and potentially explosive', '放热且可能爆炸'),
 ('requires heating; low yield', '需加热；产率低'),
 ('X = F, Cl, Br, and I; explosive with F<sub>2</sub>; low yield with I<sub>2</sub>', 'X = F、Cl、Br、I；与 F<sub>2</sub> 反应会爆炸；与 I<sub>2</sub> 反应产率低'),
])
zh['blk-00015'] = '<h4 data-type="title">与化合物反应</h4>'
zh['fs-idp28188832'] = tr(by['fs-idp28188832'], [
 ('Hydrogen reduces the heated oxides of many metals, with the formation of the metal and water vapor.', '氢可还原许多受热金属氧化物，生成金属和水蒸气。'),
 ('For example, passing hydrogen over heated CuO forms copper and water.', '例如，使氢通过加热的 CuO 可生成铜和水。'),
])
zh['fs-idp40577264'] = tr(by['fs-idp40577264'], [
 ('Hydrogen may also reduce the metal ions in some metal oxides to lower oxidation states:', '氢还可将某些金属氧化物中的金属离子还原到较低氧化态：'),
])
zh['blk-00017'] = '<h3 data-type="title">氢的化合物</h3>'
zh['fs-idp126496304'] = tr(by['fs-idp126496304'], [
 ('Other than the noble gases, each of the nonmetals forms compounds with hydrogen.', '除稀有气体外，每种非金属都能与氢形成化合物。'),
 ('For brevity, we will discuss only a few hydrogen compounds of the nonmetals here.', '为简明起见，此处只讨论少数几种非金属氢化物。'),
])
zh['blk-00019'] = '<h4 data-type="title">氮的氢化物</h4>'
zh['fs-idp63169696'] = tr(by['fs-idp63169696'], [
 ('Ammonia, NH<sub>3</sub>, forms naturally when any nitrogen-containing organic material decomposes in the absence of air.', '含氮有机物在无空气条件下分解时自然生成氨 NH<sub>3</sub>。'),
 ('The laboratory preparation of ammonia is by the reaction of an ammonium salt with a strong base such as sodium hydroxide.', '实验室用铵盐与氢氧化钠等强碱反应制取氨。'),
 ('The acid-base reaction with the weakly acidic ammonium ion gives ammonia, illustrated in ', '与弱酸性铵离子的酸碱反应生成氨，示于'),
 ('Figure 18.29', '图 18.29'),
 ('Ammonia also forms when ionic nitrides react with water.', '离子型氮化物与水反应也生成氨。'),
 ('The nitride ion is a much stronger base than the hydroxide ion:', '氮离子是比氢氧根强得多的碱：'),
])
zh['fs-idp141680832'] = tr(by['fs-idp141680832'], [
 ('The commercial production of ammonia is by the direct combination of the elements in the ', '工业上通过'),
 ('Haber process', '哈伯法'),
 (' :', '中单质直接化合生产氨：'),
])
zh['CNX_Chem_18_05_Ammonia'] = tr_fig(by['CNX_Chem_18_05_Ammonia'],
 '图示氨的结构：中心氮原子与三个氢原子相连。',
 '球棍模型：一个氮原子以单键与三个氢原子相连，氮原子上方有一对孤电子对。')
zh['fs-idp99199120'] = tr(by['fs-idp99199120'], [
 ('Ammonia is a colorless gas with a sharp, pungent odor.', '氨是有刺激性辛辣气味的无色气体。'),
 ('Smelling salts utilize this powerful odor.', '嗅盐正是利用这一强烈气味。'),
 ('Gaseous ammonia readily liquefies to give a colorless liquid that boils at −33 °C.', '气态氨易液化为无色液体，沸点 −33 °C。'),
 ('Due to intermolecular hydrogen bonding, the enthalpy of vaporization of liquid ammonia is higher than that of any other liquid except water, so ammonia is useful as a refrigerant.', '由于分子间氢键，液氨的汽化焓高于除水以外的任何其他液体，因此氨可用作制冷剂。'),
 ('Ammonia is quite soluble in water (658 L at STP dissolves in 1 L H<sub>2</sub>O).', '氨极易溶于水（标准状况下 1 L 水可溶解 658 L 氨）。'),
])
zh['fs-idp139212576'] = tr(by['fs-idp139212576'], [
 ('The chemical properties of ammonia are as follows:', '氨的化学性质如下：'),
])
zh['fs-idp73406480'] = tr(by['fs-idp73406480'], [
 ('Ammonia acts as a Brønsted base, as discussed in the chapter on acid-base chemistry.', '如酸碱化学一章所述，氨表现为布伦斯特碱。'),
 ('The ammonium ion is similar in size to the potassium ion; compounds of the two ions exhibit many similarities in their structures and solubilities.', '铵离子与钾离子大小相近，两种离子的化合物在结构和溶解性上有许多相似之处。'),
 ('Ammonia can display acidic behavior, although it is a much weaker acid than water.', '氨也可表现酸性，但酸性比水弱得多。'),
 ('Like other acids, ammonia reacts with metals, although it is so weak that high temperatures are necessary.', '与其他酸一样，氨可与金属反应，但因其酸性极弱，需要高温。'),
 ('Hydrogen and (depending on the stoichiometry) amides (salts of ', '生成氢以及（视化学计量而定）氨基化物（'),
 ('imides (salts of NH<sup>2−</sup>), or nitrides (salts of N<sup>3−</sup>) form.', '）、亚氨基化物（NH<sup>2−</sup> 的盐）或氮化物（N<sup>3−</sup> 的盐）。'),
 ('The nitrogen atom in ammonia has its lowest possible oxidation state (3−) and thus is not susceptible to reduction.', '氨中氮原子处于最低可能氧化态（−3），因而不能再被还原。'),
 ('However, it can be oxidized.', '但它可以被氧化。'),
 ('Ammonia burns in air, giving NO and water.', '氨在空气中燃烧生成 NO 和水。'),
 ('Hot ammonia and the ammonium ion are active reducing agents.', '热氨和铵离子是活泼的还原剂。'),
 ('Of particular interest are the oxidations of ammonium ion by nitrite ion, ', '尤其值得关注的是铵离子被亚硝酸根 '),
 ('to yield pure nitrogen and by nitrate ion to yield nitrous oxide, N<sub>2</sub>O.', '氧化为纯氮，以及被硝酸根氧化为一氧化二氮 N<sub>2</sub>O 的反应。'),
 ('There are a number of compounds that we can consider derivatives of ammonia through the replacement of one or more hydrogen atoms with some other atom or group of atoms.', '若用其他原子或原子团取代氨中一个或多个氢原子，可得到一系列视为氨的衍生物的化合物。'),
 ('Inorganic derivations include chloramine, NH<sub>2</sub>Cl, and hydrazine, N<sub>2</sub>H<sub>4</sub>:', '无机衍生物包括氯胺 NH<sub>2</sub>Cl 和肼 N<sub>2</sub>H<sub>4</sub>：'),
])
zh['fs-idp58524336'] = tr(by['fs-idp58524336'], [
 ('Chloramine, NH<sub>2</sub>Cl, results from the reaction of sodium hypochlorite, NaOCl, with ammonia in basic solution.', '氯胺 NH<sub>2</sub>Cl 由次氯酸钠 NaOCl 与氨在碱性溶液中反应生成。'),
 ('In the presence of a large excess of ammonia at low temperature, the chloramine reacts further to produce hydrazine, N<sub>2</sub>H<sub>4</sub>:', '低温下在大量过量氨存在时，氯胺进一步反应生成肼 N<sub>2</sub>H<sub>4</sub>：'),
])
zh['fs-idp124001328'] = tr(by['fs-idp124001328'], [
 ('Anhydrous hydrazine is relatively stable in spite of its positive free energy of formation:', '尽管生成自由能为正，无水肼仍相对稳定：'),
])
zh['fs-idp119078176'] = tr(by['fs-idp119078176'], [
 ('Hydrazine is a fuming, colorless liquid that has some physical properties remarkably similar to those of H<sub>2</sub>O (it melts at 2 °C, boils at 113.5 °C, and has a density at 25 °C of 1.00 g/mL).', '肼是发烟的无色液体，若干物理性质与 H<sub>2</sub>O 极为相似（熔点 2 °C，沸点 113.5 °C，25 °C 时密度 1.00 g/mL）。'),
 ('It burns rapidly and completely in air with substantial evolution of heat:', '它在空气中迅速完全燃烧并放出大量热：'),
])
zh['blk-00021'] = '<h4 data-type="title">磷的氢化物</h4>'
zh['fs-idp52708560'] = tr(by['fs-idp52708560'], [
 ('The most important hydride of phosphorus is phosphine, PH<sub>3</sub>, a gaseous analog of ammonia in terms of both formula and structure.', '磷最重要的氢化物是膦 PH<sub>3</sub>，无论分子式还是结构都是氨的气态类似物。'),
 ('Unlike ammonia, it is not possible to form phosphine by direct union of the elements.', '与氨不同，膦不能由单质直接化合制得。'),
 ('There are two methods for the preparation of phosphine.', '制备膦有两种方法。'),
 ('One method is by the action of an acid on an ionic phosphide.', '一种是用酸作用于离子型磷化物。'),
 ('The other method is the disproportionation of white phosphorus with hot concentrated base to produce phosphine and the hydrogen phosphite ion:', '另一种方法是白磷与热浓碱发生歧化，生成膦和亚磷酸氢根离子：'),
])
zh['blk-00023'] = '<h4 data-type="title">硫的氢化物</h4>'
zh['fs-idp30136192'] = tr(by['fs-idp30136192'], [
 ('Hydrogen sulfide, H<sub>2</sub>S, is a colorless gas that is responsible for the offensive odor of rotten eggs and of many hot springs.', '硫化氢 H<sub>2</sub>S 是无色气体，是臭鸡蛋和许多温泉难闻气味的来源。'),
 ('Hydrogen sulfide is as toxic as hydrogen cyanide; therefore, it is necessary to exercise great care in handling it.', '硫化氢与氰化氢毒性相当，因此操作时必须格外小心。'),
 ('Hydrogen sulfide is particularly deceptive because it paralyzes the olfactory nerves; after a short exposure, one does not smell it.', '硫化氢尤其具有欺骗性，因为它会麻痹嗅觉神经；短时间接触后便闻不到气味。'),
])
zh['fs-idm2233792'] = tr(by['fs-idm2233792'], [
 ('The production of hydrogen sulfide by the direct reaction of the elements (H<sub>2</sub> + S) is unsatisfactory because the yield is low.', '由单质直接反应（H<sub>2</sub> + S）制备硫化氢产率低，并不理想。'),
 ('A more effective preparation method is the reaction of a metal sulfide with a dilute acid.', '更有效的制法是用金属硫化物与稀酸反应。'),
 ('For example:', '例如：'),
])
zh['fs-idp23012800'] = tr(by['fs-idp23012800'], [
 ('It is easy to oxidize the sulfur in metal sulfides and in hydrogen sulfide, making metal sulfides and H<sub>2</sub>S good reducing agents.', '金属硫化物和硫化氢中的硫易被氧化，因此二者都是良好的还原剂。'),
 ('In acidic solutions, hydrogen sulfide reduces Fe<sup>3+</sup> to Fe<sup>2+</sup>, ', '在酸性溶液中，硫化氢将 Fe<sup>3+</sup> 还原为 Fe<sup>2+</sup>，将 '),
 (' to Mn<sup>2+</sup>, ', ' 还原为 Mn<sup>2+</sup>，将 '),
 (' to Cr<sup>3+</sup>, and HNO<sub>3</sub> to NO<sub>2</sub>.', ' 还原为 Cr<sup>3+</sup>，并将 HNO<sub>3</sub> 还原为 NO<sub>2</sub>。'),
 ('The sulfur in H<sub>2</sub>S usually oxidizes to elemental sulfur, unless a large excess of the oxidizing agent is present.', '除非存在大量过量的氧化剂，H<sub>2</sub>S 中的硫通常被氧化为单质硫。'),
 ('In which case, the sulfide may oxidizes to ', '此时硫化物可被氧化为 '),
 (' or ', ' 或 '),
 (' (or to SO<sub>2</sub> or SO<sub>3</sub> in the absence of water):', '（无水条件下则氧化为 SO<sub>2</sub> 或 SO<sub>3</sub>）：'),
])
zh['fs-idp242896784'] = tr(by['fs-idp242896784'], [
 ('This oxidation process leads to the removal of the hydrogen sulfide found in many sources of natural gas.', '这一氧化过程可用于脱除许多天然气源中的硫化氢。'),
 ('The deposits of sulfur in volcanic regions may be the result of the oxidation of H<sub>2</sub>S present in volcanic gases.', '火山地区的硫沉积可能是火山气体中 H<sub>2</sub>S 被氧化的结果。'),
])
zh['fs-idp41845872'] = tr(by['fs-idp41845872'], [
 ('Hydrogen sulfide is a weak diprotic acid that dissolves in water to form hydrosulfuric acid.', '硫化氢是弱二元酸，溶于水形成氢硫酸。'),
 ('The acid ionizes in two stages, yielding hydrogen sulfide ions, HS<sup>−</sup>, in the first stage and sulfide ions, S<sup>2−</sup>, in the second.', '该酸分两步电离，第一步生成硫氢根离子 HS<sup>−</sup>，第二步生成硫离子 S<sup>2−</sup>。'),
 ('Since hydrogen sulfide is a weak acid, aqueous solutions of soluble sulfides and hydrogen sulfides are basic:', '由于硫化氢是弱酸，可溶性硫化物和硫氢化物的水溶液呈碱性：'),
])
zh['blk-00025'] = '<h4 data-type="title">卤化氢</h4>'
zh['fs-idp30119280'] = tr(by['fs-idp30119280'], [
 ('Binary compounds containing only hydrogen and a halogen are ', '仅含氢与卤素的二元化合物称为'),
 ('hydrogen halides', '卤化氢'),
 ('. At room temperature, the pure hydrogen halides HF, HCl, HBr, and HI are gases.', '。室温下纯卤化氢 HF、HCl、HBr 和 HI 均为气体。'),
])
zh['fs-idp45585904'] = tr(by['fs-idp45585904'], [
 ('In general, it is possible to prepare the halides by the general techniques used to prepare other acids.', '一般可用制备其他酸的常规方法制备卤化氢。'),
 ('Fluorine, chlorine, and bromine react directly with hydrogen to form the respective hydrogen halide.', '氟、氯、溴可与氢直接化合生成相应的卤化氢。'),
 ('This is a commercially important reaction for preparing hydrogen chloride and hydrogen bromide.', '这是工业上制备氯化氢和溴化氢的重要反应。'),
])
zh['fs-idp39542256'] = tr(by['fs-idp39542256'], [
 ('The acid-base reaction between a nonvolatile strong acid and a metal halide will yield a hydrogen halide.', '难挥发强酸与金属卤化物发生酸碱反应生成卤化氢。'),
 ('The escape of the gaseous hydrogen halide drives the reaction to completion.', '气态卤化氢逸出推动反应进行完全。'),
 ('For example, the usual method of preparing hydrogen fluoride is by heating a mixture of calcium fluoride, CaF<sub>2</sub>, and concentrated sulfuric acid:', '例如，通常加热氟化钙 CaF<sub>2</sub> 与浓硫酸的混合物制备氟化氢：'),
])
zh['fs-idp158621184'] = tr(by['fs-idp158621184'], [
 ('Gaseous hydrogen fluoride is also a by-product in the preparation of phosphate fertilizers by the reaction of fluoroapatite, Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>F, with sulfuric acid.', '用硫酸处理氟磷灰石 Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>F 生产磷肥时，气态氟化氢也是副产物。'),
 ('The reaction of concentrated sulfuric acid with a chloride salt produces hydrogen chloride both commercially and in the laboratory.', '浓硫酸与氯化物盐反应生成氯化氢，在工业与实验室中均有应用。'),
])
zh['fs-idp56913984'] = tr(by['fs-idp56913984'], [
 ('In most cases, sodium chloride is the chloride of choice because it is the least expensive chloride.', '多数情况下首选氯化钠，因为它是最便宜的氯化物。'),
 ('Hydrogen bromide and hydrogen iodide cannot be prepared using sulfuric acid because this acid is an oxidizing agent capable of oxidizing both bromide and iodide.', '不能用硫酸制备溴化氢和碘化氢，因为硫酸是氧化剂，能将溴化物和碘化物氧化。'),
 ('However, it is possible to prepare both hydrogen bromide and hydrogen iodide using an acid such as phosphoric acid because it is a weaker oxidizing agent.', '不过可用磷酸等氧化性较弱的酸制备溴化氢和碘化氢。'),
 ('For example:', '例如：'),
])
zh['fs-idp577024'] = tr(by['fs-idp577024'], [
 ('All of the hydrogen halides are very soluble in water, forming hydrohalic acids.', '所有卤化氢都极易溶于水，形成氢卤酸。'),
 ('With the exception of hydrogen fluoride, which has a strong hydrogen-fluoride bond, they are strong acids.', '除氟化氢（H−F 键很强）外，它们都是强酸。'),
 ('Reactions of hydrohalic acids with metals, metal hydroxides, oxides, or carbonates produce salts of the halides.', '氢卤酸与金属、金属氢氧化物、氧化物或碳酸盐反应生成卤化物盐。'),
 ('Most chloride salts are soluble in water.', '大多数氯化物可溶于水。'),
 ('AgCl, PbCl<sub>2</sub>, and Hg<sub>2</sub>Cl<sub>2</sub> are the commonly encountered exceptions.', '常见的例外是 AgCl、PbCl<sub>2</sub> 和 Hg<sub>2</sub>Cl<sub>2</sub>。'),
])
zh['fs-idp77718272'] = tr(by['fs-idp77718272'], [
 ('The halide ions give the substances the properties associated with X<sup>−</sup>(<em data-effect="italics">aq</em>).', '卤离子赋予这些物质 X<sup>−</sup>(<em data-effect="italics">aq</em>) 的特征性质。'),
 ('The heavier halide ions (Cl<sup>−</sup>, Br<sup>−</sup>, and I<sup>−</sup>) can act as reducing agents, and the lighter halogens or other oxidizing agents will oxidize them:', '较重的卤离子（Cl<sup>−</sup>、Br<sup>−</sup> 和 I<sup>−</sup>）可作还原剂，会被较轻的卤素或其他氧化剂氧化：'),
])
zh['fs-idp47526048'] = tr(by['fs-idp47526048'], [
 ('For example, bromine oxidizes iodine:', '例如，溴氧化碘离子：'),
])
zh['fs-idm14922592'] = tr(by['fs-idm14922592'], [
 ('Hydrofluoric acid is unique in its reactions with sand (silicon dioxide) and with glass, which is a mixture of silicates:', '氢氟酸与砂（二氧化硅）及玻璃（硅酸盐混合物）的反应十分独特：'),
])
zh['fs-idp126469840'] = tr(by['fs-idp126469840'], [
 ('The volatile silicon tetrafluoride escapes from these reactions.', '挥发性的四氟化硅从这些反应中逸出。'),
 ('Because hydrogen fluoride attacks glass, it can frost or etch glass and is used to etch markings on thermometers, burets, and other glassware.', '由于氟化氢腐蚀玻璃，可使玻璃磨砂或刻蚀，故用于在温度计、滴定管及其他玻璃器皿上刻标记。'),
])
zh['fs-idm89281360'] = tr(by['fs-idm89281360'], [
 ('The largest use for hydrogen fluoride is in production of hydrochlorofluorocarbons for refrigerants, in plastics, and in propellants.', '氟化氢最大的用途是生产用于制冷剂、塑料和推进剂的氢氯氟烃。'),
 ('The second largest use is in the manufacture of cryolite, Na<sub>3</sub>AlF<sub>6</sub>, which is important in the production of aluminum.', '第二大用途是制造冰晶石 Na<sub>3</sub>AlF<sub>6</sub>，它在炼铝工业中十分重要。'),
 ('The acid is also important in the production of other inorganic fluorides (such as BF<sub>3</sub>), which serve as catalysts in the industrial synthesis of certain organic compounds.', '该酸也用于生产其他无机氟化物（如 BF<sub>3</sub>），后者在某些有机化合物的工业合成中充当催化剂。'),
])
save(slug, '氢的存在、制备与化合物', zh)
