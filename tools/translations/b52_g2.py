# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from b52_helpers import tr, tr_fig, common

# ---------------- 18.7 ----------------
slug = '18-7-occurrence-preparation-and-properties-of-nitrogen'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = common(slug, '18.7', '氮的存在、制备与性质', '描述氮的性质、制备与用途', 'fa6592b5-4723-4955-816d-2a0d46641b8c')
zh['fs-idp100617568'] = tr(by['fs-idp100617568'], [
 ('Most pure nitrogen comes from the fractional distillation of liquid air.', '绝大多数纯氮来自液态空气的分馏。'),
 ('The atmosphere consists of 78% nitrogen by volume.', '大气按体积计含 78% 的氮。'),
 ('This means there are more than 20 million tons of nitrogen over every square mile of the earth’s surface.', '这意味着地球表面每平方英里上空就有超过 2000 万吨氮。'),
 ('Nitrogen is a component of proteins and of the genetic material (DNA/RNA) of all plants and animals.', '氮是所有动植物蛋白质及遗传物质（DNA/RNA）的组成元素。'),
])
zh['fs-idp20917824'] = tr(by['fs-idp20917824'], [
 ('Under ordinary conditions, nitrogen is a colorless, odorless, and tasteless gas.', '通常条件下，氮是无色、无味、无臭的气体。'),
 ('It boils at 77 K and freezes at 63 K.', '其沸点为 77 K，凝固点为 63 K。'),
 ('Liquid nitrogen is a useful coolant because it is inexpensive and has a low boiling point.', '液氮是有用的冷却剂，因为价格低廉且沸点低。'),
 ('Nitrogen is very unreactive because of the very strong triple bond between the nitrogen atoms.', '由于氮原子间存在极强的三键，氮的化学性质非常不活泼。'),
 ('The only common reactions at room temperature occur with lithium to form Li<sub>3</sub>N, with certain transition metal complexes, and with hydrogen or oxygen in nitrogen-fixing bacteria.', '室温下常见的反应仅有与锂生成 Li<sub>3</sub>N、与某些过渡金属配合物反应，以及在固氮菌中与氢或氧反应。'),
 ('The general lack of reactivity of nitrogen makes the remarkable ability of some bacteria to synthesize nitrogen compounds using atmospheric nitrogen gas as the source one of the most exciting chemical events on our planet.', '氮普遍缺乏反应性，因此某些细菌能以大气氮气为原料合成含氮化合物，这一非凡能力成为地球上最令人瞩目的化学过程之一。'),
 ('This process is one type of ', '这一过程是'),
 ('nitrogen fixation', '固氮作用'),
 ('. In this case, nitrogen fixation is the process where organisms convert atmospheric nitrogen into biologically useful chemicals.', '的一种。此处固氮作用指生物体将大气氮转化为可利用的化学物质的过程。'),
 ('Nitrogen fixation also occurs when lightning passes through air, causing molecular nitrogen to react with oxygen to form nitrogen oxides, which are then carried down to the soil.', '闪电穿过空气时也会发生固氮，使氮分子与氧反应生成氮氧化物，随后被带入土壤。'),
])
zh['blk-00001'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">固氮作用</span></h4>'
zh['fs-idm122679488'] = tr(by['fs-idm122679488'], [
 ('All living organisms require nitrogen compounds for survival.', '所有生物都需要含氮化合物才能生存。'),
 ('Unfortunately, most of these organisms cannot absorb nitrogen from its most abundant source—the atmosphere.', '遗憾的是，大多数生物无法从最丰富的氮源——大气中吸收氮。'),
 ('Atmospheric nitrogen consists of N<sub>2</sub> molecules, which are very unreactive due to the strong nitrogen-nitrogen triple bond.', '大气氮由 N<sub>2</sub> 分子构成，由于氮氮三键很强，极难发生反应。'),
 ('However, a few organisms can overcome this problem through a process known as nitrogen fixation, illustrated in ', '不过少数生物可通过固氮作用克服这一难题，示于'),
 ('Figure 18.32', '图 18.32'),
 ('.', '。'),
])
zh['CNX_Chem_18_07_Nitrogen'] = tr_fig(by['CNX_Chem_18_07_Nitrogen'],
 '所有生物都需要氮。少数微生物能通过固氮作用利用大气氮。（“根”图来源：美国农业部作品改编；“根瘤”图来源：Louisa Howard 作品改编）',
 '氮循环流程图：图中央为牛、草和树，向下的箭头指向“分解者（需氧和厌氧细菌及真菌）”，继而指向“铵（NH₄⁺）”的球棍模型；向右箭头经过标有“硝化细菌”的图示指向“亚硝酸盐（NO₂⁻）”，再向上经“硝化细菌”指向“硝酸盐（NO₃⁻）”；硝酸盐经双向箭头分别指向树根（标为“同化作用”）和“反硝化细菌”，后者向左指向“大气氮（N₂）”的三键分子；大气氮向下连到“固氮土壤细菌”及“根瘤中的固氮细菌”，并与植物根部相连。')
zh['fs-idp193317744'] = tr(by['fs-idp193317744'], [
 ('Large volumes of atmospheric nitrogen are necessary for making ammonia—the principal starting material used for preparation of large quantities of other nitrogen-containing compounds.', '制造氨需要大量大气氮——氨是制备大量其他含氮化合物的重要起始原料。'),
 ('Most other uses for elemental nitrogen depend on its inactivity.', '单质氮的其他用途大多依赖其不活泼性。'),
 ('It is helpful when a chemical process requires an inert atmosphere.', '当化学过程需要惰性气氛时，氮气很有用。'),
 ('Canned foods and luncheon meats cannot oxidize in a pure nitrogen atmosphere, so they retain a better flavor and color, and spoil less rapidly, when sealed in nitrogen instead of air.', '罐头食品和午餐肉在纯氮气氛中不会氧化，因此用氮而非空气封存时，能更好地保持风味和色泽，变质也更慢。'),
 ('This technology allows fresh produce to be available year-round, regardless of growing season.', '这项技术使新鲜农产品不受生长季节限制，全年均可供应。'),
])
zh['fs-idp19296512'] = tr(by['fs-idp19296512'], [
 ('There are compounds with nitrogen in all of its oxidation states from 3− to 5+.', '存在氮呈 −3 至 +5 所有氧化态的化合物。'),
 ('Much of the chemistry of nitrogen involves oxidation-reduction reactions.', '氮化学的大部分内容涉及氧化还原反应。'),
 ('Some active metals (such as alkali metals and alkaline earth metals) can reduce nitrogen to form metal nitrides.', '某些活泼金属（如碱金属和碱土金属）可还原氮生成金属氮化物。'),
 ('In the remainder of this section, we will examine nitrogen-oxygen chemistry.', '本节余下部分将讨论氮-氧化合物的化学。'),
])
zh['fs-idp79367584'] = tr(by['fs-idp79367584'], [
 ('There are well-characterized nitrogen oxides in which nitrogen exhibits each of its positive oxidation numbers from 1+ to 5+.', '已充分表征的氮氧化物中，氮分别呈 +1 至 +5 的各正氧化数。'),
 ('When ammonium nitrate is carefully heated, nitrous oxide (dinitrogen oxide) and water vapor form.', '小心加热硝酸铵时，生成一氧化二氮（氧化二氮）和水蒸气。'),
 ('Stronger heating generates nitrogen gas, oxygen gas, and water vapor.', '更强加热则生成氮气、氧气和水蒸气。'),
 ('No one should ever attempt this reaction—it can be very explosive.', '任何人都不应尝试该反应——它可能具有极强的爆炸性。'),
 ('In 1947, there was a major ammonium nitrate explosion in Texas City, Texas, and, in 2013, there was another major explosion in West, Texas.', '1947 年得克萨斯州得克萨斯城发生一起重大硝酸铵爆炸事故，2013 年该州韦斯特又发生一起重大爆炸。'),
 ('In the last 100 years, there were nearly 30 similar disasters worldwide, resulting in the loss of numerous lives.', '过去 100 年间，全球发生了近 30 起类似灾难，造成大量人员伤亡。'),
 ('In this oxidation-reduction reaction, the nitrogen in the nitrate ion oxidizes the nitrogen in the ammonium ion.', '在这一氧化还原反应中，硝酸根中的氮氧化了铵根中的氮。'),
 ('Nitrous oxide, shown in ', '一氧化二氮示于'),
 ('Figure 18.33', '图 18.33'),
 (', is a colorless gas possessing a mild, pleasing odor and a sweet taste.', '，是一种无色气体，带有温和宜人的气味和甜味。'),
 ('It finds application as an anesthetic for minor operations, especially in dentistry, under the name “laughing gas.”', '它以“笑气”之名用作小型手术（尤其是牙科）的麻醉剂。'),
])
zh['CNX_Chem_18_07_molecreso'] = tr_fig(by['CNX_Chem_18_07_molecreso'],
 '一氧化二氮 N<sub>2</sub>O 的分子结构（左）与共振结构（右）。',
 '分子空间填充模型显示两个标为“N”的蓝色原子彼此相连并与一个标为“O”的红色原子相连；下方以双向箭头连接两个路易斯结构：左侧为带两对孤对电子的氮与第二个氮形成双键，第二个氮再与带两对孤对电子的氧形成双键；右侧为带一对孤对电子的氮与第二个氮形成三键，第二个氮与带三对孤对电子的氧形成单键。')
zh['fs-idp180929296'] = tr(by['fs-idp180929296'], [
 ('Low yields of nitric oxide, NO, form when heating nitrogen and oxygen together.', '将氮气与氧气共同加热可少量生成一氧化氮 NO。'),
 ('NO also forms when lightning passes through air during thunderstorms.', '雷暴时闪电穿过空气也会生成 NO。'),
 ('Burning ammonia is the commercial method of preparing nitric oxide.', '工业上采用氨的催化氧化制备一氧化氮。'),
 ('In the laboratory, the reduction of nitric acid is the best method for preparing nitric oxide.', '实验室中，还原硝酸是制备一氧化氮的最佳方法。'),
 ('When copper reacts with dilute nitric acid, nitric oxide is the principal reduction product:', '铜与稀硝酸反应时，主要还原产物为一氧化氮：'),
])
zh['fs-idp194327280'] = tr(by['fs-idp194327280'], [
 ('Gaseous nitric oxide is the most thermally stable of the nitrogen oxides and is the simplest known thermally stable molecule with an unpaired electron.', '气态一氧化氮是氮氧化物中热稳定性最高的，也是已知最简单的含未成对电子的热稳定分子。'),
 ('It is one of the air pollutants generated by internal combustion engines, resulting from the reaction of atmospheric nitrogen and oxygen during the combustion process.', '它是内燃机产生的空气污染物之一，源于燃烧过程中大气氮与氧的反应。'),
])
zh['fs-idp52451792'] = tr(by['fs-idp52451792'], [
 ('At room temperature, nitric oxide is a colorless gas consisting of diatomic molecules.', '室温下一氧化氮是由双原子分子组成的无色气体。'),
 ('As is often the case with molecules that contain an unpaired electron, two molecules combine to form a dimer by pairing their unpaired electrons to form a bond.', '含未成对电子的分子常会两两配对成键形成二聚体，一氧化氮也是如此。'),
 ('Liquid and solid NO both contain N<sub>2</sub>O<sub>2</sub> dimers, like that shown in ', '液态和固态 NO 均含有 N<sub>2</sub>O<sub>2</sub> 二聚体，如'),
 ('Figure 18.34', '图 18.34'),
 ('Most substances with unpaired electrons exhibit color by absorbing visible light; however, NO is colorless because the absorption of light is not in the visible region of the spectrum.', '所示。多数含未成对电子的物质因吸收可见光而显色；然而 NO 无色，因为其光吸收不在可见光区。'),
])
zh['CNX_Chem_18_07_N2O2'] = tr_fig(by['CNX_Chem_18_07_N2O2'],
 '图示 NO 与 N<sub>2</sub>O<sub>2</sub> 之间的平衡。N<sub>2</sub>O<sub>2</sub> 分子会吸收光。',
 '两个以双向箭头相连的路易斯结构：左侧为数字 2 旁的一个氮原子（带一个单电子和一对孤对电子）与带两对孤对电子的氧原子形成双键；右侧为两个各带一对孤对电子的氮原子以单键相连，各自再与带两对孤对电子的氧原子形成双键。')
zh['fs-idp124712112'] = tr(by['fs-idp124712112'], [
 ('Cooling a mixture of equal parts nitric oxide and nitrogen dioxide to −21 °C produces dinitrogen trioxide, a blue liquid consisting of N<sub>2</sub>O<sub>3</sub> molecules (shown in ', '将等份一氧化氮与二氧化氮的混合物冷却至 −21 °C，得到三氧化二氮——一种由 N<sub>2</sub>O<sub>3</sub> 分子组成的蓝色液体（见'),
 ('Figure 18.35', '图 18.35'),
 ('Dinitrogen trioxide exists only in the liquid and solid states.', '）。三氧化二氮仅存在于液态和固态。'),
 ('When heated, it reverts to a mixture of NO and NO<sub>2</sub>.', '受热时又分解为 NO 和 NO<sub>2</sub> 的混合物。'),
])
zh['CNX_Chem_18_07_molecreso2'] = tr_fig(by['CNX_Chem_18_07_molecreso2'],
 '三氧化二氮 N<sub>2</sub>O<sub>3</sub> 仅存在于液态或固态，具有图示的分子结构（左）与共振结构（右）。',
 '空间填充模型显示两个标为“N”的蓝色原子彼此相连并与三个标为“O”的红色原子相连；下方为两个以双向箭头相连的路易斯结构：两个氮单键相连，左氮与带两对孤对电子的氧双键相连，右氮带一对孤对电子并与一个带两对孤对电子的氧双键、一个带三对孤对电子的氧单键相连。')
zh['fs-idp82359632'] = tr(by['fs-idp82359632'], [
 ('It is possible to prepare nitrogen dioxide in the laboratory by heating the nitrate of a heavy metal, or by the reduction of concentrated nitric acid with copper metal, as shown in ', '实验室中可加热重金属硝酸盐，或用铜还原浓硝酸制备二氧化氮，如'),
 ('Figure 18.36', '图 18.36'),
 ('Commercially, it is possible to prepare nitrogen dioxide by oxidizing nitric oxide with air.', '所示。工业上则用空气氧化一氧化氮制备二氧化氮。'),
])
zh['CNX_Chem_18_07_CuHNO32NO2'] = tr_fig(by['CNX_Chem_18_07_CuHNO32NO2'],
 '金属铜与浓 HNO<sub>3</sub> 反应生成 Cu(NO<sub>3</sub>)<sub>2</sub> 溶液和棕色 NO<sub>2</sub> 烟雾。（来源：Mark Ott 作品改编）',
 '三张以向右箭头相连的照片：左图为夹持的试管盛无色溶液，上方悬有一根金属丝；中图为金属丝浸入浅绿色液体并逸出浅棕色气体；右图为金属丝浸入深绿色液体并逸出棕色气体。')
zh['fs-idp23039360'] = tr(by['fs-idp23039360'], [
 ('The nitrogen dioxide molecule (illustrated in ', '二氧化氮分子（示于'),
 ('Figure 18.37', '图 18.37'),
 (') contains an unpaired electron, which is responsible for its color and paramagnetism.', '）含有一个未成对电子，这决定了它的颜色和顺磁性。'),
 ('It is also responsible for the dimerization of NO<sub>2</sub>.', '该未成对电子也导致 NO<sub>2</sub> 发生二聚。'),
 ('At low pressures or at high temperatures, nitrogen dioxide has a deep brown color that is due to the presence of the NO<sub>2</sub> molecule.', '在低压或高温下，由于存在 NO<sub>2</sub> 分子，二氧化氮呈深棕色。'),
 ('At low temperatures, the color almost entirely disappears as dinitrogen tetraoxide, N<sub>2</sub>O<sub>4</sub>, forms.', '低温下生成四氧化二氮 N<sub>2</sub>O<sub>4</sub>，颜色几乎完全消失。'),
 ('At room temperature, an equilibrium exists:', '室温下存在如下平衡：'),
])
zh['CNX_Chem_18_07_N2O4'] = tr_fig(by['CNX_Chem_18_07_N2O4'],
 '图示二氧化氮（NO<sub>2</sub>，左）与四氧化二氮（N<sub>2</sub>O<sub>4</sub>，右）的分子结构和共振结构。',
 '两个空间填充模型和两个路易斯结构：左侧模型为一个标“N”的蓝色原子与两个标“O”的红色原子相连，右侧模型为两个“N”原子各与两个“O”原子相连；下方路易斯结构显示氮上有一个单电子，并通过双向箭头连接双键位置互换的共振式。')
zh['fs-idp120707200'] = tr(by['fs-idp120707200'], [
 ('Dinitrogen pentaoxide, N<sub>2</sub>O<sub>5</sub> (illustrated in ', '五氧化二氮 N<sub>2</sub>O<sub>5</sub>（示于'),
 ('Figure 18.38', '图 18.38'),
 ('), is a white solid that is formed by the dehydration of nitric acid by phosphorus(V) oxide (tetraphosphorus decoxide):', '）是白色固体，由五氧化二磷（十氧化四磷）使硝酸脱水制得：'),
])
zh['fs-idp30681184'] = tr(by['fs-idp30681184'], [
 ('It is unstable above room temperature, decomposing to N<sub>2</sub>O<sub>4</sub> and O<sub>2</sub>.', '它在高于室温时不稳定，分解为 N<sub>2</sub>O<sub>4</sub> 和 O<sub>2</sub>。'),
])
zh['CNX_Chem_18_07_N2O5'] = tr_fig(by['CNX_Chem_18_07_N2O5'],
 '图示五氧化二氮 N<sub>2</sub>O<sub>5</sub> 分子的结构及一种共振结构。',
 '空间填充模型与路易斯结构：两个标“N”的蓝色原子各与两个标“O”的红色原子相连，中间以一个“O”原子桥连；路易斯结构显示两个氮原子通过桥氧相连，各自另有一个双键氧和一个单键氧。')
zh['fs-idp68612624'] = tr(by['fs-idp68612624'], [
 ('The oxides of nitrogen(III), nitrogen(IV), and nitrogen(V) react with water and form nitrogen-containing oxyacids.', '氮(III)、氮(IV)和氮(V)的氧化物与水反应生成含氮含氧酸。'),
 ('Nitrogen(III) oxide, N<sub>2</sub>O<sub>3</sub>, is the anhydride of nitrous acid; HNO<sub>2</sub> forms when N<sub>2</sub>O<sub>3</sub> reacts with water.', '三氧化二氮 N<sub>2</sub>O<sub>3</sub> 是亚硝酸的酸酐；N<sub>2</sub>O<sub>3</sub> 与水反应生成 HNO<sub>2</sub>。'),
 ('There are no stable oxyacids containing nitrogen with an oxidation state of 4+; therefore, nitrogen(IV) oxide, NO<sub>2</sub>, disproportionates in one of two ways when it reacts with water.', '不存在氮呈 +4 氧化态的稳定含氧酸，因此二氧化氮 NO<sub>2</sub> 与水反应时按两种方式之一发生歧化。'),
 ('In cold water, a mixture of HNO<sub>2</sub> and HNO<sub>3</sub> forms.', '在冷水中生成 HNO<sub>2</sub> 与 HNO<sub>3</sub> 的混合物。'),
 ('At higher temperatures, HNO<sub>3</sub> and NO will form.', '在较高温度下则生成 HNO<sub>3</sub> 和 NO。'),
 ('Nitrogen(V) oxide, N<sub>2</sub>O<sub>5</sub>, is the anhydride of nitric acid; HNO<sub>3</sub> is produced when N<sub>2</sub>O<sub>5</sub> reacts with water:', '五氧化二氮 N<sub>2</sub>O<sub>5</sub> 是硝酸的酸酐；N<sub>2</sub>O<sub>5</sub> 与水反应生成 HNO<sub>3</sub>：'),
])
zh['fs-idp245790208'] = tr(by['fs-idp245790208'], [
 ('The nitrogen oxides exhibit extensive oxidation-reduction behavior.', '氮氧化物表现出丰富的氧化还原行为。'),
 ('Nitrous oxide resembles oxygen in its behavior when heated with combustible substances.', '一氧化二氮与可燃物共热时的行为类似氧气。'),
 ('N<sub>2</sub>O is a strong oxidizing agent that decomposes when heated to form nitrogen and oxygen.', 'N<sub>2</sub>O 是强氧化剂，受热分解为氮和氧。'),
 ('Because one-third of the gas liberated is oxygen, nitrous oxide supports combustion better than air (one-fifth oxygen).', '由于释放的气体中有三分之一是氧气，一氧化二氮比空气（含五分之一氧气）更助燃。'),
 ('A glowing splinter bursts into flame when thrust into a bottle of this gas.', '将带余烬的木条伸入盛有此气体的瓶中，会复燃。'),
 ('Nitric oxide acts both as an oxidizing agent and as a reducing agent.', '一氧化氮既可作为氧化剂，也可作为还原剂。'),
 ('For example:', '例如：'),
])
zh['fs-idp32170576'] = tr(by['fs-idp32170576'], [
 ('Nitrogen dioxide (or dinitrogen tetraoxide) is a good oxidizing agent.', '二氧化氮（或四氧化二氮）是良好的氧化剂。'),
 ('For example:', '例如：'),
])
save(slug, '氮的存在、制备与性质', zh)

# ---------------- 18.8 ----------------
slug = '18-8-occurrence-preparation-and-properties-of-phosphorus'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = common(slug, '18.8', '磷的存在、制备与性质', '描述磷的性质、制备与用途', '4121db69-abc4-44ab-b659-373f244a35bc')
zh['fs-idp52194704'] = tr(by['fs-idp52194704'], [
 ('The industrial preparation of phosphorus is by heating calcium phosphate, obtained from phosphate rock, with sand and coke:', '工业上将取自磷矿石的磷酸钙与砂和焦炭共热制备磷：'),
])
zh['fs-idp5816832'] = tr(by['fs-idp5816832'], [
 ('The phosphorus distills out of the furnace and is condensed into a solid or burned to form P<sub>4</sub>O<sub>10</sub>.', '磷从炉中蒸馏出来，冷凝为固体或燃烧生成 P<sub>4</sub>O<sub>10</sub>。'),
 ('The preparation of many other phosphorus compounds begins with P<sub>4</sub>O<sub>10</sub>.', '许多其他磷化合物的制备都以 P<sub>4</sub>O<sub>10</sub> 为起点。'),
 ('The acids and phosphates are useful as fertilizers and in the chemical industry.', '磷酸和磷酸盐可用作肥料及化工原料。'),
 ('Other uses are in the manufacture of special alloys such as ferrophosphorus and phosphor bronze.', '其他用途包括制造磷铁、磷青铜等特种合金。'),
 ('Phosphorus is important in making pesticides, matches, and some plastics.', '磷在制造农药、火柴和某些塑料方面也很重要。'),
 ('Phosphorus is an active nonmetal.', '磷是活泼的非金属。'),
 ('In compounds, phosphorus usually occurs in oxidation states of 3−, 3+, and 5+.', '在化合物中，磷通常呈 −3、+3 和 +5 氧化态。'),
 ('Phosphorus exhibits oxidation numbers that are unusual for a group 15 element in compounds that contain phosphorus-phosphorus bonds; examples include diphosphorus tetrahydride, H<sub>2</sub>P-PH<sub>2</sub>, and tetraphosphorus trisulfide, P<sub>4</sub>S<sub>3</sub>, illustrated in ', '在含磷磷键的化合物中，磷表现出对第 15 族元素而言不寻常的氧化数，例如四氢化二磷 H<sub>2</sub>P-PH<sub>2</sub> 和三硫化四磷 P<sub>4</sub>S<sub>3</sub>（见'),
 ('Figure 18.39', '图 18.39'),
 ('.', '）。'),
])
zh['CNX_Chem_18_08_P4S3'] = tr_fig(by['CNX_Chem_18_08_P4S3'],
 'P<sub>4</sub>S<sub>3</sub> 是任意擦燃火柴头部的组分。',
 '球棍模型：三个标“P”的橙色原子以单键连成三角形，每个“P”与标“S”的黄色原子单键相连，而每个“S”又与另一个橙色“P”单键相连。')
zh['blk-00001'] = '<h3 data-type="title">磷的含氧化合物</h3>'
zh['fs-idp85748768'] = tr(by['fs-idp85748768'], [
 ('Phosphorus forms two common oxides, phosphorus(III) oxide (or tetraphosphorus hexaoxide), P<sub>4</sub>O<sub>6</sub>, and phosphorus(V) oxide (or tetraphosphorus decaoxide), P<sub>4</sub>O<sub>10</sub>, both shown in ', '磷形成两种常见氧化物：磷(III)氧化物（六氧化四磷）P<sub>4</sub>O<sub>6</sub> 与磷(V)氧化物（十氧化四磷）P<sub>4</sub>O<sub>10</sub>，均示于'),
 ('Figure 18.40', '图 18.40'),
 ('Phosphorus(III) oxide is a white crystalline solid with a garlic-like odor.', '磷(III)氧化物是带蒜臭的白色晶体固体。'),
 ('Its vapor is very poisonous.', '其蒸气有剧毒。'),
 ('It oxidizes slowly in air and inflames when heated to 70 °C, forming P<sub>4</sub>O<sub>10</sub>.', '它在空气中缓慢氧化，加热至 70 °C 时着火生成 P<sub>4</sub>O<sub>10</sub>。'),
 ('Phosphorus(III) oxide dissolves slowly in cold water to form phosphorous acid, H<sub>3</sub>PO<sub>3</sub>.', '磷(III)氧化物在冷水中缓慢溶解，生成亚磷酸 H<sub>3</sub>PO<sub>3</sub>。'),
])
zh['CNX_Chem_18_08_P4O6P4O10'] = tr_fig(by['CNX_Chem_18_08_P4O6P4O10'],
 '图示 P<sub>4</sub>O<sub>6</sub>（左）与 P<sub>4</sub>O<sub>10</sub>（右）的分子结构。',
 '两个球棍模型：左模型由三个标“P”的橙色原子与标“O”的红色原子交替构成六元环，每个“P”另连一个桥氧通向一个橙色原子；右模型在类似六元环基础上，每个“P”多连两个氧，其中向上的氧经桥氧连接另一橙色原子。')
zh['fs-idm7162480'] = tr(by['fs-idm7162480'], [
 ('Phosphorus(V) oxide, P<sub>4</sub>O<sub>10</sub>, is a white powder that is prepared by burning phosphorus in excess oxygen.', '磷(V)氧化物 P<sub>4</sub>O<sub>10</sub> 是白色粉末，由磷在过量氧气中燃烧制得。'),
 ('Its enthalpy of formation is very high (−2984 kJ), and it is quite stable and a very poor oxidizing agent.', '其生成焓很负（−2984 kJ），相当稳定，是很弱的氧化剂。'),
 ('Dropping P<sub>4</sub>O<sub>10</sub> into water produces a hissing sound, heat, and orthophosphoric acid:', '将 P<sub>4</sub>O<sub>10</sub> 投入水中会发出嘶嘶声并放热，生成正磷酸：'),
])
zh['blk-00003'] = '<h3 data-type="title">磷的卤化物</h3>'
zh['fs-idp70568512'] = tr(by['fs-idp70568512'], [
 ('Phosphorus will react directly with the halogens, forming trihalides, PX<sub>3</sub>, and pentahalides, PX<sub>5</sub>.', '磷可直接与卤素反应，生成三卤化磷 PX<sub>3</sub> 和五卤化磷 PX<sub>5</sub>。'),
 ('The trihalides are much more stable than the corresponding nitrogen trihalides; nitrogen pentahalides do not form because of nitrogen’s inability to form more than four bonds.', '三卤化磷比相应的三卤化氮稳定得多；由于氮不能形成超过四个键，故不存在五卤化氮。'),
])
zh['fs-idp182518880'] = tr(by['fs-idp182518880'], [
 ('The chlorides PCl<sub>3</sub> and PCl<sub>5</sub>, both shown in ', '氯化物 PCl<sub>3</sub> 和 PCl<sub>5</sub>（均示于'),
 ('Figure 18.41', '图 18.41'),
 (', are the most important halides of phosphorus.', '）是磷最重要的卤化物。'),
 ('Phosphorus trichloride is a colorless liquid that is prepared by passing chlorine over molten phosphorus.', '三氯化磷是无色液体，由氯气通过熔融磷制得。'),
 ('Phosphorus pentachloride is an off-white solid that is prepared by oxidizing the trichloride with excess chlorine.', '五氯化磷是灰白色固体，由过量氯气氧化三氯化磷制得。'),
 ('The pentachloride sublimes when warmed and forms an equilibrium with the trichloride and chlorine when heated.', '五氯化磷受热即升华，加热时与三氯化磷和氯建立平衡。'),
])
zh['CNX_Chem_18_08_PCl3PCl5'] = tr_fig(by['CNX_Chem_18_08_PCl3PCl5'],
 '图示气相中 PCl<sub>3</sub>（左）与 PCl<sub>5</sub>（右）的分子结构。',
 '两个球棍模型：左模型中一个标“P”的橙色原子与三个标“Cl”的绿色原子以单键相连；右模型中一个“P”原子与五个“Cl”原子以单键相连。')
zh['fs-idp21181152'] = tr(by['fs-idp21181152'], [
 ('Like most other nonmetal halides, both phosphorus chlorides react with an excess of water and yield hydrogen chloride and an oxyacid: PCl<sub>3</sub> yields phosphorous acid H<sub>3</sub>PO<sub>3</sub> and PCl<sub>5</sub> yields phosphoric acid, H<sub>3</sub>PO<sub>4</sub>.', '与多数其他非金属卤化物一样，两种氯化磷均与过量水反应生成氯化氢和含氧酸：PCl<sub>3</sub> 生成亚磷酸 H<sub>3</sub>PO<sub>3</sub>，PCl<sub>5</sub> 生成磷酸 H<sub>3</sub>PO<sub>4</sub>。'),
])
save(slug, '磷的存在、制备与性质', zh)
