# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from helpers import load_page
from b52_helpers import tr, tr_fig

slug = '18-9-occurrence-preparation-and-compounds-of-oxygen'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = {
 'title-' + slug: '<h2 data-type="document-title"><span class="os-number">18</span> <span class="os-text">18.9 氧的存在、制备与化合物</span></h2>',
 'abstract-1': '<p>学完本节后，你将能够：</p>',
 'abstract-2': '<ul><li>描述氧的性质、制备与化合物</li><li>描述若干代表性金属氧化物、过氧化物与氢氧化物的制备、性质与用途</li></ul>',
 'page_a8895b18-d450-4bf2-a847-ccfab75780ec_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_a8895b18-d450-4bf2-a847-ccfab75780ec_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">18.9</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">氧的存在、制备与化合物</span></h2>',
 'para-00001': '<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001': '<ul id="list-00001"><li>描述氧的性质、制备与化合物</li>\n<li>描述若干代表性金属氧化物、过氧化物与氢氧化物的制备、性质与用途</li></ul>',
}
def put(bid, pairs):
    if isinstance(pairs, str):
        zh[bid] = pairs
    else:
        zh[bid] = tr(by[bid], pairs)

put('fs-idp152721184', [
 ('Oxygen is the most abundant element on the earth’s crust.', '氧是地壳中含量最丰富的元素。'),
 ('The earth’s surface is composed of the crust, atmosphere, and hydrosphere.', '地球表面由地壳、大气圈和水圈组成。'),
 ('About 50% of the mass of the earth’s crust consists of oxygen (combined with other elements, principally silicon).', '地壳质量约 50% 为氧（与其他元素结合，主要是硅）。'),
 ('Oxygen occurs as O<sub>2</sub> molecules and, to a limited extent, as O<sub>3</sub> (ozone) molecules in air.', '空气中氧以 O<sub>2</sub> 分子存在，少量以 O<sub>3</sub>（臭氧）分子存在。'),
 ('It forms about 20% of the mass of the air.', '氧约占空气质量的 20%。'),
 ('About 89% of water by mass consists of combined oxygen.', '水按质量计约 89% 为化合态氧。'),
 ('In combination with carbon, hydrogen, and nitrogen, oxygen is a large part of plants and animals.', '氧与碳、氢、氮结合，构成动植物的大部分质量。'),
])
put('fs-idp65251648', [
 ('Oxygen is a colorless, odorless, and tasteless gas at ordinary temperatures.', '通常温度下氧是无色、无味、无臭的气体。'),
 ('It is slightly denser than air.', '其密度略大于空气。'),
 ('Although it is only slightly soluble in water (49 mL of gas dissolves in 1 L at STP), oxygen’s solubility is very important to aquatic life.', '尽管氧在水中溶解度不大（标准状况下 1 L 水溶解 49 mL 气体），但这一溶解度对水生生物至关重要。'),
])
put('fs-idm27751680', [
 ('Most of the oxygen isolated commercially comes from air and the remainder from the electrolysis of water.', '工业制得的氧大部分来自空气，其余来自电解水。'),
 ('The separation of oxygen from air begins with cooling and compressing the air until it liquefies.', '从空气中分离氧，先将空气冷却压缩至液化。'),
 ('As liquid air warms, oxygen with its higher boiling point (90 K) separates from nitrogen, which has a lower boiling point (77 K).', '液态空气升温时，沸点较高的氧（90 K）与沸点较低的氮（77 K）分离。'),
 ('It is possible to separate the other components of air at the same time based on differences in their boiling points.', '同时还可依据沸点差异分离空气中的其他组分。'),
])
put('fs-idp51527296', [
 ('Oxygen is essential in combustion processes such as the burning of fuels.', '氧在燃料燃烧等过程中必不可少。'),
 ('Plants and animals use the oxygen from the air in respiration.', '动植物在呼吸作用中利用空气中的氧。'),
 ('The administration of oxygen-enriched air is an important medical practice when a patient is receiving an inadequate supply of oxygen because of shock, pneumonia, or some other illness.', '当患者因休克、肺炎或其他疾病供氧不足时，给予富氧空气是重要的医疗措施。'),
])
put('fs-idp11224512', [
 ('The chemical industry employs oxygen for oxidizing many substances.', '化学工业用氧氧化许多物质。'),
 ('A significant amount of oxygen produced commercially is important in the removal of carbon from iron during steel production.', '大量工业氧用于炼钢时脱除铁中的碳。'),
 ('Large quantities of pure oxygen are also necessary in metal fabrication and in the cutting and welding of metals with oxyhydrogen and oxyacetylene torches.', '金属加工以及氢氧焰、氧乙炔焰切割和焊接金属也需要大量纯氧。'),
])
put('fs-idp113966704', [
 ('Liquid oxygen is important to the space industry.', '液氧对航天工业十分重要。'),
 ('It is an oxidizing agent in rocket engines.', '它是火箭发动机中的氧化剂。'),
 ('It is also the source of gaseous oxygen for life support in space.', '也是航天生命保障系统气态氧的来源。'),
])
put('fs-idp21114016', [
 ('As we know, oxygen is very important to life.', '众所周知，氧对生命至关重要。'),
 ('The energy required for the maintenance of normal body functions in human beings and in other organisms comes from the slow oxidation of chemical compounds.', '人类及其他生物维持正常生理功能所需的能量，来自化合物的缓慢氧化。'),
 ('Oxygen is the final oxidizing agent in these reactions.', '氧是这些反应中的最终氧化剂。'),
 ('In humans, oxygen passes from the lungs into the blood, where it combines with hemoglobin, producing oxyhemoglobin.', '在人体内，氧由肺进入血液，与血红蛋白结合生成氧合血红蛋白。'),
 ('In this form, blood transports the oxygen to tissues, where it is transferred to cells and used as a chemical oxidant, yielding as ultimate products carbon dioxide and water.', '血液以此形式将氧输送至组织，再转移到细胞中作为化学氧化剂，最终生成二氧化碳和水。'),
 ('The blood carries the carbon dioxide through the veins to the lungs, where the blood releases the carbon dioxide and collects another supply of oxygen.', '血液经静脉将二氧化碳送回肺部，释放二氧化碳并再次摄取氧。'),
 ('Digestion and assimilation of food regenerate the materials consumed by oxidation in the body; the energy liberated is the same as if the food burned outside the body.', '食物的消化与吸收补充了体内氧化消耗的物质；释放的能量与食物在体外燃烧时相同。'),
])
put('fs-idm4087072', [
 ('Green plants continually replenish the oxygen in the atmosphere by a process called ', '绿色植物通过称为'),
 ('photosynthesis', '光合作用'),
 ('. The products of photosynthesis may vary, but, in general, the process converts carbon dioxide and water into glucose (a sugar) and oxygen using the energy of light:', '的过程不断补充大气中的氧。光合作用的产物可能有所不同，但总体上该过程利用光能将二氧化碳和水转化为葡萄糖（一种糖）与氧气：'),
])
put('fs-idp139331168', [
 ('Thus, the oxygen that became carbon dioxide and water by the metabolic processes in plants and animals returns to the atmosphere by photosynthesis.', '因此，动植物代谢过程中转化为二氧化碳和水的氧，又通过光合作用回到大气中。'),
])
put('fs-idm13883760', [
 ('When dry oxygen is passed between two electrically charged plates, ', '当干燥氧气通过两块带电电极板之间时，生成'),
 ('ozone', '臭氧'),
 (' (O<sub>3</sub>, illustrated in ', '（O<sub>3</sub>，示于'),
 ('Figure 18.42', '图 18.42'),
 ('), an allotrope of oxygen possessing a distinctive odor, forms.', '），这是具有特殊气味的氧的同素异形体。'),
 ('The formation of ozone from oxygen is an endothermic reaction, in which the energy comes from an electrical discharge, heat, or ultraviolet light:', '氧生成臭氧是吸热反应，能量来自放电、热或紫外光：'),
])
put('fs-idp152283536', [
 ('The sharp odor associated with sparking electrical equipment is due, in part, to ozone.', '电器打火时产生的刺鼻气味部分来自臭氧。'),
])
put('CNX_Chem_18_09_Ozone', tr_fig(by['CNX_Chem_18_09_Ozone'],
 '图示弯曲的臭氧 O<sub>3</sub> 分子以及描述其成键所需的共振结构。',
 '空间填充模型显示三个标为“O”的原子连成三角形；下方以双向箭头连接两个路易斯结构：左侧为中心带一对孤对电子的氧与左侧带两对孤对电子的氧形成双键、与右侧带三对孤对电子的氧形成单键；右侧为左侧的镜像。'))
put('fs-idp113935824', [
 ('Ozone forms naturally in the upper atmosphere by the action of ultraviolet light from the sun on the oxygen there.', '高层大气中，太阳紫外光作用于氧气自然生成臭氧。'),
 ('Most atmospheric ozone occurs in the stratosphere, a layer of the atmosphere extending from about 10 to 50 kilometers above the earth’s surface.', '大部分大气臭氧位于平流层，即地表上方约 10 至 50 公里的大气层。'),
 ('This ozone acts as a barrier to harmful ultraviolet light from the sun by absorbing it via a chemical decomposition reaction:', '该臭氧通过化学分解反应吸收有害紫外光，构成屏障：'),
])
put('fs-idp7852816', [
 ('The reactive oxygen atoms recombine with molecular oxygen to complete the ozone cycle.', '活泼氧原子与氧分子重新结合，完成臭氧循环。'),
 ('The presence of stratospheric ozone decreases the frequency of skin cancer and other damaging effects of ultraviolet radiation.', '平流层臭氧的存在降低了皮肤癌及紫外辐射其他危害的发生率。'),
 ('It has been clearly demonstrated that chlorofluorocarbons, CFCs (known commercially as Freons), which were present as aerosol propellants in spray cans and as refrigerants, caused depletion of ozone in the stratosphere.', '已明确证实，曾用作气溶胶推进剂和制冷剂的氯氟烃 CFC（商品名氟利昂）造成平流层臭氧损耗。'),
 ('This occurred because ultraviolet light also causes CFCs to decompose, producing atomic chlorine.', '这是因为紫外光也使 CFC 分解，产生氯原子。'),
 ('The chlorine atoms react with ozone molecules, resulting in a net removal of O<sub>3</sub> molecules from stratosphere.', '氯原子与臭氧分子反应，导致平流层中 O<sub>3</sub> 分子净减少。'),
 ('This process is explored in detail in our coverage of chemical kinetics.', '该过程将在化学动力学部分详细讨论。'),
 ('There is a worldwide effort to reduce the amount of CFCs used commercially, and the ozone hole is already beginning to decrease in size as atmospheric concentrations of atomic chlorine decrease.', '全球正努力减少 CFC 的商业用量，随着大气中氯原子浓度下降，臭氧空洞已开始缩小。'),
 ('While ozone in the stratosphere helps protect us, ozone in the troposphere is a problem.', '平流层臭氧保护我们，而对流层臭氧却是个问题。'),
 ('This ozone is a toxic component of photochemical smog.', '对流层臭氧是光化学烟雾的有毒组分。'),
])
put('fs-idp147670496', [
 ('The uses of ozone depend on its reactivity with other substances.', '臭氧的用途取决于它与其他物质的反应活性。'),
 ('It can be used as a bleaching agent for oils, waxes, fabrics, and starch: It oxidizes the colored compounds in these substances to colorless compounds.', '它可用作油、蜡、织物和淀粉的漂白剂：将这些物质中的有色化合物氧化为无色化合物。'),
 ('It is an alternative to chlorine as a disinfectant for water.', '它可替代氯用作水的消毒剂。'),
])
put('blk-00001', '<h3 data-type="title">反应</h3>')
put('fs-idp69945600', [
 ('Elemental oxygen is a strong oxidizing agent.', '单质氧是强氧化剂。'),
 ('It reacts with most other elements and many compounds.', '它与大多数其他元素及许多化合物反应。'),
])
put('blk-00003', '<h4 data-type="title">与单质反应</h4>')
put('fs-idm69360784', [
 ('Oxygen reacts directly at room temperature or at elevated temperatures with all other elements except the noble gases, the halogens, and few second- and third-row transition metals of low reactivity (those with higher reduction potentials than copper).', '在室温或高温下，氧能与除稀有气体、卤素以及少数活性较低的第二、第三过渡系金属（还原电位高于铜者）之外的所有元素直接反应。'),
 ('Rust is an example of the reaction of oxygen with iron.', '铁锈就是氧与铁反应的例子。'),
 ('The more active metals form peroxides or superoxides.', '较活泼的金属生成过氧化物或超氧化物。'),
 ('Less active metals and the nonmetals give oxides.', '较不活泼的金属和非金属生成氧化物。'),
 ('Two examples of these reactions are:', '这类反应的两个例子是：'),
])
put('blk-00005', '<h4 data-type="title">与化合物反应</h4>')
put('fs-idp29605072', [
 ('Elemental oxygen also reacts with some compounds.', '单质氧也与某些化合物反应。'),
 ('If it is possible to oxidize any of the elements in a given compound, further oxidation by oxygen can occur.', '只要某化合物中仍有元素可被氧化，就可能继续被氧氧化。'),
 ('For example, hydrogen sulfide, H<sub>2</sub>S, contains sulfur with an oxidation state of 2−.', '例如硫化氢 H<sub>2</sub>S 中硫的氧化态为 −2。'),
 ('Because the sulfur does not exhibit its maximum oxidation state, we would expect H<sub>2</sub>S to react with oxygen.', '由于该硫未达最高氧化态，预计 H<sub>2</sub>S 会与氧反应。'),
 ('It does, yielding water and sulfur dioxide.', '确实如此，生成水和二氧化硫。'),
 ('The reaction is:', '反应为：'),
])
put('blk-00007', '<h3 data-type="title">氧化物、过氧化物与氢氧化物</h3>')
put('fs-idp94807728', tr(by['fs-idp94807728'], [
 ('Compounds of the representative metals with oxygen fall into three categories: ', '代表性金属与氧形成的化合物分为三类：'),
 ('oxides', '氧化物'),
 (', containing oxide ions, O<sup>2−</sup>; ', '，含氧离子 O<sup>2−</sup>；'),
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
 ('Some of the metals of group 2 also form peroxides, MO<sub>2</sub>, and the metals of group 1 also form peroxides, M<sub>2</sub>O<sub>2</sub>, and superoxides, MO<sub>2</sub>.', '第 2 族部分金属还形成过氧化物 MO<sub>2</sub>，第 1 族金属还形成过氧化物 M<sub>2</sub>O<sub>2</sub> 与超氧化物 MO<sub>2</sub>。'),
]))
put('blk-00009', '<h4 data-type="title">氧化物</h4>')
put('fs-idm7884928', [
 ('It is possible to produce the oxides of most representative metals by heating the corresponding hydroxides (forming the oxide and gaseous water) or carbonates (forming the oxide and gaseous CO<sub>2</sub>).', '加热相应的氢氧化物（生成氧化物和水蒸气）或碳酸盐（生成氧化物和 CO<sub>2</sub> 气体），可制得大多数代表性金属的氧化物。'),
 ('Equations for example reactions are:', '示例反应方程式如下：'),
])
put('fs-idp15533664', [
 ('However, alkali metal salts generally are very stable and do not decompose easily when heated.', '不过碱金属盐通常很稳定，受热不易分解。'),
 ('Alkali metal oxides result from the oxidation-reduction reactions created by heating nitrates or hydroxides with the metals.', '碱金属氧化物由硝酸盐或氢氧化物与金属共热发生氧化还原反应制得。'),
 ('Equations for sample reactions are:', '示例反应方程式如下：'),
])
put('fs-idp19845744', [
 ('With the exception of mercury(II) oxide, it is possible to produce the oxides of the metals of groups 2–15 by burning the corresponding metal in air.', '除氧化汞(II)外，第 2～15 族金属的氧化物可由相应金属在空气中燃烧制得。'),
 ('The heaviest member of each group, the member for which the inert pair effect is most pronounced, forms an oxide in which the oxidation state of the metal ion is two less than the group oxidation state (inert pair effect).', '每族中最重的元素惰性电子对效应最显著，形成氧化物时金属离子的氧化态比族氧化态低 2（惰性电子对效应）。'),
 ('Thus, Tl<sub>2</sub>O, PbO, and Bi<sub>2</sub>O<sub>3</sub> form when burning thallium, lead, and bismuth, respectively.', '因此铊、铅、铋燃烧分别生成 Tl<sub>2</sub>O、PbO 和 Bi<sub>2</sub>O<sub>3</sub>。'),
 ('The oxides of the lighter members of each group exhibit the group oxidation state.', '各族较轻元素形成的氧化物表现族氧化态。'),
 ('For example, SnO<sub>2</sub> forms from burning tin.', '例如锡燃烧生成 SnO<sub>2</sub>。'),
 ('Mercury(II) oxide, HgO, forms slowly when mercury is warmed below 500 °C; it decomposes at higher temperatures.', '汞在 500 °C 以下缓慢加热时生成氧化汞(II) HgO；更高温度下则分解。'),
])
put('fs-idm27686864', [
 ('Burning the members of groups 1 and 2 in air is not a suitable way to form the oxides of these elements.', '在空气中燃烧第 1、2 族元素并不适合制备其氧化物。'),
 ('These metals are reactive enough to combine with nitrogen in the air, so they form mixtures of oxides and ionic nitrides.', '这些金属活泼到能与空气中的氮结合，因而生成氧化物与离子型氮化物的混合物。'),
 ('Several also form peroxides or superoxides when heated in air.', '其中若干金属在空气中加热还会形成过氧化物或超氧化物。'),
])
put('fs-idp88647200', [
 ('Ionic oxides all contain the oxide ion, a very powerful hydrogen ion acceptor.', '离子型氧化物均含氧离子，它是极强的氢离子接受体。'),
 ('With the exception of the very insoluble aluminum oxide, Al<sub>2</sub>O<sub>3</sub>, tin(IV), SnO<sub>2</sub>, and lead(IV), PbO<sub>2</sub>, the oxides of the representative metals react with acids to form salts.', '除极难溶的氧化铝 Al<sub>2</sub>O<sub>3</sub>、锡(IV)氧化物 SnO<sub>2</sub> 和铅(IV)氧化物 PbO<sub>2</sub> 外，代表性金属氧化物均与酸反应生成盐。'),
 ('Some equations for these reactions are:', '部分反应方程式如下：'),
])
put('CNX_Chem_18_09_Limelight', tr_fig(by['CNX_Chem_18_09_Limelight'],
 '氧化钙有许多工业用途。高温加热时会发出强烈的白光。',
 '一张照片显示炽热发光的氧化钙块发出耀眼白光。'))
put('fs-idm68622384', [
 ('Calcium oxide and calcium hydroxide are inexpensive bases used extensively in chemical processing, although most of the useful products prepared from them do not contain calcium.', '氧化钙与氢氧化钙是廉价的碱，广泛用于化工过程，尽管由它们制得的大多数有用产品并不含钙。'),
 ('Calcium oxide, CaO, is made by heating calcium carbonate, CaCO<sub>3</sub>, which is widely and inexpensively available as limestone or oyster shells:', '氧化钙 CaO 由加热碳酸钙 CaCO<sub>3</sub> 制得，后者以石灰石或牡蛎壳形式廉价易得：'),
])
put('fs-idp49770160', [
 ('Although this decomposition reaction is reversible, it is possible to obtain a 100% yield of CaO by allowing the CO<sub>2</sub> to escape.', '尽管该分解反应可逆，但让 CO<sub>2</sub> 逸出即可获得 100% 产率的 CaO。'),
 ('It is possible to prepare calcium hydroxide by the familiar acid-base reaction of a soluble metal oxide with water:', '氢氧化钙可由熟悉的可溶性金属氧化物与水的酸碱反应制得：'),
])
put('fs-idp440288', [
 ('Both CaO and Ca(OH)<sub>2</sub> are useful as bases; they accept protons and neutralize acids.', 'CaO 与 Ca(OH)<sub>2</sub> 都可用作碱；它们接受质子并中和酸。'),
])
put('fs-idp148730400', [
 ('Alumina (Al<sub>2</sub>O<sub>3</sub>) occurs in nature as the mineral corundum, a very hard substance used as an abrasive for grinding and polishing.', '氧化铝（Al<sub>2</sub>O<sub>3</sub>）在自然界以刚玉矿物形式存在，硬度很高，用作研磨和抛光磨料。'),
 ('Corundum is important to the jewelry trade as ruby and sapphire.', '刚玉以红宝石和蓝宝石形式在珠宝业中十分重要。'),
 ('The color of ruby is due to the presence of a small amount of chromium; other impurities produce the wide variety of colors possible for sapphires.', '红宝石的红色来自少量铬杂质；其他杂质使蓝宝石呈现多种颜色。'),
 ('Artificial rubies and sapphires are now manufactured by melting aluminum oxide (melting point = 2050 °C) with small amounts of oxides to produce the desired colors and cooling the melt in such a way as to produce large crystals.', '人造红宝石和蓝宝石通过将氧化铝（熔点 2050 °C）与少量氧化物共熔得到所需颜色，再控制冷却析出大晶体而制得。'),
 ('Ruby lasers use synthetic ruby crystals.', '红宝石激光器使用合成红宝石晶体。'),
])
put('fs-idm78432624', [
 ('Zinc oxide, ZnO, was a useful white paint pigment; however, pollutants tend to discolor the compound.', '氧化锌 ZnO 曾是有用的白色油漆颜料，但污染物易使其变色。'),
 ('The compound is also important in the manufacture of automobile tires and other rubber goods, and in the preparation of medicinal ointments.', '该化合物在汽车轮胎及其他橡胶制品制造、药用软膏配制中也很重要。'),
 ('For example, zinc-oxide-based sunscreens, as shown in ', '例如氧化锌防晒霜（如'),
 ('Figure 18.44', '图 18.44'),
 (', help prevent sunburn.', '所示）有助于防止晒伤。'),
 ('The zinc oxide in these sunscreens is present in the form of very small grains known as nanoparticles.', '这类防晒霜中的氧化锌以称为纳米粒子的极小颗粒形式存在。'),
 ('Lead dioxide is a constituent of charged lead storage batteries.', '二氧化铅是充电态铅蓄电池的组分。'),
 ('Lead(IV) tends to revert to the more stable lead(II) ion by gaining two electrons, so lead dioxide is a powerful oxidizing agent.', '铅(IV)易得到两个电子回到更稳定的铅(II)离子，因此二氧化铅是强氧化剂。'),
])
put('CNX_Chem_18_09_Sunblock', tr_fig(by['CNX_Chem_18_09_Sunblock'],
 '氧化锌保护裸露皮肤免受晒伤。（来源：“osseous”/Flickr 作品改编）',
 '照片显示一个人正将白色乳霜涂抹在腿上。'))
put('blk-00011', '<h4 data-type="title">过氧化物与超氧化物</h4>')
put('fs-idp65527104', [
 ('Peroxides and superoxides are strong oxidizers and are important in chemical processes.', '过氧化物和超氧化物是强氧化剂，在化学过程中很重要。'),
 ('Hydrogen peroxide, H<sub>2</sub>O<sub>2</sub>, prepared from metal peroxides, is an important bleach and disinfectant.', '由金属过氧化物制得的过氧化氢 H<sub>2</sub>O<sub>2</sub> 是重要的漂白剂和消毒剂。'),
 ('Peroxides and superoxides form when the metal or metal oxides of groups 1 and 2 react with pure oxygen at elevated temperatures.', '第 1、2 族金属或其氧化物在高温下与纯氧反应生成过氧化物和超氧化物。'),
 ('Sodium peroxide and the peroxides of calcium, strontium, and barium form by heating the corresponding metal or metal oxide in pure oxygen:', '在纯氧中加热相应的金属或金属氧化物，生成过氧化钠及钙、锶、钡的过氧化物：'),
])
put('fs-idp38768608', [
 ('The peroxides of potassium, rubidium, and cesium can be prepared by heating the metal or its oxide in a carefully controlled amount of oxygen:', '在严格控制量的氧气中加热金属或其氧化物，可制得钾、铷、铯的过氧化物：'),
])
put('fs-idp37808960', [
 ('With an excess of oxygen, the superoxides KO<sub>2</sub>, RbO<sub>2</sub>, and CsO<sub>2</sub> form.', '氧气过量时则生成超氧化物 KO<sub>2</sub>、RbO<sub>2</sub> 和 CsO<sub>2</sub>。'),
 ('For example:', '例如：'),
])
put('blk-00013', '<h4 data-type="title">氢氧化物</h4>')
put('fs-idm49602000', [
 ('Hydroxides are compounds that contain the OH<sup>−</sup> ion.', '氢氧化物是含 OH<sup>−</sup> 离子的化合物。'),
 ('It is possible to prepare these compounds by two general types of reactions.', '可通过两类反应制备这些化合物。'),
 ('Soluble metal hydroxides can be produced by the reaction of the metal or metal oxide with water.', '可溶性金属氢氧化物可由金属或金属氧化物与水反应制得。'),
 ('Insoluble metal hydroxides form when a solution of a soluble salt of the metal combines with a solution containing hydroxide ions.', '不溶性金属氢氧化物由金属可溶性盐溶液与含氢氧根离子的溶液混合生成。'),
])
put('fs-idm36144688', [
 ('With the exception of beryllium and magnesium, the metals of groups 1 and 2 react with water to form hydroxides and hydrogen gas.', '除铍和镁外，第 1、2 族金属与水反应生成氢氧化物和氢气。'),
 ('Examples of such reactions include:', '此类反应的例子包括：'),
])
put('fs-idp83430112', [
 ('However, these reactions can be violent and dangerous; therefore, it is preferable to produce soluble metal hydroxides by the reaction of the respective oxide with water:', '不过这些反应可能剧烈而危险，因此更宜用相应氧化物与水反应制备可溶性金属氢氧化物：'),
])
put('fs-idm48473616', [
 ('Most metal oxides are ', '大多数金属氧化物是'),
 ('base anhydrides', '碱酐'),
 ('. This is obvious for the soluble oxides because they form metal hydroxides.', '。对可溶性氧化物而言这很明显，因为它们生成金属氢氧化物。'),
 ('Most other metal oxides are insoluble and do not form hydroxides in water; however, they are still base anhydrides because they will react with acids.', '其他大多数金属氧化物不溶，也不在水中形成氢氧化物；但它们仍属碱酐，因为能与酸反应。'),
])
put('fs-idm50382768', [
 ('It is possible to prepare the insoluble hydroxides of beryllium, magnesium, and other representative metals by the addition of sodium hydroxide to a solution of a salt of the respective metal.', '向相应金属盐溶液中加入氢氧化钠，可制得铍、镁及其他代表性金属的不溶性氢氧化物。'),
 ('The net ionic equations for the reactions involving a magnesium salt, an aluminum salt, and a zinc salt are:', '镁盐、铝盐和锌盐反应的净离子方程式为：'),
])
put('fs-idp83761344', tr(by['fs-idp83761344'], [
 ('An excess of hydroxide must be avoided when preparing aluminum, gallium, zinc, and tin(II) hydroxides, or the hydroxides will dissolve with the formation of the corresponding complex ions: ', '制备铝、镓、锌和锡(II)的氢氧化物时必须避免氢氧根过量，否则沉淀会溶解生成相应的配离子：'),
 (' and ', ' 和 '),
 (' (see ', '（见'),
 ('Figure 18.45', '图 18.45'),
 ('). The important aspect of complex ions for this chapter is that they form by a Lewis acid-base reaction with the metal being the Lewis acid.', '）。本章关注配离子的要点在于：它们通过路易斯酸碱反应形成，其中金属为路易斯酸。'),
]))
put('CNX_Chem_18_09_ZnHydroxid', tr_fig(by['CNX_Chem_18_09_ZnHydroxid'],
 '(a) 混合 NaOH 与 Zn(NO<sub>3</sub>)<sub>2</sub> 溶液生成 Zn(OH)<sub>2</sub> 白色沉淀。(b) 加入过量 NaOH 后沉淀溶解。（来源：Mark Ott 作品改编）',
 '两张照片：第一张显示标有 NaOH 的试剂瓶和盛有液体的试管，液体中可见白色物质；第二张布置相同，但试管中只剩澄清液体。'))
put('fs-idp107250736', [
 ('Industry uses large quantities of sodium hydroxide as a cheap, strong base.', '工业上大量使用氢氧化钠作为廉价强碱。'),
 ('Sodium chloride is the starting material for the production of NaOH because NaCl is a less expensive starting material than the oxide.', '氯化钠是生产 NaOH 的起始原料，因为 NaCl 比氧化物更便宜。'),
 ('Sodium hydroxide is among the top 10 chemicals in production in the United States, and this production was almost entirely by electrolysis of solutions of sodium chloride.', '氢氧化钠位列美国产量前十的化学品，几乎全部由电解氯化钠溶液制得。'),
 ('This process is the ', '该过程即'),
 ('chlor-alkali process', '氯碱法'),
 (', and it is the primary method for producing chlorine.', '，也是生产氯的主要方法。'),
])
put('fs-idp17934448', [
 ('Sodium hydroxide is an ionic compound and melts without decomposition.', '氢氧化钠是离子化合物，熔化时不分解。'),
 ('It is very soluble in water, giving off a great deal of heat and forming very basic solutions: 40 grams of sodium hydroxide dissolves in only 60 grams of water at 25 °C.', '它极易溶于水，放出大量热并形成强碱性溶液：25 °C 时 40 g 氢氧化钠仅需 60 g 水即可溶解。'),
 ('Sodium hydroxide is employed in the production of other sodium compounds and is used to neutralize acidic solutions during the production of other chemicals such as petrochemicals and polymers.', '氢氧化钠用于生产其他钠化合物，并在石化产品、聚合物等化学品生产中中和酸性溶液。'),
])
put('fs-idm33972064', [
 ('Many of the applications of hydroxides are for the neutralization of acids (such as the antacid shown in ', '氢氧化物的许多用途是中和酸（如'),
 ('Figure 18.46', '图 18.46'),
 (') and for the preparation of oxides by thermal decomposition.', '所示抗酸药）以及通过热分解制备氧化物。'),
 ('An aqueous suspension of magnesium hydroxide constitutes the antacid milk of magnesia.', '氢氧化镁水悬浊液即抗酸药“镁乳”。'),
 ('Because of its ready availability (from the reaction of water with calcium oxide prepared by the decomposition of limestone, CaCO<sub>3</sub>), low cost, and activity, calcium hydroxide is used extensively in commercial applications needing a cheap, strong base.', '氢氧化钙来源便利（由石灰石 CaCO<sub>3</sub> 分解所得氧化钙与水反应制得）、价格低廉且活性好，广泛用于需要廉价强碱的商业用途。'),
 ('The reaction of hydroxides with appropriate acids is also used to prepare salts.', '氢氧化物与适当酸反应也用于制备盐。'),
])
put('CNX_Chem_18_09_CaOH2', tr_fig(by['CNX_Chem_18_09_CaOH2'],
 '碳酸钙 CaCO<sub>3</sub> 可作为抗酸药服用，以中和胃酸。（来源：“Midnightcomm”/Wikimedia Commons）',
 '照片：一只侧放的瓶子，正面写着“抗酸片”，瓶口散出多种颜色的圆形药片。'))
put('blk-00015', '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">氯碱法</span></h4>')
put('fs-idp34680416', [
 ('Although they are very different chemically, there is a link between chlorine and sodium hydroxide because there is an important electrochemical process that produces the two chemicals simultaneously.', '尽管氯和氢氧化钠在化学上差异很大，但二者相互关联，因为有一个重要的电化学过程可同时制得这两种化学品。'),
 ('The process known as the chlor-alkali process, utilizes sodium chloride, which occurs in large deposits in many parts of the world.', '该过程称为氯碱法，以氯化钠为原料，后者在世界许多地区有大量矿藏。'),
 ('This is an electrochemical process to oxidize chloride ion to chlorine and generate sodium hydroxide.', '这是一个将氯离子氧化为氯气并同时生成氢氧化钠的电化学过程。'),
])
put('fs-idp37058176', [
 ('Passing a direct current of electricity through a solution of NaCl causes the chloride ions to migrate to the positive electrode where oxidation to gaseous chlorine occurs when the ion gives up an electron to the electrode:', '直流电通过 NaCl 溶液时，氯离子迁移至正极，向电极交出电子被氧化为气态氯：'),
])
put('fs-idm85311152', [
 ('The electrons produced travel through the outside electrical circuit to the negative electrode.', '产生的电子经外电路流向负极。'),
 ('Although the positive sodium ions migrate toward this negative electrode, metallic sodium does not form because sodium ions are too difficult to reduce under the conditions used.', '尽管钠离子向负极迁移，但在此条件下钠离子太难还原，故不生成金属钠。'),
 ('(Recall that metallic sodium is active enough to react with water and hence, even if produced, would immediately react with water to produce sodium ions again.)', '（回想金属钠极活泼，能与水反应，因此即使生成也会立即与水反应重新变成钠离子。）'),
 ('Instead, water molecules pick up electrons from the electrode and undergo reduction to form hydrogen gas and hydroxide ions:', '相反，水分子从电极得到电子被还原，生成氢气和氢氧根离子：'),
])
put('fs-idm56502208', [
 ('The overall result is the conversion of the aqueous solution of NaCl to an aqueous solution of NaOH, gaseous Cl<sub>2</sub>, and gaseous H<sub>2</sub>:', '总结果是将 NaCl 水溶液转化为 NaOH 溶液、气态 Cl<sub>2</sub> 和气态 H<sub>2</sub>：'),
])
import json
json.dump(zh, open('/tmp/b52_18_9_a.json','w'), ensure_ascii=False, indent=2)
print('part a:', len(zh))
