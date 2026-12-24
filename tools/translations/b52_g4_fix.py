# -*- coding: utf-8 -*-
"""18.9 全文按英文文本节点逐块重译：确保零英文残留、保留全部 HTML/MathML。"""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from b52_helpers import tr, tr_fig

slug = '18-9-occurrence-preparation-and-compounds-of-oxygen'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = json.load(open('data/translations/chemistry-2e/18-9-occurrence-preparation-and-compounds-of-oxygen.json'))['blocks']
def put(bid, pairs):
    zh[bid] = pairs if isinstance(pairs, str) else tr(zh[bid], pairs)

# 重译全部含残留英文的块
put('fs-idp152721184', [
 ('Oxygen occurs as O<sub>2</sub> molecules and, to a limited extent, as O<sub>3</sub> (ozone) molecules in air.',
  '空气中氧以 O<sub>2</sub> 分子存在，少量以 O<sub>3</sub>（臭氧）分子存在。'),
])
put('fs-idm4087072', [
 ('Green plants continually replenish the oxygen in the atmosphere by a process called ', '绿色植物通过称为'),
 ('photosynthesis', '光合作用'),
 ('. The products of photosynthesis may vary, but, in general, the process converts carbon dioxide and water into glucose (a sugar) and oxygen using the energy of light:',
  '的过程不断补充大气中的氧。光合作用的产物可能有所不同，但总体上该过程利用光能将二氧化碳和水转化为葡萄糖（一种糖）与氧气：'),
])
put('fs-idm13883760', [
 ('When dry oxygen is passed between two electrically charged plates, ', '当干燥氧气通过两块带电电极板之间时，生成'),
 ('ozone', '臭氧'),
 (' (O<sub>3</sub>, illustrated in ', '（O<sub>3</sub>，示于'),
 ('Figure 18.42', '图 18.42'),
 ('), an allotrope of oxygen possessing a distinctive odor, forms. The formation of ozone from oxygen is an endothermic reaction, in which the energy comes from an electrical discharge, heat, or ultraviolet light:',
  '），这是具有特殊气味的氧的同素异形体。氧生成臭氧是吸热反应，能量来自放电、热或紫外光：'),
])
put('fs-idp7852816', [
 ('The chlorine atoms react with ozone molecules, resulting in a net removal of O<sub>3</sub> molecules from stratosphere.',
  '氯原子与臭氧分子反应，导致平流层中 O<sub>3</sub> 分子净减少。'),
])
put('fs-idp29605072', [
 ('For example, hydrogen sulfide, H<sub>2</sub>S, contains sulfur with an oxidation state of 2−. Because the sulfur does not exhibit its maximum oxidation state, we would expect H<sub>2</sub>S to react with oxygen.',
  '例如硫化氢 H<sub>2</sub>S 中硫的氧化态为 −2。由于该硫未达最高氧化态，预计 H<sub>2</sub>S 会与氧反应。'),
])
put('fs-idp94807728', tr(by['fs-idp94807728'], [
 ('Compounds of the representative metals with oxygen fall into three categories: (1) ', '代表性金属与氧形成的化合物分为三类：(1) '),
 ('oxides', '氧化物'),
 (', containing oxide ions, O<sup>2−</sup>; (2) ', '，含氧离子 O<sup>2−</sup>；(2) '),
 ('peroxides', '过氧化物'),
 (', containing peroxides ions, ', '，含过氧离子 '),
 (' with oxygen-oxygen covalent single bonds and a very limited number of ', '，含氧氧共价单键；以及数量很少的'),
 ('superoxides', '超氧化物'),
 (', containing superoxide ions, ', '，含超氧离子 '),
 (' with oxygen-oxygen covalent bonds that have a bond order of ', '，其氧氧共价键键级为 '),
 (' In addition, there are (3) ', '此外还有 (3) '),
 ('hydroxides', '氢氧化物'),
 (', containing hydroxide ions, OH<sup>−</sup>.', '，含氢氧根离子 OH<sup>−</sup>。'),
 ('All representative metals form oxides.', '所有代表性金属都形成氧化物。'),
 ('Some of the metals of group 2 also form peroxides, MO<sub>2</sub>, and the metals of group 1 also form peroxides, M<sub>2</sub>O<sub>2</sub>, and superoxides, MO<sub>2</sub>.',
  '第 2 族部分金属还形成过氧化物 MO<sub>2</sub>，第 1 族金属还形成过氧化物 M<sub>2</sub>O<sub>2</sub> 与超氧化物 MO<sub>2</sub>。'),
]))
put('fs-idm7884928', [
 ('It is possible to produce the oxides of most representative metals by heating the corresponding hydroxides (forming the oxide and gaseous water) or carbonates (forming the oxide and gaseous CO<sub>2</sub>).',
  '加热相应的氢氧化物（生成氧化物和水蒸气）或碳酸盐（生成氧化物和 CO<sub>2</sub> 气体），可制得大多数代表性金属的氧化物。'),
])
put('fs-idp19845744', [
 ('Thus, Tl<sub>2</sub>O, PbO, and Bi<sub>2</sub>O<sub>3</sub> form when burning thallium, lead, and bismuth, respectively.',
  '因此铊、铅、铋燃烧分别生成 Tl<sub>2</sub>O、PbO 和 Bi<sub>2</sub>O<sub>3</sub>。'),
 ('For example, SnO<sub>2</sub> forms from burning tin.', '例如锡燃烧生成 SnO<sub>2</sub>。'),
])
put('fs-idp88647200', [
 ('With the exception of the very insoluble aluminum oxide, Al<sub>2</sub>O<sub>3</sub>, tin(IV), SnO<sub>2</sub>, and lead(IV), PbO<sub>2</sub>, the oxides of the representative metals react with acids to form salts.',
  '除极难溶的氧化铝 Al<sub>2</sub>O<sub>3</sub>、锡(IV)氧化物 SnO<sub>2</sub> 和铅(IV)氧化物 PbO<sub>2</sub> 外，代表性金属氧化物均与酸反应生成盐。'),
])
put('fs-idm68622384', [
 ('Calcium oxide, CaO, is made by heating calcium carbonate, CaCO<sub>3</sub>, which is widely and inexpensively available as limestone or oyster shells:',
  '氧化钙 CaO 由加热碳酸钙 CaCO<sub>3</sub> 制得，后者以石灰石或牡蛎壳形式廉价易得：'),
])
put('fs-idp49770160', [
 ('Although this decomposition reaction is reversible, it is possible to obtain a 100% yield of CaO by allowing the CO<sub>2</sub> to escape.',
  '尽管该分解反应可逆，但让 CO<sub>2</sub> 逸出即可获得 100% 产率的 CaO。'),
])
put('fs-idp440288', [
 ('Both CaO and Ca(OH)<sub>2</sub> are useful as bases; they accept protons and neutralize acids.',
  'CaO 与 Ca(OH)<sub>2</sub> 都可用作碱；它们接受质子并中和酸。'),
])
put('fs-idp148730400', [
 ('Alumina (Al<sub>2</sub>O<sub>3</sub>) occurs in nature as the mineral corundum, a very hard substance used as an abrasive for grinding and polishing.',
  '氧化铝（Al<sub>2</sub>O<sub>3</sub>）在自然界以刚玉矿物形式存在，硬度很高，用作研磨和抛光磨料。'),
])
put('fs-idp65527104', [
 ('Hydrogen peroxide, H<sub>2</sub>O<sub>2</sub>, prepared from metal peroxides, is an important bleach and disinfectant.',
  '由金属过氧化物制得的过氧化氢 H<sub>2</sub>O<sub>2</sub> 是重要的漂白剂和消毒剂。'),
])
put('fs-idp37808960', [
 ('With an excess of oxygen, the superoxides KO<sub>2</sub>, RbO<sub>2</sub>, and CsO<sub>2</sub> form.',
  '氧气过量时则生成超氧化物 KO<sub>2</sub>、RbO<sub>2</sub> 和 CsO<sub>2</sub>。'),
])
put('fs-idm49602000', [
 ('Hydroxides are compounds that contain the OH<sup>−</sup> ion.', '氢氧化物是含 OH<sup>−</sup> 离子的化合物。'),
])
put('fs-idm48473616', [
 ('Most other metal oxides are insoluble and do not form hydroxides in water; however, they are still base anhydrides because they will react with acids.',
  '其他大多数金属氧化物不溶，也不在水中形成氢氧化物；但它们仍属碱酐，因为能与酸反应。'),
])
put('fs-idm33972064', [
 ('Because of its ready availability (from the reaction of water with calcium oxide prepared by the decomposition of limestone, CaCO<sub>3</sub>), low cost, and activity, calcium hydroxide is used extensively in commercial applications needing a cheap, strong base.',
  '氢氧化钙来源便利（由石灰石 CaCO<sub>3</sub> 分解所得氧化钙与水反应制得）、价格低廉且活性好，广泛用于需要廉价强碱的商业用途。'),
])
put('fs-idm56502208', [
 ('The overall result is the conversion of the aqueous solution of NaCl to an aqueous solution of NaOH, gaseous Cl<sub>2</sub>, and gaseous H<sub>2</sub>:',
  '总结果是将 NaCl 水溶液转化为 NaOH 溶液、气态 Cl<sub>2</sub> 和气态 H<sub>2</sub>：'),
])
put('fs-idm14503248', [
 ('Fluorine will combine with oxygen to form fluorides such as OF<sub>2</sub>, where the oxygen has a 2+-oxidation state.',
  '氟与氧化合形成氟化物如 OF<sub>2</sub>，其中氧呈 +2 氧化态。'),
])
put('fs-idm62637712', [
 ('The two common oxides of sulfur are sulfur dioxide, SO<sub>2</sub>, and sulfur trioxide, SO<sub>3</sub>.',
  '硫的两种常见氧化物是二氧化硫 SO<sub>2</sub> 和三氧化硫 SO<sub>3</sub>。'),
])
put('fs-idm30601216', tr(by['fs-idm30601216'], [
 ('Commercial production of sulfur dioxide is from either burning sulfur or roasting sulfide ores such as ZnS, FeS<sub>2</sub>, and Cu<sub>2</sub>S in air.',
  '工业上通过燃烧硫或在空气中焙烧 ZnS、FeS<sub>2</sub>、Cu<sub>2</sub>S 等硫化物矿制备二氧化硫。'),
 ('(Roasting, which forms the metal oxide, is the first step in the separation of many metals from their ores.)',
  '（焙烧生成金属氧化物，是从矿石中分离许多金属的第一步。）'),
 ('A convenient method for preparing sulfur dioxide in the laboratory is by the action of a strong acid on either sulfite salts containing the ',
  '实验室中便捷的制法是用强酸作用于含 '),
 (' ion or hydrogen sulfite salts containing ', ' 离子的亚硫酸盐，或含 '),
 (' Sulfurous acid, H<sub>2</sub>SO<sub>3</sub>, forms first, but quickly decomposes into sulfur dioxide and water.',
  ' 的亚硫酸氢盐。先生成亚硫酸 H<sub>2</sub>SO<sub>3</sub>，但很快分解为二氧化硫和水。'),
 ('Sulfur dioxide also forms when many reducing agents react with hot, concentrated sulfuric acid.',
  '许多还原剂与热浓硫酸反应也生成二氧化硫。'),
 ('Sulfur trioxide forms slowly when heating sulfur dioxide and oxygen together, and the reaction is exothermic:',
  '将二氧化硫与氧气共热缓慢生成三氧化硫，该反应放热：'),
]))
put('fs-idp54699968', [
 ('Sulfur dioxide is a gas at room temperature, and the SO<sub>2</sub> molecule is bent.',
  '室温下二氧化硫为气体，SO<sub>2</sub> 分子呈弯曲形。'),
 ('In the vapor state, its molecules are single SO<sub>3</sub> units (shown in ',
  '气态时其分子为单个 SO<sub>3</sub> 单元（示于'),
 ('Figure 18.48', '图 18.48'),
 ('), but in the solid state, SO<sub>3</sub> exists in several polymeric forms.',
  '），但固态 SO<sub>3</sub> 以多种聚合形式存在。'),
])
put('fs-idm61348288', [
 ('Nitrogen pentaoxide, N<sub>2</sub>O<sub>5</sub>, and NO<sub>2</sub> react with water to form nitric acid, HNO<sub>3</sub>.',
  '五氧化二氮 N<sub>2</sub>O<sub>5</sub> 和 NO<sub>2</sub> 与水反应生成硝酸 HNO<sub>3</sub>。'),
 (' as ', '，称其为'),
 (' (meaning "strong water").', '（意为“强水”）。'),
 ('There are tremendous deposits of Chile saltpeter, NaNO<sub>3</sub>, in the desert region near the boundary of Chile and Peru.',
  '智利与秘鲁边界附近的沙漠地区有巨大的智利硝石 NaNO<sub>3</sub> 矿藏。'),
 ('Bengal saltpeter, KNO<sub>3</sub>, occurs in India and in other countries of the Far East.',
  '孟加拉硝石 KNO<sub>3</sub> 产于印度及远东其他国家。'),
])
put('fs-idp16395920', [
 ('The ', ''),
 ('Ostwald process', '奥斯特瓦尔德法'),
 (' is the commercial method for producing nitric acid.', '是工业上生产硝酸的方法。'),
 ('This process involves the oxidation of ammonia to nitric oxide, NO; oxidation of nitric oxide to nitrogen dioxide, NO<sub>2</sub>; and further oxidation and hydration of nitrogen dioxide to form nitric acid:',
  '该过程包括氨氧化为一氧化氮 NO、一氧化氮氧化为二氧化氮 NO<sub>2</sub>，以及二氧化氮进一步氧化并水合生成硝酸：'),
])
put('fs-idm385968', [
 ('However, it is often yellow or brown in color because NO<sub>2</sub> forms as the acid decomposes.',
  '但由于分解产生 NO<sub>2</sub>，常呈黄色或棕色。'),
])
put('fs-idp47264016', [
 ('The action of nitric acid on a metal rarely produces H<sub>2</sub> (by reduction of H<sup>+</sup>) in more than small amounts.',
  '硝酸作用于金属时，很少产生超过微量的 H<sub>2</sub>（由 H<sup>+</sup> 还原而来）。'),
])
put('fs-idm58177632', [
 ('Nonmetallic elements, such as sulfur, carbon, iodine, and phosphorus, undergo oxidation by concentrated nitric acid to their oxides or oxyacids, with the formation of NO<sub>2</sub>:',
  '硫、碳、碘、磷等非金属元素被浓硝酸氧化为氧化物或含氧酸，同时生成 NO<sub>2</sub>：'),
])
put('fs-idm58939888', [
 ('The reaction of N<sub>2</sub>O<sub>3</sub> with water gives a pale blue solution of nitrous acid, HNO<sub>2</sub>.',
  'N<sub>2</sub>O<sub>3</sub> 与水反应生成淡蓝色的亚硝酸 HNO<sub>2</sub> 溶液。'),
])
put('fs-idp79466448', [
 ('Sodium nitrite, NaNO<sub>2</sub>, is an additive to meats such as hot dogs and cold cuts.',
  '亚硝酸钠 NaNO<sub>2</sub> 是热狗、熟肉等肉制品的添加剂。'),
])
put('fs-idp99137072', [
 ('Pure orthophosphoric acid, H<sub>3</sub>PO<sub>4</sub> (shown in ', '纯正磷酸 H<sub>3</sub>PO<sub>4</sub>（示于'),
 ('Figure 18.52', '图 18.52'),
 ('), forms colorless, deliquescent crystals that melt at 42 °C.',
  '）形成无色易潮解的晶体，熔点 42 °C。'),
])
put('fs-idm60228576', [
 ('Dilution of the products with water, followed by filtration to remove calcium sulfate, gives a dilute acid solution contaminated with calcium dihydrogen phosphate, Ca(H<sub>2</sub>PO<sub>4</sub>)<sub>2</sub>, and other compounds associated with calcium phosphate rock.',
  '产物用水稀释后过滤除去硫酸钙，得到含磷酸二氢钙 Ca(H<sub>2</sub>PO<sub>4</sub>)<sub>2</sub> 及磷酸钙矿伴生杂质的稀酸溶液。'),
 ('It is possible to prepare pure orthophosphoric acid by dissolving P<sub>4</sub>O<sub>10</sub> in water.',
  '将 P<sub>4</sub>O<sub>10</sub> 溶于水可制得纯正磷酸。'),
])
put('fs-idp83768768', [
 ('The action of water on P<sub>4</sub>O<sub>6</sub>, PCl<sub>3</sub>, PBr<sub>3</sub>, or PI<sub>3</sub> forms phosphorous acid, H<sub>3</sub>PO<sub>3</sub> (shown in ',
  '水与 P<sub>4</sub>O<sub>6</sub>、PCl<sub>3</sub>、PBr<sub>3</sub> 或 PI<sub>3</sub> 作用生成亚磷酸 H<sub>3</sub>PO<sub>3</sub>（示于'),
 ('Figure 18.53', '图 18.53'),
 ('). The best method for preparing pure phosphorous acid is by hydrolyzing phosphorus trichloride:',
  '）。制备纯亚磷酸的最佳方法是水解三氯化磷：'),
])
put('fs-idm1538016', [
 ('The preparation of sulfuric acid, H<sub>2</sub>SO<sub>4</sub> (shown in ', '硫酸 H<sub>2</sub>SO<sub>4</sub>（示于'),
 ('Figure 18.54', '图 18.54'),
 ('), begins with the oxidation of sulfur to sulfur trioxide and then converting the trioxide to sulfuric acid.',
  '）的制备先将硫氧化为三氧化硫，再将三氧化硫转化为硫酸。'),
 ('Acid of this concentration boils at 338 °C without further change in concentration (a constant boiling solution) and is commercially concentrated H<sub>2</sub>SO<sub>4</sub>.',
  '该浓度硫酸在 338 °C 沸腾且浓度不再变化（恒沸溶液），即市售浓硫酸 H<sub>2</sub>SO<sub>4</sub>。'),
])
put('fs-idm8078544', [
 ('Being a diprotic acid, sulfuric acid forms both sulfates, such as Na<sub>2</sub>SO<sub>4</sub>, and hydrogen sulfates, such as NaHSO<sub>4</sub>.',
  '作为二元酸，硫酸既形成硫酸盐（如 Na<sub>2</sub>SO<sub>4</sub>），也形成硫酸氢盐（如 NaHSO<sub>4</sub>）。'),
])
put('fs-idp20480', tr(by['fs-idp20480'], [
 ('Among the important sulfates are Na<sub>2</sub>SO<sub>4</sub>⋅10H<sub>2</sub>O and Epsom salts, MgSO<sub>4</sub>⋅7H<sub>2</sub>O.',
  '重要硫酸盐包括 Na<sub>2</sub>SO<sub>4</sub>⋅10H<sub>2</sub>O 和泻盐 MgSO<sub>4</sub>⋅7H<sub>2</sub>O。'),
 ('Because the ', '由于 '),
 (' ion is an acid, hydrogen sulfates, such as NaHSO<sub>4</sub>, exhibit acidic behavior, and this compound is the primary ingredient in some household cleansers.',
  ' 离子呈酸性，硫酸氢盐（如 NaHSO<sub>4</sub>）表现酸性，该化合物是某些家用清洁剂的主要成分。'),
]))
put('fs-idp48096528', tr(by['fs-idp48096528'], [
 ('Hot, concentrated sulfuric acid is an oxidizing agent.', '热的浓硫酸是氧化剂。'),
 ('Depending on its concentration, the temperature, and the strength of the reducing agent, sulfuric acid oxidizes many compounds and, in the process, undergoes reduction to SO<sub>2</sub>, ',
  '视浓度、温度及还原剂强弱而定，硫酸可氧化许多化合物，自身被还原为 SO<sub>2</sub>、'),
 (' ', '、'),
 (' S, H<sub>2</sub>S<sub>,</sub> or S<sup>2−</sup>.', ' S、H<sub>2</sub>S 或 S<sup>2−</sup>。'),
]))
put('fs-idm4279232', tr(by['fs-idm4279232'], [
 ('Sulfur dioxide dissolves in water to form a solution of sulfurous acid, as expected for the oxide of a nonmetal.',
  '二氧化硫溶于水形成亚硫酸溶液，这符合非金属氧化物的特征。'),
 ('Sulfurous acid is unstable, and it is not possible to isolate anhydrous H<sub>2</sub>SO<sub>3</sub>.',
  '亚硫酸不稳定，无法分离出无水 H<sub>2</sub>SO<sub>3</sub>。'),
 ('Heating a solution of sulfurous acid expels the sulfur dioxide.', '加热亚硫酸溶液会驱出二氧化硫。'),
 ('Like other diprotic acids, sulfurous acid ionizes in two steps: The hydrogen sulfite ion, ',
  '与其他二元酸一样，亚硫酸分两步电离：生成亚硫酸氢根 '),
 (' and the sulfite ion, ', ' 与亚硫酸根 '),
 (' form.', '。'),
 ('Sulfurous acid is a moderately strong acid.', '亚硫酸是中等强度酸。'),
 ('Ionization is about 25% in the first stage, but it is much less in the second (', '第一步电离约 25%，第二步小得多（'),
 (' and ', ' 与 '),
 (').', '）。'),
]))
put('fs-idp145310240', [
 ('These salts also form from the reaction of SO<sub>2</sub> with oxides and hydroxides.',
  '这些盐也可由 SO<sub>2</sub> 与氧化物或氢氧化物反应生成。'),
])
put('fs-idm47315952', [
 ('The compounds HXO, HXO<sub>2</sub>, HXO<sub>3</sub>, and HXO<sub>4</sub>, where X represents Cl, Br, or I, are the hypohalous, halous, halic, and perhalic acids, respectively.',
  '化合物 HXO、HXO<sub>2</sub>、HXO<sub>3</sub> 和 HXO<sub>4</sub>（X 为 Cl、Br 或 I）分别为次卤酸、亚卤酸、卤酸和高卤酸。'),
 (' lists the known acids, and, where known, their pK<sub>a</sub> values are given in parentheses.',
  '列出了已知酸，已知者括号内给出其 pK<sub>a</sub> 值。'),
])
tab = by['fs-idp152462192']
for a, b in [
 ('This table has five columns and six rows.', '本表有五列六行。'),
 ('The first row is a header row, and it labels each column: ', '第一行为表头，各列标注：'),
 ('Under the “Name” column are the following: hypohalous, halous, halic, perhalic, and paraperhalic.',
  '“名称”列依次为次卤酸、亚卤酸、卤酸、高卤酸和高高卤酸。'),
 ('Under the “Fluorine” column is H O F and the rest of the rows are empty.', '“氟”列仅有 HOF，其余为空。'),
 ('Under the “Chlorine” column are: ', '“氯”列依次为：'),
 ('Under the “Bromine” column are: ', '“溴”列依次为：'),
 ('Under the “Iodine” column are: ', '“碘”列依次为：'),
 ('>hypohalous<', '>次卤酸<'), ('>halous<', '>亚卤酸<'), ('>halic<', '>卤酸<'), ('>perhalic<', '>高卤酸<'), ('>paraperhalic<', '>高高卤酸<'),
 ('>Name<', '>名称<'), ('>Fluorine<', '>氟<'), ('>Chlorine<', '>氯<'), ('>Bromine<', '>溴<'), ('>Iodine<', '>碘<'),
]:
    assert a in tab, a
    tab = tab.replace(a, b)
put('fs-idp152462192', tab)
put('fs-idm52966960', [
 ('The addition of base to solutions of the hypohalous acids produces solutions of salts containing the basic hypohalite ions, OX<sup>−</sup>.',
  '向次卤酸溶液中加碱，得到含碱性次卤酸根 OX<sup>−</sup> 的盐溶液。'),
])
put('fs-idm9228176', [
 ('The only definitely known halous acid is chlorous acid, HClO<sub>2</sub>, obtained by the reaction of barium chlorite with dilute sulfuric acid:',
  '唯一确知的亚卤酸是亚氯酸 HClO<sub>2</sub>，由亚氯酸钡与稀硫酸反应制得：'),
])
put('fs-idm3702800', [
 ('Filtering the insoluble barium sulfate leaves a solution of HClO<sub>2</sub>.',
  '滤去不溶的硫酸钡，得到 HClO<sub>2</sub> 溶液。'),
])
put('fs-idp60019552', [
 ('Chloric acid, HClO<sub>3</sub>, and bromic acid, HBrO<sub>3</sub>, are stable only in solution.',
  '氯酸 HClO<sub>3</sub> 和溴酸 HBrO<sub>3</sub> 只在溶液中稳定。'),
 ('The reaction of iodine with concentrated nitric acid produces stable white iodic acid, HIO<sub>3</sub>:',
  '碘与浓硝酸反应生成稳定的白色碘酸 HIO<sub>3</sub>：'),
])
put('fs-idm25050720', [
 ('Perchloric acid, HClO<sub>4</sub>, forms when treating a perchlorate, such as potassium perchlorate, with sulfuric acid under reduced pressure.',
  '减压条件下用硫酸处理高氯酸盐（如高氯酸钾）可生成高氯酸 HClO<sub>4</sub>。'),
 ('The HClO<sub>4</sub> can be distilled from the mixture:', '可从混合物中蒸馏出 HClO<sub>4</sub>：'),
])
put('CNX_Chem_18_09_CaOH2', tr_fig(by['CNX_Chem_18_09_CaOH2'],
 '碳酸钙 CaCO<sub>3</sub> 可作为抗酸药服用，以中和胃酸。（来源：“Midnightcomm”/Wikimedia Commons）',
 '照片：一只侧放的瓶子，正面写着“抗酸片”，瓶口散出多种颜色的圆形药片。'))

json.dump(zh, open('/tmp/b52_18_9_final.json','w'), ensure_ascii=False, indent=2)
print('final blocks', len(zh))
