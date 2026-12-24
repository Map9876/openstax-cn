# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from b52_helpers import tr, tr_fig, common

# ---------------- 18.6 ----------------
slug = '18-6-occurrence-preparation-and-properties-of-carbonates'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = common(slug, '18.6', '碳酸盐的存在、制备与性质', '描述若干代表性金属碳酸盐的制备、性质与用途', '9832ddaa-8e9b-4b71-a979-b6e815242dd8')
zh['fs-idm37877696'] = tr(by['fs-idm37877696'], [
 ('The chemistry of carbon is extensive; however, most of this chemistry is not relevant to this chapter.', '碳的化学内容十分广泛，但其中大部分与本章无关。'),
 ('The other aspects of the chemistry of carbon will appear in the chapter covering organic chemistry.', '碳化学的其他方面将在有机化学一章中介绍。'),
 ('In this chapter, we will focus on the carbonate ion and related substances.', '本章聚焦于碳酸根离子及相关物质。'),
 ('The metals of groups 1 and 2, as well as zinc, cadmium, mercury, and lead(II), form ionic ', '第 1 族和第 2 族金属，以及锌、镉、汞和铅(II)，可形成离子型'),
 ('carbonates', '碳酸盐'),
 ('—compounds that contain the carbonate anions, ', '——即含有碳酸根阴离子 '),
 (' The metals of group 1, magnesium, calcium, strontium, and barium also form ', '；第 1 族金属以及镁、钙、锶、钡还可形成'),
 ('hydrogen carbonates', '碳酸氢盐'),
 ('—compounds that contain the hydrogen carbonate anion, ', '——即含有碳酸氢根阴离子 '),
 (' also known as the ', '，也称为'),
 ('bicarbonate anion', '碳酸氢根'),
 ('.', '。'),
])
zh['fs-idm59038240'] = tr(by['fs-idm59038240'], [
 ('With the exception of magnesium carbonate, it is possible to prepare carbonates of the metals of groups 1 and 2 by the reaction of carbon dioxide with the respective oxide or hydroxide.', '除碳酸镁外，第 1 族和第 2 族金属的碳酸盐可由二氧化碳与相应的氧化物或氢氧化物反应制得。'),
 ('Examples of such reactions include:', '此类反应的例子包括：'),
])
zh['fs-idm3347424'] = tr(by['fs-idm3347424'], [
 ('The carbonates of the alkaline earth metals of group 12 and lead(II) are not soluble.', '第 12 族碱土金属与铅(II)的碳酸盐不溶。'),
 ('These carbonates precipitate upon mixing a solution of soluble alkali metal carbonate with a solution of soluble salts of these metals.', '将可溶性碱金属碳酸盐溶液与这些金属的可溶性盐溶液混合，即可析出相应的碳酸盐沉淀。'),
 ('Examples of net ionic equations for the reactions are:', '这些反应的净离子方程式示例如下：'),
])
zh['fs-idp108109248'] = tr(by['fs-idp108109248'], [
 ('Pearls and the shells of most mollusks are calcium carbonate.', '珍珠和大多数软体动物的外壳都是碳酸钙。'),
 ('Tin(II) or one of the trivalent or tetravalent ions such as Al<sup>3+</sup> or Sn<sup>4+</sup> behave differently in this reaction as carbon dioxide and the corresponding oxide form instead of the carbonate.', '锡(II)或 Al<sup>3+</sup>、Sn<sup>4+</sup> 等三价、四价离子在该反应中表现不同，生成的是二氧化碳和相应的氧化物，而不是碳酸盐。'),
])
zh['fs-idm68145648'] = tr(by['fs-idm68145648'], [
 ('Alkali metal hydrogen carbonates such as NaHCO<sub>3</sub> and CsHCO<sub>3</sub> form by saturating a solution of the hydroxides with carbon dioxide.', '碱金属碳酸氢盐（如 NaHCO<sub>3</sub> 和 CsHCO<sub>3</sub>）可由二氧化碳饱和相应的氢氧化物溶液制得。'),
 ('The net ionic reaction involves hydroxide ion and carbon dioxide:', '净离子反应涉及氢氧根离子与二氧化碳：'),
])
zh['fs-idm129951472'] = tr(by['fs-idm129951472'], [
 ('It is possible to isolate the solids by evaporation of the water from the solution.', '通过蒸发溶液中的水即可分离出固体。'),
])
zh['fs-idm122685104'] = tr(by['fs-idm122685104'], [
 ('Although they are insoluble in pure water, alkaline earth carbonates dissolve readily in water containing carbon dioxide because hydrogen carbonate salts form.', '碱土金属碳酸盐虽不溶于纯水，却易溶于含二氧化碳的水，因为会生成碳酸氢盐。'),
 ('For example, caves and sinkholes form in limestone when CaCO<sub>3</sub> dissolves in water containing dissolved carbon dioxide:', '例如，当 CaCO<sub>3</sub> 溶于含溶解二氧化碳的水中时，石灰岩中便形成洞穴和落水洞：'),
])
zh['fs-idm40761024'] = tr(by['fs-idm40761024'], [
 ('Hydrogen carbonates of the alkaline earth metals remain stable only in solution; evaporation of the solution produces the carbonate.', '碱土金属碳酸氢盐只在溶液中稳定；蒸发溶液即得到碳酸盐。'),
 ('Stalactites and stalagmites, like those shown in ', '如'),
 ('Figure 18.30', '图 18.30'),
 (', form in caves when drops of water containing dissolved calcium hydrogen carbonate evaporate to leave a deposit of calcium carbonate.', '所示的钟乳石和石笋，是在洞穴中由含溶解碳酸氢钙的水滴蒸发、留下碳酸钙沉积物而形成的。'),
])
zh['CNX_Chem_18_06_Cave'] = tr_fig(by['CNX_Chem_18_06_Cave'],
 '(a) 钟乳石与 (b) 石笋是由碳酸钙形成的洞穴沉积物。（a 图来源：Arvind Govindaraj 作品改编；b 图来源：美国国家公园管理局作品改编）',
 '两张分别标为“a”和“b”的照片。照片 a 显示附着在洞穴顶部的钟乳石，照片 b 显示从洞穴地面生长向上的石笋。')
zh['fs-idm80443440'] = tr(by['fs-idm80443440'], [
 ('The two carbonates used commercially in the largest quantities are sodium carbonate and calcium carbonate.', '商业上用量最大的两种碳酸盐是碳酸钠和碳酸钙。'),
 ('In the United States, sodium carbonate is extracted from the mineral trona, Na<sub>3</sub>(CO<sub>3</sub>)(HCO<sub>3</sub>)(H<sub>2</sub>O)<sub>2</sub>.', '在美国，碳酸钠从天然碱矿物 Na<sub>3</sub>(CO<sub>3</sub>)(HCO<sub>3</sub>)(H<sub>2</sub>O)<sub>2</sub> 中提取。'),
 ('Following recrystallization to remove clay and other impurities, heating the recrystallized trona produces Na<sub>2</sub>CO<sub>3</sub>:', '经重结晶除去黏土及其他杂质后，加热重结晶的天然碱即生成 Na<sub>2</sub>CO<sub>3</sub>：'),
])
zh['fs-idm15466576'] = tr(by['fs-idm15466576'], [
 ('Carbonates are moderately strong bases.', '碳酸盐是中等强度的碱。'),
 ('Aqueous solutions are basic because the carbonate ion accepts hydrogen ion from water in this reversible reaction:', '其水溶液呈碱性，因为碳酸根离子在如下可逆反应中从水接受氢离子：'),
])
zh['fs-idp146223104'] = tr(by['fs-idp146223104'], [
 ('Carbonates react with acids to form salts of the metal, gaseous carbon dioxide, and water.', '碳酸盐与酸反应生成相应的金属盐、气态二氧化碳和水。'),
 ('The reaction of calcium carbonate, the active ingredient of the antacid Tums, with hydrochloric acid (stomach acid), as shown in ', '抗酸药 Tums 的活性成分碳酸钙与盐酸（胃酸）的反应示于'),
 ('Figure 18.31', '图 18.31'),
 (', illustrates the reaction:', '，可说明这一反应：'),
])
zh['CNX_Chem_18_06_CarbonCO2'] = tr_fig(by['CNX_Chem_18_06_CarbonCO2'],
 '图示碳酸钙与盐酸的反应。（来源：Mark Ott）',
 '一只盛有白色固体的表面皿照片；塑料滴管将无色液体滴入固体中，产生气泡。')
zh['fs-idm95841776'] = tr(by['fs-idm95841776'], [
 ('Other applications of carbonates include glass making—where carbonate ions serve as a source of oxide ions—and synthesis of oxides.', '碳酸盐的其他用途包括制造玻璃（其中碳酸根离子作为氧离子的来源）以及合成氧化物。'),
])
zh['fs-idp88265952'] = tr(by['fs-idp88265952'], [
 ('Hydrogen carbonates are amphoteric because they act as both weak acids and weak bases.', '碳酸氢盐具有两性，既可作为弱酸，也可作为弱碱。'),
 ('Hydrogen carbonate ions act as acids and react with solutions of soluble hydroxides to form a carbonate and water:', '碳酸氢根离子作为酸与可溶性氢氧化物溶液反应，生成碳酸盐和水：'),
])
zh['fs-idm73022512'] = tr(by['fs-idm73022512'], [
 ('With acids, hydrogen carbonates form a salt, carbon dioxide, and water.', '与酸反应时，碳酸氢盐生成盐、二氧化碳和水。'),
 ('Baking soda (bicarbonate of soda or sodium bicarbonate) is sodium hydrogen carbonate.', '小苏打（碳酸氢钠）即碳酸氢钠。'),
 ('Baking powder contains baking soda and a solid acid such as potassium hydrogen tartrate (cream of tartar), KHC<sub>4</sub>H<sub>4</sub>O<sub>6</sub>.', '泡打粉含有小苏打和一种固体酸，如酒石酸氢钾（塔塔粉）KHC<sub>4</sub>H<sub>4</sub>O<sub>6</sub>。'),
 ('As long as the powder is dry, no reaction occurs; immediately after the addition of water, the acid reacts with the hydrogen carbonate ions to form carbon dioxide:', '只要粉末保持干燥就不会发生反应；一加水，酸便立即与碳酸氢根离子反应生成二氧化碳：'),
])
save(slug, '碳酸盐的存在、制备与性质', zh)

# ---------------- 18.10 ----------------
slug = '18-10-occurrence-preparation-and-properties-of-sulfur'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = common(slug, '18.10', '硫的存在、制备与性质', '描述硫的性质、制备与用途', '03b0d669-3f4e-450d-a7be-1108051b9f47')
zh['fs-idm222212272'] = tr(by['fs-idm222212272'], [
 ('Sulfur exists in nature as elemental deposits as well as sulfides of iron, zinc, lead, and copper, and sulfates of sodium, calcium, barium, and magnesium.', '硫在自然界中既以单质矿藏存在，也以铁、锌、铅、铜的硫化物以及钠、钙、钡、镁的硫酸盐形式存在。'),
 ('Hydrogen sulfide is often a component of natural gas and occurs in many volcanic gases, like those shown in ', '硫化氢常是天然气的组分，也存在于许多火山气体中，如'),
 ('Figure 18.58', '图 18.58'),
 ('.', '，'),
 (' Sulfur is a constituent of many proteins and is essential for life.', '所示。硫是许多蛋白质的组成元素，为生命所必需。'),
])
zh['CNX_Chem_18_10_Volcano'] = tr_fig(by['CNX_Chem_18_10_Volcano'],
 '火山气体中含有硫化氢。（来源：Daniel Julie/Wikimedia Commons）',
 '一处被多岩石山峰环抱的湖泊，湖畔地面升起一缕白色蒸气。')
zh['fs-idm89076784'] = tr(by['fs-idm89076784'], [
 ('Frasch process', '弗拉施法'),
 (', illustrated in ', '，示于'),
 ('Figure 18.59', '图 18.59'),
 (', is important in the mining of free sulfur from enormous underground deposits in Texas and Louisiana.', '，对从得克萨斯州和路易斯安那州巨大的地下矿藏中开采游离硫十分重要。'),
 ('Superheated water (170 °C and 10 atm pressure) is forced down the outermost of three concentric pipes to the underground deposit.', '过热的水（170 °C、10 atm）经三根同心管中最外侧的一根压入地下矿层。'),
 ('The hot water melts the sulfur.', '热水将硫熔化。'),
 ('The innermost pipe conducts compressed air into the liquid sulfur.', '最内侧的管将压缩空气送入液态硫中。'),
 ('The air forces the liquid sulfur, mixed with air, to flow up through the outlet pipe.', '空气迫使与空气混合的液态硫沿出口管向上流出。'),
 ('Transferring the mixture to large settling vats allows the solid sulfur to separate upon cooling.', '将混合物转入大型沉降槽，冷却后固体硫便分离出来。'),
 ('This sulfur is 99.5% to 99.9% pure and requires no purification for most uses.', '所得硫纯度为 99.5%～99.9%，大多数用途无需进一步提纯。'),
])
zh['CNX_Chem_18_10_FrachMine'] = tr_fig(by['CNX_Chem_18_10_FrachMine'],
 '弗拉施法用于从地下矿藏中开采硫。',
 '示意图：一根竖直管下端嵌入多层固体中，上层标为“土壤”，下层标为“固态硫矿层”。一根细管自图顶部进入竖管直达底部，标为“压缩空气”，管上绘有先向左再向下的箭头；箭头在管底转为向上，表示“液态硫”自底部沿内管外侧上升至顶部，进入图右上方标为“硫、水和空气”的容器。图右侧中部有一根水平管通往外管，向下的箭头表示“过热水”流回底部。')
zh['fs-idm172180032'] = tr(by['fs-idm172180032'], [
 ('Larger amounts of sulfur also come from hydrogen sulfide recovered during the purification of natural gas.', '更大量的硫来自天然气净化过程中回收的硫化氢。'),
])
zh['fs-idm200790848'] = tr(by['fs-idm200790848'], [
 ('Sulfur exists in several allotropic forms.', '硫存在多种同素异形体。'),
 ('The stable form at room temperature contains eight-membered rings, and so the true formula is S<sub>8</sub>.', '室温下稳定的形态含有八元环，因此真实分子式为 S<sub>8</sub>。'),
 ('However, chemists commonly use S to simplify the coefficients in chemical equations; we will follow this practice in this book.', '不过化学家通常用 S 以简化化学方程式中的系数；本书也沿用这一做法。'),
])
zh['fs-idm29857024'] = tr(by['fs-idm29857024'], [
 ('Like oxygen, which is also a member of group 16, sulfur exhibits a distinctly nonmetallic behavior.', '与同属第 16 族的氧一样，硫表现出明显的非金属性。'),
 ('It oxidizes metals, giving a variety of binary sulfides in which sulfur exhibits a negative oxidation state (2−).', '它氧化金属，生成多种二元硫化物，其中硫呈 −2 氧化态。'),
 ('Elemental sulfur oxidizes less electronegative nonmetals, and more electronegative nonmetals, such as oxygen and the halogens, will oxidize it.', '单质硫可氧化电负性较小的非金属，而电负性更大的非金属（如氧和卤素）则会氧化硫。'),
 ('Other strong oxidizing agents also oxidize sulfur.', '其他强氧化剂也能氧化硫。'),
 ('For example, concentrated nitric acid oxidizes sulfur to the sulfate ion, with the concurrent formation of nitrogen(IV) oxide:', '例如，浓硝酸将硫氧化为硫酸根离子，同时生成二氧化氮：'),
])
save(slug, '硫的存在、制备与性质', zh)

# ---------------- 18.12 ----------------
slug = '18-12-occurrence-preparation-and-properties-of-the-noble-gases'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = common(slug, '18.12', '稀有气体的存在、制备与性质', '描述稀有气体的性质、制备与用途', '06383b4a-d41b-4bfe-b776-b4431f8c446a')
zh['fs-idm47164624'] = tr(by['fs-idm47164624'], [
 ('The elements in group 18 are the noble gases (helium, neon, argon, krypton, xenon, and radon).', '第 18 族元素为稀有气体（氦、氖、氩、氪、氙和氡）。'),
 ('They earned the name “noble” because they were assumed to be nonreactive since they have filled valence shells.', '它们得名“稀有（高贵）”是因为价电子层已充满，曾被认为不具反应性。'),
 ('In 1962, Dr. Neil ', '1962 年，不列颠哥伦比亚大学的尼尔·'),
 ('Bartlett', '巴特利特'),
 (' at the University of British Columbia proved this assumption to be false.', '博士证明这一假设并不成立。'),
])
zh['fs-idm76574784'] = tr(by['fs-idm76574784'], [
 ('These elements are present in the atmosphere in small amounts.', '这些元素在大气中含量很少。'),
 ('Some natural gas contains 1–2% helium by mass.', '某些天然气按质量计含 1%～2% 的氦。'),
 ('Helium is isolated from natural gas by liquefying the condensable components, leaving only helium as a gas.', '将天然气中可液化的组分液化，只剩氦仍为气体，即可从中分离出氦。'),
 ('The United States possesses most of the world’s commercial supply of this element in its helium-bearing gas fields.', '美国拥有的含氦气田提供了世界上大部分商业用氦。'),
 ('Argon, neon, krypton, and xenon come from the fractional distillation of liquid air.', '氩、氖、氪和氙来自液态空气的分馏。'),
 ('Radon comes from other radioactive elements.', '氡由其他放射性元素衰变产生。'),
 ('More recently, it was observed that this radioactive gas is present in very small amounts in soils and minerals.', '近来发现，这种放射性气体在土壤和矿物中也有极微量存在。'),
 ('Its accumulation in well-insulated, tightly sealed buildings, however, constitutes a health hazard, primarily lung cancer.', '然而，它在保温良好、密闭严实的建筑内积聚会造成健康危害，主要是诱发肺癌。'),
])
zh['fs-idm66671520'] = tr(by['fs-idm66671520'], [
 ('The boiling points and melting points of the noble gases are extremely low relative to those of other substances of comparable atomic or molecular masses.', '与原子量或分子量相近的其他物质相比，稀有气体的沸点和熔点极低。'),
 ('This is because only weak London dispersion forces are present, and these forces can hold the atoms together only when molecular motion is very slight, as it is at very low temperatures.', '这是因为其中只存在微弱的伦敦色散力，只有在温度极低、分子运动很微弱时，这些力才能把原子维系在一起。'),
 ('Helium is the only substance known that does not solidify on cooling at normal pressure.', '氦是已知唯一在常压下冷却仍不凝固的物质。'),
 ('It remains liquid close to absolute zero (0.001 K) at ordinary pressures, but it solidifies under elevated pressure.', '在常压下它接近绝对零度（0.001 K）仍保持液态，但在加压下会凝固。'),
])
zh['fs-idp93284368'] = tr(by['fs-idp93284368'], [
 ('Helium is used for filling balloons and lighter-than-air craft because it does not burn, making it safer to use than hydrogen.', '氦用于填充气球和轻于空气的飞行器，因为它不燃烧，比氢更安全。'),
 ('Helium at high pressures is not a narcotic like nitrogen.', '高压下的氦不像氮那样具有麻醉作用。'),
 ('Thus, mixtures of oxygen and helium are important for divers working under high pressures.', '因此，氧氦混合气对高压环境下工作的潜水员十分重要。'),
 ('Using a helium-oxygen mixture avoids the disoriented mental state known as nitrogen narcosis, the so-called rapture of the deep.', '使用氦氧混合气可避免称为氮麻醉（俗称“深海狂喜”）的意识紊乱状态。'),
 ('Helium is important as an inert atmosphere for the melting and welding of easily oxidizable metals and for many chemical processes that are sensitive to air.', '氦还是易氧化金属熔炼与焊接以及许多对空气敏感的化学过程的重要惰性保护气氛。'),
])
zh['fs-idm74477856'] = tr(by['fs-idm74477856'], [
 ('Liquid helium (boiling point, 4.2 K) is an important coolant to reach the low temperatures necessary for cryogenic research, and it is essential for achieving the low temperatures necessary to produce superconduction in traditional superconducting materials used in powerful magnets and other devices.', '液氦（沸点 4.2 K）是达到低温研究所需温度的重要冷却剂，也是强磁体及其他器件所用传统超导材料实现超导所需低温的关键。'),
 ('This cooling ability is necessary for the magnets used for magnetic resonance imaging, a common medical diagnostic procedure.', '这种冷却能力对磁共振成像（一种常见的医学诊断手段）所用的磁体必不可少。'),
 ('The other common coolant is liquid nitrogen (boiling point, 77 K), which is significantly cheaper.', '另一种常用冷却剂是液氮（沸点 77 K），价格便宜得多。'),
])
zh['fs-idm9267040'] = tr(by['fs-idm9267040'], [
 ('Neon is a component of neon lamps and signs.', '氖是霓虹灯和霓虹招牌的组成部分。'),
 ('Passing an electric spark through a tube containing neon at low pressure generates the familiar red glow of neon.', '使电火花通过装有低压氖气的灯管，便产生熟悉的红色辉光。'),
 ('It is possible to change the color of the light by mixing argon or mercury vapor with the neon or by utilizing glass tubes of a special color.', '将氩或汞蒸气与氖混合，或使用特殊颜色的玻璃管，即可改变光色。'),
])
zh['fs-idm73264864'] = tr(by['fs-idm73264864'], [
 ('Argon was useful in the manufacture of gas-filled electric light bulbs, where its lower heat conductivity and chemical inertness made it preferable to nitrogen for inhibiting the vaporization of the tungsten filament and prolonging the life of the bulb.', '氩曾广泛用于制造充气白炽灯；其导热性较低且化学惰性，在抑制钨丝蒸发、延长灯泡寿命方面优于氮。'),
 ('Fluorescent tubes commonly contain a mixture of argon and mercury vapor.', '荧光灯管通常充有氩与汞蒸气的混合气。'),
 ('Argon is the third most abundant gas in dry air.', '氩是干空气中含量第三高的气体。'),
])
zh['fs-idm17485520'] = tr(by['fs-idm17485520'], [
 ('Krypton-xenon flash tubes are used to take high-speed photographs.', '氪氙闪光灯用于高速摄影。'),
 ('An electric discharge through such a tube gives a very intense light that lasts only ', '此类灯管中的放电可发出极强但仅持续 '),
 (' of a second.', ' 秒的光。'),
 ('Krypton forms a difluoride, KrF<sub>2</sub>, which is thermally unstable at room temperature.', '氪可形成二氟化物 KrF<sub>2</sub>，该物质在室温下热不稳定。'),
])
zh['fs-idm82366128'] = tr(by['fs-idm82366128'], [
 ('Stable compounds of xenon form when xenon reacts with fluorine.', '氙与氟反应可生成稳定的氙化合物。'),
 ('Xenon difluoride, XeF<sub>2</sub>, forms after heating an excess of xenon gas with fluorine gas and then cooling.', '将过量氙气与氟气加热后冷却，即生成二氟化氙 XeF<sub>2</sub>。'),
 ('The material forms colorless crystals, which are stable at room temperature in a dry atmosphere.', '该物质形成无色晶体，在干燥气氛中室温下稳定。'),
 ('Xenon tetrafluoride, XeF<sub>4</sub>, and xenon hexafluoride, XeF<sub>6</sub>, are prepared in an analogous manner, with a stoichiometric amount of fluorine and an excess of fluorine, respectively.', '四氟化氙 XeF<sub>4</sub> 和六氟化氙 XeF<sub>6</sub> 以类似方法制备，分别使用化学计量量的氟和过量氟。'),
 ('Compounds with oxygen are prepared by replacing fluorine atoms in the xenon fluorides with oxygen.', '含氧的氙化合物则通过用氧取代氟化氙中的氟原子制得。'),
])
zh['fs-idp93560064'] = tr(by['fs-idp93560064'], [
 ('When XeF<sub>6</sub> reacts with water, a solution of XeO<sub>3</sub> results and the xenon remains in the 6+-oxidation state:', 'XeF<sub>6</sub> 与水反应生成 XeO<sub>3</sub> 溶液，氙仍保持 +6 氧化态：'),
])
zh['fs-idm5757248'] = tr(by['fs-idm5757248'], [
 ('Dry, solid xenon trioxide, XeO<sub>3</sub>, is extremely explosive—it will spontaneously detonate.', '干燥的固态三氧化氙 XeO<sub>3</sub> 极易爆炸，会自发引爆。'),
 ('Both XeF<sub>6</sub> and XeO<sub>3</sub> disproportionate in basic solution, producing xenon, oxygen, and salts of the perxenate ion, ', 'XeF<sub>6</sub> 和 XeO<sub>3</sub> 在碱性溶液中均发生歧化，生成氙、氧和高氙酸根离子 '),
 ('in which xenon reaches its maximum oxidation sate of 8+.', '的盐，其中氙达到最高氧化态 +8。'),
])
zh['fs-idm96517872'] = tr(by['fs-idm96517872'], [
 ('Radon apparently forms RnF<sub>2</sub>—evidence of this compound comes from radiochemical tracer techniques.', '氡显然能形成 RnF<sub>2</sub>——该化合物的证据来自放射化学示踪技术。'),
])
save(slug, '稀有气体的存在、制备与性质', zh)

# ---------------- 18-summary ----------------
slug = '18-summary'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = {
 'title-18-summary': '<h2 data-type="document-title"><span class="os-number">18</span> <span class="os-text">小结</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">小结</span></h2>',
 'fs-idp21127344': tr(by['fs-idp21127344'], [
  ('Oxygen is one of the most reactive elements.', '氧是反应性最强的元素之一。'),
  ('This reactivity, coupled with its abundance, makes the chemistry of oxygen very rich and well understood.', '这种反应性加上其丰度，使氧化学内容极为丰富且研究透彻。'),
 ]),
 'fs-idm28376624': tr(by['fs-idm28376624'], [
  ('Compounds of the representative metals with oxygen exist in three categories (1) oxides, (2) peroxides and superoxides, and (3) hydroxides.', '代表性金属与氧形成的化合物分为三类：(1) 氧化物，(2) 过氧化物和超氧化物，(3) 氢氧化物。'),
  ('Heating the corresponding hydroxides, nitrates, or carbonates is the most common method for producing oxides.', '加热相应的氢氧化物、硝酸盐或碳酸盐是制备氧化物最常用的方法。'),
  ('Heating the metal or metal oxide in oxygen may lead to the formation of peroxides and superoxides.', '在氧气中加热金属或金属氧化物可能生成过氧化物和超氧化物。'),
  ('The soluble oxides dissolve in water to form solutions of hydroxides.', '可溶性氧化物溶于水形成氢氧化物溶液。'),
  ('Most metals oxides are base anhydrides and react with acids.', '大多数金属氧化物是碱酐，可与酸反应。'),
  ('The hydroxides of the representative metals react with acids in acid-base reactions to form salts and water.', '代表性金属的氢氧化物与酸发生酸碱反应生成盐和水。'),
  ('The hydroxides have many commercial uses.', '这些氢氧化物有许多商业用途。'),
 ]),
 'fs-idm74920176': tr(by['fs-idm74920176'], [
  ('The halogens form halides with less electronegative elements.', '卤素与电负性较小的元素形成卤化物。'),
  ('Halides of the metals vary from ionic to covalent; halides of nonmetals are covalent.', '金属卤化物从离子型到共价型不等；非金属卤化物为共价型。'),
  ('Interhalogens form by the combination of two or more different halogens.', '卤素互化物由两种或多种不同卤素结合而成。'),
 ]),
}
save(slug, '小结', zh)

# ---------------- 19-introduction ----------------
slug = '19-introduction'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
NAMES = {
 'Occurrence, Preparation, and Properties of Transition Metals and their Compounds': '过渡金属及其化合物的存在、制备与性质',
 'Coordination Chemistry of Transition Metals': '过渡金属的配位化学',
 'Spectroscopic and Magnetic Properties of Coordination Compounds': '配位化合物的光谱与磁性质',
 'Occurrence, Preparation, and Properties of Transition Metals and Their Compounds': '过渡金属及其化合物的存在、制备与性质',
}
zh = {
 'title-19-introduction': '<h2 data-type="document-title"><span class="os-number">19</span> <span class="os-text">引言</span></h2>',
 'abstract-1': '<ul><li>过渡金属及其化合物的存在、制备与性质</li><li>过渡金属的配位化学</li><li>配位化合物的光谱与磁性质</li></ul>',
 'CNX_Chem_19_00_CuOre': tr_fig(by['CNX_Chem_19_00_CuOre'],
  '过渡金属常形成色彩鲜艳的配合物。孔雀石（绿色）、蓝铜矿（蓝色）和硫银锗矿（红色）即为实例。（左图来源：James St. John 作品改编；中图来源：Stephanie Clifford 作品改编；右图来源：Terry Wallace 作品改编）',
  '本图包含三张照片：第一张为带有暗色区域、表面无光泽的翠绿色矿物块；第二张为主要由鲜亮宝蓝色闪亮晶体及浅蓝色晶区构成的矿物块；第三张为细长的红色晶体。'),
 'blk-00001': '<h2 class="os-title">本章提纲</h2>',
 'blk-00003': by['blk-00003'],
 'page_ab46f6de-1fc7-46c5-93e2-7b8fc2159976_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_ab46f6de-1fc7-46c5-93e2-7b8fc2159976_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">19</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">引言</span></h2>',
 'fs-idm115162288': tr(by['fs-idm115162288'], [
  ('We have daily contact with many transition metals.', '我们每天都会接触许多过渡金属。'),
  ('Iron occurs everywhere—from the rings in your spiral notebook and the cutlery in your kitchen to automobiles, ships, buildings, and in the hemoglobin in your blood.', '铁无处不在——从螺旋笔记本的活页环、厨房餐具，到汽车、船舶、建筑，乃至血液中的血红蛋白。'),
  ('Titanium is useful in the manufacture of lightweight, durable products such as bicycle frames, artificial hips, and jewelry.', '钛用于制造轻便耐用的产品，如自行车车架、人工髋关节和首饰。'),
  ('Chromium is useful as a protective plating on plumbing fixtures and automotive detailing.', '铬可用作管道配件和汽车装饰件的保护性镀层。'),
 ]),
 'fs-idm19578416': tr(by['fs-idm19578416'], [
  ('In addition to being used in their pure elemental forms, many compounds containing transition metals have numerous other applications.', '除纯单质用途外，许多含过渡金属的化合物也有大量其他应用。'),
  ('Silver nitrate is used to create mirrors, zirconium silicate provides friction in automotive brakes, and many important cancer-fighting agents, like the drug cisplatin and related species, are platinum compounds.', '硝酸银用于制镜，硅酸锆用于汽车制动摩擦材料，而顺铂等许多重要抗癌药物都是铂化合物。'),
 ]),
}
for eng, cn in NAMES.items():
    zh['blk-00003'] = zh['blk-00003'].replace('<span class="os-text">' + eng + '</span>', '<span class="os-text">' + cn + '</span>')
    zh['blk-00003'] = zh['blk-00003'].replace('aria-label="Go to Section ' + eng + '"', 'aria-label="转到 ' + cn + '"')
save(slug, '引言', zh)
