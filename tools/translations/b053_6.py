# -*- coding: utf-8 -*-
"""B053: 20 引言与 20.1 烃"""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from b053_helpers import tr, tr_fig, common_title, common_section, finish

def load(slug):
    d = json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))
    return {b['id']: b['en'] for b in d['blocks']}

# ============ 20-introduction ============
S = '20-introduction'
BY = load(S)
zh = {
 'title-20-introduction': '<h2 data-type="document-title"><span class="os-number">20</span> <span class="os-text">引言</span></h2>',
 'abstract-1': '<ul><li>烃</li><li>醇与醚</li><li>醛、酮、羧酸与酯</li><li>胺与酰胺</li></ul>',
 'blk-00001': '<h2 class="os-title">本章提纲</h2>',
 'blk-00003': BY['blk-00003'].replace('aria-label="Go to Section ', 'aria-label="转到第 ')
  .replace('>Hydrocarbons<', '>烃<').replace('>Alcohols and Ethers<', '>醇与醚<')
  .replace('>Aldehydes, Ketones, Carboxylic Acids, and Esters<', '>醛、酮、羧酸与酯<')
  .replace('>Amines and Amides<', '>胺与酰胺<'),
 'page_a846bf55-732b-4e0b-b959-570ea8cf13e4_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_a846bf55-732b-4e0b-b959-570ea8cf13e4_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">20</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">引言</span></h2>',
}
zh['CNX_Chem_20_00_OrgCompnd'] = tr_fig(BY['CNX_Chem_20_00_OrgCompnd'],
 '所有有机化合物都含碳，多数由生物体形成，但也可通过地质和人工过程生成。（左图来源：Jon Sullivan 作品改编；中左图来源：Deb Tremper 作品改编；中右图来源：“annszyp”/Wikimedia Commons 作品改编；右图来源：George Shuklin 作品改编）')
zh['fs-idm40968368'] = tr(BY['fs-idm40968368'], [
 ('All living things on earth are formed mostly of carbon compounds.', '地球上所有生物主要由碳化合物构成。'),
 ('The prevalence of carbon compounds in living things has led to the epithet “carbon-based” life.', '碳化合物在生物中的普遍存在，使生命被称为“碳基”生命。'),
 ('The truth is we know of no other kind of life.', '事实上，我们并不知道其他类型的生命。'),
 ('Early chemists regarded substances isolated from ', '早期化学家将从'),
 ('organisms', '生物体'),
 (' (plants and animals) as a different type of matter that could not be synthesized artificially, and these substances were thus known as ', '（动植物）中分离出的物质视为另一类无法人工合成的物质，因而称之为'),
 ('organic compounds', '有机化合物'),
 ('. The widespread belief called vitalism held that organic compounds were formed by a vital force present only in living organisms.', '。盛行的“活力论”认为，有机化合物是由仅存于生物体内的生命力形成的。'),
 ('The German chemist Friedrich ', '德国化学家弗里德里希·'),
 ('Wohler', '维勒'),
 (' was one of the early chemists to refute this aspect of vitalism, when, in 1828, he reported the synthesis of urea, a component of many body fluids, from nonliving materials.', '是最早反驳这一活力论观点的化学家之一：1828 年，他报道由无生命物质合成了尿素（多种体液的组分）。'),
 ('Since then, it has been recognized that organic molecules obey the same natural laws as inorganic substances, and the category of organic compounds has evolved to include both natural and synthetic compounds that contain carbon.', '此后，人们认识到有机分子与无机物质遵循相同的自然规律，有机化合物这一类别也逐渐扩展为包括所有含碳的天然与合成化合物。'),
 ('Some carbon-containing compounds are ', '有些含碳化合物'),
 ('not', '不'),
 (' classified as organic, for example, carbonates and cyanides, and simple oxides, such as CO and CO', '归类为有机物，例如碳酸盐、氰化物以及 CO、CO'),
 ('Although a single, precise definition has yet to be identified by the chemistry community, most agree that a defining trait of organic molecules is the presence of carbon as the principal element, bonded to hydrogen and other carbon atoms.', '尽管化学界尚未给出单一精确的定义，但多数人认同有机分子的定义性特征是：以碳为主要元素，并与氢及其他碳原子成键。'),
])
finish(S, '引言', zh)

# ============ 20.1 烃 ============
S = '20-1-hydrocarbons'
BY = load(S)
OBJ = [
 '解释烃的重要性及其多样性成因',
 '命名饱和烃与不饱和烃，以及由它们衍生的分子',
 '描述饱和烃与不饱和烃的特征反应',
 '识别烃的结构异构体与几何异构体',
]
zh = common_section(S, '20.1', '烃', OBJ)
zh['page_20492b99-bcb4-4820-90e5-68b69b3cdb49_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_20492b99-bcb4-4820-90e5-68b69b3cdb49_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">20.1</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">烃</span></h2>'
HEADS = {
 'blk-00001': ('烷烃', 'h3'), 'blk-00003': ('绘制骨架结构', 'h4'),
 'blk-00005': ('解答', 'h4'), 'blk-00007': ('检验你的学习', 'h4'),
 'blk-00009': ('解读骨架结构', 'h4'), 'blk-00011': ('解答', 'h4'),
 'blk-00013': ('检验你的学习', 'h4'), 'blk-00015': ('有机命名基础：烷烃的命名', 'h3'),
 'blk-00017': ('卤代烷的命名', 'h4'), 'blk-00019': ('解答', 'h4'),
 'blk-00021': ('检验你的学习', 'h4'), 'blk-00023': ('取代烷烃的命名', 'h4'),
 'blk-00025': ('解答', 'h4'), 'blk-00027': ('检验你的学习', 'h4'),
 'blk-00029': ('烯烃', 'h3'), 'blk-00031': ('塑料回收', 'h4'),
 'blk-00033': ('烯烃的异构体', 'h4'), 'blk-00035': ('烯烃的反应活性与命名', 'h4'),
 'blk-00037': ('解答', 'h4'), 'blk-00039': ('检验你的学习', 'h4'),
 'blk-00041': ('炔烃', 'h3'), 'blk-00043': ('炔烃的结构', 'h4'),
 'blk-00045': ('解答', 'h4'), 'blk-00047': ('检验你的学习', 'h4'),
 'blk-00049': ('芳香烃', 'h3'), 'blk-00051': ('芳香烃的结构', 'h4'),
 'blk-00053': ('解答', 'h4'), 'blk-00055': ('检验你的学习', 'h4'),
 'blk-00057': ('脚注', 'h3'),
}
for bid,(t,tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{t}</{tag}>'

def put(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs,str) else pairs
def fig(bid, cap):
    zh[bid] = tr_fig(BY[bid], cap)

put('fs-idp41557488', [
 ('The largest database ', '最大的有机化合物数据库'),
 (' of organic compounds lists about 10 million substances, which include compounds originating from living organisms and those synthesized by chemists.', '收录了约 1000 万种物质，既包括源自生物体的化合物，也包括化学家合成的化合物。'),
 ('The number of potential organic compounds has been estimated ', '潜在有机化合物的数目估计达 10'),
 ('—an astronomically high number.', '——一个天文数字。'),
 ('The existence of so many organic molecules is a consequence of the ability of carbon atoms to form up to four strong bonds to other carbon atoms, resulting in chains and rings of many different sizes, shapes, and complexities.', '如此众多的有机分子之所以存在，是因为碳原子最多能与其他碳原子形成四个强键，从而构成大小、形状和复杂程度各异的链与环。'),
])
put('fs-idp68083216', [
 ('The simplest organic compounds contain only the elements carbon and hydrogen, and are called hydrocarbons.', '最简单的有机化合物只含碳和氢两种元素，称为烃。'),
 ('Even though they are composed of only two types of atoms, there is a wide variety of hydrocarbons because they may consist of varying lengths of chains, branched chains, and rings of carbon atoms, or combinations of these structures.', '尽管只由两类原子组成，烃的种类却极为丰富，因为碳链可长短不一、可带支链或成环，也可为这些结构的组合。'),
 ('In addition, hydrocarbons may differ in the types of carbon-carbon bonds present in their molecules.', '此外，烃分子中碳—碳键的类型也可不同。'),
 ('Many hydrocarbons are found in plants, animals, and their fossils; other hydrocarbons have been prepared in the laboratory.', '许多烃存在于动植物及其化石中，另一些则由实验室制备。'),
 ('We use hydrocarbons every day, mainly as fuels, such as natural gas, acetylene, propane, butane, and the principal components of gasoline, diesel fuel, and heating oil.', '我们每天使用烃，主要用作燃料，如天然气、乙炔、丙烷、丁烷，以及汽油、柴油和取暖油的主要成分。'),
 ('The derivatives of hydrocarbons are also numerous, and some of these will be introduced later in this chapter.', '烃的衍生物同样数量众多，本章稍后将介绍其中一些。'),
])
put('fs-idp68413472', [
 ('Alkanes', '烷烃'),
 (', or ', '，或称'),
 ('saturated hydrocarbons', '饱和烃'),
 (', contain only single covalent bonds between carbon atoms.', '，碳原子之间只含单共价键。'),
 ('Each of the carbon atoms in an alkane has sp', '烷烃中每个碳原子采取 sp'),
 (' hybrid orbitals and is bonded to four other atoms, each of which is either carbon or hydrogen.', ' 杂化，并与另外四个原子成键，这些原子为碳或氢。'),
 ('The Lewis structures and models of methane, ethane, and pentane are illustrated in ', '甲烷、乙烷和戊烷的路易斯结构及模型示于'),
 ('Figure 20.2', '图 20.2'),
 ('Carbon chains are usually drawn as straight lines in Lewis structures, but one has to remember that Lewis structures are not intended to indicate the geometry of molecules.', '路易斯结构中碳链通常画成直线，但须记住路易斯结构并不表示分子的几何构型。'),
 ('Notice that the carbon atoms in the structural models (the ball-and-stick and space-filling models) of the pentane molecule do not lie in a straight line.', '注意戊烷分子的结构模型（球棍模型和空间填充模型）中碳原子并不在一条直线上。'),
 ('Because of the sp', '由于 sp'),
 (' hybridization, the chain has a zigzag structure in which the C–C–C bond angles are approximately 109.5°.', ' 杂化，碳链呈锯齿状，C—C—C 键角约为 109.5°。'),
 ('View Figure 20.2', '查看图 20.2'),
])
put('fs-idp72306672', [
 ('The structures of alkanes and other organic molecules may also be represented in a less detailed manner by ', '烷烃及其他有机分子的结构也可用较简略的方式表示，即'),
 ('condensed structural formulas', '缩合结构式'),
 (' (or simply, ', '（或简称'),
 ('condensed formulas', '缩合式'),
 ('). Instead of the usual format for chemical formulas in which each element symbol appears just once, a condensed formula is written to suggest the bonding in the molecule.', '）。不同于通常化学式中每种元素符号只出现一次，缩合式写出来可提示分子中的成键情况。'),
 ('These formulas have the appearance of a Lewis structure from which most or all of the bond symbols have been removed.', '这类式子看起来像去掉了大部分或全部键线的路易斯结构。'),
 ('Condensed structural formulas for ethane and pentane are shown at the bottom of ', '乙烷和戊烷的缩合结构式示于'),
 ('Figure 20.2', '图 20.2'),
 (' at the bottom of ', '底部'),
 (', and several additional examples are provided in the exercises at the end of this chapter.', '，本章末尾习题中还有若干示例。'),
 ('View Figure 20.2', '查看图 20.2'),
])
put('fs-idp81678112', [
 ('A common method used by organic chemists to simplify the drawings of larger molecules is to use a ', '有机化学家简化大分子绘制的常用方法是使用'),
 ('skeletal structure', '骨架结构'),
 (' (also called a line-angle structure).', '（也称键线式）。'),
 ('In this type of structure, carbon atoms are not symbolized with a C, but represented by each end of a line or bend in a line.', '在这种结构中，碳原子不用 C 表示，而由线的端点或折点表示。'),
 ('Hydrogen atoms are not drawn if they are attached to a carbon.', '与碳相连的氢原子不画出。'),
 ('Other atoms besides carbon and hydrogen are represented by their elemental symbols.', '碳、氢以外的其他原子用元素符号表示。'),
 ('Figure 20.3 shows three different ways to draw the same structure.', '图 20.3 示出了同一结构的三种画法。'),
 ('View Figure 20.3', '查看图 20.3'),
])
put('fs-idp72488416', [
 ('All alkanes are composed of carbon and hydrogen atoms, and have similar bonds, structures, and formulas; noncyclic alkanes all have a formula of C', '所有烷烃均由碳、氢原子组成，具有相似的键、结构和化学式；非环烷烃的通式为 C'),
 ('Properties such as melting point and boiling point (', '熔点和沸点等性质（'),
 ('Table 20.1', '表 20.1'),
 (') usually change smoothly and predictably as the number of carbon and hydrogen atoms in the molecules change.', '）通常随分子中碳、氢原子数目的变化而平稳、可预测地变化。'),
 ('View Table 20.1', '查看表 20.1'),
])
# 烷烃物性表：翻译表头及名称列
z = BY['fs-idp53743808']
for a,b in [
 ('<th data-align="left" scope="col">Alkane</th>', '<th data-align="left" scope="col">烷烃</th>'),
 ('<th data-align="left" scope="col">Molecular Formula</th>', '<th data-align="left" scope="col">分子式</th>'),
 ('<th data-align="left" scope="col">Melting Point (°C)</th>', '<th data-align="left" scope="col">熔点 (°C)</th>'),
 ('<th data-align="left" scope="col">Boiling Point (°C)</th>', '<th data-align="left" scope="col">沸点 (°C)</th>'),
 ('<th data-align="left" scope="col">Phase at STP</th>', '<th data-align="left" scope="col">标准状况下的相态</th>'),
 ('<th data-align="left" scope="col">Number of Structural Isomers</th>', '<th data-align="left" scope="col">结构异构体数目</th>'),
 ('>methane<', '>甲烷<'), ('>ethane<', '>乙烷<'), ('>propane<', '>丙烷<'),
 ('>butane<', '>丁烷<'), ('>pentane<', '>戊烷<'), ('>hexane<', '>己烷<'),
 ('>heptane<', '>庚烷<'), ('>octane<', '>辛烷<'), ('>nonane<', '>壬烷<'),
 ('>decane<', '>癸烷<'), ('>tetradecane<', '>十四烷<'), ('>octadecane<', '>十八烷<'),
 ('>gas<', '>气态<'), ('>liquid<', '>液态<'), ('>solid<', '>固态<'),
 ('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>'),
]:
    z = z.replace(a,b)
zh['fs-idp53743808'] = z

put('fs-idp14410464', [
 ('Hydrocarbons with the same formula, including alkanes, can have different structures.', '化学式相同的烃（包括烷烃）可具有不同的结构。'),
 ('For example, two alkanes have the formula C', '例如，两种烷烃的化学式均为 C'),
 (': They are called ', '：分别称为'),
 (' and ', ' 与 '),
 (', and have the following Lewis structures:', '，其路易斯结构如下：'),
 (' and ', ' 与 '),
 (' (or isobutane)', '（或异丁烷）'),
])
put('fs-idp73202432', [
 ('The compounds ', '化合物 '),
 (' are structural isomers (the term constitutional isomers is also commonly used).', ' 是结构异构体（也常称构造异构体）。'),
 ('Constitutional isomers have the same molecular formula but different spatial arrangements of the atoms in their molecules.', '构造异构体分子式相同，但分子中原子的空间连接方式不同。'),
 ('The ', ''),
 (' molecule contains an ', ' 分子含有一条'),
 (' chain', '直链'),
 (', meaning that no carbon atom is bonded to more than two other carbon atoms.', '，即没有任何碳原子与两个以上其他碳原子成键。'),
 ('We use the term ', '用术语'),
 ('normal', '正'),
 (', or the prefix ', '或前缀 '),
 (', to refer to a chain of carbon atoms without branching.', ' 表示无支链的碳链。'),
 ('The compound 2–methylpropane has a ', '化合物 2-甲基丙烷则具有'),
 (' branched chain', '支链'),
 (' (the carbon atom in the center of the Lewis structure is bonded to three other carbon atoms)', '（路易斯结构中央的碳原子与另外三个碳原子成键）'),
])
put('fs-idp46763840', [
 ('Identifying isomers from Lewis structures is not as easy as it looks.', '从路易斯结构识别异构体并不像看上去那么容易。'),
 ('Lewis structures that look different may actually represent the same isomers.', '看似不同的路易斯结构实际上可能表示同一异构体。'),
 ('For example, the three structures in ', '例如，'),
 ('Figure 20.4', '图 20.4'),
 (' all represent the same molecule, ', ' 中的三种结构均表示同一分子 '),
 (' and hence are not different isomers.', '，因此并非不同异构体。'),
 ('They are identical because each contains an unbranched chain of four carbon atoms.', '它们相同，因为都含有四个碳原子的直链。'),
 ('View Figure 20.4', '查看图 20.4'),
])
put('fs-idp41465856', [
 ('The International Union of Pure and Applied Chemistry ( ', '国际纯粹与应用化学联合会（'),
 ('IUPAC', 'IUPAC'),
 (' ) has devised a system of nomenclature that begins with the names of the alkanes and can be adjusted from there to account for more complicated structures.', '）设计了一套命名体系，以烷烃名称为基础，再加以调整以命名更复杂的结构。'),
 ('The nomenclature for alkanes is based on two rules:', '烷烃命名基于两条规则：'),
])
put('fs-idp9620576', [
 ('To name an alkane, first identify the longest chain of carbon atoms in its structure.', '命名烷烃时，先找出结构中最长的碳链。'),
 ('A two-carbon chain is called ethane; a three-carbon chain, propane; and a four-carbon chain, butane.', '两碳链称为乙烷，三碳链称为丙烷，四碳链称为丁烷。'),
 ('Longer chains are named as follows: pentane (five-carbon chain), hexane (6), heptane (7), octane (8), nonane (9), and decane (10).', '更长碳链依次命名为：戊烷（五碳）、己烷（6）、庚烷（7）、辛烷（8）、壬烷（9）和癸烷（10）。'),
 ('These prefixes can be seen in the names of the alkanes described in ', '这些词根可见于'),
 ('Table 20.1', '表 20.1'),
 ('. Add prefixes to the name of the longest chain to indicate the positions and names of ', ' 所述烷烃名称中。在最长链名称前加前缀，以标明'),
 ('substituents', '取代基'),
 ('. Substituents are branches or functional groups that replace hydrogen atoms on a chain. The position of a substituent or branch is identified by the number of the carbon atom it is bonded to in the chain. We number the carbon atoms in the chain by counting from the end of the chain nearest the substituents. Multiple substituents are named individually and placed in alphabetical order at the front of the name.', '的位置和名称。取代基是取代链上氢原子的支链或官能团。取代基或支链的位置由其所连碳原子的编号表示；从最靠近取代基的一端开始给碳链编号；多个取代基分别命名，并按字母顺序列于名称之前。'),
 ('View Table 20.1', '查看表 20.1'),
])
put('fs-idp51843168', [
 ('When more than one substituent is present, either on the same carbon atom or on different carbon atoms, the substituents are listed alphabetically.', '当存在多个取代基（无论在同一碳原子还是不同碳原子上）时，按字母顺序列出。'),
 ('Because the carbon atom numbering begins at the end closest to a substituent, the longest chain of carbon atoms is numbered in such a way as to produce the lowest number for the substituents.', '由于编号从最靠近取代基的一端开始，最长碳链的编号应使取代基位次尽可能小。'),
 ('The ending -o replaces -ide at the end of the name of an electronegative substituent (in ionic compounds, the negatively charged ion ends with -ide like chloride; in organic compounds, such atoms are treated as substituents and the -o ending is used).', '电负性取代基名称词尾的 -ide 改为 -o（离子化合物中负离子以 -ide 结尾，如 chloride；有机化合物中此类原子视为取代基，使用 -o 结尾）。'),
 ('The number of substituents of the same type is indicated by the prefixes di- (two), tri- (three), tetra- (four), penta- (five), and hexa- (six).', '同类取代基的数目用前缀 di-（二）、tri-（三）、tetra-（四）、penta-（五）和 hexa-（六）表示。'),
])
put('fs-idp50344576', [
 ('The four-carbon chain is numbered from the end with the chlorine atom.', '四碳链从靠近氯原子的一端开始编号。'),
 ('This puts the substituents on positions 1 and 2 (numbering from the other end would put the substituents on positions 3 and 4).', '这样取代基位于 1、2 位（从另一端编号则会位于 3、4 位）。'),
 ('Four carbon atoms means that the base name of this compound will be butane.', '四个碳原子表明母体名称为丁烷。'),
 ('The bromine at position 2 will be described by adding 2-bromo-; this will come at the beginning of the name, since bromo- comes before chloro- alphabetically.', '2 位的溴用 2-bromo- 表示；按字母顺序 bromo- 在 chloro- 之前，故置于名称开头。'),
 ('The chlorine at position 1 will be described by adding 1-chloro-, resulting in the name of the molecule being 2-bromo-1-chlorobutane.', '1 位的氯用 1-chloro- 表示，故该分子名称为 2-溴-1-氯丁烷（2-bromo-1-chlorobutane）。'),
])
put('fs-idp43562000', [
 ('We call a substituent that contains one less hydrogen than the corresponding alkane an ', '比相应烷烃少一个氢原子的取代基称为'),
 ('alkyl group', '烷基'),
 ('. The name of an alkyl group is obtained by dropping the suffix -ane of the alkane name and adding -yl :', '。烷基名称由烷烃名去掉后缀 -ane 并加上 -yl 得到：'),
])
put('fs-idp53101632', '甲基和乙基中的开放键表示这些烷基与另一个原子相连。')
put('fs-idp69454848', [
 ('Some hydrocarbons can form more than one type of alkyl group when the hydrogen atoms that would be removed have different “environments” in the molecule.', '当可被取代的氢原子在分子中处于不同“环境”时，某些烃可形成一种以上的烷基。'),
 ('This diversity of possible alkyl groups can be identified in the following way: The four hydrogen atoms in a methane molecule are equivalent; they all have the same environment.', '可按如下方法识别烷基的多样性：甲烷分子中的四个氢原子是等价的，环境相同。'),
 ('They are equivalent because each is bonded to a carbon atom (the same carbon atom) that is bonded to three hydrogen atoms.', '它们等价，是因为每个氢都与同一个连有三个氢的碳原子相连。'),
 ('Removal of any one of the four hydrogen atoms from methane forms a methyl group.', '从甲烷移去四个氢中任意一个都形成甲基。'),
 ('Likewise, the six hydrogen atoms in ethane are equivalent (', '同样，乙烷中的六个氢原子等价（'),
 ('Figure 20.2', '图 20.2'),
 (') and removal of any one of them forms an ethyl group.', '），移去其中任意一个即形成乙基。'),
 ('Propane, CH', '丙烷 CH'),
 (', has two different types of hydrogen atoms, and hence can form two different alkyl groups.', ' 有两类不同的氢原子，因此可形成两种不同的烷基。'),
 ('View Figure 20.2', '查看图 20.2'),
])
put('fs-idp49961376', [
 ('Each of the six equivalent hydrogen atoms of the first type in propane and each of the nine equivalent hydrogen atoms of that type in 2-methylpropane (all shown in black) are bonded to a carbon atom that is bonded to only one other carbon atom.', '丙烷中第一类六个等价氢原子，以及 2-甲基丙烷中该类九个等价氢原子（均以黑色示出），均连在只与另一个碳原子相连的碳上。'),
 ('The two purple hydrogen atoms in propane are of a second type.', '丙烷中两个紫色氢原子属于第二类。'),
 ('They differ from the six hydrogen atoms of the first type in that they are bonded to a carbon atom bonded to two other carbon atoms.', '它们与第一类六个氢不同，连在与另外两个碳相连的碳上。'),
 ('The green hydrogen atom in 2-methylpropane differs from the other nine hydrogen atoms in that molecule and from the purple hydrogen atoms in propane.', '2-甲基丙烷中的绿色氢原子不同于该分子中其他九个氢，也不同于丙烷中的紫色氢。'),
 ('The green hydrogen atom in 2-methylpropane is bonded to a carbon atom bonded to three other carbon atoms.', '该绿色氢连在与另外三个碳相连的碳上。'),
 ('Two different alkyl groups can be formed from propane, because there are two different types of hydrogen atoms; likewise, 2-methylpropane forms two different alkyl groups.', '由于丙烷有两类氢原子，可形成两种烷基；同样，2-甲基丙烷也形成两种烷基。'),
])
put('fs-idp69552896', '注意烷基不能作为稳定的独立实体存在，它总是较大分子的一部分。烷基在烃链上的位置表示法与其他取代基相同：')
put('fs-idp73077696', '烷烃是相对稳定的分子，但加热或光照可引发涉及 C—H 或 C—C 单键断裂的反应。燃烧就是这样一种反应：')
put('fs-idp10028464', [
 ('Alkanes burn in the presence of oxygen, a highly exothermic oxidation-reduction reaction that produces carbon dioxide and water.', '烷烃在氧气中燃烧，这是一个高度放热的氧化还原反应，生成二氧化碳和水。'),
 ('As a consequence, alkanes are excellent fuels.', '因此烷烃是优良燃料。'),
 ('For example, methane, CH', '例如，甲烷 CH'),
 (' is the principal component of natural gas.', ' 是天然气的主要成分。'),
 ('Butane, C', '丁烷 C'),
 (', used in camping stoves and lighters is an alkane.', ' 用于野营炉和打火机，也是一种烷烃。'),
 ('Gasoline is a liquid mixture of continuous- and branched-chain alkanes, each containing from five to nine carbon atoms, plus various additives to improve its performance as a fuel.', '汽油是直链与支链烷烃的液体混合物，每种烷烃含 5 至 9 个碳原子，并加入多种添加剂以改善燃料性能。'),
 ('Kerosene, diesel oil, and fuel oil are primarily mixtures of alkanes with higher molecular masses.', '煤油、柴油和燃料油主要是分子量较高的烷烃混合物。'),
 ('The main source of these liquid alkane fuels is crude oil, a complex mixture that is separated by fractional distillation (', '这些液态烷烃燃料的主要来源是原油，原油是一种复杂混合物，可通过分馏分离（'),
 ('Figure 20.6', '图 20.6'),
 (').', '）。'),
 ('View Figure 20.6', '查看图 20.6'),
])
put('fs-idp66127008', [
 ('In a ', '在'),
 ('substitution reaction', '取代反应'),
 (', another typical reaction of alkanes, one or more of the alkane’s hydrogen atoms is replaced with a different atom or group of atoms.', '（烷烃的另一类典型反应）中，烷烃的一个或多个氢原子被其他原子或原子团取代。'),
 ('No carbon-carbon bonds are broken in these reactions, and the hybridization of the carbon atoms does not change.', '这类反应中不破坏碳—碳键，碳原子的杂化状态也不改变。'),
 ('For example, the reaction between ethane and molecular chlorine depicted here is a substitution reaction:', '例如，图示乙烷与氯气分子的反应即为取代反应：'),
])
put('fs-idp5852528', [
 ('The C–Cl portion of the chloroethane molecule is an example of a ', '氯乙烷分子中的 C—Cl 部分是一个'),
 ('functional group', '官能团'),
 (', the part or moiety of a molecule that imparts a specific chemical reactivity.', '的例子，即分子中赋予特定化学反应性的部分或基团。'),
 ('The types of functional groups present in an organic molecule are major determinants of its chemical properties and are used as a means of classifying organic compounds as detailed in the remaining sections of this chapter.', '有机分子中所含官能团的类型是其化学性质的主要决定因素，也是有机化合物分类的依据，详见本章后续各节。'),
])
put('fs-idp37633872', [
 ('Organic compounds that contain one or more double or triple bonds between carbon atoms are described as unsaturated.', '碳原子之间含一个或多个双键或三键的有机化合物称为不饱和化合物。'),
 ('You have likely heard of unsaturated fats.', '你可能听说过不饱和脂肪。'),
 ('These are complex organic molecules with long chains of carbon atoms, which contain at least one double bond between carbon atoms.', '它们是具有长碳链的复杂有机分子，碳链中至少含一个碳—碳双键。'),
 ('Unsaturated hydrocarbon molecules that contain one or more double bonds are called ', '含一个或多个双键的不饱和烃分子称为'),
 ('alkenes', '烯烃'),
 ('. Carbon atoms linked by a double bond are bound together by two bonds, one σ bond and one π bond.', '以双键相连的碳原子由两个键（一个 σ 键和一个 π 键）结合。'),
 ('Double and triple bonds give rise to a different geometry around the carbon atom that participates in them, leading to important differences in molecular shape and properties.', '双键和三键使参与成键的碳原子周围几何构型不同，从而导致分子形状和性质的重要差异。'),
 ('The differing geometries are responsible for the differences in properties between saturated and unsaturated fats.', '这种几何差异也是饱和与不饱和脂肪性质不同的原因。'),
])
put('fs-idp5664736', [
 ('Ethene, C', '乙烯 C'),
 (', is the simplest alkene.', ' 是最简单的烯烃。'),
 ('Each carbon atom in ethene, commonly called ethylene, has a trigonal planar structure.', '乙烯（常用工业名 ethylene）中每个碳原子呈平面三角形结构。'),
 ('The second member of the series is propene (propylene) (', '该系列第二个成员是丙烯（propylene）（'),
 ('Figure 20.7', '图 20.7'),
 ('); the butene isomers follow in the series.', '）；随后是丁烯异构体。'),
 ('Four carbon atoms in the chain of butene allows for the formation of isomers based on the position of the double bond, as well as a new form of isomerism.', '丁烯链含四个碳原子，不仅可因双键位置不同形成异构体，还可出现一种新的异构形式。'),
 ('View Figure 20.7', '查看图 20.7'),
])
put('fs-idp69169072', [
 ('Ethylene (the common industrial name for ethene) is a basic raw material in the production of polyethylene and other important compounds.', '乙烯（ethene 的常用工业名称）是生产聚乙烯及其他重要化合物的基本原料。'),
 ('Over 135 million tons of ethylene were produced worldwide in 2010 for use in the polymer, petrochemical, and plastic industries.', '2010 年全球乙烯产量超过 1.35 亿吨，用于聚合物、石化和塑料工业。'),
 ('Ethylene is produced industrially in a process called cracking, in which the long hydrocarbon chains in a petroleum mixture are broken into smaller molecules.', '工业上乙烯通过裂解工艺生产，即将石油混合物中的长烃链断裂为较小分子。'),
])
put('fs-idp73379088', [
 ('Polymers (from Greek words poly meaning “many” and mer meaning “parts”) are large molecules made up of repeating units, referred to as monomers.', '聚合物（源自希腊语 poly“多”与 mer“部分”）是由称为单体的重复单元构成的大分子。'),
 ('Polymers can be natural (starch is a polymer of sugar residues and proteins are polymers of amino acids) or synthetic [like polyethylene, polyvinyl chloride (PVC), and polystyrene].', '聚合物可以是天然的（淀粉是糖残基的聚合物，蛋白质是氨基酸的聚合物），也可以是合成的（如聚乙烯、聚氯乙烯 PVC 和聚苯乙烯）。'),
 ('The variety of structures of polymers translates into a broad range of properties and uses that make them integral parts of our everyday lives.', '聚合物结构的多样性带来广泛的性能与用途，使其成为我们日常生活中不可或缺的一部分。'),
 ('Adding functional groups to the structure of a polymer can result in significantly different properties (see the discussion about Kevlar later in this chapter).', '在聚合物结构中引入官能团可显著改变其性能（见本章后文关于凯夫拉的讨论）。'),
])
put('fs-idp45540352', [
 ('An example of a polymerization reaction is shown in ', '聚合反应的一个例子示于'),
 ('Figure 20.8', '图 20.8'),
 ('. The monomer ethylene (C', '。单体乙烯（C'),
 (') is a gas at room temperature, but when polymerized, using a transition metal catalyst, it is transformed into a solid material made up of long chains of –CH', '）在室温下是气体，但在过渡金属催化剂作用下聚合后，转变为由长 –CH'),
 ('– units called polyethylene.', '– 链组成的固体材料，即聚乙烯。'),
 ('Polyethylene is a commodity plastic used primarily for packaging (bags and films).', '聚乙烯是大宗塑料，主要用于包装（袋子和薄膜）。'),
 ('View Figure 20.8', '查看图 20.8'),
])
put('fs-idm16451072', [
 ('Polyethylene is a member of one subset of synthetic polymers classified as plastics.', '聚乙烯属于合成聚合物中称为塑料的一个子类。'),
 ('Plastics are synthetic organic solids that can be molded; they are typically organic polymers with high molecular masses.', '塑料是可模塑的合成有机固体，通常为高分子量的有机聚合物。'),
 ('Most of the monomers that go into common plastics (ethylene, propylene, vinyl chloride, styrene, and ethylene terephthalate) are derived from petrochemicals and are not very biodegradable, making them candidate materials for recycling.', '常见塑料所用大多数单体（乙烯、丙烯、氯乙烯、苯乙烯和对苯二甲酸乙二醇酯）来自石化产品，且不易生物降解，因此适合回收利用。'),
 ('Recycling plastics helps minimize the need for using more of the petrochemical supplies and also minimizes the environmental damage caused by throwing away these nonbiodegradable materials.', '塑料回收可减少石化资源的消耗，并降低丢弃这些难降解材料造成的环境损害。'),
])
put('fs-idp49901792', [
 ('Plastic recycling is the process of recovering waste, scrap, or used plastics, and reprocessing the material into useful products.', '塑料回收是指回收废弃、边角或旧塑料，再将其加工成有用产品的过程。'),
 ('For example, polyethylene terephthalate (soft drink bottles) can be melted down and used for plastic furniture, in carpets, or for other applications.', '例如，聚对苯二甲酸乙二醇酯（软饮料瓶）可熔融后用于塑料家具、地毯或其他用途。'),
 ('Other plastics, like polyethylene (bags) and polypropylene (cups, plastic food containers), can be recycled or reprocessed to be used again.', '其他塑料如聚乙烯（袋子）和聚丙烯（杯子、塑料食品容器）也可回收再加工重复使用。'),
 ('Many areas of the country have recycling programs that focus on one or more of the commodity plastics that have been assigned a recycling code (see ', '许多地区设有回收计划，针对一种或多种标有回收代码的大宗塑料（见'),
 ('Figure 20.9', '图 20.9'),
 ('). These operations have been in effect since the 1970s and have made the production of some plastics among the most recycled materials.', '）。这些措施自 20 世纪 70 年代起实施，使某些塑料成为回收率最高的材料之一。'),
 ('View Figure 20.9', '查看图 20.9'),
])
put('fs-idp63319216', [
 ('The name of an alkene is derived from the name of the alkane with the same number of carbon atoms.', '烯烃名称由相同碳原子数的烷烃名称派生。'),
 ('The presence of the double bond is signified by replacing the suffix -ane with the suffix -ene .', '双键的存在用后缀 -ene 取代 -ane 表示。'),
 ('The location of the double bond is identified by naming the smaller of the numbers of the carbon atoms participating in the double bond:', '双键位置由构成双键的两个碳原子中较小的编号表示：'),
])
put('fs-idm2630224', [
 ('Molecules of 1-butene and 2-butene are structural isomers; the arrangement of the atoms in these two molecules differs.', '1-丁烯与 2-丁烯分子是结构异构体，两者原子排列不同。'),
 ('As an example of arrangement differences, the first carbon atom in 1-butene is bonded to two hydrogen atoms; the first carbon atom in 2-butene is bonded to three hydrogen atoms.', '例如，1-丁烯的第一个碳原子与两个氢原子相连，而 2-丁烯的第一个碳原子与三个氢原子相连。'),
])
put('fs-idp46334848', [
 ('The compound 2-butene and some other alkenes also form a second type of isomer called a geometric isomer.', '2-丁烯及某些其他烯烃还形成第二类异构体，称为几何异构体。'),
 ('In a set of geometric isomers, the same types of atoms are attached to each other in the same order, but the geometries of the two molecules differ.', '在一组几何异构体中，同类型原子以相同顺序相连，但两个分子的几何构型不同。'),
 ('Geometric isomers of alkenes differ in the orientation of the groups on either side of a ', '烯烃的几何异构体在 '),
 (' bond.', ' 键两侧基团取向上不同。'),
])
put('fs-idp47842704', [
 ('Carbon atoms are free to rotate around a single bond but not around a double bond; a double bond is rigid.', '碳原子可绕单键自由旋转，但不能绕双键旋转；双键是刚性的。'),
 ('This makes it possible to have two isomers of 2-butene, one with both methyl groups on the same side of the double bond and one with the methyl groups on opposite sides.', '因此 2-丁烯可有两种异构体：两个甲基位于双键同侧，或位于异侧。'),
 ('When structures of butene are drawn with 120° bond angles around the sp', '当丁烯结构按参与双键的 sp'),
 ('-hybridized carbon atoms participating in the double bond, the isomers are apparent.', ' 杂化碳原子周围 120° 键角绘制时，两种异构体便一目了然。'),
 ('The 2-butene isomer in which the two methyl groups are on the same side is called a ', '两个甲基位于同侧的 2-丁烯异构体称为'),
 ('cis', '顺式'),
 ('-isomer; the one in which the two methyl groups are on opposite sides is called a ', '异构体；两个甲基位于异侧的称为'),
 ('trans', '反式'),
 ('-isomer (', '异构体（'),
 ('Figure 20.10', '图 20.10'),
 ('). The different geometries produce different physical properties, such as different melting points and boiling points.', '）。不同几何构型导致不同物理性质，如熔点和沸点不同。'),
 ('View Figure 20.10', '查看图 20.10'),
])
put('fs-idp51580832', [
 ('Alkenes are much more reactive than alkanes because the ', '烯烃比烷烃活泼得多，因为 '),
 (' moiety is a reactive functional group.', ' 部分是一个活泼的官能团。'),
 ('A π bond, being a weaker bond, is disrupted much more easily than a σ bond.', 'π 键较弱，比 σ 键更容易被破坏。'),
 ('Thus, alkenes undergo a characteristic reaction in which the π bond is broken and replaced by two σ bonds.', '因此烯烃发生特征反应：π 键断裂并被两个 σ 键取代。'),
 ('This reaction is called an ', '该反应称为'),
 ('addition reaction', '加成反应'),
 ('. The hybridization of the carbon atoms in the double bond in an alkene changes from sp', '。加成反应中，烯烃双键碳原子的杂化由 sp'),
 (' to sp', ' 变为 sp'),
 (' during an addition reaction.', '。'),
 ('For example, halogens add to the double bond in an alkene instead of replacing hydrogen, as occurs in an alkane:', '例如，卤素加成到烯烃双键上，而不像烷烃那样取代氢：'),
])
put('fs-idp34054896', '该分子现为取代烷烃，应按取代烷烃命名。母体名称为戊烷；从使氯原子位次为 2 和 3 的一端编号，故产物名称为 2,3-二氯戊烷。')
put('fs-idp37965376', [
 ('Hydrocarbon molecules with one or more triple bonds are called ', '含一个或多个三键的烃分子称为'),
 ('alkynes', '炔烃'),
 ('; they make up another series of unsaturated hydrocarbons.', '，构成另一类不饱和烃系列。'),
 ('Two carbon atoms joined by a triple bond are bound together by one σ bond and two π bonds.', '以三键相连的两个碳原子由一个 σ 键和两个 π 键结合。'),
 ('The sp', '参与三键的 sp'),
 ('-hybridized carbons involved in the triple bond have bond angles of 180°, giving these types of bonds a linear, rod-like shape.', ' 杂化碳原子键角为 180°，使这类键呈直线棒状。'),
])
put('fs-idp40078048', [
 ('The simplest member of the alkyne series is ethyne, C', '炔烃系列最简单的成员是乙炔 C'),
 (', commonly called acetylene.', '，俗称 acetylene。'),
 ('The Lewis structure for ethyne, a linear molecule, is:', '乙炔为直线形分子，其路易斯结构为：'),
])
put('fs-idp43136928', [
 ('The IUPAC nomenclature for alkynes is similar to that for alkenes except that the suffix -yne is used to indicate a triple bond in the chain.', '炔烃的 IUPAC 命名与烯烃类似，只是用后缀 -yne 表示链中的三键。'),
 ('For example, ', '例如，'),
 (' is called 1-butyne.', ' 称为 1-丁炔。'),
])
put('fs-idp33513136', [
 ('Chemically, the alkynes are similar to the alkenes.', '化学性质上，炔烃与烯烃相似。'),
 ('Since the ', '由于 '),
 (' functional group has two π bonds, alkynes typically react even more readily, and react with twice as much reagent in addition reactions.', ' 官能团含两个 π 键，炔烃通常反应更活泼，加成反应中消耗的试剂是烯烃的两倍。'),
 ('The reaction of acetylene with bromine is a typical example:', '乙炔与溴的反应是典型例子：'),
])
put('fs-idp68051312', [
 ('Benzene, C', '苯 C'),
 (', is the simplest member of a large family of hydrocarbons, called ', ' 是称为'),
 ('aromatic hydrocarbons', '芳香烃'),
 (' . These compounds contain ring structures and exhibit bonding that must be described using the resonance hybrid concept of valence bond theory or the delocalization concept of molecular orbital theory.', ' 的一大类烃中最简单的成员。这些化合物含环状结构，其成键须用价键理论的共振杂化概念或分子轨道理论的离域概念来描述。'),
 ('(To review these concepts, refer to the earlier chapters on chemical bonding).', '（复习这些概念可参见前面化学键章节。）'),
 ('The resonance structures for benzene, C', '苯 C'),
 (' are:', ' 的共振结构为：'),
])
put('fs-idp10659184', [
 ('Valence bond theory describes the benzene molecule and other planar aromatic hydrocarbon molecules as hexagonal rings of sp', '价键理论将苯分子及其他平面芳香烃分子描述为 sp'),
 ('-hybridized carbon atoms with the unhybridized p orbital of each carbon atom perpendicular to the plane of the ring.', ' 杂化碳原子构成的六元环，每个碳原子未杂化的 p 轨道垂直于环平面。'),
 ('Three valence electrons in the sp', '每个碳原子 sp'),
 (' hybrid orbitals of each carbon atom and the valence electron of each hydrogen atom form the framework of σ bonds in the benzene molecule.', ' 杂化轨道中的三个价电子与每个氢原子的价电子共同构成苯分子的 σ 键骨架。'),
 ('The fourth valence electron of each carbon atom is shared with an adjacent carbon atom in their unhybridized p orbitals to yield the π bonds.', '每个碳原子的第四个价电子与相邻碳原子在未杂化 p 轨道中共享，形成 π 键。'),
 ('Benzene does not, however, exhibit the characteristics typical of an alkene.', '然而苯并不表现烯烃的典型特征。'),
 ('Each of the six bonds between its carbon atoms is equivalent and exhibits properties that are intermediate between those of a C–C single bond and a ', '其碳原子间六个键完全等价，性质介于 C—C 单键与 '),
 (' double bond.', ' 双键之间。'),
 ('To represent this unique bonding, structural formulas for benzene and its derivatives are typically drawn with single bonds between the carbon atoms and a circle within the ring as shown in ', '为表示这种独特成键，苯及其衍生物的结构式通常画成碳原子间单键并在环内加一圆圈，如'),
 ('Figure 20.11', '图 20.11'),
 ('View Figure 20.11', '查看图 20.11'),
])
put('fs-idp10607328', [
 ('There are many derivatives of benzene.', '苯有许多衍生物。'),
 ('The hydrogen atoms can be replaced by many different substituents.', '其氢原子可被多种不同取代基取代。'),
 ('Aromatic compounds more readily undergo substitution reactions than addition reactions; replacement of one of the hydrogen atoms with another substituent will leave the delocalized double bonds intact.', '芳香化合物更易发生取代反应而非加成反应；以其他取代基替换一个氢原子后，离域双键仍保持完整。'),
 ('The following are typical examples of substituted benzene derivatives:', '以下是取代苯衍生物的典型例子：'),
])
put('fs-idp73674736', '甲苯和二甲苯是化学工业中重要的溶剂和原料，苯乙烯用于生产聚合物聚苯乙烯。')
put('blk-00059', '1 即 Beilstein 数据库，现可通过 Reaxys 网站（www.elsevier.com/online-tools/reaxys）访问。2 Peplow, Mark. “Organic Synthesis: The Robo-Chemist,” Nature 512 (2014): 20–2. 3 C<sub>4</sub>H<sub>10</sub> 及更重分子的物理性质为正构异构体（正丁烷、正戊烷等）的数据。4 STP 指温度 0 °C、压强 1 atm。')

# 图注
fig('CNX_Chem_20_01_alkanes', '图示甲烷、乙烷和戊烷分子的路易斯结构、球棍模型与空间填充模型。')
fig('CNX_Chem_20_01_LineStruct1', '同一结构可用三种方式表示：展开式、缩合式与骨架式。')
fig('CNX_Chem_20_01_butane_img', '正丁烷结构的这三种表示并非异构体，因为它们所含原子与键的排列完全相同。')
fig('CNX_Chem_20_01_alkyls', '本表列出从不同位置移去氢原子所形成的各种烷基的名称与化学式。')
fig('CNX_Chem_20_01_FracDistil', '在原油分馏塔中，于炉内加热至约 425 °C 的油进入塔底时汽化；蒸气上升穿过塔内多层塔盘上的泡罩，随蒸气逐渐冷却，沸点由高到低的馏分依次冷凝为液体并被抽出。')
fig('CNX_Chem_20_01_Propene1', '图示烯烃乙烯、丙烯和 1-丁烯的展开结构、球棍结构与空间填充模型。')
fig('CNX_Chem_20_01_Monomer', '图示乙烯聚合成聚乙烯的反应。')
fig('CNX_Chem_20_01_Recycle', '每种可回收塑料均压印有便于识别的回收代码。')
fig('CNX_Chem_20_01_geoIsomers_img', '这些分子模型展示了丁烯的结构异构体与几何异构体。')
fig('CNX_Chem_20_01_benzene', '该缩合式显示苯独特的成键结构。')

finish(S, '烃', zh)

# ===== 精确整块重建（消除跨标签英文残留） =====
REBUILD = {}
def R(bid, en_pairs, zh_extra=None):
    pass

# 20-intro 段落
z = BY_INTRO = json.load(open('data/books/chemistry-2e/pages/20-introduction.json'))
byi = {b['id']: b['en'] for b in z['blocks']}
zi = byi['fs-idm40968368']
for a,b in [
 ('All living things on earth are formed mostly of carbon compounds.', '地球上所有生物主要由碳化合物构成。'),
 ('The prevalence of carbon compounds in living things has led to the epithet “carbon-based” life.', '碳化合物在生物中的普遍存在，使生命被称为“碳基”生命。'),
 ('The truth is we know of no other kind of life.', '事实上，我们并不知道其他类型的生命。'),
 ('Early chemists regarded substances isolated from ', '早期化学家将从'),
 ('<em data-effect="italics">organisms</em>', '<em data-effect="italics">生物体</em>'),
 (' (plants and animals) as a different type of matter that could not be synthesized artificially, and these substances were thus known as ', '（动植物）中分离出的物质视为另一类无法人工合成的物质，因而称之为'),
 ('<em data-effect="italics">organic compounds</em>', '<em data-effect="italics">有机化合物</em>'),
 ('. The widespread belief called vitalism held that organic compounds were formed by a vital force present only in living organisms.', '。盛行的“活力论”认为，有机化合物是由仅存于生物体内的生命力形成的。'),
 ('The German chemist Friedrich ', '德国化学家弗里德里希·'),
 ('Wohler', '维勒'),
 (' was one of the early chemists to refute this aspect of vitalism, when, in 1828, he reported the synthesis of urea, a component of many body fluids, from nonliving materials.', '是最早反驳这一活力论观点的化学家之一：1828 年，他报道由无生命物质合成了尿素（多种体液的组分）。'),
 ('Since then, it has been recognized that organic molecules obey the same natural laws as inorganic substances, and the category of organic compounds has evolved to include both natural and synthetic compounds that contain carbon.', '此后，人们认识到有机分子与无机物质遵循相同的自然规律，有机化合物这一类别也逐渐扩展为包括所有含碳的天然与合成化合物。'),
 ('Some carbon-containing compounds are ', '有些含碳化合物'),
 ('<em data-effect="italics">not</em>', '<em data-effect="italics">不</em>'),
 (' classified as organic, for example, carbonates and cyanides, and simple oxides, such as CO and CO<sub>2</sub>.', '归类为有机物，例如碳酸盐、氰化物以及 CO、CO<sub>2</sub> 等简单氧化物。'),
 ('Although a single, precise definition has yet to be identified by the chemistry community, most agree that a defining trait of organic molecules is the presence of carbon as the principal element, bonded to hydrogen and other carbon atoms.', '尽管化学界尚未给出单一精确的定义，但多数人认同有机分子的定义性特征是：以碳为主要元素，并与氢及其他碳原子成键。'),
]:
    assert a in zi, a[:60]
    zi = zi.replace(a,b)
zh['fs-idm40968368'] = zi
zh.pop('fs-idm40968368', None) if False else None

# 20.1 重建：逐块对英文原文做精确替换（保留全部标签与数学）
by = BY
def R1(bid, pairs):
    z = by[bid]
    for a,b in pairs:
        if a not in z: print('SKIP', bid, a[:70]); continue
        z = z.replace(a,b)
    zh[bid] = z

R1('fs-idp41557488', [
 ('The largest database', '最大的有机化合物数据库'),
 (' of organic compounds lists about 10 million substances, which include compounds originating from living organisms and those synthesized by chemists.', '收录了约 1000 万种物质，既包括源自生物体的化合物，也包括化学家合成的化合物。'),
 ('The number of potential organic compounds has been estimated', '潜在有机化合物的数目估计达'),
 ('—an astronomically high number.', '——一个天文数字。'),
 ('The existence of so many organic molecules is a consequence of the ability of carbon atoms to form up to four strong bonds to other carbon atoms, resulting in chains and rings of many different sizes, shapes, and complexities.', '如此众多的有机分子之所以存在，是因为碳原子最多能与其他碳原子形成四个强键，从而构成大小、形状和复杂程度各异的链与环。'),
])
R1('fs-idp68083216', [
 ('The simplest ', '最简单的'),
 ('organic compounds', '有机化合物'),
 (' contain only the elements carbon and hydrogen, and are called hydrocarbons.', '只含碳、氢两种元素，称为烃。'),
 ('Even though they are composed of only two types of atoms, there is a wide variety of hydrocarbons because they may consist of varying lengths of chains, branched chains, and rings of carbon atoms, or combinations of these structures.', '尽管只由两类原子组成，烃的种类却极为丰富，因为碳链可长短不一、可带支链或成环，也可为这些结构的组合。'),
 ('In addition, hydrocarbons may differ in the types of carbon-carbon bonds present in their molecules.', '此外，烃分子中碳—碳键的类型也可不同。'),
 ('Many hydrocarbons are found in plants, animals, and their fossils; other hydrocarbons have been prepared in the laboratory.', '许多烃存在于动植物及其化石中，另一些则由实验室制备。'),
 ('We use hydrocarbons every day, mainly as fuels, such as natural gas, acetylene, propane, butane, and the principal components of gasoline, diesel fuel, and heating oil.', '我们每天使用烃，主要用作燃料，如天然气、乙炔、丙烷、丁烷，以及汽油、柴油和取暖油的主要成分。'),
 ('The familiar plastics polyethylene, polypropylene, and polystyrene are also hydrocarbons.', '常见的塑料聚乙烯、聚丙烯和聚苯乙烯也是烃。'),
 ('We can distinguish several types of hydrocarbons by differences in the bonding between carbon atoms. This leads to differences in geometries and in the hybridization of the carbon orbitals.', '依据碳原子间成键方式的差异，可区分几类烃，这进而导致几何构型及碳轨道杂化方式的差异。'),
])
R1('fs-idp68413472', [
 ('Alkanes', '烷烃'),
 ('saturated hydrocarbons', '饱和烃'),
 (', contain only single covalent bonds between carbon atoms.', '，碳原子之间只含单共价键。'),
 ('Each of the carbon atoms in an alkane has ', '烷烃中每个碳原子具有 '),
 (' hybrid orbitals and is bonded to four other atoms, each of which is either carbon or hydrogen.', ' 杂化轨道，并与另外四个原子成键，这些原子为碳或氢。'),
 ('aria-label="View Figure 20.2">Figure 20.2', 'aria-label="查看图 20.2">图 20.2'),
 ('The Lewis structures and models of methane, ethane, and pentane are illustrated in ', '甲烷、乙烷和戊烷的路易斯结构及模型示于'),
 ('Carbon chains are usually drawn as straight lines in Lewis structures, but one has to remember that Lewis structures are not intended to indicate the geometry of molecules.', '路易斯结构中碳链通常画成直线，但须记住路易斯结构并不表示分子的几何构型。'),
 ('Notice that the carbon atoms in the structural models (the ball-and-stick and space-filling models) of the pentane molecule do not lie in a straight line.', '注意戊烷分子的结构模型（球棍模型和空间填充模型）中碳原子并不在一条直线上。'),
 ('Because of the ', '由于 '),
 (' hybridization, the bond angles in carbon chains are close to 109.5°, giving such chains in an alkane a zigzag shape.', ' 杂化，碳链中键角接近 109.5°，使烷烃碳链呈锯齿状。'),
])
R1('fs-idp72306672', [
 ('The structures of alkanes and other organic molecules may also be represented in a less detailed manner by ', '烷烃及其他有机分子的结构也可用较简略的方式表示，即'),
 ('condensed structural formulas', '缩合结构式'),
 (' (or simply, ', '（或简称'),
 ('condensed formulas', '缩合式'),
 ('). Instead of the usual format for chemical formulas in which each element symbol appears just once, a condensed formula is written to suggest the bonding in the molecule.', '）。不同于通常化学式中每种元素符号只出现一次，缩合式写出来可提示分子中的成键情况。'),
 ('These formulas have the appearance of a Lewis structure from which most or all of the bond symbols have been removed.', '这类式子看起来像去掉了大部分或全部键线的路易斯结构。'),
 ('Condensed structural formulas for ethane and pentane are shown at the bottom of ', '乙烷和戊烷的缩合结构式示于'),
 ('aria-label="View Figure 20.2">Figure 20.2', 'aria-label="查看图 20.2">图 20.2'),
 (', and several additional examples are provided in the exercises at the end of this chapter.', '，本章末尾习题中还有若干示例。'),
])
R1('fs-idp81678112', [
 ('A common method used by organic chemists to simplify the drawings of larger molecules is to use a ', '有机化学家简化大分子绘制的常用方法是使用'),
 ('skeletal structure', '骨架结构'),
 (' (also called a line-angle structure).', '（也称键线式）。'),
 ('In this type of structure, carbon atoms are not symbolized with a C, but represented by each end of a line or bend in a line.', '在这种结构中，碳原子不用 C 表示，而由线的端点或折点表示。'),
 ('Hydrogen atoms are not drawn if they are attached to a carbon.', '与碳相连的氢原子不画出。'),
 ('Other atoms besides carbon and hydrogen are represented by their elemental symbols.', '碳、氢以外的其他原子用元素符号表示。'),
 ('aria-label="View Figure 20.3">Figure 20.3', 'aria-label="查看图 20.3">图 20.3'),
 (' shows three different ways to draw the same structure.', ' 示出了同一结构的三种画法。'),
])
R1('fs-idp72488416', [
 ('All alkanes are composed of carbon and hydrogen atoms, and have similar bonds, structures, and formulas; noncyclic alkanes all have a formula of ', '所有烷烃均由碳、氢原子组成，具有相似的键、结构和化学式；非环烷烃的通式为 '),
 ('. The number of carbon atoms present in an alkane has no limit.', '。烷烃所含碳原子数没有上限。'),
 ('Greater numbers of atoms in the molecules will lead to stronger intermolecular attractions (dispersion forces) and correspondingly different physical properties of the molecules.', '分子中原子数越多，分子间吸引力（色散力）越强，物理性质也相应不同。'),
 ('Properties such as melting point and boiling point (', '熔点和沸点等性质（'),
 ('aria-label="View Table 20.1">Table 20.1', 'aria-label="查看表 20.1">表 20.1'),
 (') usually change smoothly and predictably as the number of carbon and hydrogen atoms in the molecules change.', '）通常随分子中碳、氢原子数目的变化而平稳、可预测地变化。'),
])
R1('fs-idp14410464', [
 ('Hydrocarbons with the same formula, including alkanes, can have different structures.', '化学式相同的烃（包括烷烃）可具有不同的结构。'),
 ('For example, two alkanes have the formula ', '例如，两种烷烃的化学式均为 '),
 (': They are called ', '：分别称为 '),
 ('-butane', '-丁烷'),
 (' and 2-methylpropane', ' 与 2-甲基丙烷'),
 (' (or isobutane)', '（或异丁烷）'),
 (', and have the following Lewis structures:', '，其路易斯结构如下：'),
])
R1('fs-idp73202432', [
 ('The compounds ', '化合物 '),
 (' are structural isomers (the term constitutional isomers is also commonly used).', ' 是结构异构体（也常称构造异构体）。'),
 ('Constitutional isomers have the same molecular formula but different spatial arrangements of the atoms in their molecules.', '构造异构体分子式相同，但分子中原子的空间连接方式不同。'),
 ('The ', ''),
 (' molecule contains an ', ' 分子含有一条'),
 ('unbranched chain', '无支链直链'),
 (', meaning that no carbon atom is bonded to more than two other carbon atoms.', '，即没有任何碳原子与两个以上其他碳原子成键。'),
 ('We use the term ', '用术语'),
 ('normal', '正'),
 (', or the prefix ', '或前缀 '),
 (', to refer to a chain of carbon atoms without branching.', ' 表示无支链的碳链。'),
 (' (the carbon atom in the center of the Lewis structure is bonded to three other carbon atoms)', '（路易斯结构中央的碳原子与另外三个碳原子成键）'),
])
R1('fs-idp46763840', [
 ('Identifying isomers from Lewis structures is not as easy as it looks.', '从路易斯结构识别异构体并不像看上去那么容易。'),
 ('Lewis structures that look different may actually represent the same isomers.', '看似不同的路易斯结构实际上可能表示同一异构体。'),
 ('For example, the three structures in ', '例如，'),
 ('aria-label="View Figure 20.4">Figure 20.4', 'aria-label="查看图 20.4">图 20.4'),
 (' all represent the same molecule, ', ' 中的三种结构均表示同一分子 '),
 (', and hence are not different isomers.', '，因此并非不同异构体。'),
 ('They are identical because each contains an unbranched chain of four carbon atoms.', '它们相同，因为都含有四个碳原子的直链。'),
])
R1('fs-idp41465856', [
 ('The International Union of Pure and Applied Chemistry (', '国际纯粹与应用化学联合会（'),
 (') has devised a system of nomenclature that begins with the names of the alkanes and can be adjusted from there to account for more complicated structures.', '）设计了一套命名体系，以烷烃名称为基础，再加以调整以命名更复杂的结构。'),
 ('The nomenclature for alkanes is based on two rules:', '烷烃命名基于两条规则：'),
])
R1('fs-idp9620576', [
 ('To name an alkane, first identify the longest chain of carbon atoms in its structure.', '命名烷烃时，先找出结构中最长的碳链。'),
 ('A two-carbon chain is called ethane; a three-carbon chain, propane; and a four-carbon chain, butane.', '两碳链称为乙烷，三碳链称为丙烷，四碳链称为丁烷。'),
 ('Longer chains are named as follows: pentane (five-carbon chain), hexane (6), heptane (7), octane (8), nonane (9), and decane (10).', '更长碳链依次命名为：戊烷（五碳）、己烷（6）、庚烷（7）、辛烷（8）、壬烷（9）和癸烷（10）。'),
 ('These prefixes can be seen in the names of the alkanes described in ', '这些词根可见于'),
 ('aria-label="View Table 20.1">Table 20.1', 'aria-label="查看表 20.1">表 20.1'),
 ('.', '。'),
 ('Add prefixes to the name of the longest chain to indicate the positions and names of ', '在最长链名称前加前缀，以标明'),
 ('substituents', '取代基'),
 ('. Substituents are branches or functional groups that replace hydrogen atoms on a chain. The position of a substituent or branch is identified by the number of the carbon atom it is bonded to in the chain. We number the carbon atoms in the chain by counting from the end of the chain nearest the substituents. Multiple substituents are named individually and placed in alphabetical order at the front of the name.', '的位置和名称。取代基是取代链上氢原子的支链或官能团。取代基或支链的位置由其所连碳原子的编号表示；从最靠近取代基的一端开始给碳链编号；多个取代基分别命名，并按字母顺序列于名称之前。'),
])
R1('fs-idp51843168', [
 ('When more than one substituent is present, either on the same carbon atom or on different carbon atoms, the substituents are listed alphabetically.', '当存在多个取代基（无论在同一碳原子还是不同碳原子上）时，按字母顺序列出。'),
 ('Because the carbon atom numbering begins at the end closest to a substituent, the longest chain of carbon atoms is numbered in such a way as to produce the lowest number for the substituents.', '由于编号从最靠近取代基的一端开始，最长碳链的编号应使取代基位次尽可能小。'),
 ('The ending ', '电负性取代基名称词尾的 '),
 (' replaces ', ' 取代 '),
 (' at the end of the name of an electronegative substituent (in ionic compounds, the negatively charged ion ends with ', '（离子化合物中负离子以 '),
 (' like chloride; in organic compounds, such atoms are treated as substituents and the ', ' 结尾，如 chloride；有机化合物中此类原子视为取代基，使用 '),
 (' ending is used).', ' 结尾）。'),
 ('The number of substituents of the same type is indicated by the prefixes ', '同类取代基的数目用前缀 '),
 (' (two), ', '（二）、'),
 (' (three), ', '（三）、'),
 (' (four), and so on (for example, ', '（四）等表示（例如 '),
 (' indicates two fluoride substituents).', ' 表示两个氟取代基）。'),
])
R1('fs-idp50344576', [
 ('The four-carbon chain is numbered from the end with the chlorine atom.', '四碳链从靠近氯原子的一端开始编号。'),
 ('This puts the substituents on positions 1 and 2 (numbering from the other end would put the substituents on positions 3 and 4).', '这样取代基位于 1、2 位（从另一端编号则会位于 3、4 位）。'),
 ('Four carbon atoms means that the base name of this compound will be butane.', '四个碳原子表明母体名称为丁烷。'),
 ('The bromine at position 2 will be described by adding 2-bromo-; this will come at the beginning of the name, since bromo- comes before chloro- alphabetically.', '2 位的溴用 2-bromo- 表示；按字母顺序 bromo- 在 chloro- 之前，故置于名称开头。'),
 ('The chlorine at position 1 will be described by adding 1-chloro-, resulting in the name of the molecule being 2-bromo-1-chlorobutane.', '1 位的氯用 1-chloro- 表示，故该分子名称为 2-溴-1-氯丁烷（2-bromo-1-chlorobutane）。'),
])
R1('fs-idp43562000', [
 ('We call a substituent that contains one less hydrogen than the corresponding alkane an ', '比相应烷烃少一个氢原子的取代基称为'),
 ('alkyl group', '烷基'),
 ('. The name of an alkyl group is obtained by dropping the suffix ', '。烷基名称由烷烃名去掉后缀 '),
 (' of the alkane name and adding ', ' 并加上 '),
 (' :', ' 得到：'),
])
R1('fs-idp69454848', [
 ('Some hydrocarbons can form more than one type of alkyl group when the hydrogen atoms that would be removed have different “environments” in the molecule.', '当可被取代的氢原子在分子中处于不同“环境”时，某些烃可形成一种以上的烷基。'),
 ('This diversity of possible alkyl groups can be identified in the following way: The four hydrogen atoms in a methane molecule are equivalent; they all have the same environment.', '可按如下方法识别烷基的多样性：甲烷分子中的四个氢原子是等价的，环境相同。'),
 ('They are equivalent because each is bonded to a carbon atom (the same carbon atom) that is bonded to three hydrogen atoms.', '它们等价，是因为每个氢都与同一个连有三个氢的碳原子相连。'),
 (' (It may be easier to see the equivalency in the ball and stick models in ', '（在 '),
 ('aria-label="View Figure 20.2">Figure 20.2', 'aria-label="查看图 20.2">图 20.2'),
 (' . Removal', ' 的球棍模型中更容易看出这种等价性。从甲烷移去'),
 (' of any one of the four hydrogen atoms from methane forms a methyl group.', '四个氢中任意一个都形成甲基。'),
 ('Likewise, the six hydrogen atoms in ethane are equivalent (', '同样，乙烷中的六个氢原子等价（'),
 (') and removing any one of these hydrogen atoms produces an ethyl group.', '），移去其中任意一个即形成乙基。'),
 ('Each of the six hydrogen atoms is bonded to a carbon atom that is bonded to two other hydrogen atoms and a carbon atom.', '这六个氢各自连在一个与另外两个氢和一个碳相连的碳原子上。'),
 ('However, in both propane and 2–methylpropane, there are hydrogen atoms in two different environments, distinguished by the adjacent atoms or groups of atoms:', '然而，丙烷和 2-甲基丙烷中都有处于两种不同环境的氢原子，可由相邻原子或原子团区分：'),
])
R1('fs-idp49961376', [
 ('Two different alkyl groups can be formed from propane, because there are two different types of hydrogen atoms; likewise, 2-methylpropane forms two different alkyl groups.', '由于丙烷有两类氢原子，可形成两种烷基；同样，2-甲基丙烷也形成两种烷基。'),
 ('The names and structures of these and several other alkyl groups are listed in ', '这些及其他若干烷基的名称与结构列于'),
 ('aria-label="View Figure 20.5">Figure 20.5', 'aria-label="查看图 20.5">图 20.5'),
 ('.', '。'),
])
R1('fs-idp10028464', [
 ('Alkanes burn in the presence of oxygen, a highly exothermic oxidation-reduction reaction that produces carbon dioxide and water.', '烷烃在氧气中燃烧，这是一个高度放热的氧化还原反应，生成二氧化碳和水。'),
 ('As a consequence, alkanes are excellent fuels.', '因此烷烃是优良燃料。'),
 ('For example, methane, ', '例如，甲烷 '),
 (', is the principal component of natural gas.', ' 是天然气的主要成分。'),
 ('Butane, ', '丁烷 '),
 (', used in camping stoves and lighters is an alkane.', ' 用于野营炉和打火机，也是一种烷烃。'),
 ('Gasoline is a liquid mixture of continuous- and branched-chain alkanes, each containing from five to nine carbon atoms, plus various additives to improve its performance as a fuel.', '汽油是直链与支链烷烃的液体混合物，每种烷烃含 5 至 9 个碳原子，并加入多种添加剂以改善燃料性能。'),
 ('Kerosene, diesel oil, and fuel oil are primarily mixtures of alkanes with higher molecular masses.', '煤油、柴油和燃料油主要是分子量较高的烷烃混合物。'),
 ('The main source of these liquid alkane fuels is crude oil, a complex mixture that is separated by fractional distillation.', '这些液态烷烃燃料的主要来源是原油，原油是一种复杂混合物，可通过分馏分离。'),
 ('Fractional distillation takes advantage of differences in the boiling points of the components of the mixture (see ', '分馏利用混合物各组分沸点的差异（见'),
 ('aria-label="View Figure 20.6">Figure 20.6', 'aria-label="查看图 20.6">图 20.6'),
 ('). You may recall that boiling point is a function of intermolecular interactions, which was discussed in the chapter on solutions and colloids.', '）。你可能记得，沸点是分子间相互作用的函数，这已在溶液与胶体一章讨论过。'),
])
R1('fs-idp66127008', [
 ('In a ', '在'),
 ('substitution reaction', '取代反应'),
 (', another typical reaction of alkanes, one or more of the alkane’s hydrogen atoms is replaced with a different atom or group of atoms.', '（烷烃的另一类典型反应）中，烷烃的一个或多个氢原子被其他原子或原子团取代。'),
 ('No carbon-carbon bonds are broken in these reactions, and the hybridization of the carbon atoms does not change.', '这类反应中不破坏碳—碳键，碳原子的杂化状态也不改变。'),
 ('For example, the reaction between ethane and molecular chlorine depicted here is a ', '例如，图示乙烷与氯气分子的反应即为'),
 (' reaction:', '反应：'),
])
R1('fs-idp5852528', [
 ('The C–Cl portion of the chloroethane molecule is an example of a ', '氯乙烷分子中的 C—Cl 部分是一个'),
 ('functional group', '官能团'),
 (', the part or moiety of a molecule that imparts a specific chemical reactivity.', '的例子，即分子中赋予特定化学反应性的部分或基团。'),
 ('The types of ', '有机分子中所含'),
 (' present in an organic molecule are major determinants of its chemical properties and are used as a means of classifying organic compounds as detailed in the remaining sections of this chapter.', ' 的类型是其化学性质的主要决定因素，也是有机化合物分类的依据，详见本章后续各节。'),
])
R1('fs-idp37633872', [
 ('Organic compounds that contain one or more double or triple bonds between carbon atoms are described as unsaturated.', '碳原子之间含一个或多个双键或三键的有机化合物称为不饱和化合物。'),
 ('You have likely heard of unsaturated fats.', '你可能听说过不饱和脂肪。'),
 ('These are complex organic molecules with long chains of carbon atoms, which contain at least one double bond between carbon atoms.', '它们是具有长碳链的复杂有机分子，碳链中至少含一个碳—碳双键。'),
 ('Unsaturated hydrocarbon molecules that contain one or more double bonds are called ', '含一个或多个双键的不饱和烃分子称为'),
 ('alkenes', '烯烃'),
 ('. Carbon atoms linked by a double bond are bound together by two bonds, one σ bond and one π bond.', '。以双键相连的碳原子由两个键（一个 σ 键和一个 π 键）结合。'),
 ('Double and triple bonds give rise to a different geometry around the carbon atom that participates in them, leading to important differences in molecular shape and properties.', '双键和三键使参与成键的碳原子周围几何构型不同，从而导致分子形状和性质的重要差异。'),
 ('The differing geometries are responsible for the differences in properties between ', '这种几何差异也是'),
 (' fats.', ' 脂肪性质不同的原因。'),
 ('unsaturated versus saturated', '饱和与不饱和'),
])
R1('fs-idp47842704', [
 ('Carbon atoms are free to rotate around a single bond but not around a double bond; a double bond is rigid.', '碳原子可绕单键自由旋转，但不能绕双键旋转；双键是刚性的。'),
 ('This makes it possible to have two isomers of 2-butene, one with both methyl groups on the same side of the double bond and one with the methyl groups on opposite sides.', '因此 2-丁烯可有两种异构体：两个甲基位于双键同侧，或位于异侧。'),
 ('When structures of butene are drawn with ', '当丁烯结构按参与双键的 '),
 ('-hybridized carbon atoms participating in the double bond, the isomers are apparent.', ' 杂化碳原子周围 120° 键角绘制时，两种异构体便一目了然。'),
 ('The 2-butene isomer in which the two methyl groups are on the same side is called a ', '两个甲基位于同侧的 2-丁烯异构体称为'),
 ('-isomer; the one in which the two methyl groups are on opposite sides is called a ', '异构体；两个甲基位于异侧的称为'),
 ('-isomer (', '异构体（'),
 ('aria-label="View Figure 20.10">Figure 20.10', 'aria-label="查看图 20.10">图 20.10'),
 ('). The different geometries produce different physical properties, such as boiling point, that may make separation of the isomers possible:', '）。不同几何构型导致不同物理性质（如沸点），从而可能分离这些异构体：'),
])
R1('fs-idp51580832', [
 ('Alkenes are much more reactive than alkanes because the ', '烯烃比烷烃活泼得多，因为 '),
 (' moiety is a reactive functional group.', ' 部分是一个活泼的官能团。'),
 ('A π bond, being a weaker bond, is disrupted much more easily than a σ bond.', 'π 键较弱，比 σ 键更容易被破坏。'),
 ('Thus, alkenes undergo a characteristic reaction in which the π bond is broken and replaced by two σ bonds.', '因此烯烃发生特征反应：π 键断裂并被两个 σ 键取代。'),
 ('This reaction is called an ', '该反应称为'),
 ('addition reaction', '加成反应'),
 ('. The hybridization of the carbon atoms in the double bond in an alkene changes from ', '。加成反应中，烯烃双键碳原子的杂化由 '),
 (' to ', ' 变为 '),
 (' during an addition reaction.', '。'),
 ('For example, halogens add to the double bond in an alkene instead of replacing hydrogen, as occurs in an alkane:', '例如，卤素加成到烯烃双键上，而不像烷烃那样取代氢：'),
])
R1('fs-idp43136928', [
 ('The IUPAC nomenclature for alkynes is similar to that for alkenes except that the suffix ', '炔烃的 IUPAC 命名与烯烃类似，只是用后缀 '),
 (' is used to indicate a triple bond in the chain.', ' 表示链中的三键。'),
 ('For example, ', '例如，'),
 (' is called 1-butyne.', ' 称为 1-丁炔。'),
])
R1('fs-idp68051312', [
 ('Benzene, ', '苯 '),
 (', is the simplest member of a large family of hydrocarbons, called ', ' 是称为'),
 ('aromatic hydrocarbons', '芳香烃'),
 (' . These compounds contain ring structures and exhibit bonding that must be described using the resonance hybrid concept of valence bond theory or the delocalization concept of molecular orbital theory.', ' 的一大类烃中最简单的成员。这些化合物含环状结构，其成键须用价键理论的共振杂化概念或分子轨道理论的离域概念来描述。'),
 ('(To review these concepts, refer to the earlier chapters on chemical bonding).', '（复习这些概念可参见前面化学键章节。）'),
 ('The resonance structures for benzene, ', '苯 '),
 (' are:', ' 的共振结构为：'),
])
R1('fs-idp10659184', [
 ('Valence bond theory describes the benzene molecule and other planar aromatic hydrocarbon molecules as hexagonal rings of ', '价键理论将苯分子及其他平面芳香烃分子描述为 '),
 ('-hybridized carbon atoms with the unhybridized ', ' 杂化碳原子构成的六元环，每个碳原子未杂化的 '),
 (' orbital of each carbon atom perpendicular to the plane of the ring.', ' 轨道垂直于环平面。'),
 ('Three valence electrons in the ', '每个碳原子 '),
 (' hybrid orbitals of each carbon atom and the valence electron of each hydrogen atom form the framework of σ bonds in the benzene molecule.', ' 杂化轨道中的三个价电子与每个氢原子的价电子共同构成苯分子的 σ 键骨架。'),
 ('The fourth valence electron of each carbon atom is shared with an adjacent carbon atom in their unhybridized ', '每个碳原子的第四个价电子与相邻碳原子在未杂化 '),
 (' orbitals to yield the π bonds.', ' 轨道中共享，形成 π 键。'),
 ('Benzene does not, however, exhibit the characteristics typical of an alkene.', '然而苯并不表现烯烃的典型特征。'),
 ('Each of the six bonds between its carbon atoms is equivalent and exhibits properties that are intermediate between those of a C–C single bond and a ', '其碳原子间六个键完全等价，性质介于 C—C 单键与 '),
 (' double bond.', ' 双键之间。'),
 ('To represent this unique bonding, structural formulas for benzene and its derivatives are typically drawn with single bonds between the carbon atoms and a circle within the ring as shown in ', '为表示这种独特成键，苯及其衍生物的结构式通常画成碳原子间单键并在环内加一圆圈，如'),
 ('aria-label="View Figure 20.11">Figure 20.11', 'aria-label="查看图 20.11">图 20.11'),
])
R1('fs-idp49901792', [
 ('Plastic recycling is the process of recovering waste, scrap, or used plastics, and reprocessing the material into useful products.', '塑料回收是指回收废弃、边角或旧塑料，再将其加工成有用产品的过程。'),
 ('For example, polyethylene terephthalate (soft drink bottles) can be melted down and used for plastic furniture, in carpets, or for other applications.', '例如，聚对苯二甲酸乙二醇酯（软饮料瓶）可熔融后用于塑料家具、地毯或其他用途。'),
 ('Other plastics, like polyethylene (bags) and polypropylene (cups, plastic food containers), can be recycled or reprocessed to be used again.', '其他塑料如聚乙烯（袋子）和聚丙烯（杯子、塑料食品容器）也可回收再加工重复使用。'),
 ('Many areas of the country have recycling programs that focus on one or more of the commodity plastics that have been assigned a recycling code (see ', '许多地区设有回收计划，针对一种或多种标有回收代码的大宗塑料（见'),
 ('aria-label="View Figure 20.9">Figure 20.9', 'aria-label="查看图 20.9">图 20.9'),
 ('). These operations have been in effect since the 1970s and have made the production of some plastics among the most efficient industrial operations today.', '）。这些措施自 20 世纪 70 年代起实施，使某些塑料的生产成为当今效率最高的工业过程之一。'),
])
R1('fs-idp63319216', [
 ('The name of an alkene is derived from the name of the alkane with the same number of carbon atoms.', '烯烃名称由相同碳原子数的烷烃名称派生。'),
 ('The presence of the double bond is signified by replacing the suffix ', '双键的存在用后缀 '),
 (' with the suffix ', ' 取代 '),
 (' . The location of the double bond', ' 表示。双键位置'),
 (' is identified by naming the smaller of the numbers of the carbon atoms participating in the double bond:', '由构成双键的两个碳原子中较小的编号表示：'),
])
R1('fs-idp40078048', [
 ('The simplest member of the alkyne series is ethyne, ', '炔烃系列最简单的成员是乙炔 '),
 (', commonly called acetylene.', '，俗称 acetylene。'),
 ('The Lewis structure for ethyne, a linear molecule, is:', '乙炔为直线形分子，其路易斯结构为：'),
])
# 表头残留
zh['fs-idp53743808'] = zh['fs-idp53743808'].replace('Phase at STP', '标准状况下的相态').replace('aria-label="View Table 20.1"', 'aria-label="查看表 20.1"')
zh.pop('fs-idm40968368', None)
finish(S, '烃', zh)

# ===== 终检修正：逐块精确替换残留英文 =====
FIX6 = {
 'fs-idp73202432': [
  ('The compounds ', '化合物 '),
  (' are structural isomers', ' 是结构异构体'),
  ('compound 2–methylpropane has a ', '化合物 2-甲基丙烷具有'),
  ('branched chain', '支链'),
  ('n', '正'),
 ],
 'fs-idp9620576': [
  ('Substituents are branches or functional groups that replace hydrogen atoms on a chain.', '取代基是取代链上氢原子的支链或官能团。'),
  ('The position of a substituent or branch is identified by the number of the carbon atom it is bonded to in the chain.', '取代基或支链的位置由其所连碳原子的编号表示。'),
  ('We number the carbon atoms in the chain by counting from the end of the chain nearest the substituents.', '从最靠近取代基的一端开始给碳链编号。'),
  ('Multiple substituents are named individually and placed in alphabetical order at the front of the name.', '多个取代基分别命名，并按字母顺序列于名称之前。'),
 ],
 'fs-idp43562000': [
  ('The name of an ', '烷基'),
  ('alkyl group', '烷基'),
  (' is obtained by dropping the suffix ', '的名称由烷烃名去掉后缀 '),
  (' of the alkane name and adding ', ' 并加上 '),
  (' :', ' 得到：'),
 ],
 'fs-idp49961376': [
  ('Each of the six equivalent hydrogen atoms of the first type in propane and each of the nine equivalent hydrogen atoms of that type in 2-methylpropane (all shown in black) are bonded to a carbon atom that is bonded to only one other carbon atom.', '丙烷中第一类六个等价氢原子，以及 2-甲基丙烷中该类九个等价氢原子（均以黑色示出），均连在只与另一个碳原子相连的碳上。'),
  ('The two purple hydrogen atoms in propane are of a second type.', '丙烷中两个紫色氢原子属于第二类。'),
  ('They differ from the six hydrogen atoms of the first type in that they are bonded to a carbon atom bonded to two other carbon atoms.', '它们与第一类六个氢不同，连在与另外两个碳相连的碳上。'),
  ('The green hydrogen atom in 2-methylpropane differs from the other nine hydrogen atoms in that molecule and from the purple hydrogen atoms in propane.', '2-甲基丙烷中的绿色氢原子不同于该分子中其他九个氢，也不同于丙烷中的紫色氢。'),
  ('The green hydrogen atom in 2-methylpropane is bonded to a carbon atom bonded to three other carbon atoms.', '该绿色氢连在与另外三个碳相连的碳上。'),
 ],
 'fs-idp73379088': [
  ('Polymers (from Greek words ', '聚合物（源自希腊语 '),
  (' meaning “many” and ', ' 意为“多”，'),
  (' meaning “parts”) are large molecules made up of repeating units, referred to as ', ' 意为“部分”）是由称为'),
  ('monomers', '单体'),
  (') are large molecules made up of repeating units, referred to as ', ' 的重复单元构成的大分子。'),
 ],
 'fs-idp68051312': [
  ('These compounds contain ring structures and exhibit bonding that must be described using the resonance hybrid concept of valence bond theory or the delocalization concept of molecular orbital theory.', '这些化合物含环状结构，其成键须用价键理论的共振杂化概念或分子轨道理论的离域概念来描述。'),
  ('(To review these concepts, refer to the earlier chapters on chemical bonding).', '（复习这些概念可参见前面化学键章节。）'),
  ('The resonance structures for benzene, ', '苯 '),
  (' are:', ' 的共振结构为：'),
 ],
 'fs-idp51580832': [
  (' during an ', '。加成反应中，烯烃双键碳原子的杂化由 sp<sup>2</sup> 变为 sp<sup>3</sup>。'),
  ('For example, halogens add to the double bond in an alkene instead of replacing hydrogen, as occurs in an alkane:', '例如，卤素加成到烯烃双键上，而不像烷烃那样取代氢：'),
 ],
}
for bid, pairs in FIX6.items():
    z = zh[bid]
    for a,b in pairs:
        z = z.replace(a,b)
    zh[bid] = z
# 对严重跨标签块从原文重建
zh['fs-idp69454848'] = tr(by['fs-idp69454848'], [
 ('Some hydrocarbons can form more than one type of alkyl group when the hydrogen atoms that would be removed have different “environments” in the molecule.', '当可被取代的氢原子在分子中处于不同“环境”时，某些烃可形成一种以上的烷基。'),
 ('This diversity of possible alkyl groups can be identified in the following way: The four hydrogen atoms in a methane molecule are equivalent; they all have the same environment.', '可按如下方法识别烷基的多样性：甲烷分子中的四个氢原子是等价的，环境相同。'),
 ('They are equivalent because each is bonded to a carbon atom (the same carbon atom) that is bonded to three hydrogen atoms.', '它们等价，是因为每个氢都与同一个连有三个氢的碳原子相连。'),
 (' (It may be easier to see the equivalency in the ball and stick models in ', '（在 '),
 ('aria-label="View Figure 20.2">Figure 20.2', 'aria-label="查看图 20.2">图 20.2'),
 (' . Removal of any one of the four hydrogen atoms from methane forms a methyl group.', ' 的球棍模型中更容易看出这种等价性。从甲烷移去四个氢中任意一个都形成甲基。'),
 ('Likewise, the six hydrogen atoms in ethane are equivalent (', '同样，乙烷中的六个氢原子等价（'),
 (' and removing any one of these hydrogen atoms produces an ethyl group.', '），移去其中任意一个即形成乙基。'),
 ('Each of the six hydrogen atoms is bonded to a carbon atom that is bonded to two other hydrogen atoms and a carbon atom.', '这六个氢各自连在一个与另外两个氢和一个碳相连的碳原子上。'),
 ('However, in both propane and 2–methylpropane, there are hydrogen atoms in two different environments, distinguished by the adjacent atoms or groups of atoms:', '然而，丙烷和 2-甲基丙烷中都有处于两种不同环境的氢原子，可由相邻原子或原子团区分：'),
])
zh['fs-idp47842704'] = tr(by['fs-idp47842704'], [
 ('Carbon atoms are free to rotate around a single bond but not around a double bond; a double bond is rigid.', '碳原子可绕单键自由旋转，但不能绕双键旋转；双键是刚性的。'),
 ('This makes it possible to have two isomers of 2-butene, one with both methyl groups on the same side of the double bond and one with the methyl groups on opposite sides.', '因此 2-丁烯可有两种异构体：两个甲基位于双键同侧，或位于异侧。'),
 ('When structures of butene are drawn with ', '当丁烯结构按参与双键的 '),
 ('-hybridized carbon atoms participating in the double bond, the isomers are apparent.', ' 杂化碳原子周围 120° 键角绘制时，两种异构体便一目了然。'),
 ('The 2-butene isomer in which the two methyl groups are on the same side is called a ', '两个甲基位于同侧的 2-丁烯异构体称为'),
 ('-isomer; the one in which the two methyl groups are on opposite sides is called a ', '异构体；两个甲基位于异侧的称为'),
 ('-isomer (', '异构体（'),
 ('aria-label="View Figure 20.10">Figure 20.10', 'aria-label="查看图 20.10">图 20.10'),
 ('). The different geometries produce different physical properties, such as boiling point, that may make separation of the isomers possible:', '）。不同几何构型导致不同物理性质（如沸点），从而可能分离这些异构体：'),
])
zh['fs-idp51580832'] = tr(by['fs-idp51580832'], [
 ('Alkenes are much more reactive than alkanes because the ', '烯烃比烷烃活泼得多，因为 '),
 (' moiety is a reactive functional group.', ' 部分是一个活泼的官能团。'),
 ('A π bond, being a weaker bond, is disrupted much more easily than a σ bond.', 'π 键较弱，比 σ 键更容易被破坏。'),
 ('Thus, alkenes undergo a characteristic reaction in which the π bond is broken and replaced by two σ bonds.', '因此烯烃发生特征反应：π 键断裂并被两个 σ 键取代。'),
 ('This reaction is called an ', '该反应称为'),
 ('addition reaction', '加成反应'),
 ('. The hybridization of the carbon atoms in the double bond in an alkene changes from ', '。加成反应中，烯烃双键碳原子的杂化由 '),
 (' to ', ' 变为 '),
 (' during an addition reaction.', '。'),
 ('For example, halogens add to the double bond in an alkene instead of replacing hydrogen, as occurs in an alkane:', '例如，卤素加成到烯烃双键上，而不像烷烃那样取代氢：'),
])
zh['fs-idp63319216'] = tr(by['fs-idp63319216'], [
 ('The name of an alkene is derived from the name of the alkane with the same number of carbon atoms.', '烯烃名称由相同碳原子数的烷烃名称派生。'),
 ('The presence of the double bond is signified by replacing the suffix ', '双键的存在用后缀 '),
 (' with the suffix ', ' 取代 '),
 (' The location of the double bond', ' 表示。双键位置'),
 (' is identified by naming the smaller of the numbers of the carbon atoms participating in the double bond:', '由构成双键的两个碳原子中较小的编号表示：'),
])
zh['fs-idp68051312'] = tr(by['fs-idp68051312'], [
 ('Benzene, ', '苯 '),
 (', is the simplest member of a large family of hydrocarbons, called ', ' 是称为'),
 ('aromatic hydrocarbons', '芳香烃'),
 (' . These compounds contain ring structures and exhibit bonding that must be described using the resonance hybrid concept of valence bond theory or the delocalization concept of molecular orbital theory.', ' 的一大类烃中最简单的成员。这些化合物含环状结构，其成键须用价键理论的共振杂化概念或分子轨道理论的离域概念来描述。'),
 ('(To review these concepts, refer to the earlier chapters on chemical bonding).', '（复习这些概念可参见前面化学键章节。）'),
 ('The resonance structures for benzene, ', '苯 '),
 (' are:', ' 的共振结构为：'),
])
zh['fs-idp37633872'] = tr(by['fs-idp37633872'], [
 ('Organic compounds that contain one or more double or triple bonds between carbon atoms are described as unsaturated.', '碳原子之间含一个或多个双键或三键的有机化合物称为不饱和化合物。'),
 ('You have likely heard of unsaturated fats.', '你可能听说过不饱和脂肪。'),
 ('These are complex organic molecules with long chains of carbon atoms, which contain at least one double bond between carbon atoms.', '它们是具有长碳链的复杂有机分子，碳链中至少含一个碳—碳双键。'),
 ('Unsaturated hydrocarbon molecules that contain one or more double bonds are called ', '含一个或多个双键的不饱和烃分子称为'),
 ('alkenes', '烯烃'),
 ('. Carbon atoms linked by a double bond are bound together by two bonds, one σ bond and one π bond.', '。以双键相连的碳原子由两个键（一个 σ 键和一个 π 键）结合。'),
 ('Double and triple bonds give rise to a different geometry around the carbon atom that participates in them, leading to important differences in molecular shape and properties.', '双键和三键使参与成键的碳原子周围几何构型不同，从而导致分子形状和性质的重要差异。'),
 ('The differing geometries are responsible for the different properties of unsaturated versus saturated fats.', '这种几何差异也是饱和与不饱和脂肪性质不同的原因。'),
])
zh['fs-idp9620576'] = tr(by['fs-idp9620576'], [
 ('To name an alkane, first identify the longest chain of carbon atoms in its structure.', '命名烷烃时，先找出结构中最长的碳链。'),
 ('A two-carbon chain is called ethane; a three-carbon chain, propane; and a four-carbon chain, butane.', '两碳链称为乙烷，三碳链称为丙烷，四碳链称为丁烷。'),
 ('Longer chains are named as follows: pentane (five-carbon chain), hexane (6), heptane (7), octane (8), nonane (9), and decane (10).', '更长碳链依次命名为：戊烷（五碳）、己烷（6）、庚烷（7）、辛烷（8）、壬烷（9）和癸烷（10）。'),
 ('These prefixes can be seen in the names of the alkanes described in ', '这些词根可见于'),
 ('aria-label="View Table 20.1">Table 20.1', 'aria-label="查看表 20.1">表 20.1'),
 ('. Add prefixes to the name of the longest chain to indicate the positions and names of ', '。在最长链名称前加前缀，以标明'),
 ('substituents', '取代基'),
 ('. Substituents are branches or functional groups that replace hydrogen atoms on a chain.', '的位置和名称。取代基是取代链上氢原子的支链或官能团。'),
 ('The position of a substituent or branch is identified by the number of the carbon atom it is bonded to in the chain.', '取代基或支链的位置由其所连碳原子的编号表示。'),
 ('We number the carbon atoms in the chain by counting from the end of the chain nearest the substituents.', '从最靠近取代基的一端开始给碳链编号。'),
 ('Multiple substituents are named individually and placed in alphabetical order at the front of the name.', '多个取代基分别命名，并按字母顺序列于名称之前。'),
])
zh['fs-idp43562000'] = tr(by['fs-idp43562000'], [
 ('We call a substituent that contains one less hydrogen than the corresponding alkane an ', '比相应烷烃少一个氢原子的取代基称为'),
 ('alkyl group', '烷基'),
 ('. The name of an alkyl group is obtained by dropping the suffix ', '。烷基名称由烷烃名去掉后缀 '),
 (' of the alkane name and adding ', ' 并加上 '),
 (' :', ' 得到：'),
])
zh['fs-idp73202432'] = tr(by['fs-idp73202432'], [
 ('The compounds ', '化合物 '),
 (' are structural isomers', ' 是结构异构体'),
 (' (the term constitutional isomers is also commonly used).', '（也常称构造异构体）。'),
 ('Constitutional isomers have the same molecular formula but different spatial arrangements of the atoms in their molecules.', '构造异构体分子式相同，但分子中原子的空间连接方式不同。'),
 ('The ', ''),
 (' molecule contains an ', ' 分子含有一条'),
 ('unbranched chain', '无支链直链'),
 (', meaning that no carbon atom is bonded to more than two other carbon atoms.', '，即没有任何碳原子与两个以上其他碳原子成键。'),
 ('We use the term ', '用术语'),
 ('normal', '正'),
 (', or the prefix ', '或前缀 '),
 (', to refer to a chain of carbon atoms without branching.', ' 表示无支链的碳链。'),
 ('The compound 2–methylpropane has a ', '化合物 2-甲基丙烷具有'),
 ('branched chain', '支链'),
 (' (the carbon atom in the center of the Lewis structure is bonded to three other carbon atoms)', '（路易斯结构中央的碳原子与另外三个碳原子成键）'),
])
zh['fs-idp73379088'] = tr(by['fs-idp73379088'], [
 ('Polymers (from Greek words ', '聚合物（源自希腊语 '),
 (' meaning “many” and ', ' 意为“多”，'),
 (' meaning “parts”) are large molecules made up of repeating units, referred to as ', ' 意为“部分”）是由称为'),
 ('monomers', '单体'),
 ('). Polymers can be natural', ' 的重复单元构成的大分子。聚合物可以是天然的'),
 ('Polymers can be natural', '聚合物可以是天然的'),
])
finish(S, '烃', zh)

# 最终全量重建：直接用 tr 对原文逐块处理，彻底消除残留
FINAL6 = {}
def F6(bid, pairs):
    FINAL6[bid] = tr(by[bid], pairs)

F6('fs-idp73202432', [
 ('The compounds ', '化合物 '),
 (' are structural isomers', ' 是结构异构体'),
 (' (the term constitutional isomers is also commonly used).', '（也常称构造异构体）。'),
 ('Constitutional isomers have the same molecular formula but different spatial arrangements of the atoms in their molecules.', '构造异构体分子式相同，但分子中原子的空间连接方式不同。'),
 ('The ', ''),
 (' molecule contains an ', ' 分子含有一条'),
 ('unbranched chain', '无支链直链'),
 (', meaning that no carbon atom is bonded to more than two other carbon atoms.', '，即没有任何碳原子与两个以上其他碳原子成键。'),
 ('We use the term ', '用术语'),
 ('normal', '正'),
 (', or the prefix ', '或前缀 '),
 (', to refer to a chain of carbon atoms without branching.', ' 表示无支链的碳链。'),
 ('The compound 2–methylpropane has a ', '化合物 2-甲基丙烷具有'),
 ('branched chain', '支链'),
 (' (the carbon atom in the center of the Lewis structure is bonded to three other carbon atoms)', '（路易斯结构中央的碳原子与另外三个碳原子成键）'),
])
F6('fs-idp9620576', [
 ('To name an alkane, first identify the longest chain of carbon atoms in its structure.', '命名烷烃时，先找出结构中最长的碳链。'),
 ('A two-carbon chain is called ethane; a three-carbon chain, propane; and a four-carbon chain, butane.', '两碳链称为乙烷，三碳链称为丙烷，四碳链称为丁烷。'),
 ('Longer chains are named as follows: pentane (five-carbon chain), hexane (6), heptane (7), octane (8), nonane (9), and decane (10).', '更长碳链依次命名为：戊烷（五碳）、己烷（6）、庚烷（7）、辛烷（8）、壬烷（9）和癸烷（10）。'),
 ('These prefixes can be seen in the names of the alkanes described in ', '这些词根可见于'),
 ('aria-label="View Table 20.1">Table 20.1', 'aria-label="查看表 20.1">表 20.1'),
 ('. Add prefixes to the name of the longest chain to indicate the positions and names of ', '。在最长链名称前加前缀，以标明'),
 ('substituents', '取代基'),
 ('. Substituents are branches or functional groups that replace hydrogen atoms on a chain.', '的位置和名称。取代基是取代链上氢原子的支链或官能团。'),
 ('The position of a substituent or branch is identified by the number of the carbon atom it is bonded to in the chain.', '取代基或支链的位置由其所连碳原子的编号表示。'),
 ('We number the carbon atoms in the chain by counting from the end of the chain nearest the substituents.', '从最靠近取代基的一端开始给碳链编号。'),
 ('Multiple substituents are named individually and placed in alphabetical order at the front of the name.', '多个取代基分别命名，并按字母顺序列于名称之前。'),
])
F6('fs-idp43562000', [
 ('We call a substituent that contains one less hydrogen than the corresponding alkane an ', '比相应烷烃少一个氢原子的取代基称为'),
 ('alkyl group', '烷基'),
 ('. The name of an alkyl group is obtained by dropping the suffix ', '。烷基名称由烷烃名去掉后缀 '),
 (' of the alkane name and adding ', ' 并加上 '),
 (' :', ' 得到：'),
])
F6('fs-idp69454848', [
 ('Some hydrocarbons can form more than one type of alkyl group when the hydrogen atoms that would be removed have different “environments” in the molecule.', '当可被取代的氢原子在分子中处于不同“环境”时，某些烃可形成一种以上的烷基。'),
 ('This diversity of possible alkyl groups can be identified in the following way: The four hydrogen atoms in a methane molecule are equivalent; they all have the same environment.', '可按如下方法识别烷基的多样性：甲烷分子中的四个氢原子是等价的，环境相同。'),
 ('They are equivalent because each is bonded to a carbon atom (the same carbon atom) that is bonded to three hydrogen atoms.', '它们等价，是因为每个氢都与同一个连有三个氢的碳原子相连。'),
 (' (It may be easier to see the equivalency in the ball and stick models in ', '（在 '),
 ('aria-label="View Figure 20.2">Figure 20.2', 'aria-label="查看图 20.2">图 20.2'),
 (' . Removal', ' 的球棍模型中更容易看出这种等价性。从甲烷移去'),
 (' of any one of the four hydrogen atoms from methane forms a methyl group.', '四个氢中任意一个都形成甲基。'),
 ('Likewise, the six hydrogen atoms in ethane are equivalent (', '同样，乙烷中的六个氢原子等价（'),
 (' and removing any one of these hydrogen atoms produces an ethyl group.', '），移去其中任意一个即形成乙基。'),
 ('Each of the six hydrogen atoms is bonded to a carbon atom that is bonded to two other hydrogen atoms and a carbon atom.', '这六个氢各自连在一个与另外两个氢和一个碳相连的碳原子上。'),
 ('However, in both propane and 2–methylpropane, there are hydrogen atoms in two different environments, distinguished by the adjacent atoms or groups of atoms:', '然而，丙烷和 2-甲基丙烷中都有处于两种不同环境的氢原子，可由相邻原子或原子团区分：'),
])
F6('fs-idp49961376', [
 ('Each of the six equivalent hydrogen atoms of the first type in propane and each of the nine equivalent hydrogen atoms of that type in 2-methylpropane (all shown in black) are bonded to a carbon atom that is bonded to only one other carbon atom.', '丙烷中第一类六个等价氢原子，以及 2-甲基丙烷中该类九个等价氢原子（均以黑色示出），均连在只与另一个碳原子相连的碳上。'),
 ('The two purple hydrogen atoms in propane are of a second type.', '丙烷中两个紫色氢原子属于第二类。'),
 ('They differ from the six hydrogen atoms of the first type in that they are bonded to a carbon atom bonded to two other carbon atoms.', '它们与第一类六个氢不同，连在与另外两个碳相连的碳上。'),
 ('The green hydrogen atom in 2-methylpropane differs from the other nine hydrogen atoms in that molecule and from the purple hydrogen atoms in propane.', '2-甲基丙烷中的绿色氢原子不同于该分子中其他九个氢，也不同于丙烷中的紫色氢。'),
 ('The green hydrogen atom in 2-methylpropane is bonded to a carbon atom bonded to three other carbon atoms.', '该绿色氢连在与另外三个碳相连的碳上。'),
 ('Two different alkyl groups can be formed from each of these molecules, depending on which hydrogen atom is removed.', '根据被移去氢原子的不同，这些分子各自可形成两种烷基。'),
 ('The names and structures of these and several other alkyl groups are listed in ', '这些及其他若干烷基的名称与结构列于'),
 ('aria-label="View Figure 20.5">Figure 20.5', 'aria-label="查看图 20.5">图 20.5'),
])
F6('fs-idp73379088', [
 ('Polymers (from Greek words ', '聚合物（源自希腊语 '),
 (' meaning “many” and ', ' 意为“多”，'),
 (' meaning “parts”) are large molecules made up of repeating units, referred to as ', ' 意为“部分”）是由称为'),
 ('monomers', '单体'),
 ('). Polymers can be natural (starch is a polymer of sugar residues and proteins are polymers of amino acids) or synthetic [like polyethylene, polyvinyl chloride (PVC), and polystyrene].', ' 的重复单元构成的大分子。聚合物可以是天然的（淀粉是糖残基的聚合物，蛋白质是氨基酸的聚合物），也可以是合成的（如聚乙烯、聚氯乙烯 PVC 和聚苯乙烯）。'),
 ('The variety of structures of polymers translates into a broad range of properties and uses that make them integral parts of our everyday lives.', '聚合物结构的多样性带来广泛的性能与用途，使其成为日常生活中不可或缺的一部分。'),
 ('Adding functional groups to the structure of a polymer can result in significantly different properties (see the discussion about Kevlar later in this chapter).', '在聚合物结构中引入官能团可显著改变其性能（见本章后文关于凯夫拉的讨论）。'),
])
F6('fs-idp47842704', [
 ('Carbon atoms are free to rotate around a single bond but not around a double bond; a double bond is rigid.', '碳原子可绕单键自由旋转，但不能绕双键旋转；双键是刚性的。'),
 ('This makes it possible to have two isomers of 2-butene, one with both methyl groups on the same side of the double bond and one with the methyl groups on opposite sides.', '因此 2-丁烯可有两种异构体：两个甲基位于双键同侧，或位于异侧。'),
 ('When structures of butene are drawn with ', '当丁烯结构按参与双键的 '),
 ('-hybridized carbon atoms participating in the double bond, the isomers are apparent.', ' 杂化碳原子周围 120° 键角绘制时，两种异构体便一目了然。'),
 ('The 2-butene isomer in which the two methyl groups are on the same side is called a ', '两个甲基位于同侧的 2-丁烯异构体称为'),
 ('-isomer; the one in which the two methyl groups are on opposite sides is called a ', '异构体；两个甲基位于异侧的称为'),
 ('-isomer (', '异构体（'),
 ('aria-label="View Figure 20.10">Figure 20.10', 'aria-label="查看图 20.10">图 20.10'),
 ('). The different geometries produce different physical properties, such as boiling point, that may make separation of the isomers possible:', '）。不同几何构型导致不同物理性质（如沸点），从而可能分离这些异构体：'),
])
F6('fs-idp51580832', [
 ('Alkenes are much more reactive than alkanes because the ', '烯烃比烷烃活泼得多，因为 '),
 (' moiety is a reactive functional group.', ' 部分是一个活泼的官能团。'),
 ('A π bond, being a weaker bond, is disrupted much more easily than a σ bond.', 'π 键较弱，比 σ 键更容易被破坏。'),
 ('Thus, alkenes undergo a characteristic reaction in which the π bond is broken and replaced by two σ bonds.', '因此烯烃发生特征反应：π 键断裂并被两个 σ 键取代。'),
 ('This reaction is called an ', '该反应称为'),
 ('addition reaction', '加成反应'),
 ('. The hybridization of the carbon atoms in the double bond in an alkene changes from ', '。加成反应中，烯烃双键碳原子的杂化由 '),
 (' to ', ' 变为 '),
 (' during an addition reaction.', '。'),
 ('For example, halogens add to the double bond in an alkene instead of replacing hydrogen, as occurs in an alkane:', '例如，卤素加成到烯烃双键上，而不像烷烃那样取代氢：'),
])
F6('fs-idp68051312', [
 ('Benzene, ', '苯 '),
 (', is the simplest member of a large family of hydrocarbons, called ', ' 是称为'),
 ('aromatic hydrocarbons', '芳香烃'),
 (' . These compounds contain ring structures and exhibit bonding that must be described using the resonance hybrid concept of valence bond theory or the delocalization concept of molecular orbital theory.', ' 的一大类烃中最简单的成员。这些化合物含环状结构，其成键须用价键理论的共振杂化概念或分子轨道理论的离域概念来描述。'),
 ('(To review these concepts, refer to the earlier chapters on chemical bonding).', '（复习这些概念可参见前面化学键章节。）'),
 ('The resonance structures for benzene, ', '苯 '),
 (' are:', ' 的共振结构为：'),
])
F6('fs-idp66127008', [
 ('In a ', '在'),
 ('substitution reaction', '取代反应'),
 (', another typical reaction of alkanes, one or more of the alkane’s hydrogen atoms is replaced with a different atom or group of atoms.', '（烷烃的另一类典型反应）中，烷烃的一个或多个氢原子被其他原子或原子团取代。'),
 ('No carbon-carbon bonds are broken in these reactions, and the hybridization of the carbon atoms does not change.', '这类反应中不破坏碳—碳键，碳原子的杂化状态也不改变。'),
 ('For example, the reaction between ethane and molecular chlorine depicted here is a ', '例如，图示乙烷与氯气分子的反应即为'),
 (' reaction:', '反应：'),
])
zh.update(FINAL6)
finish(S, '烃', zh)
