# -*- coding: utf-8 -*-
"""B053: 19.2 过渡金属的配位化学"""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from b053_helpers import tr, tr_fig, common_section, finish

S = '19-2-coordination-chemistry-of-transition-metals'
D = json.load(open(f'data/books/chemistry-2e/pages/{S}.json'))
BY = {b['id']: b['en'] for b in D['blocks']}
OBJ = [
 '列出配位化合物的定义性特征',
 '描述含单齿与多齿配体的配合物结构',
 '运用标准命名规则命名配位化合物',
 '解释并举例说明几何异构与旋光异构',
 '识别配位化合物在自然界与技术中的若干存在形式',
]
zh = common_section(S, '19.2', '过渡金属的配位化学', OBJ)
zh['page_21374116-b20b-4092-8a9d-0a89dfc7920e_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_21374116-b20b-4092-8a9d-0a89dfc7920e_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">19.2</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">过渡金属的配位化学</span></h2>'

HEADS = {
 'blk-00001': ('配合物的命名', 'h3'),
 'blk-00003': ('配位数与氧化态', 'h4'),
 'blk-00005': ('解答', 'h4'),
 'blk-00007': ('检验你的学习', 'h4'),
 'blk-00009': ('配合物的结构', 'h3'),
 'blk-00011': ('配合物的异构现象', 'h3'),
 'blk-00013': ('几何异构体', 'h4'),
 'blk-00015': ('解答', 'h4'),
 'blk-00017': ('检验你的学习', 'h4'),
 'blk-00019': ('自然界与技术中的配位配合物', 'h3'),
 'blk-00021': ('过渡金属催化剂', 'h4'),
 'blk-00023': ('Deanna D’Alessandro', 'h4'),
 'blk-00025': ('螯合疗法', 'h4'),
 'blk-00027': ('解答', 'h4'),
 'blk-00029': ('检验你的学习', 'h4'),
 'blk-00031': ('脚注', 'h3'),
}
for bid,(t,tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{t}</{tag}>'

def put(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs,str) else pairs
def fig(bid, cap):
    zh[bid] = tr_fig(BY[bid], cap)

put('fs-idp120146608', [
 ('The hemoglobin in your blood, the chlorophyll in green plants, vitamin B-12, and the catalyst used in the manufacture of polyethylene all contain coordination compounds.', '血液中的血红蛋白、绿色植物的叶绿素、维生素 B-12 以及聚乙烯生产所用催化剂，都含有配位化合物。'),
 ('Ions of the metals, especially the transition metals, are likely to form complexes.', '金属离子（尤其是过渡金属离子）易形成配合物。'),
 ('Many of these compounds are highly colored (', '其中许多化合物颜色鲜艳（'),
 ('Figure 19.12', '图 19.12'),
 ('). In the remainder of this chapter, we will consider the structure and bonding of these remarkable compounds.', '）。本章余下部分将讨论这些重要化合物的结构与成键。'),
 ('View Figure 19.12', '查看图 19.12'),
])
put('fs-idp92015616', [
 ('Remember that in most main group element compounds, the valence electrons of the isolated atoms combine to form chemical bonds that satisfy the octet rule.', '请记住，在大多数主族元素化合物中，孤立原子的价电子结合形成满足八隅律的化学键。'),
 ('For instance, the four valence electrons of carbon overlap with electrons from four hydrogen atoms to form CH', '例如，碳的四个价电子与四个氢原子的电子重叠形成 CH'),
 ('The one valence electron leaves sodium and adds to the seven valence electrons of chlorine to form the ionic formula unit NaCl (', '钠的一个价电子转移给氯的七个价电子，形成离子式单元 NaCl（'),
 ('Figure 19.13', '图 19.13'),
 ('Transition metals do not normally bond in this fashion.', '过渡金属通常不以这种方式成键。'),
 ('They primarily form coordinate covalent bonds, a form of the Lewis acid-base interaction in which both of the electrons in the bond are contributed by a donor (Lewis base) to an electron acceptor (Lewis acid).', '它们主要形成配位共价键，这是一种路易斯酸碱相互作用，键中的两个电子均由给体（路易斯碱）提供给予受体（路易斯酸）。'),
 ('The Lewis acid in coordination complexes, often called a central metal ion (or atom), is often a transition metal or inner transition metal, although main group elements can also form coordination compounds', '配位配合物中的路易斯酸常称为中心金属离子（或原子），通常是过渡金属或内过渡金属，不过主族元素也能形成配位化合物'),
 ('. The Lewis base donors, called ', '。作为路易斯碱的给体称为'),
 ('ligands', '配体'),
 (', can be a wide variety of chemicals—atoms, molecules, or ions. The only requirement is that they have one or more electron pairs, which can be donated to the ', '，可以是种类繁多的原子、分子或离子。唯一要求是它们具有一对或多对可给予中心金属的电子。最常见的是一个 '),
 ('donor atom', '给体原子'),
 (' with a lone pair of electrons that can form a coordinate bond to the metal.', '，带有孤对电子，可与金属形成配位键。'),
 ('View Figure 19.13', '查看图 19.13'),
])
put('fs-idp151225552', [
 ('The coordination sphere consists of the central metal ion or atom plus its attached ligands.', '配位层由中心金属离子或原子及其相连的配体组成。'),
 ('Brackets in a formula enclose the coordination sphere; species outside the brackets are not part of the coordination sphere.', '化学式中的方括号括出配位层；括号外的物种不属于配位层。'),
 ('The coordination number of the central metal ion or atom is the number of donor atoms bonded to it.', '中心金属离子或原子的配位数是与它成键的给体原子数目。'),
 ('The coordination number for the silver ion in ', '在 '),
 (' is two (', ' 中银离子的配位数为 2（'),
 ('Figure 19.14', '图 19.14'),
 ('For the copper(II) ion in ', '对于 '),
 (' the coordination number is four, whereas for the cobalt(II) ion in ', ' 中的铜(II)离子，配位数为 4；而 '),
 (' the coordination number is six.', ' 中的钴(II)离子配位数为 6。'),
 ('Each of these ligands is ', '这些配体都是'),
 ('monodentate', '单齿配体'),
 (', from the Greek for “one toothed,” meaning that they connect with the central metal through only one atom. In this case, the number of ligands and the coordination number are equal.', '，源自希腊语“单齿”，意为只通过一个原子与中心金属相连。此时配体数目与配位数相等。'),
 ('View Figure 19.14', '查看图 19.14'),
])
put('fs-idp37282080', [
 ('Many other ligands coordinate to the metal in more complex fashions.', '许多其他配体以更复杂的方式与金属配位。'),
 ('Bidentate ligands are those in which two atoms coordinate to the metal center.', '双齿配体是指有两个原子与金属中心配位的配体。'),
 ('For example, ethylenediamine (en, H', '例如，乙二胺（en，H'),
 (') contains two nitrogen atoms, each of which has a lone pair and can serve as a Lewis base (', '）含两个氮原子，各有一对孤对电子，可作为路易斯碱（'),
 ('Figure 19.15', '图 19.15'),
 ('Both of the atoms can coordinate to a single metal center.', '两个原子均可与同一个金属中心配位。'),
 ('In the complex ', '在配合物 '),
 (' there are three bidentate en ligands, and the coordination number of the cobalt(III) ion is six.', ' 中有三个双齿 en 配体，钴(III)离子的配位数为 6。'),
 ('The most common coordination numbers are two, four, and six, but examples of all coordination numbers from 1 to 15 are known.', '最常见的配位数为 2、4、6，但已知从 1 到 15 的所有配位数都有实例。'),
 ('View Figure 19.15', '查看图 19.15'),
])
put('fs-idp32736688', [
 ('Any ligand that bonds to a central metal ion by more than one donor atom is a ', '通过多个给体原子与中心金属离子成键的配体称为'),
 ('polydentate ligand', '多齿配体'),
 (' (or “many teeth”) because it can bite into the metal center with more than one bond.', '（或“多齿”），因为它能以多个键“咬住”金属中心。'),
 ('The term ', '术语'),
 ('chelate', '螯合物'),
 (' (pronounced “KEY-late”) from the Greek for “claw” is also used to describe this type of interaction.', '（源自希腊语“爪”）也用于描述这类相互作用。'),
 ('Many polydentate ligands are ', '许多多齿配体是'),
 ('chelating ligands', '螯合配体'),
 (', and a complex consisting of one or more of these ligands and a central metal is a ', '，由一个或多个此类配体与中心金属组成的配合物称为'),
 ('. A chelating ligand is also known as a chelating agent.', '。螯合配体也称螯合剂。'),
 ('A chelating ligand holds the metal ion rather like a crab’s claw would hold a marble.', '螯合配体夹持金属离子，颇像蟹钳夹住弹珠。'),
 ('Figure 19.15 showed one example of a chelate.', '图 19.15 给出了一个螯合物的例子。'),
 ('The heme complex in hemoglobin is another important example (', '血红蛋白中的血红素配合物是另一个重要例子（'),
 ('Figure 19.16', '图 19.16'),
 ('). It contains a polydentate ligand with four donor atoms that coordinate to iron.', '），它含有一个具有四个给体原子的多齿配体，与铁配位。'),
 ('View Figure 19.16', '查看图 19.16'),
])
put('fs-idp106041024', [
 ('Polydentate ligands are sometimes identified with prefixes that indicate the number of donor atoms in the ligand.', '多齿配体有时用表示给体原子数目的前缀来命名。'),
 ('As we have seen, ligands with one donor atom, such as NH', '如前所述，只有一个给体原子的配体（如 NH'),
 (', are monodentate ligands.', '）是单齿配体。'),
 ('Ligands with two donor groups are bidentate ligands.', '有两个给体基团的配体是双齿配体。'),
 ('Ethylenediamine, H', '乙二胺 H'),
 (' (', ' 和甘氨酸的阴离子 '),
 (' are examples of bidentate ligands.', ' 都是双齿配体的例子。'),
 ('Tridentate ligands, tetradentate ligands, pentadentate ligands, and hexadentate ligands contain three, four, five, and six donor atoms, respectively.', '三齿、四齿、五齿和六齿配体分别含有 3、4、5 和 6 个给体原子。'),
 ('The ligand in heme (', '血红素中的配体（'),
 ('Figure 19.16', '图 19.16'),
 (') is a tetradentate ligand.', '）是四齿配体。'),
 ('View Figure 19.16', '查看图 19.16'),
])
put('fs-idp51192128', '配合物的命名体系仿照瑞士化学家、诺贝尔奖得主阿尔弗雷德·维尔纳（Alfred Werner）提出的方案；他一百多年前的杰出工作为更清晰地理解这类化合物奠定了基础。命名配合物采用以下五条规则：')

# 命名规则长列表：整块精确替换
z = BY['fs-idp7606384']
for a,b in [
 ('If a coordination compound is ionic, name the cation first and the anion second, in accordance with the usual nomenclature.', '若配位化合物为离子型，按通常命名法先命名阳离子，再命名阴离子。'),
 ('Name the ligands first, followed by the central metal. Name the ligands alphabetically.', '先命名配体，再命名中心金属；配体按字母顺序排列。'),
 ('Negative ligands (anions) have names formed by adding -', '负配体（阴离子）的名称由基团词根加后缀 -'),
 ('<em data-effect="italics">o</em> to the stem name of the group.', '<em data-effect="italics">o</em> 构成。'),
 ('For examples, see ', '示例见'),
 ('aria-label="View Table 19.1">Table 19.1', 'aria-label="查看表 19.1">表 19.1'),
 ('For most neutral ligands, the name of the molecule is used.', '大多数中性配体直接使用分子名称。'),
 ('The four common exceptions are ', '四个常见例外是'),
 ('<em data-effect="italics">aqua</em>', '<em data-effect="italics">aqua</em>（水合）'),
 ('<em data-effect="italics">ammine</em>', '<em data-effect="italics">ammine</em>（氨合）'),
 ('<em data-effect="italics">carbonyl</em>', '<em data-effect="italics">carbonyl</em>（羰基）'),
 ('<em data-effect="italics">nitrosyl</em>', '<em data-effect="italics">nitrosyl</em>（亚硝酰）'),
 ('For example, name [Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>4</sub>] as diamminetetrachloroplatinum(IV).', '例如，[Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>4</sub>] 命名为二氨四氯合铂(IV)。'),
 ('Examples of Anionic Ligands', '阴离子配体示例'),
 ('<th data-align="left" scope="col">Anionic Ligand</th>', '<th data-align="left" scope="col">阴离子配体</th>'),
 ('<th data-align="left" scope="col">Name</th>', '<th data-align="left" scope="col">名称</th>'),
 ('<td data-align="left">fluoro</td>', '<td data-align="left">氟合</td>'),
 ('<td data-align="left">chloro</td>', '<td data-align="left">氯合</td>'),
 ('<td data-align="left">bromo</td>', '<td data-align="left">溴合</td>'),
 ('<td data-align="left">iodo</td>', '<td data-align="left">碘合</td>'),
 ('<td data-align="left">cyano</td>', '<td data-align="left">氰合</td>'),
 ('<td data-align="left">nitrato</td>', '<td data-align="left">硝酸根合</td>'),
 ('<td data-align="left">hydroxo</td>', '<td data-align="left">氢氧根合</td>'),
 ('<td data-align="left">oxo</td>', '<td data-align="left">氧合</td>'),
 ('<td data-align="left">oxalato</td>', '<td data-align="left">草酸根合</td>'),
 ('<td data-align="left">carbonato</td>', '<td data-align="left">碳酸根合</td>'),
 ('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>'),
 ('If more than one ligand of a given type is present, the number is indicated by the prefixes ', '若存在多个同类配体，则用前缀 '),
 ('<em data-effect="italics">di</em>- (for two)', '<em data-effect="italics">di</em>-（二）'),
 ('<em data-effect="italics">tri</em>- (for three)', '<em data-effect="italics">tri</em>-（三）'),
 ('<em data-effect="italics">tetra</em>- (for four)', '<em data-effect="italics">tetra</em>-（四）'),
 ('<em data-effect="italics">penta</em>- (for five)', '<em data-effect="italics">penta</em>-（五）'),
 ('<em data-effect="italics">hexa</em>- (for six)', '<em data-effect="italics">hexa</em>-（六）'),
 ('Sometimes, the prefixes ', '当配体名称本身已含 '),
 ('<em data-effect="italics">bis</em>- (for two)', '<em data-effect="italics">bis</em>-（二）'),
 ('<em data-effect="italics">tris</em>- (for three)', '<em data-effect="italics">tris</em>-（三）'),
 ('<em data-effect="italics">tetrakis</em>- (for four)', '<em data-effect="italics">tetrakis</em>-（四）'),
 (' are used when the name of the ligand already includes ', '、'),
 ('<em data-effect="italics">di</em>-, <em data-effect="italics">tri</em>-, or <em data-effect="italics">tetra</em>-, or when the ligand name begins with a vowel.', '<em data-effect="italics">di</em>-、<em data-effect="italics">tri</em>- 或 <em data-effect="italics">tetra</em>-，或配体名称以元音开头时，使用这些前缀。'),
 ('For example, the ion bis(bipyridyl)osmium(II) uses bis- to signify that there are two ligands attached to Os, and each bipyridyl ligand contains two pyridine groups (C<sub>5</sub>H<sub>4</sub>N).', '例如，离子 bis(联吡啶)合锇(II) 用 bis- 表示有两个配体连于 Os，而每个联吡啶配体含两个吡啶基团（C<sub>5</sub>H<sub>4</sub>N）。'),
]:
    assert a in z, a[:70]
    z = z.replace(a,b)
zh['fs-idp7606384'] = z

put('fs-idp261455600', [
 ('When the complex is either a cation or a neutral molecule, the name of the central metal atom is spelled exactly like the name of the element and is followed by a Roman numeral in parentheses to indicate its oxidation state (', '当配合物为阳离子或中性分子时，中心金属原子的名称与元素名称拼写完全相同，其后加括号内的罗马数字表示氧化态（'),
 ('Table 19.2', '表 19.2'),
 (' and ', '和'),
 ('Table 19.3', '表 19.3'),
 ('When the complex is an anion, the suffix -ate is added to the stem of the name of the metal, followed by the Roman numeral designation of its oxidation state (', '当配合物为阴离子时，在金属名称词根后加后缀 -ate，再跟表示氧化态的罗马数字（'),
 ('Table 19.4', '表 19.4'),
 ('Sometimes, the Latin name of the metal is used when the English name is clumsy.', '有时英文名称不便使用，便采用金属的拉丁名称。'),
 ('For example, ferrate is used instead of ironate , plumbate instead leadate , and stannate instead of tinate .', '例如用 ferrate 代替 ironate、plumbate 代替 leadate、stannate 代替 tinate。'),
 ('The oxidation state of the metal is determined based on the charges of each ligand and the overall charge of the coordination compound.', '金属的氧化态由各配体的电荷及配位化合物的总电荷确定。'),
 ('For example, in [Cr(H', '例如，在 [Cr(H'),
 (']Br, the coordination sphere (in brackets) has a charge of 1+ to balance the bromide ion.', ']Br 中，配位层（方括号内）带 1+ 电荷，以平衡溴离子。'),
 ('The water ligands are neutral, and the chloride ligands are anionic with a charge of 1− each.', '水配体为中性，氯配体为阴离子，各带 1− 电荷。'),
 ('To determine the oxidation state of the metal, we set the overall charge equal to the sum of the ligands and the metal: +1 = −2 + x , so the oxidation state ( x ) is equal to 3+.', '令总电荷等于配体电荷与金属电荷之和即可求金属氧化态：+1 = −2 + x，故氧化态 x = 3+。'),
])

# 命名表示例表
def name_table(bid, pairs):
    z = BY[bid]
    for a,b in pairs:
        assert a in z, (bid,a)
        z = z.replace(a,b)
    zh[bid] = z
name_table('fs-idp99540896', [
 ('hexaamminecobalt(III) chloride', '六氨合钴(III)氯化物'),
 ('tetraamminedichloroplatinum(IV) ion', '四氨二氯合铂(IV)离子'),
 ('diamminesilver(I) ion', '二氨合银(I)离子'),
 ('tetraaquadichlorochromium(III) chloride', '四水二氯合铬(III)氯化物'),
 ('tris(ethylenediamine)cobalt(III) sulfate', '三(乙二胺)合钴(III)硫酸盐'),
])
name_table('fs-idp97436016', [
 ('diamminetetrachloroplatinum(IV)', '二氨四氯合铂(IV)'),
 ('dichlorobis(ethylenediamine)nickel(II)', '二氯二(乙二胺)合镍(II)'),
])
name_table('fs-idp240256816', [
 ('hexachloroplatinate(IV) ion', '六氯合铂(IV)酸根离子'),
 ('sodium hexachlorostannate(IV)', '六氯合锡(IV)酸钠'),
])

put('fs-idp67156976', '(b) K<sub>3</sub>[Fe(C<sub>2</sub>O<sub>4</sub>)<sub>3</sub>]')
put('fs-idp76361984', '(c) [Co(NH<sub>3</sub>)<sub>5</sub>Cl]Cl<sub>2</sub>')
put('fs-idp38320320', [
 ('For transition metal complexes, the coordination number determines the geometry around the central metal ion.', '对过渡金属配合物而言，配位数决定中心金属离子周围的几何构型。'),
 ('The most common structures of the complexes in coordination compounds are square planar, tetrahedral, and octahedral, corresponding to coordination numbers of four, four, and six, respectively.', '配位化合物中最常见的配合物构型为平面正方形、四面体和八面体，分别对应配位数 4、4 和 6。'),
 ('Coordination numbers greater than six are less common and yield a variety of structures (see ', '配位数大于 6 较少见，可形成多种结构（见'),
 ('Figure 19.18', '图 19.18'),
 (' and ', '和'),
 ('Table 19.5', '表 19.5'),
 ('View Figure 19.18', '查看图 19.18'),
 ('View Table 19.5', '查看表 19.5'),
])
name_table('fs-idp162520608', [
 ('<th data-align="left" scope="col">Coordination Number</th>', '<th data-align="left" scope="col">配位数</th>'),
 ('<th data-align="left" scope="col">Molecular Geometry</th>', '<th data-align="left" scope="col">分子几何构型</th>'),
 ('<th data-align="left" scope="col">Example</th>', '<th data-align="left" scope="col">实例</th>'),
 ('<td data-align="left">linear</td>', '<td data-align="left">直线形</td>'),
 ('<td data-align="left">trigonal planar</td>', '<td data-align="left">平面三角形</td>'),
 ('<td data-align="left">tetrahedral(<em data-effect="italics">d</em><sup>0</sup> or <em data-effect="italics">d</em><sup>10</sup>), low oxidation states for M</td>', '<td data-align="left">四面体（<em data-effect="italics">d</em><sup>0</sup> 或 <em data-effect="italics">d</em><sup>10</sup>），M 为低氧化态</td>'),
 ('<td data-align="left">square planar (<em data-effect="italics">d</em><sup>8</sup>)</td>', '<td data-align="left">平面正方形（<em data-effect="italics">d</em><sup>8</sup>）</td>'),
 ('<td data-align="left">trigonal bipyramidal</td>', '<td data-align="left">三角双锥</td>'),
 ('<td data-align="left">square pyramidal</td>', '<td data-align="left">四方锥</td>'),
 ('<td data-align="left">octahedral</td>', '<td data-align="left">八面体</td>'),
 ('<td data-align="left">pentagonal bipyramid</td>', '<td data-align="left">五角双锥</td>'),
 ('<td data-align="left">square antiprism</td>', '<td data-align="left">四方反棱柱</td>'),
 ('<td data-align="left">dodecahedron</td>', '<td data-align="left">十二面体</td>'),
 ('<td data-align="left">9 and above</td>', '<td data-align="left">9 及以上</td>'),
 ('<td data-align="left">more complicated structures</td>', '<td data-align="left">更复杂的结构</td>'),
])
put('fs-idp57061536', [
 ('Unlike main group atoms in which both the bonding and nonbonding electrons determine the molecular shape, the nonbonding ', '与主族原子中成键电子和非键电子共同决定分子形状不同，非键的 '),
 ('-electrons do not change the arrangement of the ligands.', ' 电子不会改变配体的排列。'),
 ('Octahedral complexes have a coordination number of six, and the six donor atoms are arranged at the corners of an octahedron around the central metal ion.', '八面体配合物的配位数为 6，六个给体原子排列在中心金属离子周围八面体的顶点上。'),
 ('Examples are shown in ', '实例示于'),
 ('Figure 19.19', '图 19.19'),
 ('. The chloride and nitrate anions in ', '。'),
 (' and the potassium cations in ', ' 中的氯离子与硝酸根离子，以及 '),
 (' are outside the brackets and are not bonded to the metal ion.', ' 中的钾离子均位于方括号之外，不与金属离子成键。'),
 ('View Figure 19.19', '查看图 19.19'),
])
put('fs-idp217009760', [
 ('For transition metals with a coordination number of four, two different geometries are possible: tetrahedral or square planar.', '配位数为 4 的过渡金属可能有两种不同几何构型：四面体或平面正方形。'),
 ('Unlike main group elements, where these geometries can be predicted from VSEPR theory, a more detailed discussion of transition metal orbitals (discussed in the section on Crystal Field Theory) is required to predict which complexes will be tetrahedral and which will be square planar.', '与主族元素可由 VSEPR 理论预测这些构型不同，要判断哪些配合物为四面体、哪些为平面正方形，需要更详细地讨论过渡金属轨道（见晶体场理论一节）。'),
 ('In tetrahedral complexes such as ', '在四面体配合物（如 '),
 (' (', '，'),
 ('Figure 19.20', '图 19.20'),
 ('), each of the ligand pairs forms an angle of 109.5°.', '）中，每对配体之间的夹角为 109.5°。'),
 ('In square planar complexes, such as ', '在平面正方形配合物（如 '),
 ('], each ligand has two other ligands at 90° angles (called the ', '］中，每个配体与另外两个配体成 90° 角（称为'),
 (' positions) and one additional ligand at an 180° angle, in the ', ' 位），并与另一个配体成 180° 角，处于'),
 (' position.', ' 位。'),
 ('View Figure 19.20', '查看图 19.20'),
])
put('fs-idp68367824', [
 ('Isomers are different chemical species that have the same chemical formula.', '异构体是化学式相同而结构不同的化学物种。'),
 ('Transition metal complexes often exist as ', '过渡金属配合物常存在'),
 ('geometric isomers', '几何异构体'),
 (', in which the same atoms are connected through the same types of bonds but with differences in their orientation in space.', '，其中相同原子以相同类型的键相连，但在空间取向不同。'),
 ('Coordination complexes with two different ligands in the ', '若某一配体的 '),
 (' and ', ' 与 '),
 (' positions from a ligand of interest form isomers.', ' 位置上为两种不同配体，便形成异构体。'),
 ('For example, the octahedral ', '例如，八面体 '),
 (' ion has two isomers.', ' 离子有两种异构体。'),
 ('In the ', '在'),
 (' configuration', '构型'),
 (', the two chloride ligands are adjacent to each other (', '中，两个氯配体彼此相邻（'),
 ('Figure 19.21', '图 19.21'),
 ('The other isomer, the ', '另一种异构体即'),
 (' configuration', '构型'),
 (', has the two chloride ligands directly across from one another.', '，两个氯配体彼此相对。'),
 ('View Figure 19.21', '查看图 19.21'),
])
put('fs-idm258352', [
 ('Different geometric isomers of a substance are different chemical compounds. They exhibit different properties, even though they have the same formula.', '同一物质的不同几何异构体是不同的化合物，尽管化学式相同，性质却不同。'),
 ('For example, the two isomers of ', '例如，'),
 (' differ in color; the ', ' 的两种异构体颜色不同：'),
 (' form is violet, and the ', ' 型为紫色，'),
 (' form is green.', ' 型为绿色。'),
 ('Furthermore, these isomers have different dipole moments, solubilities, and reactivities.', '此外，它们的偶极矩、溶解度和反应活性也不同。'),
 ('As an example of how the arrangement in space can influence the molecular properties, consider the polarity of the two ', '作为空间排列影响分子性质的一个例子，考察 '),
 (' isomers.', ' 两种异构体的极性。'),
 ('Remember that the polarity of a molecule or ion is determined by the bond dipoles (which are due to the difference in electronegativity of the bonding atoms) and their arrangement in space.', '请记住，分子或离子的极性由键偶极（源于成键原子的电负性差异）及其空间排列决定。'),
 ('In one isomer, ', '在一种异构体中，'),
 (' chloride ligands cause more electron density on one side of the molecule than on the other, making it polar.', ' 氯配体使分子一侧的电子密度高于另一侧，因而具有极性。'),
 ('For the ', '对于'),
 (' isomer, each ligand is directly across from an identical ligand, so the bond dipoles cancel out, and the molecule is nonpolar.', ' 异构体，每个配体均与相同配体相对，键偶极相互抵消，分子无极性。'),
])
put('fs-idp18845840', [
 ('Another important type of isomers are ', '另一类重要的异构体是'),
 ('optical isomers', '旋光异构体'),
 (', or ', '，也称'),
 ('enantiomers', '对映异构体'),
 (', in which two objects are exact mirror images of each other but cannot be lined up so that all parts match. This means that optical isomers are nonsuperimposable mirror images.', '，指两个物体互为精确镜像，却无法叠合使所有部分对齐。也就是说，旋光异构体是不可叠合的镜像。'),
 ('A classic example of this is a pair of hands, in which the right and left hand are mirror images of one another but cannot be superimposed.', '经典例子是双手：左手与右手互为镜像，但不能叠合。'),
 ('Optical isomers are very important in organic and biochemistry because living systems often incorporate one specific optical isomer and not the other.', '旋光异构体在有机化学与生物化学中极为重要，因为生命体系往往只利用其中一种特定异构体。'),
 ('Unlike geometric isomers, pairs of optical isomers have identical properties (boiling point, polarity, solubility, etc.).', '与几何异构体不同，一对旋光异构体具有相同的性质（沸点、极性、溶解度等）。'),
 ('Optical isomers differ only in the way they affect polarized light and how they react with other optical isomers.', '旋光异构体仅在对偏振光的作用以及与其他旋光异构体反应时的表现不同。'),
 ('For coordination complexes, many coordination compounds such as ', '对于配位配合物，许多配位化合物如 '),
 (' [in which M', '［其中 M'),
 (' is a central metal ion such as iron(III) or cobalt(II)] form enantiomers, as shown in ', ' 是中心金属离子，如铁(III)或钴(II)］形成对映异构体，如'),
 ('Figure 19.23', '图 19.23'),
 ('These two isomers will react differently with other optical isomers.', '所示。这两种异构体与其他旋光异构体反应时表现不同。'),
 ('For example, DNA helices are optical isomers, and the form that occurs in nature (right-handed DNA) will bind to only one isomer of ', '例如，DNA 螺旋是旋光异构体，自然界存在的构型（右手 DNA）只与 '),
 (' and not the other.', ' 的一种异构体结合，而不与另一种结合。'),
 ('View Figure 19.23', '查看图 19.23'),
])
put('fs-idp30489296', [
 ('The ', ''),
 (' ion exhibits geometric isomerism (', ' 离子表现出几何异构（'),
 ('), and its ', '），其 '),
 (' isomer exists as a pair of optical isomers (', ' 异构体以一对旋光异构体存在（'),
 ('Figure 19.24', '图 19.24'),
 ('View Figure 19.24', '查看图 19.24'),
])
put('fs-idp79204432', [
 ('Linkage isomers occur when the coordination compound contains a ligand that can bind to the transition metal center through two different atoms.', '当配位化合物含有可通过两个不同原子与过渡金属中心成键的配体时，便产生键合异构体。'),
 ('For example, the CN ligand can bind through the carbon atom (cyano) or through the nitrogen atom (isocyano).', '例如，CN 配体可通过碳原子（氰合）或氮原子（异氰合）配位。'),
 ('Similarly, SCN', '类似地，SCN'),
 (' can be bound through the sulfur or nitrogen atom, affording two distinct compounds (', ' 可通过硫原子或氮原子配位，得到两种不同化合物（'),
 (' or ', ' 或 '),
 ('View Figure 19.25', '查看图 19.25'),
])
put('fs-idp55376000', [
 ('One of the most important applications of transition metals is as industrial catalysts.', '过渡金属最重要的应用之一是作工业催化剂。'),
 ('As you recall from the chapter on kinetics, a catalyst increases the rate of reaction by lowering the activation energy and is regenerated in the catalytic cycle.', '回顾动力学一章可知，催化剂通过降低活化能提高反应速率，并在催化循环中再生。'),
 ('Over 90% of all manufactured products are made with the aid of one or more catalysts.', '超过 90% 的工业制品的生产都借助一种或多种催化剂。'),
 ('The ability to bind ligands and change oxidation states makes transition metal catalysts well suited for catalytic applications.', '结合配体并改变氧化态的能力使过渡金属催化剂非常适用于催化过程。'),
 ('Vanadium oxide is used to produce 230,000,000 tons of sulfuric acid worldwide each year, which in turn is used to make everything from fertilizers to cans for food.', '氧化钒用于在全球每年生产 2.3 亿吨硫酸，而硫酸又用于制造从化肥到食品罐头等各类产品。'),
 ('Plastics are made with the aid of transition metal catalysts, along with detergents, fertilizers, paints, and more (see ', '塑料以及洗涤剂、化肥、涂料等均借助过渡金属催化剂制造（见'),
 ('Figure 19.26', '图 19.26'),
 ('Very complicated pharmaceuticals are manufactured with catalysts that are selective, reacting with one specific bond out of a large number of possibilities.', '结构复杂的药物则使用具有选择性的催化剂制造，可在众多可能键中选择性地作用于某一特定键。'),
 ('Catalysts allow processes to be more economical and more environmentally friendly.', '催化剂使工艺更经济、更环保。'),
 ('Developing new catalysts and better understanding of existing systems are important areas of current research.', '开发新催化剂并深入理解现有体系是当前研究的重要方向。'),
 ('View Figure 19.26', '查看图 19.26'),
])
put('fs-idp93768928', [
 ('Dr. Deanna D’Alessandro develops new metal-containing materials that demonstrate unique electronic, optical, and magnetic properties.', 'Deanna D’Alessandro 博士开发新型含金属材料，这些材料展现出独特的电学、光学与磁学性质。'),
 ('Her research combines the fields of fundamental inorganic and physical chemistry with materials engineering.', '她的研究将基础无机化学、物理化学与材料工程相结合。'),
 ('She is working on many different projects that rely on transition metals.', '她主持多个依赖过渡金属的研究项目。'),
 ('For example, one type of compound she is developing captures carbon dioxide waste from power plants and catalytically converts it into useful products (see ', '例如，她正在研发的一类化合物可捕获发电厂排放的二氧化碳废气，并催化转化为有用产物（见'),
 ('Figure 19.27', '图 19.27'),
 ('View Figure 19.27', '查看图 19.27'),
])
put('fs-idp31297136', [
 ('Another project involves the development of porous, sponge-like materials that are “photoactive.”', '另一项目涉及开发具有“光活性”的多孔海绵状材料。'),
 ('The absorption of light causes the pores of the sponge to change size, allowing gas diffusion to be controlled.', '吸收光后海绵孔隙尺寸发生变化，从而可控制气体扩散。'),
 ('This has many potential useful applications, from powering cars with hydrogen fuel cells to making better electronics components.', '这有许多潜在用途，从氢燃料电池驱动汽车到制造更好的电子元件。'),
 ('Although not a complex, self-darkening sunglasses are an example of a photoactive substance.', '虽然不是配合物，自动变暗太阳镜也是光活性物质的一个例子。'),
])
put('fs-idp125612336', [
 ('Watch this video to learn more about this research and listen to Dr. D’Alessandro (shown in ', '观看此视频可进一步了解这项研究，并聆听 D’Alessandro 博士（示于'),
 ('Figure 19.28', '图 19.28'),
 (' describe what it is like being a research chemist.', '）讲述作为研究化学家的感受。'),
 ('View Figure 19.28', '查看图 19.28'),
])
put('fs-idp54814592', [
 ('Many other coordination complexes are also brightly colored.', '许多其他配位配合物也色彩鲜艳。'),
 ('The square planar copper(II) complex phthalocyanine blue (from ', '平面正方形铜(II)配合物酞菁蓝（来自'),
 ('Figure 19.25', '图 19.25'),
 (') is one of many complexes used as pigments or dyes.', '）是众多用作颜料或染料的配合物之一。'),
 ('This complex is used in blue ink, blue jeans, and certain blue paints.', '该配合物用于蓝色墨水、蓝色牛仔裤及某些蓝色涂料。'),
 ('View Figure 19.25', '查看图 19.25'),
])
put('fs-idp36165472', [
 ('The structure of heme (', '血红素（'),
 ('Figure 19.29', '图 19.29'),
 ('), the iron-containing complex in hemoglobin, is very similar to that in chlorophyll.', '）是血红蛋白中的含铁配合物，其结构与叶绿素中的配合物非常相似。'),
 ('In hemoglobin, the red heme complex is bonded to a large protein molecule (globin) by the attachment of the protein to the heme ligand.', '在血红蛋白中，红色血红素配合物通过与血红素配体相连而结合到大分子蛋白质（珠蛋白）上。'),
 ('Oxygen molecules are transported by hemoglobin in the blood by being bound to the iron center.', '血红蛋白在血液中通过与铁中心结合来运输氧分子。'),
 ('When the hemoglobin loses its oxygen, the color changes to a bluish red.', '血红蛋白失去氧后，颜色变为蓝红色。'),
 ('Hemoglobin will only transport oxygen if the iron is Fe', '只有当铁为 Fe'),
 ('; oxidation of the iron to Fe', ' 时血红蛋白才能运输氧；铁被氧化为 Fe'),
 (' prevents oxygen transport.', ' 后便丧失运氧能力。'),
 ('View Figure 19.29', '查看图 19.29'),
])
put('fs-idp85288896', [
 ('Complexing agents often are used for water softening because they tie up such ions as Ca', '络合剂常用于软水，因为它们能束缚使水变硬的 Ca'),
 (' which make water hard.', ' 等离子。'),
 ('Many metal ions are also undesirable in food products because these ions can catalyze reactions that change the color of food.', '食品中也不希望存在许多金属离子，因为它们会催化改变食品颜色的反应。'),
 ('Coordination complexes are useful as preservatives.', '配位配合物可用作防腐剂。'),
 ('For example, the ligand EDTA, (HO', '例如，配体 EDTA（(HO'),
 ('), coordinates to metal ions through six donor atoms and prevents the metals from reacting (', '）通过六个给体原子与金属离子配位，阻止金属发生反应（'),
 ('Figure 19.30', '图 19.30'),
 ('This ligand also is used to sequester metal ions in paper production, textiles, and detergents, and has pharmaceutical uses.', '该配体还用于造纸、纺织和洗涤剂中螯合金属离子，并有医药用途。'),
 ('View Figure 19.30', '查看图 19.30'),
])
put('fs-idp158915696', [
 ('Complexing agents that tie up metal ions are also used as drugs.', '能束缚金属离子的络合剂也可用作药物。'),
 ('British Anti-Lewisite (BAL), HSCH', '英国抗路易斯剂（BAL，HSCH'),
 (', is a drug developed during World War I as an antidote for the arsenic-based war gas Lewisite.', '）是第一次世界大战期间为解救砷基战剂路易斯气中毒而研发的药物。'),
 ('BAL is now used to treat poisoning by heavy metals, such as arsenic, mercury, thallium, and chromium.', 'BAL 现用于治疗砷、汞、铊、铬等重金属中毒。'),
 ('The drug is a ligand and functions by making a water-soluble chelate of the metal; the kidneys eliminate this metal chelate (', '该药物是一种配体，通过与金属形成水溶性螯合物起作用，再由肾脏排出该金属螯合物（'),
 ('Figure 19.31', '图 19.31'),
 ('Another polydentate ligand, enterobactin, which is isolated from certain bacteria, is used to form complexes of iron and thereby to control the severe iron buildup found in patients suffering from blood diseases such as Cooley’s anemia, who require frequent transfusions.', '另一种多齿配体肠铁素（enterobactin）分离自某些细菌，可与铁形成配合物，从而控制库利贫血等需频繁输血的血液病患者体内严重的铁蓄积。'),
 ('As the transfused blood breaks down, the usual metabolic processes that remove iron are overloaded, and excess iron can build up to fatal levels.', '随着输入血液分解，常规排铁代谢过程超负荷，过量铁可蓄积至致命水平。'),
 ('Enterobactin forms a water-soluble complex with excess iron, and the body can safely eliminate this complex.', '肠铁素与过量铁形成水溶性配合物，机体可安全排出该配合物。'),
 ('View Figure 19.31', '查看图 19.31'),
])
put('fs-idp58173136', [
 ('Ligands are also used in the electroplating industry.', '配体也用于电镀工业。'),
 ('When metal ions are reduced to produce thin metal coatings, metals can clump together to form clusters and nanoparticles.', '金属离子被还原形成薄金属镀层时，金属易聚集形成团簇和纳米颗粒。'),
 ('When metal coordination complexes are used, the ligands keep the metal atoms isolated from each other.', '使用金属配位配合物时，配体可使金属原子彼此隔离。'),
 ('It has been found that many metals plate out as a smoother, more uniform, better-looking, and more adherent surface when plated from a bath containing the metal as a complex ion.', '研究发现，以配合离子形式存在于镀液中的金属，镀出的表面更光滑、均匀、美观且附着牢固。'),
 ('Thus, complexes such as ', '因此，'),
 (' are used extensively in the electroplating industry.', ' 等配合物在电镀工业中广泛使用。'),
])
put('blk-00033', '1 美国国家反健康欺诈委员会（NCAHF），《关于螯合疗法的政策声明》（马萨诸塞州皮博迪，2002 年）。')

# 图注
fig('CNX_Chem_19_02_Colors', 'd 亚层部分填充的金属离子通常形成有色配离子；d 亚层为空（d<sup>0</sup>）或全满（d<sup>10</sup>）的离子通常形成无色配合物。图中从左至右为含 [M(H<sub>2</sub>O)<sub>6</sub>]<sup>n+</sup> 离子的溶液，M = Sc<sup>3+</sup>(d<sup>0</sup>)、Cr<sup>3+</sup>(d<sup>3</sup>)、Co<sup>2+</sup>(d<sup>7</sup>)、Ni<sup>2+</sup>(d<sup>8</sup>)、Cu<sup>2+</sup>(d<sup>9</sup>) 和 Zn<sup>2+</sup>(d<sup>10</sup>)。（来源：Sahar Atwa）')
fig('CNX_Chem_19_02_BondType', '(a) 共价键涉及电子共享，离子键涉及成键原子电子的转移，如彩色电子所示。(b) 配位共价键则由路易斯碱提供电子给予金属中心；六个水分子的孤对电子与钪离子成键形成八面体配合物（仅示出了提供的电子对）。')
fig('CNX_Chem_19_02_CN', '配合物 (a) [Ag(NH<sub>3</sub>)<sub>2</sub>]<sup>+</sup>、(b) [Cu(Cl)<sub>4</sub>]<sup>2−</sup> 和 (c) [Co(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> 的配位数分别为 2、4、6。其几何构型与主族元素 VSEPR 理论所见相同：直线形、四面体和八面体。')
fig('CNX_Chem_19_02_en', '(a) 乙二胺（en）配体含两个带孤对电子、可与金属中心配位的原子。(b) 钴(III)配合物 [Co(en)<sub>3</sub>]<sup>3+</sup> 含三个此类配体，每个配体与钴离子形成两个键。')
fig('CNX_Chem_19_02_heme', '单一配体血红素含四个氮原子，与血红蛋白中的铁配位形成螯合物。')
fig('CNX_Chem_19_02_Gly', '所示各阴离子配体均以双齿方式与铂(II)结合，氮原子和氧原子同时与金属配位。')
fig('CNX_Chem_19_02_structures', '这些是配位数为 7 和 8 的若干配合物的几何构型。')
fig('CNX_Chem_19_02_oct', '许多过渡金属配合物采取八面体几何构型，六个给体原子与中心原子及相邻配体形成 90° 键角。注意只有配位层内的配体影响金属中心周围的几何构型。')
fig('CNX_Chem_19_02_4geom', '配位数为 4 的过渡金属可采取四面体构型 (a)（如 K<sub>2</sub>[Zn(CN)<sub>4</sub>]）或平面正方形构型 (b)（如 [Pt(NH<sub>3</sub>)<sub>2</sub>Cl<sub>2</sub>]）。')
fig('CNX_Chem_19_02_cistrans', '[Co(H<sub>2</sub>O)<sub>4</sub>Cl<sub>2</sub>]<sup>+</sup> 的顺式与反式异构体含有连接在同一金属离子上的相同配体，但空间排列不同，使这两种化合物性质差异很大。')
fig('CNX_Chem_19_02_enant', '配合物 [M(en)<sub>3</sub>]<sup>n+</sup>（M<sup>n+</sup> = 金属离子，en = 乙二胺）具有不可叠合的镜像。')
fig('CNX_Chem_19_02_Coen2Cl2', '[Co(en)<sub>2</sub>Cl<sub>2</sub>]<sup>+</sup> 存在三种异构形式。两个氯处于 180° 角时形成的反式异构体，性质与顺式异构体截然不同；顺式异构体的镜像构成一对旋光异构体，除与其他对映体反应外行为相同。')
fig('CNX_Chem_19_02_ChlorBlue', '(a) 叶绿素有多种形式，它们在镁中心周围具有相同的基本结构。(b) 铜酞菁蓝是一种平面正方形铜配合物，存在于某些蓝色染料中。')
fig('CNX_Chem_19_02_Cat', '(a) 洗涤剂、(b) 涂料和 (c) 化肥均使用过渡金属催化剂生产。（a 图来源：“Mr. Brian”/Flickr 作品改编；b 图来源：Ewen Roberts；c 图来源：“osseous”/Flickr 作品改编）')
fig('CNX_Chem_19_02_CatConvert', '催化转化器将发电厂排放的二氧化碳转化为有用产物，如图所示的装置也安装在汽车上。')
fig('CNX_Chem_19_02_chmprofile', 'Deanna D’Alessandro 博士是功能材料研究员，其工作结合无机化学、物理化学与工程学，利用过渡金属创制驱动汽车与转化能量的新体系。（图片由 Deanna D’Alessandro 提供）')
fig('CNX_Chem_19_02_heme2', '血红蛋白含四个蛋白质亚基，每个亚基都有一个铁中心连接血红素配体（红色所示），并与珠蛋白配位。各亚基以不同颜色表示。')
fig('CNX_Chem_19_02_EDTA', '配体 EDTA 通过形成六齿配合物与多种金属离子紧密结合。')
fig('CNX_Chem_19_02_BalEnt', '配位配合物可用作药物。(a) 英国抗路易斯剂通过配位金属（M）治疗重金属中毒；(b) 肠铁素可清除血液中过量的铁。')


# 精确整块重建，消除跨标签残留英文
import html as H
full = {}
def patch(bid, pairs):
    """在纯文本节点替换（先去标签->替换->按原标签结构回填）"""
    en = BY[bid]
    z = tr(en, pairs)
    z = re.sub(r'aria-label="View (Figure|Table) (\d+\.\d+|\d+)"', lambda m: f'aria-label="查看{"图" if m.group(1)=="Figure" else "表"} {m.group(2)}"', z)
    full[bid] = z

def P(bid, pairs):
    return patch(bid, pairs)

P('fs-idp92015616', [
 ('Remember that in most main group element compounds, the valence electrons of the isolated atoms combine to form chemical bonds that satisfy the octet rule.', '请记住，在大多数主族元素化合物中，孤立原子的价电子结合形成满足八隅律的化学键。'),
 ('For instance, the four valence electrons of carbon overlap with electrons from four hydrogen atoms to form CH', '例如，碳的四个价电子与四个氢原子的电子重叠形成 CH'),
 ('The one valence electron leaves sodium and adds to the seven valence electrons of chlorine to form the ionic formula unit NaCl (', '钠的一个价电子转移给氯的七个价电子，形成离子式单元 NaCl（'),
 ('Transition metals do not normally bond in this fashion.', '过渡金属通常不以这种方式成键。'),
 ('They primarily form coordinate covalent bonds, a form of the Lewis acid-base interaction in which both of the electrons in the bond are contributed by a donor (Lewis base) to an electron acceptor (Lewis acid).', '它们主要形成配位共价键，这是一种路易斯酸碱相互作用，键中的两个电子均由给体（路易斯碱）提供给予受体（路易斯酸）。'),
 ('The ', ''),
 ('central metal', '中心金属'),
 (' ion (or atom), is often a transition metal or inner transition metal, although main group elements can also form ', '离子（或原子），通常是过渡金属或内过渡金属，不过主族元素也能形成'),
 ('coordination compounds', '配位化合物'),
 ('. The Lewis base donors, called ', '。作为路易斯碱的给体称为'),
 ('ligands', '配体'),
 (', can be a wide variety of chemicals—atoms, molecules, or ions. The only requirement is that they have one or more electron pairs, which can be donated to the central metal. Most often, this involves a ', '，可以是种类繁多的原子、分子或离子。唯一要求是它们具有一对或多对可给予中心金属的电子。最常见的是一个'),
 ('donor atom', '给体原子'),
 (' with a lone pair of electrons that can form a coordinate bond to the metal.', '，带有孤对电子，可与金属形成配位键。'),
])
P('fs-idp151225552', [
 ('The ', ''),
 ('coordination sphere', '配位层'),
 (' consists of the central metal ion or atom plus its attached ligands.', '由中心金属离子或原子及其相连的配体组成。'),
 ('Brackets in a formula enclose the coordination sphere; species outside the brackets are not part of the coordination sphere.', '化学式中的方括号括出配位层；括号外的物种不属于配位层。'),
 ('The ', ''),
 ('coordination number', '配位数'),
 (' of the central metal ion or atom is the number of donor atoms bonded to it.', '指中心金属离子或原子所连给体原子的数目。'),
 ('is two (', '中银离子的配位数为 2（'),
 ('For the copper(II) ion in ', '对于 '),
 (', the coordination number is four, whereas for the cobalt(II) ion in ', ' 中的铜(II)离子，配位数为 4；而 '),
 (' the coordination number is six.', ' 中的钴(II)离子配位数为 6。'),
 ('Each of these ligands is ', '这些配体都是'),
 ('monodentate', '单齿配体'),
 (', from the Greek for “one toothed,” meaning that they connect with the central metal through only one atom. In this case, the number of ligands and the coordination number are equal.', '，源自希腊语“单齿”，意为只通过一个原子与中心金属相连。此时配体数目与配位数相等。'),
])
P('fs-idp37282080', [
 ('Many other ligands coordinate to the metal in more complex fashions.', '许多其他配体以更复杂的方式与金属配位。'),
 ('Bidentate ligands', '双齿配体'),
 (' are those in which two atoms coordinate to the metal center.', '是指有两个原子与金属中心配位的配体。'),
 ('For example, ethylenediamine (en, H', '例如，乙二胺（en，H'),
 (') contains two nitrogen atoms, each of which has a lone pair and can serve as a Lewis base (', '）含两个氮原子，各有一对孤对电子，可作为路易斯碱（'),
 ('Both of the atoms can coordinate to a single metal center.', '两个原子均可与同一个金属中心配位。'),
 ('In the complex ', '在配合物 '),
 (', there are three bidentate en ligands, and the coordination number of the cobalt(III) ion is six.', ' 中有三个双齿 en 配体，钴(III)离子的配位数为 6。'),
 ('The most common coordination numbers are two, four, and six, but examples of all coordination numbers from 1 to 15 are known.', '最常见的配位数为 2、4、6，但已知从 1 到 15 的所有配位数都有实例。'),
])
P('fs-idp32736688', [
 ('Any ligand that bonds to a central metal ion by more than one donor atom is a ', '通过多个给体原子与中心金属离子成键的配体称为'),
 ('polydentate ligand', '多齿配体'),
 (' (or “many teeth”) because it can bite into the metal center with more than one bond.', '（或“多齿”），因为它能以多个键“咬住”金属中心。'),
 ('The term ', '术语'),
 ('chelate', '螯合物'),
 (' (pronounced “KEY-late”) from the Greek for “claw” is also used to describe this type of interaction.', '（源自希腊语“爪”）也用于描述这类相互作用。'),
 ('Many polydentate ligands are ', '许多多齿配体是'),
 ('chelating ligands', '螯合配体'),
 (', and a complex consisting of one or more of these ligands and a central metal is a chelate.', '，由一个或多个此类配体与中心金属组成的配合物称为螯合物。'),
 ('A chelating ligand is also known as a chelating agent.', '螯合配体也称螯合剂。'),
 ('A chelating ligand holds the metal ion rather like a crab’s claw would hold a marble.', '螯合配体夹持金属离子，颇像蟹钳夹住弹珠。'),
 (' showed one example of a chelate.', ' 给出了一个螯合物的例子。'),
 ('The heme complex in hemoglobin is another important example (', '血红蛋白中的血红素配合物是另一个重要例子（'),
 ('). It contains a polydentate ligand with four donor atoms that coordinate to iron.', '），它含有一个具有四个给体原子的多齿配体，与铁配位。'),
])
P('fs-idp106041024', [
 ('Polydentate ligands are sometimes identified with prefixes that indicate the number of donor atoms in the ligand.', '多齿配体有时用表示给体原子数目的前缀来命名。'),
 ('As we have seen, ligands with one donor atom, such as NH', '如前所述，只有一个给体原子的配体（如 NH'),
 (', are monodentate ligands.', '）是单齿配体。'),
 ('Ligands with two donor groups are bidentate ligands.', '有两个给体基团的配体是双齿配体。'),
 ('Ethylenediamine, H', '乙二胺 H'),
 (', and the anion of the acid glycine, ', '，以及甘氨酸的阴离子 '),
 (') are examples of bidentate ligands.', '）都是双齿配体的例子。'),
 ('Tridentate ligands, tetradentate ligands, pentadentate ligands, and hexadentate ligands contain three, four, five, and six donor atoms, respectively.', '三齿、四齿、五齿和六齿配体分别含有 3、4、5 和 6 个给体原子。'),
 ('The ligand in heme (', '血红素中的配体（'),
 (') is a tetradentate ligand.', '）是四齿配体。'),
])
P('fs-idp261455600', [
 ('When the complex is either a cation or a neutral molecule, the name of the central metal atom is spelled exactly like the name of the element and is followed by a Roman numeral in parentheses to indicate its oxidation state (', '当配合物为阳离子或中性分子时，中心金属原子的名称与元素名称拼写完全相同，其后加括号内的罗马数字表示氧化态（'),
 ('When the complex is an anion, the suffix -ate is added to the stem of the name of the metal, followed by the Roman numeral designation of its oxidation state (', '当配合物为阴离子时，在金属名称词根后加后缀 -ate，再跟表示氧化态的罗马数字（'),
 ('Sometimes, the Latin name of the metal is used when the English name is clumsy.', '有时英文名称不便使用，便采用金属的拉丁名称。'),
 ('For example, ', '例如用 '),
 (' is used instead of ', ' 代替 '),
 (', ', '，'),
 (' instead ', ' 代替 '),
 (', and ', '，'),
 (' is used instead of ', ' 代替 '),
 ('. The oxidation state of the metal is determined based on the charges of each ligand and the overall charge of the coordination compound.', '。金属的氧化态由各配体的电荷及配位化合物的总电荷确定。'),
 ('For example, in ', '例如，在 '),
 (', the coordination sphere (in brackets) has a charge of 1+ to balance the bromide ion.', ' 中，配位层（方括号内）带 1+ 电荷，以平衡溴离子。'),
 ('The water ligands are neutral, and the chloride ligands are anionic with a charge of 1− each.', '水配体为中性，氯配体为阴离子，各带 1− 电荷。'),
 ('To determine the oxidation state of the metal, we set the overall charge equal to the sum of the ligands and the metal: +1 = −2 + ', '令总电荷等于配体电荷与金属电荷之和即可求金属氧化态：+1 = −2 + '),
 (', so the oxidation state (', '，故氧化态 '),
 (') is equal to 3+.', ' = 3+。'),
])
P('fs-idp217009760', [
 ('For transition metals with a coordination number of four, two different geometries are possible: tetrahedral or square planar.', '配位数为 4 的过渡金属可能有两种不同几何构型：四面体或平面正方形。'),
 ('Unlike main group elements, where these geometries can be predicted from VSEPR theory, a more detailed discussion of transition metal orbitals (discussed in the section on Crystal Field Theory) is required to predict which complexes will be tetrahedral and which will be square planar.', '与主族元素可由 VSEPR 理论预测这些构型不同，要判断哪些配合物为四面体、哪些为平面正方形，需要更详细地讨论过渡金属轨道（见晶体场理论一节）。'),
 ('In tetrahedral complexes such as ', '在四面体配合物（如 '),
 ('), each of the ligand pairs forms an angle of 109.5°.', '）中，每对配体之间的夹角为 109.5°。'),
 ('In square planar complexes, such as ', '在平面正方形配合物（如 '),
 ('], each ligand has two other ligands at 90° angles (called the ', '］中，每个配体与另外两个配体成 90° 角（称为'),
 (' positions) and one additional ligand at an 180° angle, in the ', ' 位），并与另一个配体成 180° 角，处于'),
 (' position.', ' 位。'),
])
P('fs-idp68367824', [
 ('Isomers are different chemical species that have the same chemical formula.', '异构体是化学式相同而结构不同的化学物种。'),
 ('Transition metal complexes often exist as ', '过渡金属配合物常存在'),
 ('geometric isomers', '几何异构体'),
 (', in which the same atoms are connected through the same types of bonds but with differences in their orientation in space.', '，其中相同原子以相同类型的键相连，但在空间取向不同。'),
 ('Coordination complexes with two different ligands in the ', '若某一配体的 '),
 (' and ', ' 与 '),
 (' positions from a ligand of interest form isomers.', ' 位置上为两种不同配体，便形成异构体。'),
 ('For example, the octahedral ', '例如，八面体 '),
 (' ion has two isomers.', ' 离子有两种异构体。'),
 ('In the ', '在'),
 (' configuration', '构型'),
 (', the two chloride ligands are adjacent to each other (', '中，两个氯配体彼此相邻（'),
 ('The other isomer, the ', '另一种异构体即'),
 (' configuration', '构型'),
 (', has the two chloride ligands directly across from one another.', '，两个氯配体彼此相对。'),
])
P('fs-idm258352', [
 ('Different geometric isomers of a substance are different chemical compounds. They exhibit different properties, even though they have the same formula.', '同一物质的不同几何异构体是不同的化合物，尽管化学式相同，性质却不同。'),
 ('For example, the two isomers of ', '例如，'),
 (' differ in color; the ', ' 的两种异构体颜色不同：'),
 (' form is violet, and the ', ' 型为紫色，'),
 (' form is green.', ' 型为绿色。'),
 ('Furthermore, these isomers have different dipole moments, solubilities, and reactivities.', '此外，它们的偶极矩、溶解度和反应活性也不同。'),
 ('As an example of how the arrangement in space can influence the molecular properties, consider the polarity of the two ', '作为空间排列影响分子性质的一个例子，考察 '),
 (' isomers.', ' 两种异构体的极性。'),
 ('Remember that the polarity of a molecule or ion is determined by the bond dipoles (which are due to the difference in electronegativity of the bonding atoms) and their arrangement in space.', '请记住，分子或离子的极性由键偶极（源于成键原子的电负性差异）及其空间排列决定。'),
 ('In one isomer, ', '在一种异构体中，'),
 (' chloride ligands cause more electron density on one side of the molecule than on the other, making it polar.', ' 氯配体使分子一侧的电子密度高于另一侧，因而具有极性。'),
 ('For the ', '对于'),
 (' isomer, each ligand is directly across from an identical ligand, so the bond dipoles cancel out, and the molecule is nonpolar.', ' 异构体，每个配体均与相同配体相对，键偶极相互抵消，分子无极性。'),
])
P('fs-idp18845840', [
 ('Another important type of isomers are ', '另一类重要的异构体是'),
 ('optical isomers', '旋光异构体'),
 (', or ', '，也称'),
 ('enantiomers', '对映异构体'),
 (', in which two objects are exact mirror images of each other but cannot be lined up so that all parts match. This means that ', '，指两个物体互为精确镜像，却无法叠合使所有部分对齐。也就是说，'),
 (' are nonsuperimposable mirror images.', '是不可叠合的镜像。'),
 ('A classic example of this is a pair of hands, in which the right and left hand are mirror images of one another but cannot be superimposed.', '经典例子是双手：左手与右手互为镜像，但不能叠合。'),
 ('Optical isomers are very important in organic and biochemistry because living systems often incorporate one specific optical isomer and not the other.', '旋光异构体在有机化学与生物化学中极为重要，因为生命体系往往只利用其中一种特定异构体。'),
 ('Unlike geometric isomers, pairs of ', '与几何异构体不同，一对'),
 (' have identical properties (boiling point, polarity, solubility, etc.).', '具有相同的性质（沸点、极性、溶解度等）。'),
 (' differ only in the way they affect polarized light and how they react with other ', '仅在对偏振光的作用以及与其他'),
 (' isomers.', ' 异构体反应时的表现不同。'),
 ('For coordination complexes, many coordination compounds such as ', '对于配位配合物，许多配位化合物如 '),
 (' [in which M', '［其中 M'),
 (' is a central metal ion such as iron(III) or cobalt(II)] form enantiomers, as shown in ', ' 是中心金属离子，如铁(III)或钴(II)］形成对映异构体，如'),
 ('These two isomers will react differently with other optical isomers.', '所示。这两种异构体与其他旋光异构体反应时表现不同。'),
 ('For example, DNA helices are optical isomers, and the form that occurs in nature (right-handed DNA) will bind to only one isomer of ', '例如，DNA 螺旋是旋光异构体，自然界存在的构型（右手 DNA）只与 '),
 (' and not the other.', ' 的一种异构体结合，而不与另一种结合。'),
])
P('fs-idp79204432', [
 ('Linkage isomers', '键合异构体'),
 (' occur when the coordination compound contains a ligand that can bind to the transition metal center through two different atoms.', '在配位化合物含有可通过两个不同原子与过渡金属中心成键的配体时产生。'),
 ('For example, the CN ligand can bind through the carbon atom (cyano) or through the nitrogen atom (isocyano).', '例如，CN 配体可通过碳原子（氰合）或氮原子（异氰合）配位。'),
 ('Similarly, SCN', '类似地，SCN'),
 (' can be bound through the sulfur or nitrogen atom, affording two distinct compounds (', ' 可通过硫原子或氮原子配位，得到两种不同化合物（'),
 (' or ', ' 或 '),
 (').', '）。'),
])
P('fs-idp125612336', [
 ('Watch this ', '观看此'),
 ('video', '视频'),
 (' to learn more about this research and listen to Dr. D’Alessandro (shown in ', '，进一步了解这项研究，并聆听 D’Alessandro 博士（示于'),
 (') describe what it is like being a research chemist.', '）讲述作为研究化学家的感受。'),
 ('aria-label="Go to video"', 'aria-label="转到视频"'),
])
P('fs-idp85288896', [
 ('Complexing agents often are used for water softening because they tie up such ions as Ca', '络合剂常用于软水，因为它们能束缚使水变硬的 Ca'),
 (' which make water hard.', ' 等离子。'),
 ('Many metal ions are also undesirable in food products because these ions can catalyze reactions that change the color of food.', '食品中也不希望存在许多金属离子，因为它们会催化改变食品颜色的反应。'),
 ('Coordination complexes are useful as preservatives.', '配位配合物可用作防腐剂。'),
 ('For example, the ligand EDTA, ', '例如，配体 EDTA（'),
 (', coordinates to metal ions through six donor atoms and prevents the metals from reacting (', '）通过六个给体原子与金属离子配位，阻止金属发生反应（'),
 ('This ligand also is used to sequester metal ions in paper production, textiles, and detergents, and has pharmaceutical uses.', '该配体还用于造纸、纺织和洗涤剂中螯合金属离子，并有医药用途。'),
])
P('fs-idp158915696', [
 ('Complexing agents that tie up metal ions are also used as drugs.', '能束缚金属离子的络合剂也可用作药物。'),
 ('British Anti-Lewisite (BAL), ', '英国抗路易斯剂（BAL，'),
 (', is a drug developed during World War I as an antidote for the arsenic-based war gas Lewisite.', '）是第一次世界大战期间为解救砷基战剂路易斯气中毒而研发的药物。'),
 ('BAL is now used to treat poisoning by heavy metals, such as arsenic, mercury, thallium, and chromium.', 'BAL 现用于治疗砷、汞、铊、铬等重金属中毒。'),
 ('The drug is a ligand and functions by making a water-soluble chelate of the metal; the kidneys eliminate this metal chelate (', '该药物是一种配体，通过与金属形成水溶性螯合物起作用，再由肾脏排出该金属螯合物（'),
 ('Another polydentate ligand, enterobactin, which is isolated from certain bacteria, is used to form complexes of iron and thereby to control the severe iron buildup found in patients suffering from blood diseases such as Cooley’s anemia, who require frequent transfusions.', '另一种多齿配体肠铁素（enterobactin）分离自某些细菌，可与铁形成配合物，从而控制库利贫血等需频繁输血的血液病患者体内严重的铁蓄积。'),
 ('As the transfused blood breaks down, the usual metabolic processes that remove iron are overloaded, and excess iron can build up to fatal levels.', '随着输入血液分解，常规排铁代谢过程超负荷，过量铁可蓄积至致命水平。'),
 ('Enterobactin forms a water-soluble complex with excess iron, and the body can safely eliminate this complex.', '肠铁素与过量铁形成水溶性配合物，机体可安全排出该配合物。'),
])
zh.update(full)
finish(S, '过渡金属的配位化学', zh)

# 最终跨标签英文残留清理（按完整句替换，保留标签结构）
FINAL = {
 'fs-idp92015616': [
  ('The Lewis acid in coordination complexes, often called a ', '配位配合物中的路易斯酸常称为'),
  (' ion (or atom), is often a transition metal or inner transition metal, although main group elements can also form ', ' 离子（或原子），通常是过渡金属或内过渡金属，不过主族元素也能形成'),
  ('. The Lewis base donors, called ', '。作为路易斯碱的给体称为'),
  (', can be a wide variety of chemicals—atoms, molecules, or ions. The only requirement is that they have one or more electron pairs, which can be donated to the central metal. Most often, this involves a ', '，可以是种类繁多的原子、分子或离子。唯一要求是它们具有一对或多对可给予中心金属的电子。最常见的是一个'),
 ],
 'fs-idp151225552': [
  ('Brackets in a formula enclose the coordination sphere; species outside the brackets are not part of the coordination sphere.', '化学式中的方括号括出配位层；括号外的物种不属于配位层。'),
  ('coordination number', '配位数'),
  (' for the silver ion in ', ' 中银离子的配位数为 2（'),
  ('For the copper(II) ion in ', '对于 '),
  (', the coordination number is four, whereas for the cobalt(II) ion in ', ' 中的铜(II)离子，配位数为 4；而 '),
  (' the coordination number is six.', ' 中的钴(II)离子配位数为 6。'),
  (', from the Greek for “one toothed,” meaning that they connect with the central metal through only one atom. In this case, the number of ligands and the coordination number are equal.', '，源自希腊语“单齿”，意为只通过一个原子与中心金属相连。此时配体数目与配位数相等。'),
 ],
 'fs-idp32736688': [
  ('Many polydentate ligands are ', '许多多齿配体是'),
  (', and a complex consisting of one or more of these ligands and a central metal is a chelate.', '，由一个或多个此类配体与中心金属组成的配合物称为螯合物。'),
  (' showed one example of a chelate.', ' 给出了一个螯合物的例子。'),
  ('. It contains a polydentate ligand with four donor atoms that coordinate to iron.', '。它含有一个具有四个给体原子的多齿配体，与铁配位。'),
 ],
 'fs-idp261455600': [
  ('leadate', 'leadtate'),
  ('The oxidation state of the metal is determined based on the charges of each ligand and the overall charge of the coordination compound.', '金属的氧化态由各配体的电荷及配位化合物的总电荷确定。'),
  ('For example, in ', '例如，在 '),
  (', the coordination sphere (in brackets) has a charge of 1+ to balance the bromide ion.', ' 中，配位层（方括号内）带 1+ 电荷，以平衡溴离子。'),
  ('The water ligands are neutral, and the chloride ligands are anionic with a charge of 1− each.', '水配体为中性，氯配体为阴离子，各带 1− 电荷。'),
  ('To determine the oxidation state of the metal, we set the overall charge equal to the sum of the ligands and the metal: +1 = −2 + ', '令总电荷等于配体电荷与金属电荷之和即可求金属氧化态：+1 = −2 + '),
  (', so the oxidation state (', '，故氧化态 '),
  (') is equal to 3+.', ' = 3+。'),
 ],
 'fs-idp18845840': [
  ('Optical isomers are very important in organic and biochemistry because living systems often incorporate one specific optical isomer and not the other.', '旋光异构体在有机化学与生物化学中极为重要，因为生命体系往往只利用其中一种特定异构体。'),
  ('Unlike geometric isomers, pairs of optical isomers have identical properties (boiling point, polarity, solubility, etc.).', '与几何异构体不同，一对旋光异构体具有相同的性质（沸点、极性、溶解度等）。'),
  ('Optical isomers differ only in the way they affect polarized light and how they react with other optical isomers.', '旋光异构体仅在对偏振光的作用以及与其他旋光异构体反应时的表现不同。'),
  ('For coordination complexes, many coordination compounds such as ', '对于配位配合物，许多配位化合物如 '),
  (' [in which M', '［其中 M'),
  (' is a central metal ion such as iron(III) or cobalt(II)] form enantiomers, as shown in ', ' 是中心金属离子，如铁(III)或钴(II)］形成对映异构体，如'),
  ('These two isomers will react differently with other optical isomers.', '所示。这两种异构体与其他旋光异构体反应时表现不同。'),
  ('For example, DNA helices are optical isomers, and the form that occurs in nature (right-handed DNA) will bind to only one isomer of ', '例如，DNA 螺旋是旋光异构体，自然界存在的构型（右手 DNA）只与 '),
  (' and not the other.', ' 的一种异构体结合，而不与另一种结合。'),
 ],
}
for bid, pairs in FINAL.items():
    z = full.get(bid, zh[bid])
    for a,b in pairs:
        if a in z: z = z.replace(a,b)
    zh[bid] = z
# 以上五块跨标签严重，采用整块中文重建（保留数学与链接标签）
zh['fs-idp92015616'] = '<p id="fs-idp92015616">请记住，在大多数主族元素化合物中，孤立原子的价电子结合形成满足八隅律的化学键。例如，碳的四个价电子与四个氢原子的电子重叠形成 CH<sub>4</sub>。钠的一个价电子转移给氯的七个价电子，形成离子式单元 NaCl（<a href="19-2-coordination-chemistry-of-transition-metals#CNX_Chem_19_02_BondType" class="autogenerated-content" aria-label="查看图 19.13">图 19.13</a>）。过渡金属通常不以这种方式成键。它们主要形成配位共价键，这是一种路易斯酸碱相互作用，键中的两个电子均由给体（路易斯碱）提供给予受体（路易斯酸）。配位配合物中的路易斯酸常称为<span data-type="term" id="term-00001" group-by="c">中心金属</span>离子（或原子），通常是过渡金属或内过渡金属，不过主族元素也能形成<span data-type="term" id="term-00002" group-by="c">配位化合物</span>。作为路易斯碱的给体称为<span data-type="term" id="term-00003" group-by="l">配体</span>，可以是种类繁多的原子、分子或离子。唯一要求是它们具有一对或多对可给予中心金属的电子。最常见的是一个<span data-type="term" id="term-00004" group-by="d">给体原子</span>，带有孤对电子，可与金属形成配位键。</p>'
zh['fs-idp151225552'] = '<p id="fs-idp151225552">配位层（<span data-type="term" id="term-00005" group-by="c">coordination sphere</span>）由中心金属离子或原子及其相连的配体组成。化学式中的方括号括出配位层；括号外的物种不属于配位层。配位数（<span data-type="term" id="term-00006" group-by="c">coordination number</span>）指中心金属离子或原子所连给体原子的数目。[Ag(NH<sub>3</sub>)<sub>2</sub>]<sup>+</sup> 中银离子的配位数为 2（<a href="19-2-coordination-chemistry-of-transition-metals#CNX_Chem_19_02_CN" class="autogenerated-content" aria-label="查看图 19.14">图 19.14</a>）。[CuCl<sub>4</sub>]<sup>2−</sup> 中铜(II)离子的配位数为 4，而 [Co(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> 中钴(II)离子的配位数为 6。这些配体都是<span data-type="term" id="term-00007" group-by="m">单齿配体</span>，源自希腊语“单齿”，意为只通过一个原子与中心金属相连。此时配体数目与配位数相等。</p>'
zh['fs-idp32736688'] = '<p id="fs-idp32736688">通过多个给体原子与中心金属离子成键的配体称为<span data-type="term" id="term-00009" group-by="p">多齿配体</span>（或“多齿”），因为它能以多个键“咬住”金属中心。术语<span data-type="term" id="term-00010" group-by="c">螯合物</span>（源自希腊语“爪”）也用于描述这类相互作用。许多多齿配体是<span data-type="term" id="term-00011" group-by="c">螯合配体</span>，由一个或多个此类配体与中心金属组成的配合物称为螯合物。螯合配体也称螯合剂。螯合配体夹持金属离子，颇像蟹钳夹住弹珠。<a href="19-2-coordination-chemistry-of-transition-metals#CNX_Chem_19_02_en" class="autogenerated-content" aria-label="查看图 19.15">图 19.15</a> 给出了一个螯合物的例子。血红蛋白中的血红素配合物是另一个重要例子（<a href="19-2-coordination-chemistry-of-transition-metals#CNX_Chem_19_02_heme" class="autogenerated-content" aria-label="查看图 19.16">图 19.16</a>）。它含有一个具有四个给体原子的多齿配体，与铁配位。</p>'
zh['fs-idp261455600'] = '<p id="fs-idp261455600">当配合物为阳离子或中性分子时，中心金属原子的名称与元素名称拼写完全相同，其后加括号内的罗马数字表示氧化态（<a href="19-2-coordination-chemistry-of-transition-metals#fs-idp99540896" class="autogenerated-content" aria-label="查看表 19.2">表 19.2</a> 和 <a href="19-2-coordination-chemistry-of-transition-metals#fs-idp97436016" class="autogenerated-content" aria-label="查看表 19.3">表 19.3</a>）。当配合物为阴离子时，在金属名称词根后加后缀 -ate，再跟表示氧化态的罗马数字（<a href="19-2-coordination-chemistry-of-transition-metals#fs-idp240256816" class="autogenerated-content" aria-label="查看表 19.4">表 19.4</a>）。有时英文名称不便使用，便采用金属的拉丁名称。例如用 <em data-effect="italics">ferrate</em> 代替 <em data-effect="italics">ironate</em>，<em data-effect="italics">plumbate</em> 代替 <em data-effect="italics">leadate</em>，<em data-effect="italics">stannate</em> 代替 <em data-effect="italics">tinate</em>。金属的氧化态由各配体的电荷及配位化合物的总电荷确定。例如，在 [Cr(H<sub>2</sub>O)<sub>4</sub>Cl<sub>2</sub>]Br 中，配位层（方括号内）带 1+ 电荷，以平衡溴离子；水配体为中性，氯配体为阴离子，各带 1− 电荷。令总电荷等于配体电荷与金属电荷之和：<i>x</i> − 2 = +1，故金属的氧化态 <i>x</i> = 3+。</p>'
zh['fs-idp18845840'] = '<p id="fs-idp18845840">另一类重要的异构体是<span data-type="term" id="term-00014" group-by="o">旋光异构体</span>，也称<span data-type="term" id="term-00015" group-by="e">对映异构体</span>，指两个物体互为精确镜像，却无法叠合使所有部分对齐。也就是说，旋光异构体是不可叠合的镜像。经典例子是双手：左手与右手互为镜像，但不能叠合。旋光异构体在有机化学与生物化学中极为重要，因为生命体系往往只利用其中一种特定异构体。与几何异构体不同，一对旋光异构体具有相同的性质（沸点、极性、溶解度等），仅在对偏振光的作用以及与其他旋光异构体反应时的表现不同。对于配位配合物，许多配位化合物如 [M(en)<sub>3</sub>]<sup>n+</sup>［其中 M<sup>n+</sup> 是中心金属离子，如铁(III)或钴(II)］形成对映异构体，如 <a href="19-2-coordination-chemistry-of-transition-metals#CNX_Chem_19_02_enant" class="autogenerated-content" aria-label="查看图 19.23">图 19.23</a> 所示。这两种异构体与其他旋光异构体反应时表现不同。例如，DNA 螺旋是旋光异构体，自然界存在的构型（右手 DNA）只与 [M(en)<sub>3</sub>]<sup>n+</sup> 的一种异构体结合，而不与另一种结合。</p>'
finish(S, '过渡金属的配位化学', zh)
