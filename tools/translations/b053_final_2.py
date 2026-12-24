# -*- coding: utf-8 -*-
"""B053: 20.2–20.4 跨标签残留最终覆盖"""
import json, sys, re
sys.path.insert(0, 'tools/translations')
from helpers import save

def override(slug, blocks, title_zh):
    d = json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))
    trp = f'data/translations/chemistry-2e/{slug}.json'
    tr = json.load(open(trp))
    for bid, zh in blocks.items():
        tr['blocks'][bid] = zh
    clean = lambda h: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h)).strip()
    for b in d['blocks']:
        b['zh'] = tr['blocks'][b['id']]
        b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = title_zh
    d['status'] = 'translated'
    json.dump(d, open(f'data/books/chemistry-2e/pages/{slug}.json','w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(trp,'w'), ensure_ascii=False, indent=2)
    print('OK', slug, len(d['blocks']))

def T(slug, bid, pairs):
    d = json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))
    z = next(b['en'] for b in d['blocks'] if b['id'] == bid)
    for a,b in pairs:
        assert a in z, (bid, a[:80])
        z = z.replace(a,b)
    return z

S2 = '20-2-alcohols-and-ethers'
O2 = {
 'fs-idm33604032': T(S2,'fs-idm33604032',[
  ('<span data-type="term" id="term-00001" group-by="A">Alcohols</span> are derivatives of hydrocarbons in which an –OH group has replaced a hydrogen atom.', '<span data-type="term" id="term-00001" group-by="A">醇</span>是烃的衍生物，其中一个氢原子被 –OH 基团取代。'),
  ('Although all alcohols have one or more hydroxyl (–OH) functional groups, they do not behave like bases such as NaOH and KOH.', '尽管所有醇都含一个或多个羟基（–OH）官能团，但它们并不表现得像 NaOH、KOH 那样的碱。'),
  ('NaOH and KOH are ionic compounds that contain OH<sup>–</sup> ions.', 'NaOH 和 KOH 是含 OH<sup>–</sup> 离子的离子化合物；'),
  ('Alcohols are covalent molecules; the –OH group in an alcohol molecule is attached to a carbon atom by a covalent bond.', '醇是共价分子，醇分子中的 –OH 基团通过共价键与碳原子相连。'),
 ]),
 'fs-idm13274688': T(S2,'fs-idm13274688',[
  ('Ethanol, CH', '乙醇 CH'),
  (', also called ethyl alcohol, is a particularly important alcohol for human use.', '，又称酒精，对人类尤为重要。'),
  ('Ethanol is the alcohol produced by some species of yeast that is found in wine, beer, and distilled drinks.', '乙醇是某些酵母产生的醇，存在于葡萄酒、啤酒和蒸馏酒中。'),
  ('It has long been prepared by humans harnessing the metabolic efforts of yeasts in fermenting various sugars:', '人类长期利用酵母发酵各种糖的代谢作用来制备乙醇：'),
 ]),
 'fs-idm24572576': T(S2,'fs-idm24572576',[
  ('The name of an alcohol comes from the hydrocarbon from which it was derived.', '醇的名称来自其所由衍生的烃。'),
  ('The final ', '将烃名称词尾的 '),
  (' in the name of the hydrocarbon is replaced by ', ' 换成 '),
  (', and the carbon atom to which the –OH group is bonded is indicated by a number placed before the name.', '，并在名称前加数字标明与 –OH 基团相连的碳原子位次。'),
 ]),
 'fs-idp6654240': T(S2,'fs-idp6654240',[
  ('<span data-type="term" id="term-00002" group-by="E">Ethers</span> are compounds that contain the functional group –O–.', '<span data-type="term" id="term-00002" group-by="E">醚</span>是含官能团 –O– 的化合物。'),
  ('Ethers do not have a designated suffix like the other types of molecules we have named so far.', '与前面命名过的其他分子不同，醚没有专门的后缀。'),
  ('In the IUPAC system, the oxygen atom and the smaller carbon branch are named as an alkoxy substituent and the remainder of the molecule as the base chain, as in alkanes.', '在 IUPAC 体系中，氧原子与较小的碳支链一起命名为烷氧基取代基，分子其余部分作为母体链，与烷烃命名类似。'),
  ('As shown in the following compound, the red symbols represent the smaller alkyl group and the oxygen atom, which would be named “methoxy.” The larger carbon branch would be ethane, making the molecule methoxyethane.', '如下述化合物所示，红色符号代表较小烷基与氧原子，命名为“甲氧基”；较大的碳支链为乙烷，故该分子为甲氧基乙烷。'),
  ('Many ethers are referred to with common names instead of the IUPAC system names.', '许多醚使用俗名而非 IUPAC 系统名称。'),
  ('For common names, the two branches connected to the oxygen atom are named separately and followed by “ether.”', '俗名中，与氧相连的两个支链分别命名，后加“醚”字。'),
 ('aria-label="Go to Example 20.9">Example 20.9', 'aria-label="转到示例 20.9">示例 20.9'),
 (' is ethylmethyl ether:', ' 中化合物的俗名为甲乙醚：'),
 ('The common name for the compound shown in ', '示例 '),
 ]),
 'fs-idp6657008': T(S2,'fs-idp6657008',[
  ('In the general formula for ethers, R—', '醚的通式为 R—'),
  ('—R, the hydrocarbon groups (R) may be the same or different.', '—R，其中烃基（R）可以相同或不同。'),
  ('Diethyl ether, the most widely used compound of this class, is a colorless, volatile liquid that is highly flammable.', '二乙醚是该类化合物中应用最广的一种，为无色、易挥发、高度易燃的液体。'),
  ('It was first used in 1846 as an anesthetic, but better anesthetics have now largely taken its place.', '1846 年首次用作麻醉剂，如今已基本被更好的麻醉剂取代。'),
  ('Diethyl ether and other ethers are presently used primarily as solvents for gums, fats, waxes, and resins.', '二乙醚及其他醚目前主要用作树胶、脂肪、蜡和树脂的溶剂。'),
  ('<em data-effect="italics">Tertiary</em>', '叔'),
  ('-butyl methyl ether, C', '丁基甲醚 C'),
  (' (abbreviated MTBE—italicized portions of names are not counted when ranking the groups alphabetically—so butyl comes before methyl in the common name), is used as an additive for gasoline.', '（缩写 MTBE；按字母顺序排列基团时名称中的斜体部分不计，故俗名中丁基排在甲基之前）用作汽油添加剂。'),
  ('MTBE belongs to a group of chemicals known as oxygenates due to their capacity to increase the oxygen content of gasoline.', 'MTBE 属于含氧化合物一类，因其能提高汽油的含氧量。'),
 ]),
 'fs-idm73541184': T(S2,'fs-idm73541184',[
  ('Carbohydrates are large biomolecules made up of carbon, hydrogen, and oxygen.', '碳水化合物是由碳、氢、氧组成的大型生物分子。'),
  ('The dietary forms of carbohydrates are foods rich in these types of molecules, like pastas, bread, and candy.', '膳食中的碳水化合物即富含此类分子的食物，如面食、面包和糖果。'),
  ('The name “carbohydrate” comes from the formula of the molecules, which can be described by the general formula C', '“碳水化合物”之名源于其分子式，可用通式 C'),
  (', which shows that they are in a sense “carbon and water” or “hydrates of carbon.”', ' 表示，表明它们在某种意义上可看作“碳与水”或“碳的水合物”。'),
  ('In many cases, <em data-effect="italics">m</em> and <em data-effect="italics">n</em> have the same value, but they can be different.', '许多情况下 m 与 n 相同，但也可以不同。'),
  ('The smaller carbohydrates are generally referred to as “sugars,” the biochemical term for this group of molecules is “saccharide” from the Greek word for sugar (', '较小的碳水化合物通常称为“糖”，这类分子的生物化学术语为“糖（saccharide）”，源自希腊语“糖”（'),
  ('aria-label="View Figure 20.12">Figure 20.12', 'aria-label="查看图 20.12">图 20.12'),
 ('). Depending on the number of sugar units joined together, they may be classified as monosaccharides (one sugar unit), disaccharides (two sugar units), oligosaccharides (a few sugars), or polysaccharides (the polymeric version of sugars—polymers were described in the feature box earlier in this chapter on recycling plastics).', '）。按糖单元数目可分为单糖（一个糖单元）、二糖（两个糖单元）、寡糖（几个糖）或多糖（糖的聚合形式——聚合物已在本章前文“塑料回收”专栏介绍）。'),
  ('The scientific names of sugars can be recognized by the suffix <em data-effect="italics">-ose</em> at the end of the name (for instance, fruit sugar is a monosaccharide called “fructose” and milk sugar is a disaccharide called lactose composed of two monosaccharides, glucose and galactose, connected together).', '糖的学名可以词尾 -ose 识别（例如果糖是称 fructose 的单糖；乳糖是二糖，由葡萄糖和半乳糖两个单糖连接而成）。'),
  ('Sugars contain some of the functional groups we have discussed: Note the alcohol groups present in the structures and how monosaccharide units are linked to form a disaccharide by formation of an ether.', '糖含有我们讨论过的一些官能团：注意结构中的醇羟基，以及单糖单元如何通过形成醚键连接成二糖。'),
 ]),
}
override(S2, O2, '醇与醚')

S3 = '20-3-aldehydes-ketones-carboxylic-acids-and-esters'
O3 = {
 'fs-idp50721744': '<p id="fs-idp50721744">醛和酮都含有<span data-type="term" id="term-00003" group-by="c">羰基</span>，即含碳—氧双键的官能团。醛和酮的命名采用与烷烃、醇相似的规则，分别加上类别后缀 <em data-effect="italics">-al</em> 和 <em data-effect="italics">-one</em>：</p>',
'fs-idp17452784': T(S3,'fs-idp17452784',[
  ('In both aldehydes and ketones, the geometry around the carbon atom in the carbonyl group is trigonal planar; the carbon atom exhibits ', '醛和酮中羰基碳原子的几何构型均为平面三角形，碳原子采取 '),
  (' hybridization.', ' 杂化。'),
  ('Two of the ', '羰基碳的 '),
  (' orbitals on the carbon atom in the carbonyl group are used to form σ bonds to the other carbon or hydrogen atoms in a molecule.', ' 轨道用于与分子中其他碳或氢原子形成 σ 键。'),
  ('The remaining ', '剩余的 '),
  (' hybrid orbital forms a σ bond to the oxygen atom.', ' 杂化轨道与氧原子形成 σ 键。'),
  ('The unhybridized ', '羰基碳上未杂化的 '),
  (' orbital on the carbon atom in the carbonyl group overlaps a ', ' 轨道与氧原子的 '),
  (' orbital on the oxygen atom to form the π bond in the double bond.', ' 轨道重叠，形成双键中的 π 键。'),
 ]),
 'fs-idp44521216': '<p id="fs-idp44521216">羧酸和酯都含羰基，且羰基碳还以单键连接第二个氧原子。羧酸中该氧原子还与氢原子相连；酯中该氧原子则与另一个碳原子相连。羧酸和酯的名称包含表示碳链长度的前缀，命名规则与无机酸和盐类似（见示例）：</p>',
'fs-idp50413488': '<p id="fs-idp50413488">最简单的羧酸是甲酸 HCO<sub>2</sub>H，自 1670 年即为人所知。其名源自拉丁语 <em data-effect="italics">formicus</em>，意为“蚂蚁”；它最早由蒸馏红蚂蚁分离得到。它部分导致蚂蚁和黄蜂螫伤的疼痛与刺激，也是有时能在蚁巢中闻到的蚂蚁特有气味的原因。</p>',
}
override(S3, O3, '醛、酮、羧酸与酯')

S4 = '20-4-amines-and-amides'
O4 = {
 'fs-idp88512176': T(S4,'fs-idp88512176',[
  ('<span data-type="term" id="term-00001" group-by="A">Amines</span> are molecules that contain carbon-nitrogen bonds.', '<span data-type="term" id="term-00001" group-by="A">胺</span>是含有碳—氮键的分子。'),
  ('The nitrogen atom in an amine has a lone pair of electrons and three bonds to other atoms, either carbon or hydrogen.', '胺中的氮原子有一对孤对电子，并与碳或氢原子形成三个键。'),
  ('Various nomenclatures are used to derive names for amines, but all involve the class-identifying suffix ', '胺有多种命名法，但都使用类别后缀 '),
  (' as illustrated here for a few simple examples:', '，以下列举几个简单示例：'),
 ]),
 'fs-idp84448528': T(S4,'fs-idp84448528',[
  ('It probably makes sense that the sequence of nucleotides in the DNA of a cat differs from those of a dog.', '猫与狗的 DNA 核苷酸序列不同，这很合理。'),
  ('But it is also true that the sequences of the DNA in the cells of two individual pugs differ.', '但两只不同巴哥犬细胞中的 DNA 序列同样彼此不同。'),
  ('Likewise, the sequences of DNA in you and a sibling differ (unless your sibling is an identical twin), as do those between you and an unrelated individual.', '同样，你与兄弟姐妹的 DNA 序列也不同（除非是同卵双胞胎），你与无亲缘关系者之间更是如此。'),
  ('However, the DNA sequences of two related individuals are more similar than the sequences of two unrelated individuals, and these similarities in sequence can be observed in various ways.', '不过，有亲缘关系个体的 DNA 序列比无亲缘关系者更为相似，这些序列相似性可通过多种方式观察。'),
  ('This is the principle behind DNA fingerprinting, which is a method used to determine whether two DNA samples came from related (or the same) individuals or unrelated individuals.', '这就是 DNA 指纹技术的原理：用以判断两份 DNA 样品是否来自有亲缘（或同一个）个体，还是无亲缘个体。'),
 ]),
 'fs-idp60237616': T(S4,'fs-idp60237616',[
  ('<span data-type="term" id="term-00002" group-by="A">Amides</span> are molecules that contain nitrogen atoms connected to the carbon atom of a carbonyl group.', '<span data-type="term" id="term-00002" group-by="A">酰胺</span>是含有与羰基碳原子相连的氮原子的分子。'),
  ('Like amines, various nomenclature rules may be used to name amides, but all include use of the class-specific suffix ', '与胺类似，酰胺有多种命名规则，但都使用类别后缀 '),
  (':', '：'),
 ]),
 'fs-idp22615024': '<p id="fs-idp22615024">该材料的强度很大程度上来自聚合物链间的氢键（回顾分子间相互作用一章）。这些氢键形成于一个单体的羰基氧原子（因氧电负性而带部分负电荷）与聚合物结构中相邻单体 N—H 键上带部分正电荷的氢原子之间（见<a href="20-4-amines-and-amides#CNX_Chem_20_04_kevpoly" class="autogenerated-content" aria-label="查看图 20.23">图 20.23</a> 中的虚线）。六元环中未杂化 p 轨道之间的相互作用（称芳香堆积）还带来额外强度。</p>',
}
override(S4, O4, '胺与酰胺')
