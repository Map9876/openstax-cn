# -*- coding: utf-8 -*-
import json, re, sys
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page

slug = '18-5-occurrence-preparation-and-compounds-of-hydrogen'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
trp = f'data/translations/chemistry-2e/{slug}.json'
tr = json.load(open(trp))
zh = tr['blocks']

def setblock(bid, text):
    zh[bid] = text

# 完全覆盖未翻译或错译的块（保留全部标签与 MathML 原样）
setblock('fs-idp106673632', by['fs-idp106673632'].replace(
 'At ordinary temperatures, hydrogen is a colorless, odorless, tasteless, and nonpoisonous gas consisting of the diatomic molecule H<sub>2</sub>. Hydrogen is composed of three isotopes, and unlike other elements, these isotopes have different names and chemical symbols: protium, <sup>1</sup>H, deuterium, <sup>2</sup>H (or “D”), and tritium <sup>3</sup>H (or “T”). In a naturally occurring sample of hydrogen, there is one atom of deuterium for every 7000 H atoms and one atom of radioactive tritium for every 10<sup>18</sup> H atoms. The chemical properties of the different isotopes are very similar because they have identical electron structures, but they differ in some physical properties because of their differing atomic masses. Elemental deuterium and tritium have lower vapor pressure than ordinary hydrogen. Consequently, when liquid hydrogen evaporates, the heavier isotopes are concentrated in the last portions to evaporate. Electrolysis of heavy water, D<sub>2</sub>O, yields deuterium. Most tritium originates from nuclear reactions.',
 '通常温度下，氢是由双原子分子 H<sub>2</sub> 组成的无色、无味、无臭、无毒气体。氢有三种同位素，与其他元素不同的是，它们各有专名和化学符号：氕 <sup>1</sup>H、氘 <sup>2</sup>H（或“D”）和氚 <sup>3</sup>H（或“T”）。在天然氢样品中，每 7000 个氢原子对应 1 个氘原子，每 10<sup>18</sup> 个氢原子对应 1 个放射性氚原子。不同同位素的化学性质非常相似，因为电子结构相同；但由于原子质量不同，某些物理性质存在差异。单质氘和氚的蒸气压低于普通氢。因此液氢蒸发时，较重的同位素富集于最后蒸发的部分。电解重水 D<sub>2</sub>O 可得氘。大部分氚来自核反应。'))

setblock('fs-idp58801168', by['fs-idp58801168'].replace(
 'Water gas is as an industrial fuel.', '水煤气可用作工业燃料。').replace(
 'It is possible to produce additional hydrogen by mixing the water gas with steam in the presence of a catalyst to convert the CO to CO<sub>2</sub>. This reaction is the water gas shift reaction.',
 '在催化剂存在下将水煤气与水蒸气混合，使 CO 转化为 CO<sub>2</sub>，可制得更多氢气。该反应称为水煤气变换反应。'))

setblock('fs-idp79258016', by['fs-idp79258016'].replace(
 'Hydrogen forms when direct current electricity passes through water containing an electrolyte such as H<sub>2</sub>SO<sub>4</sub>, as illustrated in ', '直流电通过含 H<sub>2</sub>SO<sub>4</sub> 等电解质的水时生成氢，示于'
).replace('Figure 18.26', '图 18.26').replace(
 ' Bubbles of hydrogen form at the cathode, and oxygen evolves at the anode. The net reaction is:',
 '阴极产生氢气泡，阳极析出氧气。总反应为：'))

setblock('fs-idp172230192', by['fs-idp172230192'].replace(
 'It is possible to produce hydrogen from the reaction of hydrides of the active metals, which contain the very strongly basic H<sup>−</sup> anion, with water:',
 '活泼金属的氢化物含有强碱性 H<sup>−</sup> 阴离子，与水反应可制得氢气：'))

setblock('fs-idp30011296', by['fs-idp30011296'].replace(
 'An uncombined hydrogen atom consists of a nucleus and one valence electron in the 1<em data-effect="italics">s</em> orbital. The <em data-effect="italics">n</em> = 1 valence shell has a capacity for two electrons, and hydrogen can rightfully occupy two locations in the periodic table. It is possible to consider hydrogen a group 1 element because hydrogen can lose an electron to form the cation, H<sup>+</sup>. It is also possible to consider hydrogen to be a group 17 element because it needs only one electron to fill its valence orbital to form a hydride ion, H<sup>−</sup>, or it can share an electron to form a single, covalent bond. In reality, hydrogen is a unique element that almost deserves its own location in the periodic table.',
 '孤立的氢原子由一个原子核和处于 1<em data-effect="italics">s</em> 轨道的一个价电子组成。<em data-effect="italics">n</em> = 1 价层可容纳两个电子，因此氢在周期表中有理由占据两个位置。氢可失去一个电子形成阳离子 H<sup>+</sup>，故可将其视为第 1 族元素。氢只需再得一个电子即可填满价轨道形成氢负离子 H<sup>−</sup>，或共用电子形成单共价键，故也可将其视为第 17 族元素。实际上氢是独一无二的元素，几乎应在周期表中独占一个位置。'))

setblock('fs-idp90253696', by['fs-idp90253696'].replace(
 'When heated, hydrogen reacts with the metals of group 1 and with Ca, Sr, and Ba (the more active metals in group 2). The compounds formed are crystalline, ionic hydrides that contain the hydride anion, H<sup>−</sup>, a strong reducing agent and a strong base, which reacts vigorously with water and other acids to form hydrogen gas.',
 '加热时，氢与第 1 族金属以及第 2 族中较活泼的 Ca、Sr、Ba 反应。生成的化合物是含氢负离子 H<sup>−</sup> 的晶态离子型氢化物；H<sup>−</sup> 是强还原剂和强碱，与水及其他酸剧烈反应生成氢气。'))

setblock('fs-idp263935152', by['fs-idp263935152'].replace(
 'The reactions of hydrogen with nonmetals generally produce <em data-effect="italics">acidic</em> hydrogen compounds with hydrogen in the 1+ oxidation state. The reactions become more exothermic and vigorous as the electronegativity of the nonmetal increases. Hydrogen reacts with nitrogen and sulfur only when heated, but it reacts explosively with fluorine (forming HF) and, under some conditions, with chlorine (forming HCl). A mixture of hydrogen and oxygen explodes if ignited. Because of the explosive nature of the reaction, it is necessary to exercise caution when handling hydrogen (or any other combustible gas) to avoid the formation of an explosive mixture in a confined space. Although most hydrides of the nonmetals are acidic, ammonia and phosphine (PH<sub>3</sub>) are very, very weak acids and generally function as bases. There is a summary of these reactions of hydrogen with the elements in ',
 '氢与非金属反应通常生成<em data-effect="italics">酸性</em>氢化物，其中氢呈 +1 氧化态。随着非金属电负性增大，反应放热更多、更剧烈。氢只在加热时与氮、硫反应，但与氟反应会爆炸（生成 HF），在某些条件下与氯反应（生成 HCl）也会爆炸。氢氧混合气一经点燃即爆炸。鉴于反应的爆炸性，操作氢（或任何其他可燃气体）时必须谨慎，避免在密闭空间形成爆炸性混合物。尽管大多数非金属氢化物呈酸性，氨和膦（PH<sub>3</sub>）却是极弱的酸，通常表现为碱。氢与各单质反应的总结见'
).replace('Table 18.1', '表 18.1').replace('".', '。').replace('</a>.', '</a>。'))

# 表格：翻译表头、说明列与 data-summary
setblock('fs-idp87200896', by['fs-idp87200896'].replace(
 'This table has two columns and seven rows.', '本表有两列七行。'
).replace('“General Equation” and “Comments.”', '“通式”和“说明”。'
).replace('Under the “General Equation” column are the following equations: ', '“通式”列列出以下方程式：'
).replace('Under the “Comments” column are the following: ', '“说明”列列出以下内容：'
).replace('“ionic hydrides with group 1 and C a, S r, and B a,” nothing, “requires high pressure and temperature; low yield,” “exothermic and potentially explosive,” “requires heating; low yield,” and “X equals F, C l, B r, and I; explosive with F subscript 2; low yield with I subscript 2.”',
 '“与第 1 族及 Ca、Sr、Ba 形成离子型氢化物”、空白、“需高温高压；产率低”、“放热且可能爆炸”、“需加热；产率低”以及“X = F、Cl、Br、I；与 F₂ 反应会爆炸；与 I₂ 反应产率低”。'
).replace('>General Equation<', '>通式<').replace('>Comments<', '>说明<'
).replace('>ionic hydrides with group 1 and Ca, Sr, and Ba<', '>与第 1 族及 Ca、Sr、Ba 形成离子型氢化物<'
).replace('>(no reaction)<', '>（不反应）<'
).replace('>requires high pressure and temperature; low yield<', '>需高温高压；产率低<'
).replace('>exothermic and potentially explosive<', '>放热且可能爆炸<'
).replace('>requires heating; low yield<', '>需加热；产率低<'
).replace('>X = F, Cl, Br, and I; explosive with F<sub>2</sub>; low yield with I<sub>2</sub><',
 '>X = F、Cl、Br、I；与 F<sub>2</sub> 反应会爆炸；与 I<sub>2</sub> 反应产率低<'))

setblock('fs-idp63169696', by['fs-idp63169696'].replace(
 'Ammonia, NH<sub>3</sub>, forms naturally when any nitrogen-containing organic material decomposes in the absence of air. The laboratory preparation of ammonia is by the reaction of an ammonium salt with a strong base such as sodium hydroxide. The acid-base reaction with the weakly acidic ammonium ion gives ammonia, illustrated in ',
 '含氮有机物在无空气条件下分解时自然生成氨 NH<sub>3</sub>。实验室用铵盐与氢氧化钠等强碱反应制取氨。与弱酸性铵离子的酸碱反应生成氨，示于'
).replace('Figure 18.29', '图 18.29').replace('</a>. Ammonia also forms when ionic nitrides react with water. The nitride ion is a much stronger base than the hydroxide ion:',
 '</a>。离子型氮化物与水反应也生成氨。氮离子是比氢氧根强得多的碱：'))

setblock('fs-idp141680832', by['fs-idp141680832'].replace(
 'The commercial production of ammonia is by the direct combination of the elements in the ', '工业上通过'
).replace('Haber process', '哈伯法').replace(':', '：'))

setblock('fs-idp73406480', by['fs-idp73406480']
 .replace('<li>Ammonia acts as a Brønsted base, as discussed in the chapter on acid-base chemistry. The ammonium ion is similar in size to the potassium ion; compounds of the two ions exhibit many similarities in their structures and solubilities.</li>',
  '<li>如酸碱化学一章所述，氨表现为布伦斯特碱。铵离子与钾离子大小相近，两种离子的化合物在结构和溶解性上有许多相似之处。</li>')
 .replace('Ammonia can display acidic behavior, although it is a much weaker acid than water. Like other acids, ammonia reacts with metals, although it is so weak that high temperatures are necessary. Hydrogen and (depending on the stoichiometry) amides (salts of ',
  '氨也可表现酸性，但酸性比水弱得多。与其他酸一样，氨可与金属反应，但因其酸性极弱，需要高温。生成氢以及（视化学计量而定）氨基化物（')
 .replace(' imides (salts of NH<sup>2−</sup>), or nitrides (salts of N<sup>3−</sup>) form.',
  '）、亚氨基化物（NH<sup>2−</sup> 的盐）或氮化物（N<sup>3−</sup> 的盐）。')
 .replace('The nitrogen atom in ammonia has its lowest possible oxidation state (3−) and thus is not susceptible to reduction. However, it can be oxidized. Ammonia burns in air, giving NO and water. Hot ammonia and the ammonium ion are active reducing agents. Of particular interest are the oxidations of ammonium ion by nitrite ion, ',
  '氨中氮原子处于最低可能氧化态（−3），因而不能再被还原。但它可以被氧化。氨在空气中燃烧生成 NO 和水。热氨和铵离子是活泼的还原剂。尤其值得关注的是铵离子被亚硝酸根 ')
 .replace(' to yield pure nitrogen and by nitrate ion to yield nitrous oxide, N<sub>2</sub>O.',
  ' 氧化为纯氮，以及被硝酸根氧化为一氧化二氮 N<sub>2</sub>O。')
 .replace('There are a number of compounds that we can consider derivatives of ammonia through the replacement of one or more hydrogen atoms with some other atom or group of atoms. Inorganic derivations include chloramine, NH<sub>2</sub>Cl, and hydrazine, N<sub>2</sub>H<sub>4</sub>:',
  '若用其他原子或原子团取代氨中一个或多个氢原子，可得到一系列视为氨的衍生物的化合物。无机衍生物包括氯胺 NH<sub>2</sub>Cl 和肼 N<sub>2</sub>H<sub>4</sub>：'))

setblock('fs-idp58524336', by['fs-idp58524336'].replace(
 'Chloramine, NH<sub>2</sub>Cl, results from the reaction of sodium hypochlorite, NaOCl, with ammonia in basic solution. In the presence of a large excess of ammonia at low temperature, the chloramine reacts further to produce hydrazine, N<sub>2</sub>H<sub>4</sub>:',
 '氯胺 NH<sub>2</sub>Cl 由次氯酸钠 NaOCl 与氨在碱性溶液中反应生成。低温下在大量过量氨存在时，氯胺进一步反应生成肼 N<sub>2</sub>H<sub>4</sub>：'))

setblock('fs-idp119078176', by['fs-idp119078176'].replace(
 'Hydrazine is a fuming, colorless liquid that has some physical properties remarkably similar to those of H<sub>2</sub>O (it melts at 2 °C, boils at 113.5 °C, and has a density at 25 °C of 1.00 g/mL). It burns rapidly and completely in air with substantial evolution of heat:',
 '肼是发烟的无色液体，若干物理性质与 H<sub>2</sub>O 极为相似（熔点 2 °C，沸点 113.5 °C，25 °C 时密度 1.00 g/mL）。它在空气中迅速完全燃烧并放出大量热：'))

setblock('fs-idp52708560', by['fs-idp52708560'].replace(
 'The most important hydride of phosphorus is phosphine, PH<sub>3</sub>, a gaseous analog of ammonia in terms of both formula and structure. Unlike ammonia, it is not possible to form phosphine by direct union of the elements. There are two methods for the preparation of phosphine. One method is by the action of an acid on an ionic phosphide. The other method is the disproportionation of white phosphorus with hot concentrated base to produce phosphine and the hydrogen phosphite ion:',
 '磷最重要的氢化物是膦 PH<sub>3</sub>，无论分子式还是结构都是氨的气态类似物。与氨不同，膦不能由单质直接化合制得。制备膦有两种方法。一种是用酸作用于离子型磷化物。另一种方法是白磷与热浓碱发生歧化，生成膦和亚磷酸氢根离子：'))

setblock('fs-idp30136192', by['fs-idp30136192'].replace(
 'Hydrogen sulfide, H<sub>2</sub>S, is a colorless gas that is responsible for the offensive odor of rotten eggs and of many hot springs. Hydrogen sulfide is as toxic as hydrogen cyanide; therefore, it is necessary to exercise great care in handling it. Hydrogen sulfide is particularly deceptive because it paralyzes the olfactory nerves; after a short exposure, one does not smell it.',
 '硫化氢 H<sub>2</sub>S 是无色气体，是臭鸡蛋和许多温泉难闻气味的来源。硫化氢与氰化氢毒性相当，因此操作时必须格外小心。硫化氢尤其具有欺骗性，因为它会麻痹嗅觉神经；短时间接触后便闻不到气味。'))

setblock('fs-idm2233792', by['fs-idm2233792'].replace(
 'The production of hydrogen sulfide by the direct reaction of the elements (H<sub>2</sub> + S) is unsatisfactory because the yield is low. A more effective preparation method is the reaction of a metal sulfide with a dilute acid. For example:',
 '由单质直接反应（H<sub>2</sub> + S）制备硫化氢产率低，并不理想。更有效的制法是用金属硫化物与稀酸反应。例如：'))

setblock('fs-idp23012800', by['fs-idp23012800']
 .replace('It is easy to oxidize the sulfur in metal sulfides and in hydrogen sulfide, making metal sulfides and H<sub>2</sub>S good reducing agents. In acidic solutions, hydrogen sulfide reduces Fe<sup>3+</sup> to Fe<sup>2+</sup>, ',
  '金属硫化物和硫化氢中的硫易被氧化，因此二者都是良好的还原剂。在酸性溶液中，硫化氢将 Fe<sup>3+</sup> 还原为 Fe<sup>2+</sup>，将 ')
 .replace(' to Mn<sup>2+</sup>, ', ' 还原为 Mn<sup>2+</sup>，将 ')
 .replace(' to Cr<sup>3+</sup>, and HNO<sub>3</sub> to NO<sub>2</sub>. The sulfur in H<sub>2</sub>S usually oxidizes to elemental sulfur, unless a large excess of the oxidizing agent is present. In which case, the sulfide may oxidize to ',
  ' 还原为 Cr<sup>3+</sup>，并将 HNO<sub>3</sub> 还原为 NO<sub>2</sub>。除非存在大量过量的氧化剂，H<sub>2</sub>S 中的硫通常被氧化为单质硫。此时硫化物可被氧化为 ')
 .replace(' (or to SO<sub>2</sub> or SO<sub>3</sub> in the absence of water):', '（无水条件下则氧化为 SO<sub>2</sub> 或 SO<sub>3</sub>）：'))

setblock('fs-idp242896784', by['fs-idp242896784'].replace(
 'This oxidation process leads to the removal of the hydrogen sulfide found in many sources of natural gas. The deposits of sulfur in volcanic regions may be the result of the oxidation of H<sub>2</sub>S present in volcanic gases.',
 '这一氧化过程可用于脱除许多天然气源中的硫化氢。火山地区的硫沉积可能是火山气体中 H<sub>2</sub>S 被氧化的结果。'))

setblock('fs-idp41845872', by['fs-idp41845872'].replace(
 'Hydrogen sulfide is a weak diprotic acid that dissolves in water to form hydrosulfuric acid. The acid ionizes in two stages, yielding hydrogen sulfide ions, HS<sup>−</sup>, in the first stage and sulfide ions, S<sup>2−</sup>, in the second. Since hydrogen sulfide is a weak acid, aqueous solutions of soluble sulfides and hydrogen sulfides are basic:',
 '硫化氢是弱二元酸，溶于水形成氢硫酸。该酸分两步电离，第一步生成硫氢根离子 HS<sup>−</sup>，第二步生成硫离子 S<sup>2−</sup>。由于硫化氢是弱酸，可溶性硫化物和硫氢化物的水溶液呈碱性：'))

setblock('fs-idp30119280', '<p id="fs-idp30119280">仅含氢与卤素的二元化合物称为<span data-type="term" id="term-00003" group-by="h">卤化氢</span>。室温下纯卤化氢 HF、HCl、HBr 和 HI 均为气体。</p>')

setblock('fs-idp39542256', by['fs-idp39542256'].replace(
 'The acid-base reaction between a nonvolatile strong acid and a metal halide will yield a hydrogen halide. The escape of the gaseous hydrogen halide drives the reaction to completion. For example, the usual method of preparing hydrogen fluoride is by heating a mixture of calcium fluoride, CaF<sub>2</sub>, and concentrated sulfuric acid:',
 '难挥发强酸与金属卤化物发生酸碱反应生成卤化氢。气态卤化氢逸出推动反应进行完全。例如，通常加热氟化钙 CaF<sub>2</sub> 与浓硫酸的混合物制备氟化氢：'))

setblock('fs-idp158621184', by['fs-idp158621184'].replace(
 'Gaseous hydrogen fluoride is also a by-product in the preparation of phosphate fertilizers by the reaction of fluoroapatite, Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>F, with sulfuric acid. The reaction of concentrated sulfuric acid with a chloride salt produces hydrogen chloride both commercially and in the laboratory.',
 '用硫酸处理氟磷灰石 Ca<sub>5</sub>(PO<sub>4</sub>)<sub>3</sub>F 生产磷肥时，气态氟化氢也是副产物。浓硫酸与氯化物盐反应生成氯化氢，在工业与实验室中均有应用。'))

setblock('fs-idp577024', by['fs-idp577024'].replace(
 'All of the hydrogen halides are very soluble in water, forming hydrohalic acids. With the exception of hydrogen fluoride, which has a strong hydrogen-fluoride bond, they are strong acids. Reactions of hydrohalic acids with metals, metal hydroxides, oxides, or carbonates produce salts of the halides. Most chloride salts are soluble in water. AgCl, PbCl<sub>2</sub>, and Hg<sub>2</sub>Cl<sub>2</sub> are the commonly encountered exceptions.',
 '所有卤化氢都极易溶于水，形成氢卤酸。除氟化氢（H−F 键很强）外，它们都是强酸。氢卤酸与金属、金属氢氧化物、氧化物或碳酸盐反应生成卤化物盐。大多数氯化物可溶于水。常见的例外是 AgCl、PbCl<sub>2</sub> 和 Hg<sub>2</sub>Cl<sub>2</sub>。'))

setblock('fs-idp77718272', by['fs-idp77718272'].replace(
 'The halide ions give the substances the properties associated with X<sup>−</sup>(<em data-effect="italics">aq</em>). The heavier halide ions (Cl<sup>−</sup>, Br<sup>−</sup>, and I<sup>−</sup>) can act as reducing agents, and the lighter halogens or other oxidizing agents will oxidize them:',
 '卤离子赋予这些物质 X<sup>−</sup>(<em data-effect="italics">aq</em>) 的特征性质。较重的卤离子（Cl<sup>−</sup>、Br<sup>−</sup> 和 I<sup>−</sup>）可作还原剂，会被较轻的卤素或其他氧化剂氧化：'))

setblock('fs-idm89281360', by['fs-idm89281360'].replace(
 'The largest use for hydrogen fluoride is in production of hydrochlorofluorocarbons for refrigerants, in plastics, and in propellants. The second largest use is in the manufacture of cryolite, Na<sub>3</sub>AlF<sub>6</sub>, which is important in the production of aluminum. The acid is also important in the production of other inorganic fluorides (such as BF<sub>3</sub>), which serve as catalysts in the industrial synthesis of certain organic compounds.',
 '氟化氢最大的用途是生产用于制冷剂、塑料和推进剂的氢氯氟烃。第二大用途是制造冰晶石 Na<sub>3</sub>AlF<sub>6</sub>，它在炼铝工业中十分重要。该酸也用于生产其他无机氟化物（如 BF<sub>3</sub>），后者在某些有机化合物的工业合成中充当催化剂。'))

# 其余残留细碎英文片段
patch = {
}
for bid, pairs in patch.items():
    for a, b in pairs:
        assert a in zh[bid], (bid, a)
        zh[bid] = zh[bid].replace(a, b)

# 清理中文标点中误替换的英文句点/逗号（链接标签之后的句号）
for bid in zh:
    zh[bid] = zh[bid].replace('</a>.', '</a>。').replace('</a>,', '</a>，')

json.dump({'title_zh': tr['title_zh'], 'blocks': zh}, open(trp, 'w'), ensure_ascii=False, indent=2)
clean = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
for b in d['blocks']:
    b['zh'] = zh[b['id']]
    b['text_zh'] = clean(b['zh'])
d['status'] = 'translated'
json.dump(d, open(f'data/books/chemistry-2e/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
print('OK fixed', slug, len(d['blocks']))
