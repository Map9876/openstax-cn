# -*- coding: utf-8 -*-
"""B053: 19.3 配位化合物的光谱与磁性质"""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from b053_helpers import tr, tr_fig, common_section, finish

S = '19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds'
D = json.load(open(f'data/books/chemistry-2e/pages/{S}.json'))
BY = {b['id']: b['en'] for b in D['blocks']}
OBJ = [
 '概述晶体场理论（CFT）的基本前提',
 '识别与各种 d 轨道分裂模式相关的分子几何构型',
 '预测所选过渡金属原子或离子分裂后 d 轨道的电子排布',
 '用 CFT 概念解释光谱与磁性质',
]
zh = common_section(S, '19.3', '配位化合物的光谱与磁性质', OBJ)
zh['page_4a918153-5a57-41ce-b908-fc035ade7c1e_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_4a918153-5a57-41ce-b908-fc035ade7c1e_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">19.3</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">配位化合物的光谱与磁性质</span></h2>'
HEADS = {
 'blk-00001': ('晶体场理论', 'h3'),
 'blk-00003': ('高自旋与低自旋配合物', 'h4'),
 'blk-00005': ('解答', 'h4'),
 'blk-00007': ('检验你的学习', 'h4'),
 'blk-00009': ('其他几何构型的晶体场理论', 'h4'),
 'blk-00011': ('解答', 'h4'),
 'blk-00013': ('检验你的学习', 'h4'),
 'blk-00015': ('分子与离子的磁矩', 'h3'),
 'blk-00017': ('过渡金属配合物的颜色', 'h3'),
 'blk-00019': ('配合物的颜色', 'h4'),
 'blk-00021': ('解答', 'h4'),
 'blk-00023': ('检验你的学习', 'h4'),
}
for bid,(t,tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{t}</{tag}>'

def put(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs,str) else pairs
def fig(bid, cap):
    zh[bid] = tr_fig(BY[bid], cap)

put('fs-idm91090512', [
 ('The behavior of coordination compounds cannot be adequately explained by the same theories used for main group element chemistry.', '配位化合物的行为无法用解释主族元素化学的同样理论充分说明。'),
 ('The observed geometries of coordination complexes are not consistent with hybridized orbitals on the central metal overlapping with ligand orbitals, as would be predicted by valence bond theory.', '观察到的配位配合物几何构型，与价键理论所预测的中心金属杂化轨道同配体轨道重叠并不一致。'),
 ('The observed colors indicate that the d orbitals often occur at different energy levels rather than all being degenerate, that is, of equal energy, as are the three p orbitals.', '观察到的颜色表明，d 轨道常处于不同能级，而非像三个 p 轨道那样全部简并（能量相等）。'),
 ('To explain the stabilities, structures, colors, and magnetic properties of transition metal complexes, a different bonding model has been developed.', '为解释过渡金属配合物的稳定性、结构、颜色与磁性质，人们建立了另一种成键模型。'),
 ('Just as valence bond theory explains many aspects of bonding in main group chemistry, crystal field theory is useful in understanding and predicting the behavior of transition metal complexes.', '正如价键理论解释了主族化学成键的许多方面，晶体场理论有助于理解并预测过渡金属配合物的行为。'),
])
put('fs-idm133288048', [
 ('To explain the observed behavior of transition metal complexes (such as how colors arise), a model involving electrostatic interactions between the electrons from the ligands and the electrons in the unhybridized d orbitals of the central metal atom has been developed.', '为解释过渡金属配合物观察到的行为（如颜色如何产生），人们建立了配体电子与中心金属原子未杂化 d 轨道电子之间静电相互作用的模型。'),
 ('This electrostatic model is ', '这一静电模型即'),
 ('crystal field theory (CFT)', '晶体场理论（CFT）'),
 ('. It allows us to understand, interpret, and predict the colors, magnetic behavior, and some structures of coordination compounds of transition metals.', '。它使我们能够理解、阐释并预测过渡金属配位化合物的颜色、磁行为及部分结构。'),
])
put('fs-idm89530000', [
 ('CFT focuses on the nonbonding electrons on the central metal ion in coordination complexes not on the metal-ligand bonds.', 'CFT 关注配位配合物中中心金属离子上的非键电子，而非金属—配体键。'),
 ('Like valence bond theory, CFT tells only part of the story of the behavior of complexes. However, it tells the part that valence bond theory does not.', '与价键理论一样，CFT 只揭示了配合物行为的一部分，但恰好补足了价键理论未涉及的部分。'),
 ('In its pure form, CFT ignores any covalent bonding between ligands and metal ions. Both the ligand and the metal are treated as infinitesimally small point charges.', '在纯粹形式下，CFT 忽略配体与金属离子之间的任何共价成键，将配体和金属都视为无限小的点电荷。'),
])
put('fs-idm52652048', [
 ('All electrons are negative, so the electrons donated from the ligands will repel the electrons of the central metal.', '所有电子均带负电，因此配体提供的电子会排斥中心金属的电子。'),
 ('Let us consider the behavior of the electrons in the unhybridized d orbitals in an octahedral complex.', '考察八面体配合物中未杂化 d 轨道电子的行为。'),
 ('The five d orbitals consist of lobe-shaped regions and are arranged in space, as shown in ', '五个 d 轨道由瓣状区域构成，在空间中的排布如'),
 ('Figure 19.33', '图 19.33'),
 ('In an octahedral complex, the six ligands coordinate along the axes.', '所示。在八面体配合物中，六个配体沿坐标轴方向配位。'),
 ('View Figure 19.33', '查看图 19.33'),
])
put('fs-idm103130128', '气相中未配位的金属离子，其电子按洪特规则分布在五个 d 轨道中，因为这些轨道能量相同。然而当配体与金属离子配位时，d 轨道的能量不再相同。')
put('fs-idm39708976', [
 ('In octahedral complexes, the lobes in two of the five d orbitals, the ', '在八面体配合物中，五个 d 轨道中有两个轨道的波瓣指向配体（'),
 (' orbitals, point toward the ligands (', '，'),
 ('Figure 19.33', '图 19.33'),
 ('These two orbitals are called the ', '）。这两个轨道称为'),
 (' orbitals (the symbol actually refers to the symmetry of the orbitals, but we will use it as a convenient name for these two orbitals in an octahedral complex).', ' 轨道（该符号实际指轨道的对称性，此处仅用作八面体配合物中这两个轨道的简便名称）。'),
 ('The other three orbitals, the d', '其余三个轨道 d'),
 (', have lobes that point between the ligands and are called the ', ' 的波瓣指向配体之间，称为'),
 (' orbitals (again, the symbol really refers to the symmetry of the orbitals).', ' 轨道（同样，该符号实际指轨道对称性）。'),
 ('As six ligands approach the metal ion along the axes of the octahedron, their point charges repel the electrons in the d orbitals of the metal ion.', '当六个配体沿八面体各轴靠近金属离子时，其点电荷排斥金属离子 d 轨道中的电子。'),
 ('However, the repulsions between the electrons in the ', '然而，'),
 (' orbitals and the ligands are greater than the repulsions between the electrons in the ', ' 轨道电子与配体之间的排斥，大于 '),
 (' orbitals and the ligands.', ' 轨道电子与配体之间的排斥。'),
 ('This is because the lobes of the ', '这是因为 '),
 (' orbitals point directly at the ligands, whereas the lobes of the ', ' 轨道的波瓣直接指向配体，而 '),
 (' orbitals point between them.', ' 轨道的波瓣指向配体之间。'),
 ('Thus, electrons in the ', '因此，八面体配合物中 '),
 (' orbitals of the metal ion in an octahedral complex have higher potential energies than those of electrons in the ', ' 轨道中的电子势能高于 '),
 (' orbitals.', ' 轨道中的电子。'),
 ('The difference in energy may be represented as shown in ', '这一能量差可表示为'),
 ('Figure 19.34', '图 19.34'),
 ('View Figure 19.33', '查看图 19.33'),
 ('View Figure 19.34', '查看图 19.34'),
])
put('fs-idm71803888', [
 ('The difference in energy between the ', ' '),
 (' and the ', ' 与 '),
 (' orbitals is called the crystal field splitting and is symbolized by Δ', ' 轨道之间的能量差称为晶体场分裂，记作 Δ'),
 (', where ', '，其中 '),
 (' stands for octahedral.', ' 表示八面体。'),
])
put('fs-idm102136864', [
 ('The magnitude of Δ', 'Δ'),
 (' depends on many factors, including the nature of the six ligands located around the central metal ion, the charge on the metal, and whether the metal is using 3', ' 的大小取决于许多因素，包括中心金属离子周围六个配体的性质、金属所带电荷，以及金属使用的是 3'),
 (' orbitals. Different ligands produce different crystal field splittings.', '、4'),
 (' orbitals. Different ligands produce different crystal field splittings.', ' 还是 5'),
 (' orbitals. Different ligands produce different crystal field splittings.', ' 轨道。不同配体产生不同的晶体场分裂。'),
 ('The increasing crystal field splitting produced by ligands is expressed in the ', '配体所致晶体场分裂由小到大的顺序称为'),
 ('spectrochemical series', '光谱化学序列'),
 (', a short version of which is given here:', '，简表如下：'),
])
put('fs-idm118198736', [
 ('In this series, ligands on the left cause small crystal field splittings and are ', '在此序列中，左侧配体引起较小的晶体场分裂，称为'),
 ('weak-field ligands', '弱场配体'),
 (', whereas those on the right cause larger splittings and are ', '，而右侧配体引起较大分裂，称为'),
 ('strong-field ligands', '强场配体'),
 ('Thus, the Δ', '因此，含碘配体（I'),
 (' value for an octahedral complex with iodide ligands (I', '）的八面体配合物的 Δ'),
 (') is much smaller than the Δ', ' 值远小于同一金属与氰配体（CN'),
 (' value for the same metal with cyanide ligands (CN', '）配合物的 Δ'),
 ('View Figure 19.34', '查看图 19.34'),
])
put('fs-idm52923792', [
 ('Electrons in the d orbitals follow the aufbau (“filling up”) principle, which says that the orbitals will be filled to give the lowest total energy, just as in main group chemistry.', 'd 轨道中的电子遵循构造原理（“填充”原理），即轨道填充使总能量最低，与主族化学相同。'),
 ('When two electrons occupy the same orbital, the like charges repel each other.', '当两个电子占据同一轨道时，同种电荷相互排斥。'),
 ('The energy needed to pair up two electrons in a single orbital is called the ', '将两个电子成对置于同一轨道所需的能量称为'),
 ('pairing energy (P)', '成对能（P）'),
 ('Electrons will always singly occupy each orbital in a degenerate set before pairing.', '在简并轨道组中，电子总是先单占各轨道，再发生配对。'),
 ('P is similar in magnitude to Δ', 'P 的大小与 Δ'),
 ('. When electrons fill the d orbitals, the relative magnitudes of Δ', ' 相近。电子填充 d 轨道时，Δ'),
 (' and P determine which orbitals will be occupied.', ' 与 P 的相对大小决定哪些轨道被占据。'),
])
put('fs-idm90828912', [
 ('In ', '在 '),
 (', the strong field of six cyanide ligands produces a large Δ', ' 中，六个氰配体的强场产生较大的 Δ'),
 ('Under these conditions, the electrons require less energy to pair than they require to be excited to the ', '此时电子配对所需能量低于激发至 '),
 (' orbitals (Δ', ' 轨道所需能量（Δ'),
 ('The six 3', 'Fe'),
 (' electrons of the ', ' 离子的六个 3'),
 (' ion pair in the three ', ' 电子在三个 '),
 (' orbitals (', ' 轨道中配对（'),
 ('Figure 19.35', '图 19.35'),
 ('Complexes in which the electrons are paired because of the large crystal field splitting are called ', '）。因晶体场分裂较大而使电子配对的配合物称为'),
 ('low-spin complexes', '低自旋配合物'),
 (' because the number of unpaired electrons (spins) is minimized.', '，因为未成对电子（自旋）数降至最少。'),
 ('View Figure 19.35', '查看图 19.35'),
])
put('fs-idm103034960', [
 ('In ', '另一方面，在 '),
 (', on the other hand, the weak field of the water molecules produces only a small crystal field splitting (Δ', ' 中，水分子的弱场仅产生较小的晶体场分裂（Δ'),
 ('Because it requires less energy for the electrons to occupy the ', '由于电子占据 '),
 (' orbitals than to pair together, there will be an electron in each of the five 3', ' 轨道比相互配对所需能量更低，因此在发生配对前，五个 3'),
 (' orbitals before pairing occurs.', ' 轨道中各有一个电子。'),
 ('For the six d electrons on the iron(II) center in ', '对 '),
 (', there will be one pair of electrons and four unpaired electrons (', ' 中铁(II)中心的六个 d 电子，将形成一对电子和四个未成对电子（'),
 ('Figure 19.35', '图 19.35'),
 ('Complexes such as the ', '）。像 '),
 (' ion, in which the electrons are unpaired because the crystal field splitting is not large enough to cause them to pair, are called ', ' 离子这样，因晶体场分裂不足以使电子配对而保持未成对的配合物，称为'),
 ('high-spin complexes', '高自旋配合物'),
 (' because the number of unpaired electrons (spins) is maximized.', '，因为未成对电子（自旋）数达到最大。'),
 ('View Figure 19.35', '查看图 19.35'),
])
put('fs-idm124162784', '类似的推理可说明为何 [Fe(CN)<sub>6</sub>]<sup>3−</sup> 是仅有一个未成对电子的低自旋配合物，而 [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> 和 [FeF<sub>6</sub>]<sup>3−</sup> 都是具有五个未成对电子的高自旋配合物。')
put('fs-idm107549296', '(b) [Cu(en)<sub>2</sub>(H<sub>2</sub>O)<sub>2</sub>]Cl<sub>2</sub>')
put('fs-idm68197776', '(c) Na<sub>3</sub>[Co(NO<sub>2</sub>)<sub>6</sub>]')
put('fs-idm83064688', '(b) Cu<sup>2+</sup> 为 <em data-effect="italics">d</em><sup>9</sup>，因此有一个未成对电子。')
put('fs-idm39483584', '(c) Co<sup>3+</sup> 有 <em data-effect="italics">d</em><sup>6</sup> 价电子，晶体场分裂决定配对数目。亚硝酸根是强场配体，故配合物为低自旋：六个电子全部进入 <em data-effect="italics">t</em><sub>2<em data-effect="italics">g</em></sub> 轨道，未成对电子数为 0。')
put('fs-idp5785504', [
 ('The other common geometry is square planar.', '另一种常见几何构型是平面正方形。'),
 ('It is possible to consider a square planar geometry as an octahedral structure with a pair of ', '可把平面正方形构型看作移去一对 '),
 (' ligands removed.', ' 配体后的八面体结构。'),
 ('The removed ligands are assumed to be on the ', '假定被移去的配体位于 '),
 ('-axis.', ' 轴上。'),
 ('This changes the distribution of the d orbitals, as orbitals on or near the ', '这改变了 d 轨道的能量分布：位于或靠近 '),
 ('-axis become more stable, and those on or near the ', ' 轴的轨道变得更稳定，而位于或靠近 '),
 ('-axes become less stable.', ' 轴的轨道变得更不稳定。'),
 ('This results in the octahedral ', '结果是八面体的 '),
 (' and the ', ' 与 '),
 (' sets splitting and gives a more complicated pattern, as depicted below:', ' 组进一步分裂，给出更复杂的图样，如下所示：'),
])
put('fs-idp59322128', [
 ('Experimental evidence of magnetic measurements supports the theory of high- and low-spin complexes.', '磁测量实验证据支持高自旋与低自旋配合物理论。'),
 ('Remember that molecules such as O', '请记住，像 O'),
 (' that contain unpaired electrons are paramagnetic. Paramagnetic substances are attracted to magnetic fields.', ' 这样含未成对电子的分子是顺磁性的，顺磁性物质会被磁场吸引。'),
 ('Many transition metal complexes have unpaired electrons and hence are paramagnetic.', '许多过渡金属配合物含未成对电子，因而呈顺磁性。'),
 ('Molecules such as N', '像 N'),
 (' and ions such as Na', ' 这样的分子以及 Na'),
 (' and ', ' 和 '),
 (' that contain no unpaired electrons are diamagnetic. Diamagnetic substances have a slight tendency to be repelled by magnetic fields.', ' 等不含未成对电子的离子是抗磁性的，抗磁性物质有被磁场轻微排斥的倾向。'),
])
put('fs-idm81753104', '当原子或分子吸收适当频率的光时，其电子被激发到更高能轨道。对许多主族原子和分子，吸收的光子位于电磁波谱的紫外区，人眼无法察觉。对配位化合物而言，d 轨道之间的能量差常使其能吸收可见光区的光子。')
put('fs-idm22856880', [
 ('The human eye perceives a mixture of all the colors, in the proportions present in sunlight, as white light.', '人眼将按日光比例混合的所有颜色感知为白光。'),
 ('Complementary colors, those located across from each other on a color wheel, are also used in color vision.', '互补色（色轮上彼此相对的颜色）也用于色觉描述。'),
 ('The eye perceives a mixture of two complementary colors, in the proper proportions, as white light.', '按适当比例混合的两种互补色，人眼感知为白光。'),
 ('Likewise, when a color is missing from white light, the eye sees its complement.', '同样，当白光中缺少某一种颜色时，人眼看到其补色。'),
 ('For example, when red photons are absorbed from white light, the eyes see the color green.', '例如，从白光中吸收红色光子时，眼睛看到绿色。'),
 ('When violet photons are removed from white light, the eyes see lemon yellow.', '移除紫色光子时，眼睛看到柠檬黄色。'),
 ('The blue color of the [Cu(NH', '[Cu(NH'),
 ('] ion results because this ion absorbs orange and red light, leaving the complementary colors of blue and green (', '］离子呈蓝色，是因为该离子吸收橙光和红光，留下互补的蓝光和绿光（'),
 ('Figure 19.37', '图 19.37'),
 ('View Figure 19.37', '查看图 19.37'),
])
put('fs-idm65485312', '由于该配合物吸收 600 nm（橙）至 450 nm（蓝）的光，靛、紫和红波长被透射，因而配合物呈紫色。')
put('fs-idm164326160', [
 ('Small changes in the relative energies of the orbitals that electrons are transitioning between can lead to drastic shifts in the color of light absorbed.', '电子跃迁所涉轨道相对能量的微小变化，可导致吸收光颜色发生显著改变。'),
 ('Therefore, the colors of coordination compounds depend on many factors.', '因此，配位化合物的颜色取决于许多因素。'),
 ('As shown in ', '如'),
 ('Figure 19.38', '图 19.38'),
 (', different aqueous metal ions can have different colors.', ' 所示，不同水合金属离子可呈现不同颜色。'),
 ('In addition, different oxidation states of one metal can produce different colors, as shown for the vanadium complexes in the link below.', '此外，同一金属的不同氧化态也可产生不同颜色，如下方链接中钒配合物所示。'),
 ('View Figure 19.38', '查看图 19.38'),
])
put('fs-idm48256880', [
 ('The specific ligands coordinated to the metal center also influence the color of coordination complexes.', '与金属中心配位的具体配体也会影响配位化合物的颜色。'),
 ('For example, the iron(II) complex [Fe(H', '例如，铁(II)配合物 [Fe(H'),
 (']SO', ']SO'),
 (' appears blue-green because the high-spin complex absorbs photons in the red wavelengths (', ' 呈蓝绿色，因为该高自旋配合物吸收红光波段的光子（'),
 ('Figure 19.39', '图 19.39'),
 ('In contrast, the low-spin iron(II) complex K', '相反，低自旋铁(II)配合物 K'),
 (' appears pale yellow because it absorbs higher-energy violet photons.', ' 吸收能量更高的紫色光子，因而呈淡黄色。'),
 ('View Figure 19.39', '查看图 19.39'),
])
put('fs-idm73744320', [
 ('In general, strong-field ligands cause a large split in the energies of d orbitals of the central metal atom (large Δ', '一般地，强场配体使中心金属原子 d 轨道能量产生较大分裂（Δ'),
 ('). Transition metal coordination compounds with these ligands are yellow, orange, or red because they absorb higher-energy violet or blue light.', ' 较大）。含这类配体的过渡金属配位化合物呈黄、橙或红色，因为它们吸收能量较高的紫光或蓝光。'),
 ('On the other hand, coordination compounds of transition metals with weak-field ligands are often blue-green, blue, or indigo because they absorb lower-energy yellow, orange, or red light.', '另一方面，含弱场配体的过渡金属配位化合物常呈蓝绿、蓝或靛色，因为它们吸收能量较低的黄、橙或红光。'),
])
put('fs-idm243292976', [
 ('A coordination compound of the Cu', 'Cu'),
 (' ion has a d', ' 离子的配位化合物具有 d'),
 (' configuration, and all the ', ' 构型，所有 '),
 (' orbitals are filled.', ' 轨道均已填满。'),
 ('To excite an electron to a higher level, such as the 4', '要把电子激发到更高能级（如 4'),
 (' orbital, photons of very high energy are necessary.', ' 轨道），需要能量很高的光子。'),
 ('This energy corresponds to very short wavelengths in the ultraviolet region of the spectrum.', '该能量对应于光谱紫外区极短的波长。'),
 ('No visible light is absorbed, so the eye sees no change, and the compound appears white or colorless.', '不吸收可见光，因此人眼看不到颜色变化，化合物呈白色或无色。'),
 ('For example, a solution containing [Cu(CN)', '例如，含 [Cu(CN)'),
 (' is colorless.', ' 的溶液是无色的。'),
 ('On the other hand, octahedral Cu', '另一方面，八面体 Cu'),
 (' complexes have a vacancy in the ', ' 配合物在 '),
 (' orbitals, and electrons can be excited to this level.', ' 轨道中有空位，电子可被激发到该能级。'),
 ('The wavelength (energy) of the light absorbed corresponds to the visible part of the spectrum, and Cu', '所吸收光的波长（能量）落在可见光区，因此 Cu'),
 (' complexes are almost always colored—blue, blue-green violet, or yellow (', ' 配合物几乎总是有色的——蓝、蓝绿、紫或黄（'),
 ('Figure 19.40', '图 19.40'),
 ('). Although CFT successfully describes many properties of coordination complexes, molecular orbital explanations (beyond the introductory scope provided here) are required to understand fully the behavior of coordination complexes.', '）。尽管 CFT 成功描述了配位配合物的许多性质，但要全面理解其行为还需分子轨道理论解释（超出本入门范围）。'),
 ('View Figure 19.40', '查看图 19.40'),
])

fig('CNX_Chem_19_03_Dorbital', '图示五个 d 轨道的方向特征。阴影区域表示轨道相位。配体（L）沿各坐标轴配位；为清楚起见，d<sub>x²−y²</sub> 轨道中省略了配体，以便显示坐标轴标签。')
fig('CNX_Chem_19_03_CFSE', '在八面体配合物中，由于配体与指向其方向的 d 轨道相互作用更强，e<sub>g</sub> 轨道相对于 t<sub>2g</sub> 轨道能量升高（不稳定）。')
fig('CNX_Chem_19_03_Lowhigh', '铁(II)配合物在 5 个 d 轨道中有六个电子。无晶体场时轨道简并。对于含强场配体（如 [Fe(CN)<sub>6</sub>]<sup>4−</sup>）的配位配合物，Δ<sub>oct</sub> > P，电子先在较低能的 t<sub>2g</sub> 轨道配对，再占据 e<sub>g</sub> 轨道。对于 H<sub>2</sub>O 等弱场配体，配体场分裂小于成对能（Δ<sub>oct</sub> < P），故电子先单占所有 d 轨道再配对。')
fig('CNX_Chem_19_03_Lightper', '(a) 吸收所有颜色光的物体呈黑色；反射所有颜色光的物体呈白色；吸收除一种以外所有颜色光的物体呈现该未吸收色，如黄色条带；若从白光中吸收其补色（此处为靛色），该条带同样显黄色。(b) 互补色位于色轮正对位置。(c) [Cu(NH<sub>3</sub>)<sub>4</sub>]<sup>2+</sup> 离子溶液吸收红光和橙光，透射光便呈现补色蓝色。')
fig('CNX_Chem_19_03_ColorAq', '稳定离子 Cr<sup>3+</sup>(aq)、Fe<sup>3+</sup>(aq) 和 Co<sup>2+</sup>(aq)（左、中、右）的部分填充 d 轨道产生不同颜色。（来源：Sahar Atwa）')
fig('CNX_Chem_19_03_Feabs', '(a) 六水合硫酸铁(II)与 (b) 六氰合铁(II)酸钾均含 d<sup>6</sup> 铁(II)八面体金属中心，但吸收可见光谱中不同波段的光子。')
fig('CNX_Chem_19_03_Cu', '(a) d<sup>10</sup> 构型的铜(I)配合物（如 CuI）通常无色，而 (b) d<sup>9</sup> 铜(II)配合物（如 Cu(NO<sub>3</sub>)<sub>2</sub>·5H<sub>2</sub>O）色彩鲜艳。')

finish(S, '配位化合物的光谱与磁性质', zh)

# 跨标签残留清理：按完整英文句子/短语在 zh 中替换（保留全部标签）
FIX3 = {
 'fs-idm91090512': [
  ('The observed colors indicate that the d orbitals often occur at different energy levels rather than all being degenerate, that is, of equal energy, as are the three p orbitals.', '观察到的颜色表明，d 轨道常处于不同能级，而非像三个 p 轨道那样全部简并（能量相等）。'),
 ],
 'fs-idm133288048': [
  ('To explain the observed behavior of transition metal complexes (such as how colors arise), a model involving electrostatic interactions between the electrons from the ligands and the electrons in the unhybridized d orbitals of the central metal atom has been developed.', '为解释过渡金属配合物观察到的行为（如颜色如何产生），人们建立了配体电子与中心金属原子未杂化 d 轨道电子之间静电相互作用的模型。'),
  ('This electrostatic model is ', '这一静电模型即'),
  ('crystal field theory (CFT)', '晶体场理论（CFT）'),
 ],
 'fs-idm52652048': [
  ('Let us consider the behavior of the electrons in the unhybridized d orbitals in an octahedral complex. The five d orbitals consist of lobe-shaped regions and are arranged in space, as shown in ', '考察八面体配合物中未杂化 d 轨道电子的行为。五个 d 轨道由瓣状区域构成，在空间中的排布如'),
 ],
 'fs-idm39708976': [
  ('In octahedral complexes, the lobes in two of the five d orbitals, the ', '在八面体配合物中，五个 d 轨道中有两个轨道的波瓣指向配体（'),
  (' and ', ' 和 '),
  (' orbitals, point toward the ligands (', '），'),
  ('These two orbitals are called the ', '这两个轨道称为'),
  (' orbitals (the symbol actually refers to the symmetry of the orbitals, but we will use it as a convenient name for these two orbitals in an octahedral complex).', ' 轨道（该符号实际指轨道的对称性，此处仅用作八面体配合物中这两个轨道的简便名称）。'),
  ('The other three orbitals, the ', '其余三个轨道 '),
  (', have lobes that point between the ligands and are called the ', ' 的波瓣指向配体之间，称为'),
  (' orbitals (again, the symbol really refers to the symmetry of the orbitals).', ' 轨道（同样，该符号实际指轨道对称性）。'),
  ('As six ligands approach the metal ion along the axes of the octahedron, their point charges repel the electrons in the d orbitals of the metal ion.', '当六个配体沿八面体各轴靠近金属离子时，其点电荷排斥金属离子 d 轨道中的电子。'),
  ('However, the repulsions between the electrons in the ', '然而，'),
  (' orbitals (the ', ' 轨道（'),
  (' orbitals) and the ligands are greater than the repulsions between the electrons in the ', ' 轨道）电子与配体之间的排斥，大于 '),
  (' orbitals (the ', ' 轨道（'),
  (' orbitals) and the ligands.', ' 轨道）电子与配体之间的排斥。'),
  ('This is because the lobes of the ', '这是因为 '),
  (' orbitals point directly at the ligands, whereas the lobes of the ', ' 轨道的波瓣直接指向配体，而 '),
  (' orbitals point between them.', ' 轨道的波瓣指向配体之间。'),
  ('Thus, electrons in the ', '因此，八面体配合物中 '),
  (' orbitals of the metal ion in an octahedral complex have higher potential energies than those of electrons in the ', ' 轨道中的电子势能高于 '),
  (' orbitals.', ' 轨道中的电子。'),
  ('The difference in energy may be represented as shown in ', '这一能量差可表示为'),
 ],
 'fs-idm71803888': [
  ('The difference in energy between the ', ''),
  (' and the ', ' 与 '),
  (' orbitals is called the ', ' 轨道之间的能量差称为'),
  ('crystal field splitting', '晶体场分裂'),
  (' and is symbolized by ', '，记作 '),
  (', where oct stands for octahedral.', '，其中 oct 表示八面体。'),
 ],
 'fs-idm52923792': [
  ('Electrons in the d orbitals follow the aufbau (“filling up”) principle, which says that the orbitals will be filled to give the lowest total energy, just as in main group chemistry.', 'd 轨道中的电子遵循构造原理（“填充”原理），即轨道填充使总能量最低，与主族化学相同。'),
  ('pairing energy (P)', '成对能（P）'),
  ('Electrons will always singly occupy each orbital in a degenerate set before pairing.', '在简并轨道组中，电子总是先单占各轨道，再发生配对。'),
  ('P is similar in magnitude to Δ', 'P 的大小与 Δ'),
  ('. When electrons fill the d orbitals, the relative magnitudes of Δ', ' 相近。电子填充 d 轨道时，Δ'),
  (' and P determine which orbitals will be occupied.', ' 与 P 的相对大小决定哪些轨道被占据。'),
 ],
 'fs-idm103034960': [
  ('For the six d electrons on the iron(II) center in ', '对 '),
  (', there will be one pair of electrons and four unpaired electrons (', ' 中铁(II)中心的六个 d 电子，将形成一对电子和四个未成对电子（'),
 ],
 'fs-idp5785504': [
  ('This changes the distribution of the d orbitals, as orbitals on or near the ', '这改变了 d 轨道的能量分布：位于或靠近 '),
  ('-axis become more stable, and those on or near the ', ' 轴的轨道变得更稳定，而位于或靠近 '),
  ('-axes become less stable.', ' 轴的轨道变得更不稳定。'),
 ],
 'fs-idm22856880': [
  ('The blue color of the ', ''),
  (' ion results because this ion absorbs orange and red light, leaving the complementary colors of blue and green (', '］离子呈蓝色，是因为该离子吸收橙光和红光，留下互补的蓝光和绿光（'),
 ],
 'fs-idm73744320': [
  ('In general, strong-field ligands cause a large split in the energies of d orbitals of the central metal atom (large Δ', '一般地，强场配体使中心金属原子 d 轨道能量产生较大分裂（Δ'),
  ('). Transition metal coordination compounds with these ligands are yellow, orange, or red because they absorb higher-energy violet or blue light.', ' 较大）。含这类配体的过渡金属配位化合物呈黄、橙或红色，因为它们吸收能量较高的紫光或蓝光。'),
 ],
 'fs-idm243292976': [
  ('A coordination compound of the Cu', 'Cu'),
  (' ion has a d', ' 离子的配位化合物具有 d'),
  (' configuration, and all the ', ' 构型，所有 '),
  (' orbitals are filled.', ' 轨道均已填满。'),
  ('To excite an electron to a higher level, such as the 4', '要把电子激发到更高能级（如 4'),
  (' orbital, photons of very high energy are necessary.', ' 轨道），需要能量很高的光子。'),
  ('A solution containing ', '例如，含 '),
  (', for example, is colorless.', ' 的溶液是无色的。'),
  ('On the other hand, octahedral Cu', '另一方面，八面体 Cu'),
  (' complexes have a vacancy in the ', ' 配合物在 '),
  (' orbitals, and electrons can be excited to this level.', ' 轨道中有空位，电子可被激发到该能级。'),
  (', and Cu', '，因此 Cu'),
  (' complexes are almost always colored—blue, blue-green violet, or yellow (', ' 配合物几乎总是有色的——蓝、蓝绿、紫或黄（'),
 ],
}
for bid, pairs in FIX3.items():
    z = zh[bid]
    for a,b in pairs:
        if a in z: z = z.replace(a,b)
    zh[bid] = z
finish(S, '配位化合物的光谱与磁性质', zh)

# 终检：跨标签拆断句采用整块中文重建（保留 MathML/链接/术语标签）
FULL3 = {}
def F3(bid, s):
    FULL3[bid] = s
F3('fs-idm91090512', '<p id="fs-idm91090512">配位化合物的行为无法用解释主族元素化学的同样理论充分说明。观察到的配位配合物几何构型，与价键理论所预测的中心金属杂化轨道同配体轨道重叠并不一致。观察到的颜色表明，d 轨道常处于不同能级，而非像三个 p 轨道那样全部简并（能量相等）。为解释过渡金属配合物的稳定性、结构、颜色与磁性质，人们建立了另一种成键模型。正如价键理论解释了主族化学成键的许多方面，晶体场理论有助于理解并预测过渡金属配合物的行为。</p>')
F3('fs-idm133288048', '<p id="fs-idm133288048">为解释过渡金属配合物观察到的行为（如颜色如何产生），人们建立了配体电子与中心金属原子未杂化 d 轨道电子之间静电相互作用的模型。这一静电模型即<span data-type="term" id="term-00001" group-by="c">晶体场理论（CFT）</span>。它使我们能够理解、阐释并预测过渡金属配位化合物的颜色、磁行为及部分结构。</p>')
F3('fs-idm52652048', '<p id="fs-idm52652048">所有电子均带负电，因此配体提供的电子会排斥中心金属的电子。考察八面体配合物中未杂化 d 轨道电子的行为。五个 d 轨道由瓣状区域构成，在空间中的排布如<a href="19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds#CNX_Chem_19_03_Dorbital" class="autogenerated-content" aria-label="查看图 19.33">图 19.33</a> 所示。在八面体配合物中，六个配体沿坐标轴方向配位。</p>')
F3('fs-idm39708976', '<p id="fs-idm39708976">在八面体配合物中，五个 d 轨道中有两个轨道的波瓣指向配体（<a href="19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds#CNX_Chem_19_03_Dorbital" class="autogenerated-content" aria-label="查看图 19.33">图 19.33</a>）。这两个轨道称为<span data-type="term" id="term-00002" group-by="e"><em data-effect="italics">e</em><sub><em data-effect="italics">g</em></sub> 轨道</span>（该符号实际指轨道对称性，此处仅用作八面体配合物中这两个轨道的简便名称）。其余三个轨道 d<sub>xy</sub>、d<sub>xz</sub> 和 d<sub>yz</sub> 的波瓣指向配体之间，称为<span data-type="term" id="term-00003" group-by="t"><em data-effect="italics">t</em><sub>2<em data-effect="italics">g</em></sub> 轨道</span>（同样，该符号实际指轨道对称性）。当六个配体沿八面体各轴靠近金属离子时，其点电荷排斥金属离子 d 轨道中的电子。然而，e<sub>g</sub> 轨道电子与配体之间的排斥大于 t<sub>2g</sub> 轨道电子与配体之间的排斥，因为 e<sub>g</sub> 轨道的波瓣直接指向配体，而 t<sub>2g</sub> 轨道的波瓣指向配体之间。因此，八面体配合物中 e<sub>g</sub> 轨道电子的势能高于 t<sub>2g</sub> 轨道电子。这一能量差可表示为<a href="19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds#CNX_Chem_19_03_CFSE" class="autogenerated-content" aria-label="查看图 19.34">图 19.34</a> 所示。</p>')
F3('fs-idm52923792', '<p id="fs-idm52923792">d 轨道中的电子遵循构造原理（“填充”原理），即轨道填充使总能量最低，与主族化学相同。当两个电子占据同一轨道时，同种电荷相互排斥。将两个电子成对置于同一轨道所需的能量称为<span data-type="term" id="term-00009" group-by="p">成对能（P）</span>。在简并轨道组中，电子总是先单占各轨道，再发生配对。P 的大小与 Δ<sub>oct</sub> 相近。电子填充 d 轨道时，Δ<sub>oct</sub> 与 P 的相对大小决定哪些轨道被占据。</p>')
F3('fs-idm103034960', '<p id="fs-idm103034960">另一方面，在 [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> 中，水分子的弱场仅产生较小的晶体场分裂（Δ<sub>oct</sub> &lt; P）。由于电子占据 e<sub>g</sub> 轨道比相互配对所需能量更低，因此在发生配对前，五个 3d 轨道中各有一个电子。对 [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> 中铁(II)中心的六个 d 电子，将形成一对电子和四个未成对电子（<a href="19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds#CNX_Chem_19_03_Lowhigh" class="autogenerated-content" aria-label="查看图 19.35">图 19.35</a>）。像 [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> 离子这样，因晶体场分裂不足以使电子配对而保持未成对的配合物，称为<span data-type="term" id="term-00011" group-by="h">高自旋配合物</span>，因为未成对电子（自旋）数达到最大。</p>')
F3('fs-idp5785504', '<p id="fs-idp5785504">另一种常见几何构型是平面正方形。可把平面正方形构型看作移去一对反式（<em data-effect="italics">trans</em>）配体后的八面体结构，被移去的配体假定位于 <em data-effect="italics">z</em> 轴上。这改变了 d 轨道的能量分布：位于或靠近 <em data-effect="italics">z</em> 轴的轨道变得更稳定，而位于或靠近 <em data-effect="italics">x</em> 或 <em data-effect="italics">y</em> 轴的轨道变得更不稳定。结果是八面体的 t<sub>2g</sub> 与 e<sub>g</sub> 组进一步分裂，给出更复杂的图样，如下所示：</p>')
F3('fs-idm73744320', '<p id="fs-idm73744320">一般地，强场配体使中心金属原子 d 轨道能量产生较大分裂（Δ<sub>oct</sub> 较大）。含这类配体的过渡金属配位化合物呈黄、橙或红色，因为它们吸收能量较高的紫光或蓝光。另一方面，含弱场配体的过渡金属配位化合物常呈蓝绿、蓝或靛色，因为它们吸收能量较低的黄、橙或红光。</p>')
F3('fs-idm243292976', '<p id="fs-idm243292976">Cu<sup>+</sup> 离子的配位化合物具有 d<sup>10</sup> 构型，所有 e<sub>g</sub> 轨道均已填满。要把电子激发到更高能级（如 4p 轨道），需要能量很高的光子，该能量对应于光谱紫外区极短的波长。不吸收可见光，因此人眼看不到颜色变化，化合物呈白色或无色。例如，含 [Cu(CN)<sub>2</sub>]<sup>−</sup> 的溶液是无色的。另一方面，八面体 Cu<sup>2+</sup> 配合物在 e<sub>g</sub> 轨道中有空位，电子可被激发到该能级。所吸收光的波长（能量）落在可见光区，因此 Cu<sup>2+</sup> 配合物几乎总是有色的——蓝、蓝绿、紫或黄（<a href="19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds#CNX_Chem_19_03_Cu" class="autogenerated-content" aria-label="查看图 19.40">图 19.40</a>）。尽管 CFT 成功描述了配位配合物的许多性质，但要全面理解其行为还需分子轨道理论解释（超出本入门范围）。</p>')
zh.update(FULL3)
finish(S, '配位化合物的光谱与磁性质', zh)
