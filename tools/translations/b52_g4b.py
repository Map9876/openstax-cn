# -*- coding: utf-8 -*-
import sys, re, json
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from b52_helpers import tr, tr_fig

slug = '18-9-occurrence-preparation-and-compounds-of-oxygen'
d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = json.load(open('/tmp/b52_18_9_a.json'))
def put(bid, pairs):
    if isinstance(pairs, str): zh[bid] = pairs
    else: zh[bid] = tr(by[bid], pairs)

put('fs-idm71724768', [
 ('The oxides of the metals of groups 1 and 2 and of thallium(I) oxide react with water and form hydroxides.', '第 1、2 族金属氧化物及氧化亚铊(Tl<sub>2</sub>O)与水反应生成氢氧化物。'),
 ('Examples of such reactions are:', '此类反应的例子如下：'),
])
put('fs-idp12102384', [
 ('The oxides of the alkali metals have little industrial utility, unlike magnesium oxide, calcium oxide, and aluminum oxide.', '与氧化镁、氧化钙和氧化铝不同，碱金属氧化物工业用途很少。'),
 ('Magnesium oxide is important in making firebrick, crucibles, furnace linings, and thermal insulation—applications that require chemical and thermal stability.', '氧化镁用于制造耐火砖、坩埚、炉衬和隔热材料，这些用途要求化学与热稳定性。'),
 ('Calcium oxide, sometimes called ', '氧化钙在工业市场有时称为'),
 ('quicklime', '生石灰'),
 (' or lime in the industrial market, is very reactive, and its principal uses reflect its reactivity.', '或石灰，反应性很强，其主要用途正体现了这一反应性。'),
 ('Pure calcium oxide emits an intense white light when heated to a high temperature (as illustrated in ', '纯氧化钙加热至高温时会发出强烈白光（如'),
 ('Figure 18.43', '图 18.43'),
 ('). Blocks of calcium oxide heated by gas flames were the stage lights in theaters before electricity was available.', '所示）。在电力出现之前，用燃气火焰加热的氧化钙块曾是剧院的舞台照明光源。'),
 ('This is the source of the phrase “in the limelight.”', '“in the limelight”（置于聚光灯下）一词即源于此。'),
])
put('blk-00017', '<h3 data-type="title">非金属的含氧化合物</h3>')
put('fs-idm14503248', [
 ('Most nonmetals react with oxygen to form nonmetal oxides.', '大多数非金属与氧反应生成非金属氧化物。'),
 ('Depending on the available oxidation states for the element, a variety of oxides might form.', '依据该元素可取的氧化态，可能形成多种氧化物。'),
 ('Fluorine will combine with oxygen to form fluorides such as OF<sub>2</sub>, where the oxygen has a 2+-oxidation state.', '氟与氧化合形成氟化物如 OF<sub>2</sub>，其中氧呈 +2 氧化态。'),
])
put('blk-00019', '<h4 data-type="title">硫的含氧化合物</h4>')
put('fs-idm62637712', [
 ('The two common oxides of sulfur are sulfur dioxide, SO<sub>2</sub>, and sulfur trioxide, SO<sub>3</sub>.', '硫的两种常见氧化物是二氧化硫 SO<sub>2</sub> 和三氧化硫 SO<sub>3</sub>。'),
 ('The odor of burning sulfur comes from sulfur dioxide.', '硫燃烧的气味来自二氧化硫。'),
 ('Sulfur dioxide, shown in ', '二氧化硫示于'),
 ('Figure 18.47', '图 18.47'),
 (', occurs in volcanic gases and in the atmosphere near industrial plants that burn fuel containing sulfur compounds.', '，存在于火山气体及燃烧含硫燃料的工厂附近大气中。'),
])
put('CNX_Chem_18_09_Sulfrdiox', tr_fig(by['CNX_Chem_18_09_Sulfrdiox'],
 '图示二氧化硫的分子结构（左）与共振式（右）。',
 '球棍模型显示一个标“S”的黄色原子两侧各连一个标“O”的红色原子；下方以双向箭头连接两个互为镜像的路易斯结构：硫带一对孤对电子，与一个氧双键、与另一个氧单键。'))
put('fs-idm30601216', tr(by['fs-idm30601216'], [
 ('Commercial production of sulfur dioxide is from either burning sulfur or roasting sulfide ores such as ZnS, FeS<sub>2</sub>, and Cu<sub>2</sub>S in air.', '工业上通过燃烧硫或在空气中焙烧 ZnS、FeS<sub>2</sub>、Cu<sub>2</sub>S 等硫化物矿制备二氧化硫。'),
 (' (Roasting, which forms the metal oxide, is the first step in the separation of many metals from their ores.)', '（焙烧生成金属氧化物，是从矿石中分离许多金属的第一步。）'),
 ('A convenient method for preparing sulfur dioxide in the laboratory is by the action of a strong acid on either sulfite salts containing the ', '实验室中便捷的制法是用强酸作用于含 '),
 (' ion or hydrogen sulfite salts containing ', ' 离子的亚硫酸盐，或含 '),
 (' Sulfurous acid, H<sub>2</sub>SO<sub>3</sub>, forms first, but quickly decomposes into sulfur dioxide and water.', ' 的亚硫酸氢盐。先生成亚硫酸 H<sub>2</sub>SO<sub>3</sub>，但很快分解为二氧化硫和水。'),
 ('Sulfur dioxide also forms when many reducing agents react with hot, concentrated sulfuric acid.', '许多还原剂与热浓硫酸反应也生成二氧化硫。'),
 ('Sulfur trioxide forms slowly when heating sulfur dioxide and oxygen together, and the reaction is exothermic:', '将二氧化硫与氧气共热缓慢生成三氧化硫，该反应放热：'),
]))
put('fs-idp54699968', [
 ('Sulfur dioxide is a gas at room temperature, and the SO<sub>2</sub> molecule is bent.', '室温下二氧化硫为气体，SO<sub>2</sub> 分子呈弯曲形。'),
 ('Sulfur trioxide melts at 17 °C and boils at 43 °C.', '三氧化硫熔点 17 °C，沸点 43 °C。'),
 ('In the vapor state, its molecules are single SO<sub>3</sub> units (shown in ', '气态时其分子为单个 SO<sub>3</sub> 单元（示于'),
 ('Figure 18.48', '图 18.48'),
 ('), but in the solid state, SO<sub>3</sub> exists in several polymeric forms.', '），但固态 SO<sub>3</sub> 以多种聚合形式存在。'),
])
put('CNX_Chem_18_09_Sulfrtriox', tr_fig(by['CNX_Chem_18_09_Sulfrtriox'],
 '图示气相三氧化硫的结构（上）及其共振式（下）。',
 '球棍模型显示一个标“S”的黄色原子与三个标“O”的红色原子相连；下方以双向箭头连接三个路易斯结构，区别仅在于双键氧所处位置分别为上方、左下和右下。'))
put('blk-00021', '<h4 data-type="title">卤素的含氧化合物</h4>')
put('fs-idm65795712', [
 ('The halogens do not react directly with oxygen, but it is possible to prepare binary oxygen-halogen compounds by the reactions of the halogens with oxygen-containing compounds.', '卤素不与氧直接反应，但可通过卤素与含氧化合物反应制备二元氧卤化合物。'),
 ('Oxygen compounds with chlorine, bromine, and iodine are oxides because oxygen is the more electronegative element in these compounds.', '氯、溴、碘与氧形成的化合物是氧化物，因为其中氧的电负性更大。'),
 ('On the other hand, fluorine compounds with oxygen are fluorides because fluorine is the more electronegative element.', '另一方面，氟与氧形成的化合物是氟化物，因为氟的电负性更大。'),
])
put('fs-idp159291200', [
 ('As a class, the oxides are extremely reactive and unstable, and their chemistry has little practical importance.', '这类氧化物反应性极强且不稳定，其化学实际意义不大。'),
 ('Dichlorine oxide, formally called dichlorine monoxide, and chlorine dioxide, both shown in ', '一氧化二氯（正式名一氧化二氯）与二氧化氯（均示于'),
 ('Figure 18.49', '图 18.49'),
 (', are the only commercially important compounds.', '）是仅有的具有商业价值的化合物。'),
 ('They are important as bleaching agents (for use with pulp and flour) and for water treatment.', '它们作为漂白剂（用于纸浆和面粉）及水处理剂十分重要。'),
])
put('CNX_Chem_18_09_Cl2OClO2', tr_fig(by['CNX_Chem_18_09_Cl2OClO2'],
 '图示 (a) Cl<sub>2</sub>O 与 (b) ClO<sub>2</sub> 分子的结构。',
 '两个标为“a”和“b”的空间填充模型：模型 a 为一个标“O”的红色原子呈 V 形连接两个标“Cl”的绿色原子；模型 b 为一个“Cl”原子呈 V 形连接两个“O”原子。'))
put('blk-00023', '<h3 data-type="title">非金属含氧酸及其盐</h3>')
put('blk-00025', '<h3 data-type="title">氮的含氧酸与盐</h3>')
put('fs-idm61348288', [
 ('Nitrogen pentaoxide, N<sub>2</sub>O<sub>5</sub>, and NO<sub>2</sub> react with water to form nitric acid, HNO<sub>3</sub>.', '五氧化二氮 N<sub>2</sub>O<sub>5</sub> 和 NO<sub>2</sub> 与水反应生成硝酸 HNO<sub>3</sub>。'),
 ('Alchemists, as early as the eighth century, knew nitric acid (shown in ', '早在八世纪，炼金术士就已知硝酸（示于'),
 ('Figure 18.50', '图 18.50'),
 (') as ', '），称之为'),
 ('aqua fortis', '“强水”'),
 (' (meaning "strong water").', '（意为“强水”）。'),
 ('The acid was useful in the separation of gold from silver because it dissolves silver but not gold.', '该酸能溶解银而不溶解金，故可用于分离金和银。'),
 ('Traces of nitric acid occur in the atmosphere after thunderstorms, and its salts are widely distributed in nature.', '雷雨后大气中存在微量硝酸，其盐在自然界分布广泛。'),
 ('There are tremendous deposits of Chile saltpeter, NaNO<sub>3</sub>, in the desert region near the boundary of Chile and Peru.', '智利与秘鲁边界附近的沙漠地区有巨大的智利硝石 NaNO<sub>3</sub> 矿藏。'),
 ('Bengal saltpeter, KNO<sub>3</sub>, occurs in India and in other countries of the Far East.', '孟加拉硝石 KNO<sub>3</sub> 产于印度及远东其他国家。'),
])
put('CNX_Chem_18_09_HNO3', tr_fig(by['CNX_Chem_18_09_HNO3'],
 '图示硝酸 HNO<sub>3</sub> 的分子结构（左）及其共振式（右）。',
 '空间填充模型显示一个标“N”的蓝色原子三面连接标“O”的红色原子，其中一个红色原子再连一个标“H”的白色原子；下方以双向箭头连接两个路易斯结构，区别在于双键氧与单键氧的上下位置互换。'))
put('fs-idp180830096', [
 ('In the laboratory, it is possible to produce nitric acid by heating a nitrate salt (such as sodium or potassium nitrate) with concentrated sulfuric acid:', '实验室中可用浓硫酸与硝酸盐（如硝酸钠或硝酸钾）共热制取硝酸：'),
])
put('fs-idp16395920', [
 ('Ostwald process', '奥斯特瓦尔德法'),
 (' is the commercial method for producing nitric acid.', '是工业上生产硝酸的方法。'),
 ('This process involves the oxidation of ammonia to nitric oxide, NO; oxidation of nitric oxide to nitrogen dioxide, NO<sub>2</sub>; and further oxidation and hydration of nitrogen dioxide to form nitric acid:', '该过程包括氨氧化为一氧化氮 NO、一氧化氮氧化为二氧化氮 NO<sub>2</sub>，以及二氧化氮进一步氧化并水合生成硝酸：'),
])
put('fs-idp27580736', '<p id="fs-idp27580736">或</p>')
put('fs-idm385968', [
 ('Pure nitric acid is a colorless liquid.', '纯硝酸是无色液体。'),
 ('However, it is often yellow or brown in color because NO<sub>2</sub> forms as the acid decomposes.', '但由于分解产生 NO<sub>2</sub>，常呈黄色或棕色。'),
 ('Nitric acid is stable in aqueous solution; solutions containing 68% of the acid are commercially available concentrated nitric acid.', '硝酸在水溶液中稳定；含 68% 硝酸的溶液即市售浓硝酸。'),
 ('It is both a strong oxidizing agent and a strong acid.', '它既是强氧化剂，又是强酸。'),
])
put('fs-idp47264016', [
 ('The action of nitric acid on a metal rarely produces H<sub>2</sub> (by reduction of H<sup>+</sup>) in more than small amounts.', '硝酸作用于金属时，很少产生超过微量的 H<sub>2</sub>（由 H<sup>+</sup> 还原而来）。'),
 ('Instead, the reduction of nitrogen occurs.', '发生还原的是氮而非氢离子。'),
 ('The products formed depend on the concentration of the acid, the activity of the metal, and the temperature.', '产物取决于酸的浓度、金属的活泼性和温度。'),
 ('Normally, a mixture of nitrates, nitrogen oxides, and various reduction products form.', '通常生成硝酸盐、氮氧化物和各种还原产物的混合物。'),
 ('Less active metals such as copper, silver, and lead reduce concentrated nitric acid primarily to nitrogen dioxide.', '铜、银、铅等较不活泼金属主要将浓硝酸还原为二氧化氮。'),
 ('The reaction of dilute nitric acid with copper produces NO.', '稀硝酸与铜反应生成 NO。'),
 ('In each case, the nitrate salts of the metals crystallize upon evaporation of the resultant solutions.', '各种情况下，蒸发所得溶液即可析出相应金属的硝酸盐。'),
])
put('fs-idm58177632', [
 ('Nonmetallic elements, such as sulfur, carbon, iodine, and phosphorus, undergo oxidation by concentrated nitric acid to their oxides or oxyacids, with the formation of NO<sub>2</sub>:', '硫、碳、碘、磷等非金属元素被浓硝酸氧化为氧化物或含氧酸，同时生成 NO<sub>2</sub>：'),
])
put('fs-idm7528336', [
 ('Nitric acid oxidizes many compounds; for example, concentrated nitric acid readily oxidizes hydrochloric acid to chlorine and chlorine dioxide.', '硝酸可氧化许多化合物；例如浓硝酸易将盐酸氧化为氯和二氧化氯。'),
 ('A mixture of one part concentrated nitric acid and three parts concentrated hydrochloric acid (called ', '一体积浓硝酸与三体积浓盐酸的混合物（称为'),
 ('aqua regia', '王水'),
 (', which means royal water) reacts vigorously with metals.', '，意为“王之水”）与金属剧烈反应。'),
 ('This mixture is particularly useful in dissolving gold, platinum, and other metals that are more difficult to oxidize than hydrogen.', '该混合物尤其适于溶解金、铂等比氢更难氧化的金属。'),
 ('A simplified equation to represent the action of ', '表示'),
 ('aqua regia', '王水'),
 (' on gold is:', '作用于金的简化方程式为：'),
])
put('fs-idm29734944', [
 ('Nitrates', '硝酸盐'),
 (', salts of nitric acid, form when metals, oxides, hydroxides, or carbonates react with nitric acid.', '是硝酸的盐，由金属、氧化物、氢氧化物或碳酸盐与硝酸反应生成。'),
 ('Most nitrates are soluble in water; indeed, one of the significant uses of nitric acid is to prepare soluble metal nitrates.', '大多数硝酸盐溶于水；事实上硝酸的重要用途之一就是制备可溶性金属硝酸盐。'),
])
put('fs-idp61633936', [
 ('Nitric acid finds extensive use in the laboratory and in chemical industries as a strong acid and strong oxidizing agent.', '硝酸作为强酸和强氧化剂在实验室与化学工业中用途广泛。'),
 ('It is important in the manufacture of explosives, dyes, plastics, and drugs.', '在炸药、染料、塑料和药物制造中十分重要。'),
 ('Salts of nitric acid (nitrates) are valuable as fertilizers.', '硝酸的盐（硝酸盐）是重要肥料。'),
 ('Gunpowder is a mixture of potassium nitrate, sulfur, and charcoal.', '黑火药是硝酸钾、硫和木炭的混合物。'),
])
put('fs-idm58939888', [
 ('The reaction of N<sub>2</sub>O<sub>3</sub> with water gives a pale blue solution of nitrous acid, HNO<sub>2</sub>.', 'N<sub>2</sub>O<sub>3</sub> 与水反应生成淡蓝色的亚硝酸 HNO<sub>2</sub> 溶液。'),
 ('However, HNO<sub>2</sub> (shown in ', '不过 HNO<sub>2</sub>（示于'),
 ('Figure 18.51', '图 18.51'),
 (') is easier to prepare by the addition of an acid to a solution of nitrite; nitrous acid is a weak acid, so the nitrite ion is basic in aqueous solution:', '）更便于向亚硝酸盐溶液中加酸制得；亚硝酸是弱酸，故亚硝酸根在水溶液中呈碱性：'),
])
put('fs-idm29214096', [
 ('Nitrous acid is very unstable and exists only in solution.', '亚硝酸很不稳定，只存在于溶液中。'),
 ('It disproportionates slowly at room temperature (rapidly when heated) into nitric acid and nitric oxide.', '室温下缓慢歧化（加热时迅速）为硝酸和一氧化氮。'),
 ('Nitrous acid is an active oxidizing agent with strong reducing agents, and strong oxidizing agents oxidize it to nitric acid.', '对强还原剂而言亚硝酸是活泼氧化剂，而强氧化剂又可将它氧化为硝酸。'),
])
put('CNX_Chem_18_09_NitrosAcid', tr_fig(by['CNX_Chem_18_09_NitrosAcid'],
 '图示亚硝酸 HNO<sub>2</sub> 分子的结构。',
 '空间填充模型显示一个标“N”的蓝色原子两侧连接标“O”的红色原子，其中一个红色原子再连一个标“H”的白色原子。'))
put('fs-idp79466448', [
 ('Sodium nitrite, NaNO<sub>2</sub>, is an additive to meats such as hot dogs and cold cuts.', '亚硝酸钠 NaNO<sub>2</sub> 是热狗、熟肉等肉制品的添加剂。'),
 ('The nitrite ion has two functions.', '亚硝酸根有两种作用。'),
 ('It limits the growth of bacteria that can cause food poisoning, and it prolongs the meat’s retention of its red color.', '它抑制可致食物中毒的细菌生长，并延长肉制品保持红色的时间。'),
 ('The addition of sodium nitrite to meat products is controversial because nitrous acid reacts with certain organic compounds to form a class of compounds known as nitrosamines.', '在肉制品中添加亚硝酸钠存在争议，因为亚硝酸会与某些有机化合物反应生成一类称为亚硝胺的化合物。'),
 ('Nitrosamines produce cancer in laboratory animals.', '亚硝胺能在实验动物中诱发癌症。'),
 ('This has prompted the FDA to limit the amount of NaNO<sub>2</sub> in foods.', '这促使美国食品药品监督管理局限制食品中 NaNO<sub>2</sub> 的含量。'),
])
put('blk-00027', '<h3 data-type="title">磷的含氧酸与盐</h3>')
put('fs-idp99137072', [
 ('Pure orthophosphoric acid, H<sub>3</sub>PO<sub>4</sub> (shown in ', '纯正磷酸 H<sub>3</sub>PO<sub>4</sub>（示于'),
 ('Figure 18.52', '图 18.52'),
 ('), forms colorless, deliquescent crystals that melt at 42 °C.', '）形成无色易潮解的晶体，熔点 42 °C。'),
 ('The common name of this compound is phosphoric acid, and is commercially available as a viscous 82% solution known as syrupy phosphoric acid.', '该化合物通称磷酸，商品形式常为黏稠的 82% 溶液，称糖浆状磷酸。'),
 ('One use of phosphoric acid is as an additive to many soft drinks.', '磷酸的用途之一是作为许多软饮料的添加剂。'),
])
put('fs-idm47466240', [
 ('One commercial method of preparing orthophosphoric acid is to treat calcium phosphate rock with concentrated sulfuric acid:', '工业制备正磷酸的一种方法是用浓硫酸处理磷酸钙矿石：'),
])
put('CNX_Chem_18_09_Phosphate', tr_fig(by['CNX_Chem_18_09_Phosphate'],
 '纯正磷酸 H<sub>3</sub>PO<sub>4</sub> 无色，具有图示分子结构（左）与路易斯结构（右）。',
 '空间填充模型显示一个标“P”的橙色原子四面连接标“O”的红色原子，其中三个红色原子再连标“H”的白色原子；下方路易斯结构中磷以单键连四个氧，其中三个氧各带两对孤对电子并连氢，另一个氧带三对孤对电子。'))
put('fs-idm60228576', [
 ('Dilution of the products with water, followed by filtration to remove calcium sulfate, gives a dilute acid solution contaminated with calcium dihydrogen phosphate, Ca(H<sub>2</sub>PO<sub>4</sub>)<sub>2</sub>, and other compounds associated with calcium phosphate rock.', '产物用水稀释后过滤除去硫酸钙，得到含磷酸二氢钙 Ca(H<sub>2</sub>PO<sub>4</sub>)<sub>2</sub> 及磷酸钙矿伴生杂质的稀酸溶液。'),
 ('It is possible to prepare pure orthophosphoric acid by dissolving P<sub>4</sub>O<sub>10</sub> in water.', '将 P<sub>4</sub>O<sub>10</sub> 溶于水可制得纯正磷酸。'),
])
put('fs-idp83768768', [
 ('The action of water on P<sub>4</sub>O<sub>6</sub>, PCl<sub>3</sub>, PBr<sub>3</sub>, or PI<sub>3</sub> forms phosphorous acid, H<sub>3</sub>PO<sub>3</sub> (shown in ', '水与 P<sub>4</sub>O<sub>6</sub>、PCl<sub>3</sub>、PBr<sub>3</sub> 或 PI<sub>3</sub> 作用生成亚磷酸 H<sub>3</sub>PO<sub>3</sub>（示于'),
 ('Figure 18.53', '图 18.53'),
 ('). The best method for preparing pure phosphorous acid is by hydrolyzing phosphorus trichloride:', '）。制备纯亚磷酸的最佳方法是水解三氯化磷：'),
])
put('fs-idp57027376', [
 ('Heating the resulting solution expels the hydrogen chloride and leads to the evaporation of water.', '加热所得溶液驱出氯化氢并使水蒸发。'),
 ('When sufficient water evaporates, white crystals of phosphorous acid will appear upon cooling.', '水分蒸发到一定程度后，冷却即析出亚磷酸白色晶体。'),
 ('The crystals are deliquescent, very soluble in water, and have an odor like that of garlic.', '晶体易潮解、极易溶于水，带有类似大蒜的气味。'),
 ('The solid melts at 70.1 °C and decomposes at about 200 °C by disproportionation into phosphine and orthophosphoric acid:', '固体熔点 70.1 °C，约 200 °C 时歧化分解为膦和正磷酸：'),
])
put('CNX_Chem_18_09_PhosphAcid', tr_fig(by['CNX_Chem_18_09_PhosphAcid'],
 '亚磷酸 H<sub>3</sub>PO<sub>3</sub> 分子中只有与氧相连的两个氢原子具有酸性。',
 '空间填充模型显示一个标“P”的橙色原子三面连标“O”的红色原子、另一面连标“H”的白色原子，其中两个红色原子再连白色氢原子；下方路易斯结构中磷单键连一个氢和三个氧，两个氧各带两对孤对电子并连氢，另一个氧带三对孤对电子。'))
put('blk-00029', '<h3 data-type="title">硫的含氧酸与盐</h3>')
put('fs-idm1538016', [
 ('The preparation of sulfuric acid, H<sub>2</sub>SO<sub>4</sub> (shown in ', '硫酸 H<sub>2</sub>SO<sub>4</sub>（示于'),
 ('Figure 18.54', '图 18.54'),
 ('), begins with the oxidation of sulfur to sulfur trioxide and then converting the trioxide to sulfuric acid.', '）的制备先将硫氧化为三氧化硫，再将三氧化硫转化为硫酸。'),
 ('Pure sulfuric acid is a colorless, oily liquid that freezes at 10.5 °C.', '纯硫酸是无色油状液体，凝固点 10.5 °C。'),
 ('It fumes when heated because the acid decomposes to water and sulfur trioxide.', '加热时发烟，因为硫酸分解为水和三氧化硫。'),
 ('The heating process causes the loss of more sulfur trioxide than water, until reaching a concentration of 98.33% acid.', '加热过程中三氧化硫损失多于水，直至酸浓度达到 98.33%。'),
 ('Acid of this concentration boils at 338 °C without further change in concentration (a constant boiling solution) and is commercially concentrated H<sub>2</sub>SO<sub>4</sub>.', '该浓度硫酸在 338 °C 沸腾且浓度不再变化（恒沸溶液），即市售浓硫酸 H<sub>2</sub>SO<sub>4</sub>。'),
 ('The amount of sulfuric acid used in industry exceeds that of any other manufactured compound.', '工业上硫酸的用量超过任何其他人工制造的化合物。'),
])
put('CNX_Chem_18_09_SulfrAcid', tr_fig(by['CNX_Chem_18_09_SulfrAcid'],
 '硫酸具有四面体分子结构。',
 '空间填充模型显示一个标“S”的黄色原子四面连接标“O”的红色原子，其中两个红色原子再连标“H”的白色原子。'))
put('fs-idp65301664', [
 ('The strong affinity of concentrated sulfuric acid for water makes it a good dehydrating agent.', '浓硫酸对水的强亲和力使其成为良好的脱水剂。'),
 ('It is possible to dry gases and immiscible liquids that do not react with the acid by passing them through the acid.', '将不与硫酸反应的气体和不混溶液体通过硫酸即可干燥。'),
])
put('fs-idm32710656', tr(by['fs-idm32710656'], [
 ('Sulfuric acid is a strong diprotic acid that ionizes in two stages.', '硫酸是强二元酸，分两步电离。'),
 ('In aqueous solution, the first stage is essentially complete.', '在水溶液中第一步电离基本完全。'),
 ('The secondary ionization is not nearly so complete, and ', '第二步电离远不完全，'),
 (' is a moderately strong acid (about 25% ionized in solution of a ', ' 是中等强度酸（在 '),
 (' salt: ', ' 的盐溶液中约 25% 电离：'),
 (').', '）。'),
]))
put('fs-idm8078544', [
 ('Being a diprotic acid, sulfuric acid forms both sulfates, such as Na<sub>2</sub>SO<sub>4</sub>, and hydrogen sulfates, such as NaHSO<sub>4</sub>.', '作为二元酸，硫酸既形成硫酸盐（如 Na<sub>2</sub>SO<sub>4</sub>），也形成硫酸氢盐（如 NaHSO<sub>4</sub>）。'),
 ('Most sulfates are soluble in water; however, the sulfates of barium, strontium, calcium, and lead are only slightly soluble in water.', '大多数硫酸盐溶于水；但钡、锶、钙、铅的硫酸盐在水中仅微溶。'),
])
put('fs-idp20480', tr(by['fs-idp20480'], [
 ('Among the important sulfates are Na<sub>2</sub>SO<sub>4</sub>⋅10H<sub>2</sub>O and Epsom salts, MgSO<sub>4</sub>⋅7H<sub>2</sub>O.', '重要硫酸盐包括 Na<sub>2</sub>SO<sub>4</sub>⋅10H<sub>2</sub>O 和泻盐 MgSO<sub>4</sub>⋅7H<sub>2</sub>O。'),
 ('Because the ', '由于 '),
 (' ion is an acid, hydrogen sulfates, such as NaHSO<sub>4</sub>, exhibit acidic behavior, and this compound is the primary ingredient in some household cleansers.', ' 离子呈酸性，硫酸氢盐（如 NaHSO<sub>4</sub>）表现酸性，该化合物是某些家用清洁剂的主要成分。'),
]))
put('fs-idp48096528', tr(by['fs-idp48096528'], [
 ('Hot, concentrated sulfuric acid is an oxidizing agent.', '热的浓硫酸是氧化剂。'),
 ('Depending on its concentration, the temperature, and the strength of the reducing agent, sulfuric acid oxidizes many compounds and, in the process, undergoes reduction to SO<sub>2</sub>, ', '视浓度、温度及还原剂强弱而定，硫酸可氧化许多化合物，自身被还原为 SO<sub>2</sub>、'),
 (' ', '、'),
 (' S, H<sub>2</sub>S<sub>,</sub> or S<sup>2−</sup>.', ' S、H<sub>2</sub>S 或 S<sup>2−</sup>。'),
]))
put('fs-idm4279232', tr(by['fs-idm4279232'], [
 ('Sulfur dioxide dissolves in water to form a solution of sulfurous acid, as expected for the oxide of a nonmetal.', '二氧化硫溶于水形成亚硫酸溶液，这符合非金属氧化物的特征。'),
 ('Sulfurous acid is unstable, and it is not possible to isolate anhydrous H<sub>2</sub>SO<sub>3</sub>.', '亚硫酸不稳定，无法分离出无水 H<sub>2</sub>SO<sub>3</sub>。'),
 ('Heating a solution of sulfurous acid expels the sulfur dioxide.', '加热亚硫酸溶液会驱出二氧化硫。'),
 ('Like other diprotic acids, sulfurous acid ionizes in two steps: The hydrogen sulfite ion, ', '与其他二元酸一样，亚硫酸分两步电离：生成亚硫酸氢根 '),
 (' and the sulfite ion, ', ' 与亚硫酸根 '),
 (' form.', '。'),
 ('Sulfurous acid is a moderately strong acid.', '亚硫酸是中等强度酸。'),
 ('Ionization is about 25% in the first stage, but it is much less in the second (', '第一步电离约 25%，第二步小得多（'),
 (' and ', ' 与 '),
 (').', '）。'),
]))
put('fs-idp145310240', [
 ('In order to prepare solid sulfite and hydrogen sulfite salts, it is necessary to add a stoichiometric amount of a base to a sulfurous acid solution and then evaporate the water.', '要制备固态亚硫酸盐和亚硫酸氢盐，需向亚硫酸溶液中加入化学计量量的碱，再蒸发水。'),
 ('These salts also form from the reaction of SO<sub>2</sub> with oxides and hydroxides.', '这些盐也可由 SO<sub>2</sub> 与氧化物或氢氧化物反应生成。'),
 ('Heating solid sodium hydrogen sulfite forms sodium sulfite, sulfur dioxide, and water:', '加热固态亚硫酸氢钠生成亚硫酸钠、二氧化硫和水：'),
])
put('fs-idp206115680', [
 ('Strong oxidizing agents can oxidize sulfurous acid.', '强氧化剂可氧化亚硫酸。'),
 ('Oxygen in the air oxidizes it slowly to the more stable sulfuric acid:', '空气中的氧将其缓慢氧化为更稳定的硫酸：'),
])
put('blk-00031', '<h3 data-type="title">卤素的含氧酸及其盐</h3>')
put('fs-idm47315952', [
 ('The compounds HXO, HXO<sub>2</sub>, HXO<sub>3</sub>, and HXO<sub>4</sub>, where X represents Cl, Br, or I, are the hypohalous, halous, halic, and perhalic acids, respectively.', '化合物 HXO、HXO<sub>2</sub>、HXO<sub>3</sub> 和 HXO<sub>4</sub>（X 为 Cl、Br 或 I）分别为次卤酸、亚卤酸、卤酸和高卤酸。'),
 ('The strengths of these acids increase from the hypohalous acids, which are very weak acids, to the perhalic acids, which are very strong.', '这些酸的强度从极弱的次卤酸逐渐增强到很强的高卤酸。'),
 ('Table 18.2', '表 18.2'),
 (' lists the known acids, and, where known, their pK<sub>a</sub> values are given in parentheses.', '列出了已知酸，已知者括号内给出其 pK<sub>a</sub> 值。'),
])
tab = by['fs-idp152462192']
tab = tr(tab, [
 ('This table has five columns and six rows.', '本表有五列六行。'),
 ('The first row is a header row, and it labels each column: ', '第一行为表头，各列标注：'),
 ('Under the “Name” column are the following: hypohalous, halous, halic, perhalic, and paraperhalic.', '“名称”列依次为次卤酸、亚卤酸、卤酸、高卤酸和高高卤酸。'),
 ('Under the “Fluorine” column is H O F and the rest of the rows are empty.', '“氟”列仅有 HOF，其余为空。'),
 ('Under the “Chlorine” column are: ', '“氯”列依次为：'),
 ('Under the “Bromine” column are: ', '“溴”列依次为：'),
 ('Under the “Iodine” column are: ', '“碘”列依次为：'),
 ('>Name<', '>名称<'), ('>Fluorine<', '>氟<'), ('>Chlorine<', '>氯<'), ('>Bromine<', '>溴<'), ('>Iodine<', '>碘<'),
 ('>hypohalous<', '>次卤酸<'), ('>halous<', '>亚卤酸<'), ('>halic<', '>卤酸<'), ('>perhalic<', '>高卤酸<'), ('>paraperhalic<', '>高高卤酸<'),
])
put('fs-idp152462192', tab)
put('fs-idm58677424', [
 ('The only known oxyacid of fluorine is the very unstable hypofluorous acid, HOF, which is prepared by the reaction of gaseous fluorine with ice:', '氟唯一已知的含氧酸是极不稳定的次氟酸 HOF，由气态氟与冰反应制得：'),
])
put('fs-idp21282672', [
 ('The compound is very unstable and decomposes above −40 °C.', '该化合物极不稳定，在 −40 °C 以上即分解。'),
 ('This compound does not ionize in water, and there are no known salts.', '它在水中不电离，也未发现相应的盐。'),
 ('It is uncertain whether the name hypofluorous acid is even appropriate for HOF; a more appropriate name might be hydrogen hypofluorite.', '“次氟酸”这一名称是否适用于 HOF 尚不确定；更恰当的名称或许是氟化氢氧（次氟酸氢）。'),
])
put('fs-idm12187664', [
 ('The reactions of chlorine and bromine with water are analogous to that of fluorine with ice, but these reactions do not go to completion, and mixtures of the halogen and the respective hypohalous and hydrohalic acids result.', '氯和溴与水的反应类似于氟与冰的反应，但反应不完全，得到卤素与相应次卤酸、氢卤酸的混合物。'),
 ('Other than HOF, the hypohalous acids only exist in solution.', '除 HOF 外，次卤酸只存在于溶液中。'),
 ('The hypohalous acids are all very weak acids; however, HOCl is a stronger acid than HOBr, which, in turn, is stronger than HOI.', '次卤酸都是很弱的酸；但 HOCl 酸性强于 HOBr，HOBr 又强于 HOI。'),
])
put('fs-idm52966960', [
 ('The addition of base to solutions of the hypohalous acids produces solutions of salts containing the basic hypohalite ions, OX<sup>−</sup>.', '向次卤酸溶液中加碱，得到含碱性次卤酸根 OX<sup>−</sup> 的盐溶液。'),
 ('It is possible to isolate these salts as solids.', '可分离出这些盐的固体。'),
 ('All of the hypohalites are unstable with respect to disproportionation in solution, but the reaction is slow for hypochlorite.', '所有次卤酸盐在溶液中都易歧化，但次氯酸盐反应较慢。'),
 ('Hypobromite and hypoiodite disproportionate rapidly, even in the cold:', '次溴酸盐和次碘酸盐即使在低温下也迅速歧化：'),
])
put('fs-idp53552928', [
 ('Sodium hypochlorite is an inexpensive bleach (Clorox) and germicide.', '次氯酸钠是廉价漂白剂（如高乐氏）和杀菌剂。'),
 ('The commercial preparation involves the electrolysis of cold, dilute, aqueous sodium chloride solutions under conditions where the resulting chlorine and hydroxide ion can react.', '工业制法是在使生成的氯与氢氧根能够反应的条件下电解冷的稀氯化钠溶液。'),
 ('The net reaction is:', '净反应为：'),
])
put('fs-idm9228176', [
 ('The only definitely known halous acid is chlorous acid, HClO<sub>2</sub>, obtained by the reaction of barium chlorite with dilute sulfuric acid:', '唯一确知的亚卤酸是亚氯酸 HClO<sub>2</sub>，由亚氯酸钡与稀硫酸反应制得：'),
])
put('fs-idm3702800', [
 ('Filtering the insoluble barium sulfate leaves a solution of HClO<sub>2</sub>.', '滤去不溶的硫酸钡，得到 HClO<sub>2</sub> 溶液。'),
 ('Chlorous acid is not stable; it slowly decomposes in solution to yield chlorine dioxide, hydrochloric acid, and water.', '亚氯酸不稳定，在溶液中缓慢分解为二氧化氯、盐酸和水。'),
 ('Chlorous acid reacts with bases to give salts containing the chlorite ion (shown in ', '亚氯酸与碱反应生成含亚氯酸根的盐（示于'),
 ('Figure 18.55', '图 18.55'),
 ('). Sodium chlorite finds an extensive application in the bleaching of paper because it is a strong oxidizing agent and does not damage the paper.', '）。亚氯酸钠广泛用于纸张漂白，因为它是强氧化剂且不损伤纸张。'),
])
put('CNX_Chem_18_09_ChloritIon', tr_fig(by['CNX_Chem_18_09_ChloritIon'],
 '亚氯酸与碱反应生成亚氯酸根离子 ClO<sub>2</sub><sup>−</sup>。',
 '三个带方括号和负电荷上标的分子模型：左侧为氯原子带两对孤对电子，以单键连两个氧原子，三者夹角约 109.5°；中间为标“Cl”的绿色原子连两个标“O”的红色原子的空间填充模型；右侧为路易斯结构，氯带两对孤对电子，两侧各有一个带四对孤对电子的氧。'))
put('fs-idp60019552', [
 ('Chloric acid, HClO<sub>3</sub>, and bromic acid, HBrO<sub>3</sub>, are stable only in solution.', '氯酸 HClO<sub>3</sub> 和溴酸 HBrO<sub>3</sub> 只在溶液中稳定。'),
 ('The reaction of iodine with concentrated nitric acid produces stable white iodic acid, HIO<sub>3</sub>:', '碘与浓硝酸反应生成稳定的白色碘酸 HIO<sub>3</sub>：'),
])
put('fs-idm69933232', [
 ('It is possible to obtain the lighter halic acids from their barium salts by reaction with dilute sulfuric acid.', '较轻卤素对应的卤酸可由其钡盐与稀硫酸反应制得。'),
 ('The reaction is analogous to that used to prepare chlorous acid.', '该反应与制备亚氯酸的反应类似。'),
 ('All of the halic acids are strong acids and very active oxidizing agents.', '所有卤酸都是强酸和很活泼的氧化剂。'),
 ('The acids react with bases to form salts containing chlorate ions (shown in ', '这些酸与碱反应生成含氯酸根离子的盐（示于'),
 ('Figure 18.56', '图 18.56'),
 ('). Another preparative method is the electrochemical oxidation of a hot solution of a metal halide to form the appropriate metal chlorates.', '）。另一制法是电解氧化热的金属卤化物溶液，得到相应的金属氯酸盐。'),
 ('Sodium chlorate is a weed killer; potassium chlorate is used as an oxidizing agent.', '氯酸钠是除草剂；氯酸钾用作氧化剂。'),
])
put('CNX_Chem_18_09_ClO3Ion', tr_fig(by['CNX_Chem_18_09_ClO3Ion'],
 '卤酸与碱反应生成氯酸根离子 ClO<sub>3</sub><sup>−</sup>。',
 '三个带方括号和负电荷上标的分子模型：左侧为氯原子带一对孤对电子，以单键连三个氧原子，夹角约 109.5°；中间为标“Cl”的绿色原子连三个标“O”的红色原子的空间填充模型；右侧为路易斯结构，氯带一对孤对电子，周围三个氧各带四对孤对电子。'))
put('fs-idm25050720', [
 ('Perchloric acid, HClO<sub>4</sub>, forms when treating a perchlorate, such as potassium perchlorate, with sulfuric acid under reduced pressure.', '减压条件下用硫酸处理高氯酸盐（如高氯酸钾）可生成高氯酸 HClO<sub>4</sub>。'),
 ('The HClO<sub>4</sub> can be distilled from the mixture:', '可从混合物中蒸馏出 HClO<sub>4</sub>：'),
])
put('fs-idp39285584', [
 ('Dilute aqueous solutions of perchloric acid are quite stable thermally, but concentrations above 60% are unstable and dangerous.', '高氯酸稀水溶液热稳定性良好，但浓度超过 60% 时不稳定且危险。'),
 ('Perchloric acid and its salts are powerful oxidizing agents, as the very electronegative chlorine is more stable in a lower oxidation state than 7+.', '高氯酸及其盐是强氧化剂，因为电负性很大的氯在较低氧化态比 +7 更稳定。'),
 ('Serious explosions have occurred when heating concentrated solutions with easily oxidized substances.', '浓溶液与易氧化物质共热曾引发严重爆炸。'),
 ('However, its reactions as an oxidizing agent are slow when perchloric acid is cold and dilute.', '但冷而稀的高氯酸作为氧化剂反应缓慢。'),
 ('The acid is among the strongest of all acids.', '高氯酸是最强的酸之一。'),
 ('Most salts containing the perchlorate ion (shown in ', '大多数含高氯酸根离子的盐（示于'),
 ('Figure 18.57', '图 18.57'),
 (') are soluble.', '）可溶。'),
 ('It is possible to prepare them from reactions of bases with perchloric acid and, commercially, by the electrolysis of hot solutions of their chlorides.', '它们可由碱与高氯酸反应制得，工业上则通过电解其氯化物热溶液制备。'),
])
put('CNX_Chem_18_09_PerchloIon', tr_fig(by['CNX_Chem_18_09_PerchloIon'],
 '高氯酸与碱反应，或电解相应氯化物热溶液，均可生成高氯酸根离子 ClO<sub>4</sub><sup>−</sup>。',
 '两个均带负电荷上标的模型：左侧为标“Cl”的绿色原子连四个标“O”的红色原子的空间填充模型；右侧为带方括号的路易斯结构，中心氯原子周围四个氧各带四对孤对电子。'))
put('fs-idp110410496', [
 ('Perbromate salts are difficult to prepare, and the best syntheses currently involve the oxidation of bromates in basic solution with fluorine gas followed by acidification.', '高溴酸盐难以制备，目前最佳合成路线是用氟气在碱性溶液中氧化溴酸盐，随后酸化。'),
 ('There are few, if any, commercial uses of this acid or its salts.', '该酸及其盐几乎没有商业用途。'),
])

ids = [b['id'] for b in d['blocks']]
missing = set(ids) - set(zh)
extra = set(zh) - set(ids)
assert not missing and not extra, (missing, extra)
json.dump(zh, open('/tmp/b52_18_9_b.json','w'), ensure_ascii=False, indent=2)
print('b blocks', len(zh))
