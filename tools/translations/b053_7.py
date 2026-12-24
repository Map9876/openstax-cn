# -*- coding: utf-8 -*-
"""B053: 20.2 醇与醚、20.3 醛酮羧酸酯、20.4 胺与酰胺"""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from b053_helpers import tr, tr_fig, common_section, finish

def load(slug):
    d = json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))
    return {b['id']: b['en'] for b in d['blocks']}

# ================= 20.2 醇与醚 =================
S = '20-2-alcohols-and-ethers'
BY = load(S)
OBJ = ['描述醇的结构与性质', '描述醚的结构与性质', '命名并画出醇与醚的结构']
zh = common_section(S, '20.2', '醇与醚', OBJ)
zh['page_8a5a66ca-b690-4656-8bf4-ce10c3d6786e_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_8a5a66ca-b690-4656-8bf4-ce10c3d6786e_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">20.2</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">醇与醚</span></h2>'
HEADS = {
 'blk-00001': ('醇', 'h3'), 'blk-00003': ('醇的命名', 'h4'),
 'blk-00005': ('醇的命名', 'h4'), 'blk-00007': ('解答', 'h4'),
 'blk-00009': ('检验你的学习', 'h4'), 'blk-00011': ('醚', 'h3'),
 'blk-00013': ('醚的命名', 'h4'), 'blk-00015': ('解答', 'h4'),
 'blk-00017': ('检验你的学习', 'h4'), 'blk-00019': ('碳水化合物与糖尿病', 'h4'),
 'blk-00021': ('脚注', 'h3'),
}
for bid,(t,tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{t}</{tag}>'
def P(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs,str) else pairs
def F(bid, cap):
    zh[bid] = tr_fig(BY[bid], cap)

P('fs-idm483680', '本节我们将学习醇与醚。')
P('fs-idm66465552', [('Incorporation of an oxygen atom into carbon- and hydrogen-containing molecules leads to new functional groups and new families of compounds.', '将氧原子引入含碳、氢的分子会产生新的官能团和新的化合物家族。'), ('When the oxygen atom is attached by single bonds, the molecule is either an alcohol or ether.', '当氧原子以单键相连时，该分子为醇或醚。')])
P('fs-idm33604032', [
 ('Alcohols are derivatives of hydrocarbons in which an –OH group has replaced a hydrogen atom.', '醇是烃的衍生物，其中一个氢原子被 –OH 基团取代。'),
 ('Although all alcohols have one or more hydroxyl (–OH) functional groups, they do not behave like bases such as NaOH and KOH.', '尽管所有醇都含一个或多个羟基（–OH）官能团，但它们并不表现得像 NaOH、KOH 那样的碱。'),
 ('NaOH and KOH are ionic compounds that contain OH', 'NaOH 和 KOH 是含 OH'),
 (' ions. Alcohols are covalent molecules; the –OH group in an alcohol molecule is attached to a carbon atom by a covalent bond.', ' 离子的离子化合物；醇是共价分子，醇分子中的 –OH 基团通过共价键与碳原子相连。'),
])
P('fs-idm13274688', [
 ('Ethanol, CH', '乙醇 CH'),
 (', also called ethyl alcohol, is a particularly important alcohol for human use.', '，又称酒精，对人类 particularly 重要。'),
 ('Ethanol is the alcohol produced by some species of yeast that is found in wine, beer, and distilled drinks.', '乙醇是某些酵母产生的醇，存在于葡萄酒、啤酒和蒸馏酒中。'),
 ('It has long been prepared by humans harnessing the metabolic efforts of yeasts in fermenting various sugars:', '人类长期利用酵母发酵各种糖的代谢作用来制备乙醇：'),
])
P('fs-idm8648512', '大量乙醇以酸为催化剂，由水与乙烯的加成反应合成：')
P('fs-idp8269216', '可制备含两个或更多羟基的醇，例如 1,2-乙二醇（乙二醇，用作防冻剂）和 1,2,3-丙三醇（甘油，用作化妆品和药物的溶剂）：')
P('fs-idm24572576', [
 ('The name of an alcohol comes from the hydrocarbon from which it was derived.', '醇的名称来自其所由衍生的烃。'),
 ('The final -e in the name of the hydrocarbon is replaced by -ol , and the carbon atom to which the –OH group is bonded is indicated by a number placed before the name.', '将烃名称词尾的 -e 换成 -ol，并在名称前加数字标明与 –OH 基团相连的碳原子位次。'),
])
P('fs-idp6654240', [
 ('Ethers are compounds that contain the functional group –O–.', '醚是含有官能团 –O– 的化合物。'),
 ('Ethers do not have a designated suffix like the other types of molecules we have named so far.', '与前面命名过的其他分子不同，醚没有专门的后缀。'),
 ('In the IUPAC system, the oxygen atom and the smaller carbon branch are named as an alkoxy substituent and the remainder of the molecule as the base chain, as in alkanes.', '在 IUPAC 体系中，氧原子与较小的碳支链一起命名为烷氧基取代基，分子其余部分作为母体链，与烷烃命名类似。'),
 ('As shown in the following compound, the red symbols represent the smaller alkyl group and the oxygen atom, which would be named “methoxy.”', '如下述化合物所示，红色符号代表较小烷基与氧原子，命名为“甲氧基”。'),
 ('The larger carbon branch would be ethane, making the molecule methoxyethane.', '较大的碳支链为乙烷，故该分子为甲氧基乙烷。'),
 ('Many ethers are referred to with common names instead of the IUPAC system names.', '许多醚使用俗名而非 IUPAC 系统名称。'),
 ('For common names, the two branches connected to the oxygen atom are named separately and followed by “ether.”', '俗名中，与氧原子相连的两个支链分别命名，后加“醚”字。'),
 ('The common name for the compound shown in Example 20.9 is ethylmethyl ether:', '示例 20.9 中化合物的俗名为甲乙醚：'),
])
P('fs-idp12818416', '醚可由两分子醇脱去一分子水制得。例如，乙醇在限量硫酸作用下加热至 140 °C，生成二乙醚和水：')
P('fs-idp6657008', [
 ('In the general formula for ethers, R— O —R, the hydrocarbon groups (R) may be the same or different.', '醚的通式为 R—O—R，其中烃基（R）可以相同或不同。'),
 ('Diethyl ether, the most widely used compound of this class, is a colorless, volatile liquid that is highly flammable.', '二乙醚是该类化合物中应用最广的一种，为无色、易挥发、高度易燃的液体。'),
 ('It was first used in 1846 as an anesthetic, but better anesthetics have now largely taken its place.', '1846 年首次用作麻醉剂，如今已基本被更好的麻醉剂取代。'),
 ('Diethyl ether and other ethers are presently used primarily as solvents for gums, fats, waxes, and resins.', '二乙醚及其他醚目前主要用作树胶、脂肪、蜡和树脂的溶剂。'),
 ('Tertiary -butyl methyl ether, C', '叔丁基甲醚 C'),
 (' (abbreviated MTBE—italicized portions of names are not counted when ranking the groups alphabetically—so butyl comes before methyl in the common name), is used as an additive for gasoline.', '（缩写 MTBE；按字母顺序排列基团时名称中的斜体部分不计，故俗名中丁基排在甲基之前）用作汽油添加剂。'),
 ('MTBE belongs to a group of chemicals known as oxygenates due to their capacity to increase the oxygen content of gasoline.', 'MTBE 属于含氧化合物一类，因其能提高汽油的含氧量。'),
])
P('fs-idm73541184', [
 ('Carbohydrates are large biomolecules made up of carbon, hydrogen, and oxygen.', '碳水化合物是由碳、氢、氧组成的大型生物分子。'),
 ('The dietary forms of carbohydrates are foods rich in these types of molecules, like pastas, bread, and candy.', '膳食中的碳水化合物即富含此类分子的食物，如面食、面包和糖果。'),
 ('The name “carbohydrate” comes from the formula of the molecules, which can be described by the general formula C', '“碳水化合物”之名源于其分子式，可用通式 C'),
 (' which shows that they are in a sense “carbon and water” or “hydrates of carbon.”', ' 表示，表明它们在某种意义上可看作“碳与水”或“碳的水合物”。'),
 ('In many cases, m and n have the same value, but they can be different.', '许多情况下 m 与 n 数值相同，但也可以不同。'),
 ('The smaller carbohydrates are generally referred to as “sugars,” the biochemical term for this group of molecules is “saccharide” from the Greek word for sugar (', '较小的碳水化合物通常称为“糖”，这类分子的生物化学术语为“糖（saccharide）”，源自希腊语“糖”（'),
 ('). Depending on the number of sugar units joined together, they may be classified as monosaccharides (one sugar unit), disaccharides (two sugar units), oligosaccharides (a few sugars), or polysaccharides (the polymeric version of sugars—polymers were described in the feature box earlier in this chapter on recycling plastics).', '）。按连接糖单元数目，可分为单糖（一个糖单元）、二糖（两个糖单元）、寡糖（几个糖）或多糖（糖的聚合形式——聚合物已在本章前文“塑料回收”专栏介绍）。'),
 ('The scientific names of sugars can be recognized by the suffix -ose at the end of the name (for instance, fruit sugar is a monosaccharide called “fructose” and milk sugar is a disaccharide called lactose composed of two monosaccharides, glucose and galactose, connected together).', '糖的学名可以词尾 -ose 识别（例如果糖是称为 fructose 的单糖；乳糖是二糖，由葡萄糖和半乳糖两个单糖连接而成）。'),
 ('Sugars contain some of the functional groups we have discussed: Note the alcohol groups present in the structures and how monosaccharide units are linked to form a disaccharide by formation of an ether.', '糖含有我们讨论过的一些官能团：注意结构中的醇羟基，以及单糖单元如何通过形成醚键连接成二糖。'),
])
P('fs-idm33645104', [
 ('Organisms use carbohydrates for a variety of functions.', '生物体将碳水化合物用于多种功能。'),
 ('Carbohydrates can store energy, such as the polysaccharides glycogen in animals or starch in plants.', '碳水化合物可储存能量，如动物中的糖原和植物中的淀粉等多糖。'),
 ('They also provide structural support, such as the polysaccharide cellulose in plants and the modified polysaccharide chitin in fungi and animals.', '它们也提供结构支撑，如植物中的纤维素多糖，以及真菌和动物中的改性多糖几丁质。'),
 ('The sugars ribose and deoxyribose are components of the backbones of RNA and DNA, respectively.', '核糖与脱氧核糖分别是 RNA 和 DNA 骨架的组分。'),
 ('Other sugars play key roles in the function of the immune system, in cell-cell recognition, and in many other biological roles.', '其他糖在免疫系统功能、细胞识别及许多其他生物学作用中发挥关键作用。'),
])
P('fs-idm20354000', [
 ('Diabetes is a group of metabolic diseases in which a person has a high sugar concentration in their blood (', '糖尿病是一组以血糖浓度过高为特征的代谢性疾病（'),
 ('Diabetes may be caused by insufficient insulin production by the pancreas or by the body’s cells not responding properly to the insulin that is produced.', '病因可能是胰腺分泌胰岛素不足，或机体细胞对已产生的胰岛素反应不正常。'),
 ('In a healthy person, insulin is produced when it is needed and functions to transport glucose from the blood into the cells where it can be used for energy.', '健康人在需要时产生胰岛素，其作用是将葡萄糖从血液运入细胞以供产能。'),
 ('The long-term complications of diabetes can include loss of eyesight, heart disease, and kidney failure.', '糖尿病的长期并发症可包括视力丧失、心脏病和肾衰竭。'),
])
P('fs-idm13367296', [
 ('In 2013, it was estimated that approximately 3.3% of the world’s population (~380 million people) suffered from diabetes, resulting in over a million deaths annually.', '2013 年估计全球约 3.3% 人口（约 3.8 亿人）患糖尿病，每年导致逾百万人死亡。'),
 ('Prevention involves eating a healthy diet, getting plenty of exercise, and maintaining a normal body weight.', '预防包括健康饮食、充足运动和保持正常体重。'),
 ('Treatment involves all of these lifestyle practices and may require injections of insulin.', '治疗包括上述生活方式调整，并可能需要注射胰岛素。'),
])
P('eip-109', [
 ('Even after treatment protocols were introduced, the need to continually monitor their glucose levels posed a challenge for people with diabetes.', '即使治疗方案已经出台，持续监测血糖水平仍是糖尿病患者面临的一大挑战。'),
 ('The first tests required a doctor or lab, and therefore limited access and frequency.', '最早的检测需由医生或实验室完成，因而可及性和检测频率受限。'),
 ('Eventually, researchers developed small tablets that would react to the presence of glucose in urine, but these still required a relatively complex process.', '后来研究人员开发出能与尿液中葡萄糖反应的小片剂，但操作仍较复杂。'),
 ('Chemist Helen Free, who was working on improvements to the tablets, conceived a simpler device: a small test strip.', '化学家海伦·弗里（Helen Free）在改进片剂时构想出更简便的装置：小型试纸。'),
 ('With her husband and research partner, Alfred Free, she produced the first such product for measuring glucose; soon after, she expanded the technology to provide test strips for other compounds and conditions.', '她与丈夫兼研究伙伴阿尔弗雷德·弗里（Alfred Free）共同制出首个此类葡萄糖测量产品；不久又将该技术扩展至其他化合物和病症的试纸。'),
 ('While very recent advances (such as breath tests, discussed earlier in the text) have shown promise in replacing test strips, they have been widely used for decades and remain a primary method today.', '尽管近期进展（如前文所述的呼气检测）有望替代试纸，试纸已广泛使用数十年，至今仍是主要方法。'),
])
P('blk-00023', '5 IUPAC 于 2013 年采纳新命名指南，要求将该数字作为“中缀”而非前缀。例如 2-丙醇的新名称为 propan-2-ol。新命名的广泛采用需要时间，建议学生同时熟悉新旧命名法。')
F('CNX_Chem_20_02_Sugars', '图示果糖（五碳单糖）与乳糖（由两个互为异构体的六碳糖组成的二糖）的分子结构。')
F('CNX_Chem_20_02_Diabetes', '糖尿病以血液中葡萄糖浓度过高为特征。治疗包括改变生活方式、监测血糖水平，有时需注射胰岛素。（来源：“Blausen Medical Communications”/Wikimedia Commons）')
finish(S, '醇与醚', zh)

# ================= 20.3 醛、酮、羧酸与酯 =================
S = '20-3-aldehydes-ketones-carboxylic-acids-and-esters'
BY = load(S)
OBJ = ['描述醛、酮、羧酸与酯的结构和性质']
zh = common_section(S, '20.3', '醛、酮、羧酸与酯', OBJ)
zh['page_5b973783-ed86-4363-9600-4e10fd316b90_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_5b973783-ed86-4363-9600-4e10fd316b90_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">20.3</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">醛、酮、羧酸与酯</span></h2>'
HEADS = {
 'blk-00001': ('醛与酮', 'h3'), 'blk-00003': ('有机化学中的氧化与还原', 'h4'),
 'blk-00005': ('解答', 'h4'), 'blk-00007': ('检验你的学习', 'h4'),
 'blk-00009': ('羧酸与酯', 'h3'),
}
for bid,(t,tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{t}</{tag}>'
def P(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs,str) else pairs
def F(bid, cap):
    zh[bid] = tr_fig(BY[bid], cap)

P('fs-idp53896496', [('Another class of organic molecules contains a carbon atom connected to an oxygen atom by a double bond, commonly called a carbonyl group.', '另一类有机分子含有通过双键与氧原子相连的碳原子，通常称为羰基。'), ('The trigonal planar carbon in the carbonyl group can attach to two other substituents leading to several subfamilies (aldehydes, ketones, carboxylic acids and esters) described in this section.', '羰基中呈平面三角形的碳可再连接两个取代基，形成本节所述的若干亚类（醛、酮、羧酸和酯）。')])
P('fs-idp50721744', [
 ('Both aldehydes and ketones contain a ', '醛和酮都含有'),
 ('carbonyl group', '羰基'),
 (', a functional group with a carbon-oxygen double bond.', '，即含碳—氧双键的官能团。'),
 ('The names for aldehyde and ketone compounds are derived using similar nomenclature rules as for alkanes and alcohols, and include the class-identifying suffixes -al and -one , respectively:', '醛和酮的命名采用与烷烃、醇相似的规则，分别加上类别后缀 -al 和 -one：'),
])
P('fs-idp87077168', [('In an aldehyde, the carbonyl group is bonded to at least one hydrogen atom.', '醛中羰基至少与一个氢原子相连。'), ('In a ketone, the carbonyl group is bonded to two carbon atoms:', '酮中羰基与两个碳原子相连：')])
P('fs-idp15639776', '以文字表示时，醛基写作 –CHO；酮写作 –C(O)– 或 –CO–。')
P('fs-idp17452784', [
 ('In both aldehydes and ketones, the geometry around the carbon atom in the carbonyl group is trigonal planar; the carbon atom exhibits sp', '醛和酮中羰基碳原子的几何构型均为平面三角形，碳原子采取 sp'),
 (' hybridization. Two of the sp', ' 杂化。羰基碳的两个 sp'),
 (' orbitals on the carbon atom in the carbonyl group are used to form σ bonds to the other carbon or hydrogen atoms in a molecule.', ' 轨道用于与分子中其他碳或氢原子形成 σ 键。'),
 ('The remaining sp', '剩余的 sp'),
 (' hybrid orbital forms a σ bond to the oxygen atom.', ' 杂化轨道与氧原子形成 σ 键。'),
 ('The unhybridized p orbital on the carbon atom in the carbonyl group overlaps a p orbital on the oxygen atom to form the π bond in the double bond.', '羰基碳上未杂化的 p 轨道与氧原子的 p 轨道重叠，形成双键中的 π 键。'),
])
P('fs-idm60696832', [
 ('Like the ', '与二氧化碳中的 '),
 (' bond in carbon dioxide, the ', ' 键类似，羰基的 '),
 (' bond of a carbonyl group is polar (recall that oxygen is significantly more electronegative than carbon, and the shared electrons are pulled toward the oxygen atom and away from the carbon atom).', ' 键是有极性的（回想氧的电负性明显大于碳，共用电子被拉向氧原子而远离碳原子）。'),
 ('Many of the reactions of aldehydes and ketones start with the reaction between a Lewis base and the carbon atom at the positive end of the polar ', '醛和酮的许多反应始于路易斯碱与极性 '),
 (' bond to yield an unstable intermediate that subsequently undergoes one or more structural rearrangements to form the final product (', ' 键带正电一端的碳原子反应，生成不稳定中间体，随后经一次或多次结构重排形成最终产物（'),
 ('Figure 20.14', '图 20.14'),
 (').', '）。'),
])
P('fs-idp29962352', [
 ('The importance of molecular structure in the reactivity of organic compounds is illustrated by the reactions that produce aldehydes and ketones.', '分子结构对有机化合物反应活性的重要性，可由生成醛和酮的反应体现。'),
 ('We can prepare a carbonyl group by oxidation of an alcohol—for organic molecules, oxidation of a carbon atom is said to occur when a carbon-hydrogen bond is replaced by a carbon-oxygen bond.', '可通过醇的氧化制备羰基——对有机分子而言，当碳—氢键被碳—氧键取代时，称该碳原子被氧化。'),
 ('The reverse reaction—replacing a carbon-oxygen bond by a carbon-hydrogen bond—is a reduction of that carbon atom.', '逆反应（以碳—氢键取代碳—氧键）则是该碳原子的还原。'),
 ('Recall that oxygen is generally assigned a –2 oxidation number unless it is elemental or attached to a fluorine.', '回想氧通常被指定为 –2 氧化数，除非为单质或与氟相连。'),
 ('Hydrogen is generally assigned an oxidation number of +1 unless it is attached to a metal.', '氢通常被指定为 +1 氧化数，除非与金属相连。'),
 ('Since carbon does not have a specific rule, its oxidation number is determined algebraically by factoring the atoms it is attached to and the overall charge of the molecule or ion.', '碳没有特定规则，其氧化数由所连原子及分子或离子总电荷通过代数计算确定。'),
 ('In general, a carbon atom attached to an oxygen atom will have a more positive oxidation number and a carbon atom attached to a hydrogen atom will have a more negative oxidation number.', '一般地与氧相连的碳氧化数较正，与氢相连的碳氧化数较负。'),
 ('This should fit nicely with your understanding of the polarity of C–O and C–H bonds.', '这与你对 C—O 和 C—H 键极性的理解相符。'),
 ('The other reagents and possible products of these reactions are beyond the scope of this chapter, so we will focus only on the changes to the carbon atoms:', '这些反应的其他试剂与可能产物超出本章范围，故仅关注碳原子的变化：'),
])
P('fs-idp26912672', '图示分子中碳原子的氧化数各是多少？')
P('fs-idp44393648', '此处无需计算氧化态，只需比较与标记碳原子相连的原子类型：')
P('fs-idp30729120', '醛通常由 –OH 官能团位于碳链末端的醇氧化制得：')
P('fs-idp51354096', '合成酮需要 –OH 位于链中部的醇，因为酮的羰基须与两个碳原子相连：')
P('fs-idp56722224', [
 ('An alcohol with its –OH group bonded to a carbon atom that is bonded to no or one other carbon atom will form an aldehyde.', '–OH 所连碳原子不与或仅与一个其他碳原子相连的醇生成醛。'),
 ('An alcohol with its –OH group attached to two other carbon atoms will form a ketone.', '–OH 所连碳原子与另外两个碳原子相连的醇生成酮。'),
 ('If three carbons are attached to the carbon bonded to the –OH, the molecule will not have a C–H bond to be replaced, so it will not be susceptible to oxidation.', '若与 –OH 相连的碳上连有三个碳，则分子没有可被取代的 C—H 键，因而不易被氧化。'),
])
P('fs-idp36184256', [
 ('Formaldehyde, an aldehyde with the formula HCHO, is a colorless gas with a pungent and irritating odor.', '甲醛（HCHO）是无色、有刺鼻刺激性气味的气体。'),
 ('It is sold in an aqueous solution called formalin, which contains about 37% formaldehyde by weight.', '其水溶液称福尔马林，含约 37% 质量分数的甲醛。'),
 ('Formaldehyde causes coagulation of proteins, so it kills bacteria (and any other living organism) and stops many of the biological processes that cause tissue to decay.', '甲醛使蛋白质凝固，因而杀灭细菌（及其他生物）并阻止导致组织腐败的多种生物过程。'),
 ('Thus, formaldehyde is used for preserving tissue specimens and embalming bodies.', '因此甲醛用于保存组织标本和尸体防腐。'),
 ('It is also used to sterilize soil or other materials.', '也用于土壤或其他材料的灭菌。'),
 ('Formaldehyde is used in the manufacture of Bakelite, a hard plastic having high chemical and electrical resistance.', '甲醛还用于制造电木（Bakelite），一种耐化学腐蚀、绝缘性高的硬质塑料。'),
])
P('fs-idp11635888', [
 ('The odor of vinegar is caused by the presence of acetic acid, a carboxylic acid, in the vinegar.', '醋的气味来自其中的乙酸（一种羧酸）。'),
 ('The odor of ripe bananas and many other fruits is due to the presence of esters, compounds that can be prepared by the reaction of a carboxylic acid with an alcohol.', '成熟香蕉和许多其他水果的香气来自酯，酯可由羧酸与醇反应制得。'),
 ('Because esters do not have hydrogen bonds between molecules, they have lower vapor pressures than the alcohols and carboxylic acids from which they are derived (see ', '由于酯分子间不形成氢键，其蒸气压低于合成它们的醇与羧酸（见'),
 ('Figure 20.15', '图 20.15'),
 (').', '）。'),
])
P('fs-idp44521216', [
 ('Both carboxylic acids and esters contain a carbonyl group with a second oxygen atom bonded to the carbon atom in the carbonyl group by a single bond.', '羧酸和酯都含羰基，且羰基碳还以单键连接第二个氧原子。'),
 ('In a carboxylic acid, the second oxygen atom also bonds to a hydrogen atom.', '羧酸中该氧原子还与氢原子相连。'),
 ('In an ester, the second oxygen atom bonds to another carbon atom.', '酯中该氧原子则与另一个碳原子相连。'),
 ('The names for carboxylic acids and esters include prefixes that denote the lengths of the carbon chains in the molecules and are derived following nomenclature rules similar to those for inorganic acids and salts (see these examples):', '羧酸和酯的名称包含表示碳链长度的前缀，命名规则与无机酸和盐类似（见示例）：'),
])
P('fs-idp7408', '这些化学式中酸与酯的官能团以红色标出。')
P('fs-idp57794672', '羧酸官能团中的氢原子可与碱反应生成离子型盐：')
P('fs-idm12686144', '羧酸是弱酸（见酸碱一章），即在水中并非 100% 电离。通常任一时刻溶解在水中的羧酸分子只有约 1% 电离，其余分子在溶液中未解离。')
P('fs-idp17450928', '羧酸可由醛或 –OH 位于碳链末端的醇氧化制得：')
P('fs-idm2251408', '酯由酸与醇反应生成。例如乙酸与乙醇反应生成乙酸乙酯 CH<sub>3</sub>CO<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>：')
P('fs-idp50413488', [
 ('The simplest carboxylic acid is formic acid, HCO', '最简单的羧酸是甲酸 HCO'),
 (', known since 1670. Its name comes from the Latin word ', '，自 1670 年即为人所知。其名源自拉丁语 '),
 ('formicus', 'formicus'),
 (', which means “ant”; it was first isolated by the distillation of red ants.', '，意为“蚂蚁”；它最早由蒸馏红蚂蚁分离得到。'),
 ('It is partially responsible for the pain and irritation of ant and wasp stings, and is responsible for a characteristic odor of ants that can be sometimes detected in their nests.', '它部分导致蚂蚁和黄蜂螫伤的疼痛与刺激，也是有时能在蚁巢中闻到的蚂蚁特有气味的原因。'),
])
P('fs-idp55932432', [
 ('Acetic acid, CH', '乙酸 CH'),
 (', constitutes 3–6% vinegar.', ' 占食醋的 3–6%。'),
 ('Cider vinegar is produced by allowing apple juice to ferment without oxygen present.', '苹果醋是在无氧条件下使苹果汁发酵制成的。'),
 ('Yeast cells present in the juice carry out the fermentation reactions.', '果汁中的酵母细胞进行发酵反应。'),
 ('The fermentation reactions change the sugar present in the juice to ethanol, then to acetic acid.', '发酵反应将果汁中的糖转化为乙醇，再转化为乙酸。'),
 ('Pure acetic acid has a penetrating odor and produces painful burns.', '纯乙酸有刺激性气味，会造成疼痛性灼伤。'),
 ('It is an excellent solvent for many organic and some inorganic compounds, and it is essential in the production of cellulose acetate, a component of many synthetic fibers such as rayon.', '它是许多有机化合物及部分无机化合物的优良溶剂，也是生产醋酸纤维素（人造丝等合成纤维的组分）所必需的原料。'),
])
P('fs-idp43651248', [
 ('The distinctive and attractive odors and flavors of many flowers, perfumes, and ripe fruits are due to the presence of one or more esters (', '许多花朵、香水和成熟果实特有而宜人的气味与风味，源于其中含有一种或多种酯（'),
 ('Figure 20.16', '图 20.16'),
 ('). Among the most important of the natural esters are fats (such as lard, tallow, and butter) and oils (such as linseed, cottonseed, and olive oils), which are esters of the trihydroxyl alcohol glycerine, C', '）。最重要的天然酯包括脂肪（如猪油、牛脂和黄油）与油（如亚麻籽油、棉籽油和橄榄油），它们是三元醇甘油 C'),
 (', with large carboxylic acids, such as palmitic acid, CH', ' 与高级羧酸形成的酯，如棕榈酸 CH'),
 (', stearic acid, CH', '、硬脂酸 CH'),
 (', and oleic acid, ', ' 和油酸 '),
 ('Oleic acid is an unsaturated acid; it contains a ', '油酸是不饱和酸，含一个 '),
 (' double bond. Palmitic and stearic acids are saturated acids that contain no double or triple bonds.', ' 双键。棕榈酸和硬脂酸是饱和酸，不含双键或三键。'),
])
F('CNX_Chem_20_03_COgeom_img', '羰基有极性，中心碳原子周围的键呈平面三角形几何构型。')
F('CNX_Chem_20_03_CarboxEst1_img', '酯是各种植物及其果实气味的原因。')
F('CNX_Chem_20_03_strawberry', '草莓中已鉴定出 350 多种挥发性分子（其中许多属于酯类）。（来源：Rebecca Siegel）')
finish(S, '醛、酮、羧酸与酯', zh)

# ================= 20.4 胺与酰胺 =================
S = '20-4-amines-and-amides'
BY = load(S)
OBJ = ['描述胺的结构与性质', '描述酰胺的结构与性质']
zh = common_section(S, '20.4', '胺与酰胺', OBJ)
zh['page_5f6bcc43-ab2c-48ff-8cf0-115f6697f8ce_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_5f6bcc43-ab2c-48ff-8cf0-115f6697f8ce_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">20.4</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">胺与酰胺</span></h2>'
HEADS = {
 'blk-00001': ('法医学与亲子鉴定中的 DNA', 'h4'),
 'blk-00003': ('成瘾性生物碱', 'h4'),
 'blk-00005': ('蛋白质与酶', 'h4'),
 'blk-00007': ('凯夫拉', 'h4'),
}
for bid,(t,tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{t}</{tag}>'
def P(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs,str) else pairs
def F(bid, cap):
    zh[bid] = tr_fig(BY[bid], cap)

P('fs-idp88512176', [
 ('Amines are molecules that contain carbon-nitrogen bonds.', '胺是含有碳—氮键的分子。'),
 ('The nitrogen atom in an amine has a lone pair of electrons and three bonds to other atoms, either carbon or hydrogen.', '胺中的氮原子有一对孤对电子，并与碳或氢原子形成三个键。'),
 ('Various nomenclatures are used to derive names for amines, but all involve the class-identifying suffix –ine as illustrated here for a few simple examples:', '胺有多种命名法，但都使用类别后缀 -ine，以下列举几个简单示例：'),
])
P('fs-idp59347936', [
 ('In some amines, the nitrogen atom replaces a carbon atom in an aromatic hydrocarbon.', '在某些胺中，氮原子取代芳香烃中的碳原子。'),
 ('Pyridine (', '吡啶（'),
 ('Figure 20.17', '图 20.17'),
 (') is one such heterocyclic amine.', '）就是这样一种杂环胺。'),
 ('A heterocyclic compound contains atoms of two or more different elements in its ring structure.', '杂环化合物的环结构中含有两种或更多不同元素的原子。'),
])
P('fs-idp160626944', [
 ('The genetic material for all living things is a polymer of four different molecules, which are themselves a combination of three subunits.', '所有生物的遗传物质是由四种不同分子构成的聚合物，而每种分子本身又是三个亚基的组合。'),
 ('The genetic information, the code for developing an organism, is contained in the specific sequence of the four molecules, similar to the way the letters of the alphabet can be sequenced to form words that convey information.', '遗传信息（发育出生物体的编码）蕴含在这四种分子的特定排列顺序中，类似字母按序排成传达信息的单词。'),
 ('The information in a DNA sequence is used to form two other types of polymers, one of which are proteins.', 'DNA 序列中的信息用于生成另外两类聚合物，其中一类是蛋白质。'),
 ('The proteins interact to form a specific type of organism with individual characteristics.', '蛋白质相互作用，形成具有个体特征的特定生物体。'),
])
P('fs-idp31248416', [
 ('A genetic molecule is called DNA, which stands for deoxyribonucleic acid.', '一种遗传分子称为 DNA，即脱氧核糖核酸。'),
 ('The four molecules that make up DNA are called nucleotides.', '构成 DNA 的四种分子称为核苷酸。'),
 ('Each nucleotide consists of a single- or double-ringed molecule containing nitrogen, carbon, oxygen, and hydrogen called a nitrogenous base.', '每个核苷酸由含氮、碳、氧、氢的单环或双环分子（含氮碱基）构成。'),
 ('Each base is bonded to a five-carbon sugar called deoxyribose.', '每个碱基与称为脱氧核糖的五碳糖相连。'),
 ('The sugar is in turn bonded to a phosphate group ', '该糖又与磷酸基团相连 '),
 ('When new DNA is made, a polymerization reaction occurs that binds the phosphate group of one nucleotide to the sugar group of a second nucleotide.', '合成新 DNA 时发生聚合反应，将一个核苷酸的磷酸基团与另一个核苷酸的糖基相连。'),
 ('The nitrogenous bases of each nucleotide stick out from this sugar-phosphate backbone.', '各核苷酸的含氮碱基从糖—磷酸骨架向外伸出。'),
 ('DNA is actually formed from two such polymers coiled around each other and held together by hydrogen bonds between the nitrogenous bases.', 'DNA 实际上由两条这样的聚合物相互盘绕，靠含氮碱基间的氢键结合而成。'),
 ('Thus, the two backbones are on the outside of the coiled pair of strands, and the bases are on the inside.', '因此两条骨架位于盘绕双链的外侧，碱基位于内侧。'),
 ('The shape of the two strands wound around each other is called a double helix (see ', '两条链相互缠绕的形状称为双螺旋（见'),
 ('Figure 20.18', '图 20.18'),
 (').', '）。'),
])
P('fs-idp84448528', [
 ('It probably makes sense that the sequence of nucleotides in the DNA of a cat differs from those of a dog.', '猫与狗的 DNA 核苷酸序列不同，这很合理。'),
 ('But it is also true that the sequences of the DNA in the cells of two individual pugs differ.', '但两只不同巴哥犬细胞中的 DNA 序列同样彼此不同。'),
 ('Likewise, the sequences of DNA in you and a sibling differ (unless your sibling is an identical twin), as do those between you and an unrelated individual.', '同样，你与兄弟姐妹的 DNA 序列也不同（除非是同卵双胞胎），你与无亲缘关系者之间更是如此。'),
 ('However, the DNA sequences of two related individuals are more相似 than the sequences of two unrelated individuals', 'PLACEHOLDER'),
])
P('fs-idm25350928', '与氨类似，胺因氮原子上的孤对电子而呈弱碱性：')
P('fs-idp166587776', [
 ('The basicity of an amine’s nitrogen atom plays an important role in much of the compound’s chemistry.', '胺中氮原子的碱性在该化合物的许多化学行为中起重要作用。'),
 ('Amine functional groups are found in a wide variety of compounds, including natural and synthetic dyes, polymers, vitamins, and medications such as penicillin and codeine.', '胺官能团存在于种类繁多的化合物中，包括天然与合成染料、聚合物、维生素，以及青霉素和可待因等药物。'),
 ('They are also found in many molecules essential to life, such as amino acids, hormones, neurotransmitters, and DNA.', '它们也存在于氨基酸、激素、神经递质和 DNA 等生命必需分子中。'),
])
P('fs-idp60584304', [
 ('Since ancient times, plants have been used for medicinal purposes.', '自古以来植物就被用于医疗。'),
 ('One class of substances, called ', '其中一类物质称为'),
 ('alkaloids', '生物碱'),
 (', found in many of these plants has been isolated and found to contain cyclic molecules with an amine functional group.', '，存在于许多此类植物中，分离后发现其含有带胺官能团的环状分子。'),
 ('These amines are bases.', '这些胺是碱。'),
 ('They can react with H', '它们可与稀酸中的 H'),
 (' in a dilute acid to form an ammonium salt, and this property is used to extract them from the plant:', ' 反应生成铵盐，利用这一性质可从植物中提取：'),
])
P('fs-idp111005088', [
 ('The name alkaloid means “like an alkali.”', '“生物碱”之名意为“类似碱”。'),
 ('Thus, an alkaloid reacts with acid.', '因此生物碱与酸反应。'),
 ('The free compound can be recovered after extraction by reaction with a base:', '萃取后与碱反应即可回收游离化合物：'),
])
P('fs-idp96833280', [
 ('The structures of many naturally occurring alkaloids have profound physiological and psychotropic effects in humans.', '许多天然生物碱的结构对人体具有显著的生理与精神作用。'),
 ('Examples of these drugs include nicotine, morphine, codeine, and heroin.', '这类药物包括尼古丁、吗啡、可待因和海洛因。'),
 ('The plant produces these substances, collectively called secondary plant compounds, as chemical defenses against the numerous pests that attempt to feed on the plant:', '植物产生这些统称次生代谢产物的物质，作为化学防御以抵御众多取食植物的害虫：'),
])
P('fs-idp24284304', [
 ('In these diagrams, as is common in representing structures of large organic compounds, carbon atoms in the rings and the hydrogen atoms bonded to them have been omitted for clarity.', '在这些图示中，按大型有机化合物结构表示的惯例，为清晰起见省略了环中的碳原子及与其相连的氢原子。'),
 ('The solid wedges indicate bonds that extend out of the page.', '实楔形线表示伸出纸面的键。'),
 ('The dashed wedges indicate bonds that extend into the page.', '虚楔形线表示伸入纸面的键。'),
 ('Notice that small changes to a part of the molecule change the properties of morphine, codeine, and heroin.', '注意分子局部的微小改变即可得到性质不同的吗啡、可待因和海洛因。'),
 ('Morphine, a strong narcotic used to relieve pain, contains two hydroxyl functional groups, located at the bottom of the molecule in this structural formula.', '吗啡是缓解疼痛的强效麻醉剂，含两个羟基官能团，在此结构式中位于分子底部。'),
 ('Changing one of these hydroxyl groups to a methyl ether group forms codeine, a less potent drug used as a local anesthetic.', '将其中一个羟基改为甲醚基即得可待因，一种效力较弱的局部麻醉药。'),
 ('If both hydroxyl groups are converted to esters of acetic acid, the powerfully addictive drug heroin results (', '若两个羟基都转化为乙酸酯，便得到成瘾性极强的海洛因（'),
 ('Figure 20.19', '图 20.19'),
 (').', '）。'),
])
P('fs-idp60237616', [
 ('Amides are molecules that contain nitrogen atoms connected to the carbon atom of a carbonyl group.', '酰胺是含有与羰基碳原子相连的氮原子的分子。'),
 ('Like amines, various nomenclature rules may be used to name amides, but all include use of the class-specific suffix -amide :', '与胺类似，酰胺有多种命名规则，但都使用类别后缀 -amide：'),
])
P('fs-idp95037440', [
 ('Amides can be produced when carboxylic acids react with amines or ammonia in a process called amidation.', '羧酸与胺或氨反应生成酰胺，该过程称为酰胺化。'),
 ('A water molecule is eliminated from the reaction, and the amide is formed from the remaining pieces of the carboxylic acid and the amine (note the similarity to formation of an ester from a carboxylic acid and an alcohol discussed in the previous section):', '反应脱去一分子水，由羧酸与胺的剩余部分形成酰胺（注意与上一节羧酸和醇生成酯的相似性）：'),
])
P('fs-idp108930272', '胺与羧酸生成酰胺的反应具有重要生物学意义。氨基酸（同时含胺基和羧基的分子）正是通过这一反应连接成聚合物，形成蛋白质。')
P('fs-idp54783248', [
 ('Proteins are large biological molecules made up of long chains of smaller molecules called amino acids.', '蛋白质是由称为氨基酸的较小分子构成的长链大型生物分子。'),
 ('Organisms rely on proteins for a variety of functions—proteins transport molecules across cell membranes, replicate DNA, and catalyze metabolic reactions, to name only a few of their functions.', '生物依赖蛋白质执行多种功能——跨细胞膜运输分子、复制 DNA、催化代谢反应等等，仅举数例。'),
 ('The properties of proteins are functions of the combination of amino acids that compose them and can vary greatly.', '蛋白质的性质取决于其氨基酸组合，差异极大。'),
 ('Interactions between amino acid sequences in the chains of proteins result in the folding of the chain into specific, three-dimensional structures that determine the protein’s activity.', '蛋白质链中氨基酸序列间的相互作用使肽链折叠成特定的三维结构，从而决定蛋白质的活性。'),
])
P('fs-idp61284464', [
 ('Amino acids are organic molecules that contain an amine functional group (–NH', '氨基酸是含有胺官能团（–NH'),
 ('), a carboxylic acid functional group (–COOH), and a side chain (that is specific to each individual amino acid).', '）、羧酸官能团（–COOH）以及（每种氨基酸特有的）侧链的有机分子。'),
 ('Most living things build proteins from the same 20 different amino acids.', '大多数生物用同样的 20 种氨基酸构建蛋白质。'),
 ('Amino acids connect by the formation of a peptide bond, which is a covalent bond formed between two amino acids when the carboxylic acid group of one amino acid reacts with the amine group of the other amino acid.', '氨基酸通过肽键连接；当一个氨基酸的羧基与另一个氨基酸的胺基反应时，两者之间形成共价肽键。'),
 ('The formation of the bond results in the production of a molecule of water (in general, reactions that result in the production of water when two other molecules combine are referred to as condensation reactions).', '成键同时生成一分子水（一般而言，两个分子结合并生成水的反应称为缩合反应）。'),
 ('The resulting bond—between the carbonyl group carbon atom and the amine nitrogen atom is called a peptide link or peptide bond.', '所形成的羰基碳与胺氮之间的键称为肽键。'),
 ('Since each of the original amino acids has an unreacted group (one has an unreacted amine and the other an unreacted carboxylic acid), more peptide bonds can form to other amino acids, extending the structure.', '由于原有两个氨基酸各保留一个未反应基团（一个剩未反应胺基，另一个剩未反应羧基），可继续与其他氨基酸形成更多肽键，延长结构。'),
 ('A chain of connected amino acids is called a polypeptide.', '由氨基酸连接成的链称为多肽。'),
 ('Proteins contain at least one long polypeptide chain.', '蛋白质至少含一条长多肽链。'),
])
P('fs-idp22984416', [
 ('Enzymes are large biological molecules, mostly composed of proteins, which are responsible for the thousands of metabolic processes that occur in living organisms.', '酶是主要由蛋白质构成的大型生物分子，负责生物体内成千上万项代谢过程。'),
 ('Enzymes are highly specific catalysts; they speed up the rates of certain reactions.', '酶是高度专一的催化剂，可加快特定反应速率。'),
 ('Enzymes function by lowering the activation energy of the reaction they are catalyzing, which can dramatically increase the rate of the reaction.', '酶通过降低所催化反应的活化能发挥作用，可显著提高反应速率。'),
 ('Most reactions catalyzed by enzymes have rates that are millions of times faster than the noncatalyzed version.', '酶催化的大多数反应速率比非催化反应快数百万倍。'),
 ('Like all catalysts, enzymes are not consumed during the reactions that they catalyze.', '与所有催化剂一样，酶在催化反应过程中不被消耗。'),
 ('Enzymes do differ from other catalysts in how specific they are for their substrates (the molecules that an enzyme will convert into a different product).', '酶与其他催化剂的不同之处在于对底物（酶将其转化为不同产物的分子）具有高度专一性。'),
 ('Each enzyme is only capable of speeding up one or a few very specific reactions or types of reactions.', '每种酶只能加速一种或少数几种非常特定的反应或反应类型。'),
 ('Since the function of enzymes is so specific, the lack or malfunctioning of an enzyme can lead to serious health consequences.', '由于酶功能高度专一，酶的缺乏或功能失常会导致严重健康后果。'),
 ('One disease that is the result of an enzyme malfunction is phenylketonuria.', '由酶功能失常引起的疾病之一是苯丙酮尿症。'),
 ('In this disease, the enzyme that catalyzes the first step in the degradation of the amino acid phenylalanine is not functional (', '该病中催化氨基酸苯丙氨酸降解第一步的酶失去功能（'),
 ('Figure 20.21', '图 20.21'),
 ('). Untreated, this can lead to an accumulation of phenylalanine, which can lead to intellectual disabilities.', '）。若不治疗，苯丙氨酸会蓄积，导致智力障碍。'),
])
P('fs-idp67897760', [
 ('Kevlar (', '凯夫拉（Kevlar，'),
 (' Figure 20.22', '图 20.22'),
 (') is a synthetic polymer made from two monomers 1,4-phenylene-diamine and terephthaloyl chloride (Kevlar is a registered trademark of DuPont).', '）是由 1,4-苯二胺与对苯二甲酰氯两种单体合成的合成聚合物（Kevlar 是杜邦公司的注册商标）。'),
 ('The material was developed by Stephanie Kwolek while she worked to find a replacement for steel in tires.', '该材料由斯蒂芬妮·克沃莱克（Stephanie Kwolek）在寻找轮胎用钢材替代品时开发。'),
 ("Kwolek's work involved synthesizing polyamides and dissolving them in solvents, then spinning the resulting solution into fibers.", '她的工作包括合成聚酰胺、将其溶于溶剂，再将溶液纺成纤维。'),
 ('One of her solutions proved to be quite different in initial appearance and structure.', '其中一种溶液在初始外观与结构上颇为不同。'),
 ('And once spun, the resulting fibers were particularly strong.', '纺出的纤维格外强韧。'),
 ('From this initial discovery, Kevlar was created.', '凯夫拉由此诞生。'),
 ('The material has a high tensile strength-to-weight ratio (it is about 5 times stronger than an equal weight of steel), making it useful for many applications from bicycle tires to sails to body armor.', '该材料抗拉强度与重量比很高（同等重量下强度约为钢的 5 倍），适用于从自行车轮胎、船帆到防弹衣等众多用途。'),
])
P('fs-idp22615024', [
 ('The material owes much of its strength to hydrogen bonds between polymer chains (refer back to the chapter on intermolecular interactions).', '该材料的强度很大程度上来自聚合物链间的氢键（回顾分子间相互作用一章）。'),
 ('These bonds form between the carbonyl group oxygen atom (which has a partial negative charge due to oxygen’s electronegativity) on one monomer and the partially positively charged hydrogen atom in the N–H bond of an adjacent monomer in the polymer structure (see dashed line in ', '这些氢键形成于一个单体的羰基氧原子（因氧电负性而带部分负电荷）与聚合物结构中相邻单体 N—H 键上带部分正电荷的氢原子之间（见'),
 ('Figure 20.23', '图 20.23'),
 ('). There is additional strength derived from the interaction between the unhybridized p orbitals in the six-membered rings, called aromatic stacking.', '中的虚线）。六元环中未杂化 p 轨道之间的相互作用（称芳香堆积）还带来额外强度。'),
])
P('fs-idp98329008', [
 ('Kevlar may be best known as a component of body armor, combat helmets, and face masks.', '凯夫拉最著名的用途或许是防弹衣、作战头盔和面罩。'),
 ('Since the 1980s, the US military has used Kevlar as a component of the PASGT (personal armor system for ground troops) helmet and vest.', '自 20 世纪 80 年代起，美军将凯夫拉用于 PASGT（地面部队个人防护系统）头盔与背心。'),
 ('Kevlar is also used to protect armored fighting vehicles and aircraft carriers.', '凯夫拉还用于防护装甲战车与航空母舰。'),
 ('Civilian applications include protective gear for emergency service personnel such as body armor for police officers and heat-resistant clothing for fire fighters.', '民用领域包括应急救援人员防护装备，如警用防弹衣和消防员耐热服。'),
 ('Kevlar based clothing is considerably lighter and thinner than equivalent gear made from other materials (', '凯夫拉制服装比同等防护能力的其他材料装备轻薄得多（'),
 ('Figure 20.24', '图 20.24'),
 ('). Beyond Kevlar, Stephanie Kwolek was instrumental in the development of Nomex, a fireproof material, and was also involved in the creation of Lycra.', '）。除凯夫拉外，克沃莱克还参与了防火材料诺梅克斯（Nomex）的开发以及莱卡（Lycra）的创制。'),
 ('She became just the fourth woman inducted into the National Inventors Hall of Fame, and received a number of other awards for her significant contributions to science and society.', '她成为入选美国国家发明家名人堂的第四位女性，并因对科学和社会的重大贡献获得多项其他奖项。'),
])
P('fs-idp22360000', '下表总结了本章讨论的结构：')
F('CNX_Chem_20_04_pyridine_img', '图示吡啶的一种共振结构。')
F('CNX_Chem_20_04_DNA', 'DNA 是有机分子，也是所有生物的遗传物质。(a) DNA 是由两条单链在各含氮碱基处氢键结合而成的双螺旋。(b) 细节图示出每条链含氮碱基间的氢键（虚线）以及各核苷酸连接到糖—磷酸骨架的方式。')
F('CNX_Chem_20_04_poppies', '罂粟可用于生产鸦片，这是一种含吗啡的植物乳汁，吗啡可进一步合成海洛因等其他阿片类药物。（来源：Karen Roe）')
F('CNX_Chem_20_04_peptide', '该缩合反应由两个氨基酸形成二肽，同时生成水。')
F('CNX_Chem_20_04_PhenylH_img', '计算机渲染图显示苯丙氨酸羟化酶的三维结构。在苯丙酮尿症中，苯丙氨酸羟化酶形状缺陷使其丧失分解苯丙氨酸的功能。')
F('CNX_Chem_20_04_kevlar1', '图示聚合物凯夫拉的结构式。')
F('CNX_Chem_20_04_kevpoly', '图示凯夫拉的聚合物结构，聚合物链间的氢键以虚线表示。')
F('CNX_Chem_20_04_kevlar2', '(a) 这些士兵正在整理帮助吸收手榴弹爆炸冲击的凯夫拉头盔碎片。凯夫拉还用于制造 (b) 独木舟和 (c) 船用系泊缆。（a 图来源：“Cla68”/Wikimedia Commons 作品改编；b 图来源：“OakleyOriginals”/Flickr 作品改编；c 图来源：Casey H. Kyhl）')
finish(S, '胺与酰胺', zh)
