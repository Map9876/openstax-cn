# -*- coding: utf-8 -*-
"""B056 chapter-1..9 全量逐块中文化：按英文文本节点精确替换，保留全部 HTML/MathML/图片。"""
import re, sys
sys.path.insert(0, 'tools/translations')
from b056_core import load_page, tr_all, title_block, kicker, finish

# 高优先短语/句子（先替换）
SENT = [
 # ch2
 ('The starting materials consist of one green sphere and two blue spheres. The products consist of two green spheres and two blue spheres. This violates Dalton’s postulate that that atoms are not created during a chemical change, but are merely redistributed.',
  '起始物由一个绿色球和两个蓝色球组成，产物由两个绿色球和两个蓝色球组成。这违反了道尔顿的假设：化学变化中原子不会被创造，只是重新排列。'),
 ('This statement violates Dalton’s fourth postulate: In a given compound, the numbers of atoms of each type (and thus also the percentage) always have the same ratio.',
  '这一说法违反了道尔顿第四条假设：在给定化合物中，各类原子的数目（因而质量百分比）始终具有固定比例。'),
 ('Dalton originally thought that all atoms of a particular element had identical properties, including mass. Thus, the concept of isotopes, in which an element has different masses, was a violation of the original idea. To account for the existence of isotopes, the second postulate of his atomic theory was modified to state that atoms of the same element must have identical chemical properties.',
  '道尔顿最初认为同一种元素的所有原子性质（包括质量）完全相同。因此，同一元素可具有不同质量的同位素概念与最初设想相冲突。为解释同位素的存在，其原子论第二条假设被修改为：同种元素的原子必须具有相同的化学性质。'),
 ('Both are subatomic particles that reside in an atom’s nucleus. Both have approximately the same mass. Protons are positively charged, whereas neutrons are uncharged.',
  '二者都是位于原子核内的亚原子粒子，质量大致相同。质子带正电，中子不带电。'),
 ('The Rutherford atom has a small, positively charged nucleus, so most α particles will pass through empty space far from the nucleus and be undeflected. Those α particles that pass near the nucleus will be deflected from their paths due to positive-positive repulsion. The more directly toward the nucleus the α particles are headed, the larger the deflection angle will be.',
  '卢瑟福原子模型有一个很小的带正电原子核，因此大多数 α 粒子会穿过远离原子核的空旷区域而不发生偏转。靠近原子核的 α 粒子会因同号电荷相斥而偏离原路径；越是对准原子核入射，偏转角越大。'),
 ('Higher-energy α particles that pass near the nucleus will still undergo deflection, but the faster they travel, the less the expected angle of deflection.',
  '能量较高的 α 粒子经过核附近时仍会偏转，但速度越快，在核附近停留时间越短，偏转越小。'),
 ('This atom contains six protons and six neutrons. There are six electrons in a neutral',
  '该原子含 6 个质子和 6 个中子；中性的'),
 ('atom. The net charge of such a neutral atom is zero, and the mass number is 12.',
  '原子含 6 个电子。这种中性原子的净电荷为零，质量数为 12。'),
 ('The preceding answers are correct.', '上述答案是正确的。'),
 ('The atom will be stable since C-12 is a stable isotope of carbon.', '该原子稳定，因为碳-12 是碳的稳定同位素。'),
 ('The preceding answer is correct. Other answers for this exercise are possible if a different element of isotope is chosen.',
  '上述答案是正确的。若选择其他元素或同位素，本题也可有其他答案。'),
 ('(a) Lithium-6 contains three protons, three neutrons, and three electrons. The isotope symbol is',
  '(a) 锂-6 含 3 个质子、3 个中子和 3 个电子。同位素符号为'),
 ('(a) Iron, 26 protons, 24 electrons, and 32 neutrons; (b) iodine, 53 protons, 54 electrons, and 74 neutrons',
  '(a) 铁：26 个质子、24 个电子、32 个中子；(b) 碘：53 个质子、54 个电子、74 个中子'),
 ('(a) 3 protons, 3 electrons, 4 neutrons; (b) 52 protons, 52 electrons, 73 neutrons; (c) 47 protons, 47 electrons, 62 neutrons; (d) 7 protons, 7 electrons, 8 neutrons; (e) 15 protons, 15 electrons, 16 neutrons',
  '(a) 3 个质子、3 个电子、4 个中子；(b) 52 个质子、52 个电子、73 个中子；(c) 47 个质子、47 个电子、62 个中子；(d) 7 个质子、7 个电子、8 个中子；(e) 15 个质子、15 个电子、16 个中子'),
 ('Let us use neon as an example. Since there are three isotopes, there is no way to be sure to accurately predict the abundances to make the total of 20.18 amu average atomic mass.',
  '以氖为例。由于有三种同位素，无法确证各丰度以恰好得到 20.18 amu 的平均原子质量。'),
 ('Let us guess that the abundances are 9% Ne-22, 91% Ne-20, and only a trace of Ne-21. The average mass would be 20.18 amu.',
  '不妨猜测丰度为 9% 氖-22、91% 氖-20 和极微量氖-21，此时平均质量为 20.18 amu。'),
 ('Checking the nature’s mix of isotopes shows that the abundances are 90.48% Ne-20, 9.25% Ne-22, and 0.27% Ne-21, so our guessed amounts have to be slightly adjusted.',
  '核对天然同位素组成可知，丰度实际为 90.48% 氖-20、9.25% 氖-22 和 0.27% 氖-21，因此猜测值需稍作调整。'),
 ('(of 10.0129 amu isotope)', '(10.0129 amu 同位素)'),
 ('The symbol for the element oxygen, O, represents both the element and one atom of oxygen.',
  '氧的元素符号 O 既表示氧元素，也表示一个氧原子。'),
 ('A molecule of oxygen,', '一个氧分子'),
 ('contains two oxygen atoms; the subscript 2 in the formula must be used to distinguish the diatomic molecule from two single oxygen atoms.',
  '含两个氧原子；化学式中必须用下标 2 来区分双原子分子与两个单独的氧原子。'),
 ('(a) ethanol (b) methoxymethane, more commonly known as dimethyl ether (c) These molecules have the same chemical composition (types and number of atoms) but different chemical structures. They are structural isomers.',
  '(a) 乙醇；(b) 甲氧基甲烷，通常称二甲醚；(c) 这些分子具有相同的化学组成（原子种类和数目），但化学结构不同，互为结构异构体。'),
 ('(a) metal, inner transition metal;', '(a) 金属，内过渡金属；'),
 ('(b) nonmetal, representative element;', '(b) 非金属，主族元素；'),
 ('(c) metal, representative element;', '(c) 金属，主族元素；'),
 ('(d) nonmetal, representative element;', '(d) 非金属，主族元素；'),
 ('(e) metal, transition metal;', '(e) 金属，过渡金属；'),
 ('(f) metal, inner transition metal;', '(f) 金属，内过渡金属；'),
 ('(g) metal, transition metal;', '(g) 金属，过渡金属；'),
 ('(h) nonmetal, representative element;', '(h) 非金属，主族元素；'),
 ('(i) nonmetal, representative element;', '(i) 非金属，主族元素；'),
 ('(j) metal, representative element', '(j) 金属，主族元素'),
 ('(a) chromium(III) oxide;', '(a) 三氧化二铬；'), ('(b) iron(II) chloride;', '(b) 氯化亚铁；'),
 ('(c) chromium(VI) oxide;', '(c) 三氧化铬；'), ('(d) titanium(IV) chloride;', '(d) 四氯化钛；'),
 ('(e) cobalt(II) chloride hexahydrate;', '(e) 六水合氯化钴；'),
 ('(f) molybdenum(IV) sulfide', '(f) 二硫化钼'),
 ('(a) manganese(IV) oxide;', '(a) 二氧化锰；'), ('(b) mercury(I) chloride;', '(b) 氯化亚汞；'),
 ('(c) iron(III) nitrate;', '(c) 硝酸铁；'), ('(d) titanium(IV) chloride;', '(d) 四氯化钛；'),
 ('(e) copper(II) bromide', '(e) 溴化铜'),
 ('(a) cesium chloride;', '(a) 氯化铯；'), ('(b) barium oxide;', '(b) 氧化钡；'),
 ('(c) potassium sulfide;', '(c) 硫化钾；'), ('(d) beryllium chloride;', '(d) 氯化铍；'),
 ('(e) hydrogen bromide;', '(e) 溴化氢；'), ('(f) aluminum fluoride', '(f) 氟化铝'),
 ('(a) krypton,', '(a) 氪，'), ('(b) calcium,', '(b) 钙，'), ('(c) fluorine,', '(c) 氟，'), ('(d) tellurium,', '(d) 碲，'),
 # ch3
 ('Formic acid. Its formula has twice as many oxygen atoms as the other two compounds (one each). Therefore, 0.60 mol of formic acid would be equivalent to 1.20 mol of a compound containing a single oxygen atom.',
  '甲酸。其分子中的氧原子数是另外两种化合物（各含一个氧原子）的两倍。因此 0.60 mol 甲酸相当于 1.20 mol 只含一个氧原子的化合物。'),
 ('The two masses have the same numerical value, but the units are different: The molecular mass is the mass of 1 molecule while the molar mass is the mass of 6.022 × × 10 23 molecules.',
  '这两个质量的数值相同，但单位不同：分子质量是一个分子的质量，而摩尔质量是 6.022 × × 10 23 个分子的质量。'),
 ('The Al 2 S 3 sample thus contains the greatest mass of Al.', '因此 Al 2 S 3 样品中铝的质量最大。'),
 ('20.0 g H 2 O represents the least number of molecules since it has the least number of moles.',
  '20.0 g H 2 O 所含分子数最少，因为它的摩尔数最少。'),
 ('We need to know the number of moles of sulfuric acid dissolved in the solution and the volume of the solution.',
  '需要知道溶液中所溶硫酸的摩尔数以及溶液的体积。'),
 ('determine the number of moles of glucose in 0.500 L of solution; determine the molar mass of glucose; determine the mass of glucose from the number of moles and its molar mass;',
  '求 0.500 L 溶液中葡萄糖的摩尔数；求葡萄糖的摩尔质量；由摩尔数和摩尔质量求葡萄糖的质量；'),
 ('Determine the molar mass of KMnO 4 ; determine the number of moles of KMnO 4 in the solution; from the number of moles and the volume of solution, determine the molarity;',
  '求 KMnO 4 的摩尔质量；求溶液中 KMnO 4 的摩尔数；由摩尔数和溶液体积求物质的量浓度；'),
 ('This equation can be rearranged to isolate mass 1 and the given quantities substituted into this equation.',
  '可将该方程变形以解出 mass 1，再代入已知量。'),
 ('servings, or about 1 serving.', '份，约 1 份。'),
 # ch5
 ('The temperature of 1 gram of burning wood is approximately the same for both a match and a bonfire. This is an intensive property and depends on the material (wood). However, the overall amount of produced heat depends on the amount of material; this is an extensive property. The amount of wood in a bonfire is much greater than that in a match; the total amount of produced heat is also much greater, which is why we can sit around a bonfire to stay warm, but a match would not provide enough heat to keep us from getting cold.',
  '一根火柴和一堆篝火中，每 1 克燃烧木材的温度大致相同。这是强度性质，取决于材料（木材）本身。然而产生的总热量取决于材料的量，这是广度性质。篝火中的木材远多于火柴，总放热量也大得多，所以人们可以围坐篝火取暖，而一根火柴提供的热量远远不够。'),
 ('Heat capacity refers to the heat required to raise the temperature of the mass of the substance 1 degree; specific heat refers to the heat required to raise the temperature of 1 gram of the substance 1 degree. Thus, heat capacity is an extensive property, and specific heat is an intensive one.',
  '热容指使一定质量的物质升高 1 度所需的热量；比热容指使 1 克物质升高 1 度所需的热量。因此热容是广度性质，比热容是强度性质。'),
 ('We assume that the density of water is 1.0 g/cm 3 (1 g/mL) and that it takes as much energy to keep the water at 85 °F as to heat it from 72 °F to 85 °F. We also assume that only the water is going to be heated.',
  '假设水的密度为 1.0 g/cm 3（1 g/mL），且把水维持在 85 °F 所需能量与将其从 72 °F 加热到 85 °F 相同；同时假设只有水被加热。'),
 ('more heat would be lost to the coffee cup and the environment and so Δ T for the water would be lesser and the calculated q would be lesser',
  '更多热量会散失到咖啡杯和环境中，因而水的 Δ T 更小，算得的 q 也更小'),
 ('since both q solution and q calorimeter are negative, including the latter term ( q rxn ) will yield a greater value for the heat of the dissolution',
  '由于 q solution 和 q calorimeter 均为负值，纳入后一项后所得 q rxn 对应更大的溶解热数值'),
 ('The temperature of the coffee will drop 1 degree.', '咖啡的温度将下降 1 度。'),
 ('The heat produced shows that the reaction is exothermic.', '放出的热量表明该反应为放热反应。'),
 ('Since the mass and the heat capacity of the solution is approximately equal to that of the water, the two-fold increase in the amount of water leads to a two-fold decrease of the temperature change.',
  '由于溶液的质量和热容近似等于水的质量和热容，水量加倍使温度变化减半。'),
 ('The enthalpy change of the indicated reaction is for exactly 1 mol HCL and 1 mol NaOH; the heat in the example is produced by 0.0500 mol HCl and 0.0500 mol NaOH.',
  '所示反应的焓变对应恰好 1 mol HCl 与 1 mol NaOH；示例中的热量由 0.0500 mol HCl 与 0.0500 mol NaOH 反应产生。'),
 ('On the assumption that the best rocket fuel is the one that gives off the most heat, B 2 H 6 is the prime candidate.',
  '若假定放热最多的火箭燃料最佳，则 B 2 H 6 是首选。'),
 ('Copper is a likely candidate.', '铜很可能是候选材料。'),
 # ch6
 ('If the requirements of classical electromagnetic theory that electrons in such orbits would emit electromagnetic radiation are ignored, such atoms would be stable.',
  '若忽略经典电磁理论中关于此类轨道上的电子会辐射电磁波的要求，这样的原子便可以是稳定的。'),
 ('The Bohr model assumes that the electrons move in circular orbits that have quantized energies, angular momentum, and radii that are specified by a single quantum number, n = 1, 2, 3, …, but this quantization is an ad hoc assumption made by Bohr to incorporate quantization into an essentially classical mechanics description of the atom.',
  '玻尔模型假设电子在圆轨道上运动，其能量、角动量和半径由单一量子数 n = 1, 2, 3, … 决定并量子化；但这种量子化是玻尔为在本质上是经典力学的原子描述中引入量子化而作的特设假设。'),
 ('Both involve a relatively heavy nucleus with electrons moving around it, although strictly speaking, the Bohr model works only for one-electron atoms or ions.',
  '两者都涉及一个较重的原子核以及绕核运动的电子，不过严格来说，玻尔模型只适用于单电子原子或离子。'),
 ('Both models have a central positively charged nucleus with electrons moving about the nucleus in accordance with the Coulomb electrostatic potential.',
  '两个模型都有位于中心的带正电原子核，电子按照库仑静电势绕核运动。'),
 ('n determines the general range for the value of energy and the probable distances that the electron can be from the nucleus.',
  'n 决定能量值的大致范围以及电子离核的可能距离。'),
 ('determines the orientation of the orbitals of the same l value with respect to one another.',
  '决定相同 l 值的各轨道彼此之间的取向。'),
 ('determines the spin of an electron.', '决定电子的自旋。'),
 ('The charge on the ion.', '离子所带的电荷。'),
 ('Although both (b) and (c) are correct, (e) encompasses both and is the best answer.',
  '虽然 (b) 和 (c) 都正确，但 (e) 涵盖了二者，是最佳答案。'),
 ('Co has', 'Co 有'), ('I has', 'I 有'),
 ('For example,', '例如，'), ('IE 1', '第一电离能 IE 1'),
 ('Energy mol −1 =', '每摩尔能量 ='), ('The color of (a) is red; (b) is blue.', '(a) 为红色；(b) 为蓝色。'),
 ('Red:', '红色：'), ('Green:', '绿色：'), ('Blue:', '蓝色：'),
 ('Somewhat different numbers are also possible.', '数值略有差异也可接受。'),
 ('; no', '；否'),
 ('The spectrum consists of colored lines, at least one of which (probably the brightest) is red.',
  '该光谱由彩色谱线组成，其中至少一条（很可能是最亮的一条）为红色。'),
 ('Quantized energy means that the electrons can possess only certain discrete energy values; values between those quantized values are not permitted.',
  '能量量子化意味着电子只能具有某些分立的能量值，不能取这些量子化值之间的数值。'),
 # ch7
 ('Two valence electrons per Pb atom are transferred to Cl atoms; the resulting Pb 2+ ion has a 6 s 2 valence shell configuration. Two of the valence electrons in the HCl molecule are shared, and the other six are located on the Cl atom as lone pairs of electrons.',
  '每个 Pb 原子把两个价电子转移给 Cl 原子；所得 Pb 2+ 离子的价电子层排布为 6 s 2 。HCl 分子中有两个价电子被共用，其余六个以孤对电子形式位于 Cl 原子上。'),
 ('CO has the strongest carbon-oxygen bond because there is a triple bond joining C and O. CO 2 has double bonds.',
  'CO 的碳氧键最强，因为 C 与 O 之间为三键；CO 2 中为双键。'),
 ('When two electrons are removed from the valence shell, the Ca radius loses the outermost energy level and reverts to the lower n = 3 level, which is much smaller in radius.',
  '失去价电子层的两个电子后，Ca 失去最外能级，回到半径小得多的 n = 3 能级。'),
 ('The +2 charge on calcium pulls the oxygen much closer compared with K, thereby increasing the lattice energy relative to a less charged ion.',
  '与 K 相比，钙的 +2 电荷把氧拉得更近，从而比电荷较低的离子产生更大的晶格能。'),
 ('both ions in MgO have twice the charge of the ions in LiF; the bond length is very similar and both have the same structure; a quadrupling of the energy is expected based on the equation for lattice energy',
  'MgO 中两种离子的电荷都是 LiF 中离子的两倍；键长非常接近且结构相同；按晶格能方程，预期能量增大为四倍'),
 ('The placement of the two sets of unpaired electrons in water forces the bonds to assume a tetrahedral arrangement, and the resulting HOH molecule is bent.',
  '水中两组未成对电子的排布迫使键采取四面体取向，因此 HOH 分子呈折线形。'),
 ('The HBeH molecule (in which Be has only two electrons to bond with the two electrons from the hydrogens) must have the electron pairs as far from one another as possible and is therefore linear.',
  'HBeH 分子（Be 只有两个电子与来自两个氢的电子成键）中电子对须尽可能远离，故呈直线形。'),
 ('Space must be provided for each pair of electrons whether they are in a bond or are present as lone pairs.',
  '无论成键电子对还是孤对电子，都需要占据一定空间。'),
 ('Electron-pair geometry considers the placement of all electrons. Molecular structure considers only the bonding-pair geometry.',
  '电子对空间构型考虑所有电子的排布；分子结构只考虑成键电子对的几何构型。'),
 ('As long as the polar bonds are compensated (for example. two identical atoms are found directly across the central atom from one another), the molecule can be nonpolar.',
  '只要极性键彼此抵消（例如中心原子两侧正对处为两个相同原子），分子就可以是非极性的。'),
 ('includes three regions of electron density (all are bonds with no lone pairs); the shape is trigonal planar;',
  '含三个电子密度区域（均为成键电子对，无孤对电子），形状为平面三角形；'),
 ('has only two regions of electron density (all bonds with no lone pairs); the shape is linear',
  '只有两个电子密度区域（均为成键电子对，无孤对电子），形状为直线形'),
 ('The structures are very similar. In the model mode, each electron group occupies the same amount of space, so the bond angle is shown as 109.5°. In the “real” mode, the lone pairs are larger, causing the hydrogens to be compressed. This leads to the smaller angle of 104.5°.',
  '两种结构非常相似。在模型模式中，每个电子基团占据相同空间，因此键角显示为 109.5°；在“真实”模式中，孤对电子占据更大空间，使氢原子受到挤压，从而键角减小为 104.5°。'),
 ('The Lewis structure is made from three units, but the atoms must be rearranged:', '该路易斯结构由三个单元组成，但原子必须重新排列：'),
 ('The molecular dipole points away from the hydrogen atoms.', '分子偶极指向背离氢原子的方向。'),
 ('In this case, the Lewis structure is inadequate to depict the fact that experimental studies have shown two unpaired electrons in each oxygen molecule.',
  '在这种情况下，路易斯结构不足以表示实验研究已证实的每个氧分子含两个未成对电子这一事实。'),
 ('The structure that gives zero formal charges is consistent with the actual structure:', '使形式电荷均为零的结构与实际结构一致：'),
 ('The greater bond energy is in the figure on the left. It is the more stable form.', '左图所示结构的键能更大，因而是更稳定的形式。'),
 ('The S–F bond in SF 4 is stronger.', 'SF 4 中的 S–F 键更强。'), ('The C–C single bonds are longest.', 'C–C 单键最长。'),
 ('NaCl consists of discrete ions arranged in a crystal lattice, not covalently bonded molecules.',
  'NaCl 由排列在晶格中的分立离子组成，并非以共价键结合的分子。'),
 ('P, I, Cl, and O would form anions because they are nonmetals. Mg, In, Cs, Pb, and Co would form cations because they are metals.',
  'P、I、Cl 和 O 是非金属，会形成阴离子；Mg、In、Cs、Pb 和 Co 是金属，会形成阳离子。'),
 ('Each bond includes a sharing of electrons between atoms. Two electrons are shared in a single bond; four electrons are shared in a double bond; and six electrons are shared in a triple bond.',
  '每个键都包含原子间共用电子：单键共用两个电子，双键共用四个电子，三键共用六个电子。'),
 # ch8
 ('Bonding: One σ bond and one π bond. The s orbitals are filled and do not overlap. The p orbitals overlap along the axis to form a σ bond and side-by-side to form the π bond.',
  '成键情况：一个 σ 键和一个 π 键。s 轨道已充满，不参与重叠；p 轨道沿键轴重叠形成 σ 键，肩并肩重叠形成 π 键。'),
 ('No, two of the p orbitals (one on each N) will be oriented end-to-end and will form a σ bond.',
  '否，其中两个 p 轨道（每个 N 上各一个）将头碰头取向并形成 σ 键。'),
 ('Phosphorus and nitrogen can form sp 3 hybrids to form three bonds and hold one lone pair in PF 3 and NF 3 , respectively.',
  '磷和氮均可形成 sp 3 杂化轨道，在 PF 3 和 NF 3 中分别形成三个键并容纳一对孤对电子。'),
 ('However, nitrogen has no valence d orbitals, so it cannot form a set of sp 3 d hybrid orbitals to bind five fluorine atoms in NF 5 .',
  '但氮没有价层 d 轨道，无法形成一组 sp 3 d 杂化轨道来与五个氟原子成键生成 NF 5 。'),
 ('Phosphorus has d orbitals and can bind five fluorine atoms with sp 3 d hybrid orbitals in PF 5 .',
  '磷具有 d 轨道，可在 PF 5 中用 sp 3 d 杂化轨道与五个氟原子成键。'),
 ('The terminal carbon atom uses sp 3 hybrid orbitals, while the central carbon atom is sp hybridized.',
  '端位碳原子采用 sp 3 杂化轨道，中心碳原子为 sp 杂化。'),
 ('Each of the two π bonds is formed by overlap of a 2 p orbital on carbon and a nitrogen 2 p orbital.',
  '两个 π 键各由碳的 2 p 轨道与氮的 2 p 轨道重叠形成。'),
 ('Differences: ψ for an atomic orbital describes the behavior of only one electron at a time based on the atom.',
  '不同点：原子轨道的 ψ 仅基于该原子描述单个电子的行为。'),
 ('Both are orbitals that can contain two electrons.', '二者都是可容纳两个电子的轨道。'),
 ('Yes, fluorine is a smaller atom than Li, so atoms in the 2 s orbital are closer to the nucleus and more stable.',
  '是，氟原子比锂原子小，因此 2 s 轨道中的电子更靠近原子核，也更稳定。'),
 ('N 2 has s-p mixing, so the π orbitals are the last filled in N 2 2+ .',
  'N 2 存在 s-p 混合，因此在 N 2 2+ 中 π 轨道最后被填充。'),
 ('O 2 does not have s-p mixing, so the σ p orbital fills before the π orbitals.',
  'O 2 没有 s-p 混合，因此 σ p 轨道先于 π 轨道被填充。'),
 # ch9
 ('At low pressures, the correction factor for intermolecular attractions is close to 1, and the effect of the volume of the gas molecules is small.',
  '在低压下，分子间吸引力的校正因子接近 1，气体分子自身体积的影响也很小。'),
 ('Determine the moles of HgO that decompose; using the chemical equation, determine the moles of O 2 produced by decomposition of this amount of HgO; and determine the volume of O 2 from the moles of O 2 , temperature, and pressure.',
  '求分解的 HgO 的摩尔数；由化学方程式求该量 HgO 分解产生的 O 2 摩尔数；再由 O 2 摩尔数、温度和压强求 O 2 体积。'),
 ('Determine the molar mass of CCl 2 F 2 . From the balanced equation, calculate the moles of H 2 needed for the complete reaction. From the ideal gas law, convert moles of H 2 into volume.',
  '求 CCl 2 F 2 的摩尔质量；由配平方程式计算完全反应所需 H 2 的摩尔数；再由理想气体定律把 H 2 摩尔数换算为体积。'),
 ('Balance the equation. Determine the grams of CO 2 produced and the number of moles. From the ideal gas law, determine the volume of gas.',
  '配平方程式；求生成 CO 2 的质量（克）与摩尔数；再由理想气体定律求气体体积。'),
]

# 通用短语（按长度降序逐文本节点替换）
TERMS = [
 ('Answers will vary.', '答案因人而异。'), ('Sample answer:', '示例答案：'),
 ('Go to ', '前往第 '), ('is the limiting reactant.', '是限量反应物。'),
 ('The limiting reactant is', '限量反应物是'), ('Percent yield', '产率'), ('percent yield', '产率'),
 ('molar mass', '摩尔质量'), ('molecular mass', '分子质量'),
 ('molecular formula', '分子式'), ('empirical formula', '实验式'),
 ('oxidation-reduction', '氧化还原'), ('acid-base', '酸碱'),
 ('electron-pair geometry', '电子对空间构型'), ('electron geometry', '电子空间构型'),
 ('molecular structure', '分子结构'), ('dipole moments', '偶极矩'), ('dipole moment', '偶极矩'),
 ('valence electrons', '价电子'), ('valence electron', '价电子'), ('valence shell', '价电子层'),
 ('lone pairs', '孤对电子'), ('lone pair', '孤对电子'),
 ('hybrid orbitals', '杂化轨道'), ('hybrid orbitals', '杂化轨道'), ('hybridized', '杂化'),
 ('Hybridization', '杂化'), ('hybridization', '杂化'),
 ('bond energy', '键能'), ('bond order', '键级'), ('bonding orbitals', '成键轨道'),
 ('bonding orbital', '成键轨道'), ('antibonding', '反键'),
 ('formal charges', '形式电荷'), ('formal charge', '形式电荷'),
 ('electronegativity', '电负性'), ('ionization energy', '电离能'),
 ('electron affinity', '电子亲和能'), ('atomic radius', '原子半径'),
 ('ionic radius', '离子半径'), ('crystal lattice', '晶格'), ('lattice energy', '晶格能'),
 ('Lewis structure', '路易斯结构'), ('ideal gas law', '理想气体定律'),
 ('Boyle’s law', '波义耳定律'), ('Graham’s law', '格雷姆定律'),
 ('Dalton’s fourth postulate', '道尔顿第四条假设'), ('Archimedes’ principle', '阿基米德原理'),
 ('specific heat', '比热容'), ('heat capacity', '热容'), ('calorimeter', '量热计'),
 ('enthalpy change', '焓变'), ('exothermic', '放热'), ('endothermic', '吸热'),
 ('significant figures', '有效数字'), ('electron capture', '电子俘获'),
 ('Spontaneous fission', '自发裂变'), ('half-life', '半衰期'),
 ('electron configuration', '电子排布'), ('ground state', '基态'),
 ('photoelectric effect', '光电效应'), ('stoichiometry', '化学计量'),
 ('complete ionic equation:', '完整离子方程式：'), ('net ionic equation:', '净离子方程式：'),
 ('(complete)', '（完整）'), ('(net)', '（净）'), ('(in base)', '（碱性条件下）'),
 ('step 1:', '步骤 1：'), ('step 2:', '步骤 2：'), ('(after drying)', '（干燥后）'),
 ('Energy required =', '所需能量 ='), ('net lifting capacity =', '净举升能力 ='),
 ('bond order =', '键级 ='), ('strongest bond is', '最强的键是'),
 ('the density of', '的密度'), ('molar mass of B', 'B 的摩尔质量'), ('molar mass of A', 'A 的摩尔质量'),

 ('Only four molecules can be made.', '最多只能制得四个分子。'),
 ('This amount cannot be weighted by ordinary balances and is worthless.', '这个质量无法用普通天平称量，没有实际意义。'),
 ('The dilution equation can be used, appropriately modified to accommodate mass-based concentration units:',
  '可使用稀释方程，适当改写以适用于以质量表示的浓度单位：'),
 ('Octahedral', '八面体'),








 ('All of these molecules and ions contain polar bonds.', '所有这些分子和离子都含极性键。'),
 ('all have dipole moments.', '都具有偶极矩。'), ('have dipole moments.', '具有偶极矩。'),



 ('displaced water volume =', '排开水的体积 ='), ('displaced water mass =', '排开水的质量 ='),








 ('significant figures', '有效数字'),











]


# 各章逐句覆盖（最长句优先，避免通用词误伤）
CH_OVERRIDES = {
 2: {
  'fs-idm61727056-solution': [
   ('Higher-energy α particles that pass near the nucleus will still undergo deflection, but the faster they travel, the less time they spend near the nucleus and the smaller the deflection angle.',
    '能量较高的 α 粒子经过核附近时仍会偏转，但速度越快，在核附近停留时间越短，偏转角越小。')],
  'fs-idm57514192-solution': [
   ('(a) ethanol (b) methoxymethane, more commonly known as dimethyl ether (c) These molecules have the same chemical composition (types and number of atoms) but different chemical structures. They are structural isomers.',
    '(a) 乙醇；(b) 甲氧基甲烷，通常称二甲醚；(c) 这些分子具有相同的化学组成（原子种类和数目），但化学结构不同，互为结构异构体。')],
 },
 3: {
  'fs-idp17737968-solution': [
   ('Use the molecular formula to find the molar mass; to obtain the number of moles, divide the mass of compound by the molar mass of the compound expressed in grams.',
    '由分子式求摩尔质量；再用化合物的质量除以以克表示的摩尔质量，即得物质的量（摩尔数）。')],
  'fs-idp23072-solution': [
   ('The two masses have the same numerical value, but the units are different: The molecular mass is the mass of 1 molecule while the molar mass is the mass of 6.022 × × 10 23 molecules.',
    '这两个质量的数值相同，但单位不同：分子质量是一个分子的质量，而摩尔质量是 6.022 × × 10 23 个分子的质量。')],
  'fs-idp40492096-solution': [('The Al 2 S 3 sample thus contains the greatest mass of Al.',
    '因此 Al 2 S 3 样品中铝的质量最大。')],
  'fs-idp40890272-solution': [
   ('20.0 g H 2 O represents the least number of molecules since it has the least number of moles.',
    '20.0 g H 2 O 所含分子数最少，因为它的摩尔数最少。')],
  'fs-idm66121488-solution': [('We need to know the number of moles of sulfuric acid dissolved in the solution and the volume of the solution.',
    '需要知道溶液中所溶硫酸的摩尔数以及溶液的体积。')],
  'fs-idm62194192-solution': [
   ('determine the number of moles of glucose in 0.500 L of solution; determine the molar mass of glucose; determine the mass of glucose from the number of moles and its molar mass;',
    '求 0.500 L 溶液中葡萄糖的摩尔数；求葡萄糖的摩尔质量；由摩尔数和摩尔质量求葡萄糖的质量；')],
  'fs-idm26500064-solution': [
   ('Determine the molar mass of KMnO 4 ; determine the number of moles of KMnO 4 in the solution; from the number of moles and the volume of solution, determine the molarity;',
    '求 KMnO 4 的摩尔质量；求溶液中 KMnO 4 的摩尔数；由摩尔数和溶液体积求物质的量浓度；')],
  'fs-idp14147136-solution': [
   ('This equation can be rearranged to isolate mass 1 and the given quantities substituted into this equation.',
    '可将该方程变形以解出 mass 1，再代入已知量。')],
 },
 4: {
  'fs-idp56139840-solution': [
   ('An equation is balanced when the same number of each element is represented on the reactant and product sides. Equations must be balanced to accurately reflect the law of conservation of matter.',
    '当反应物侧与生成物侧每种元素的原子数相同时，方程式即配平。方程式必须配平，才能准确反映物质守恒定律。')],
  'fs-idm49658992-solution': [
   ('It is an oxidation-reduction reaction because the oxidation state of the silver changes during the reaction.',
    '这是氧化还原反应，因为反应中银的氧化态发生了变化。')],
  'fs-idm46525040-solution': [
   ('Convert mass of ethanol to moles of ethanol; relate the moles of ethanol to the moles of ether produced using the stoichiometry of the balanced equation. Convert moles of ether to grams; divide the actual grams of ether (determined through the density) by the theoretical mass to determine the percent yield;',
    '把乙醇质量换算为乙醇的摩尔数；依据配平方程式的化学计量关系，由乙醇摩尔数求生成醚的摩尔数；再把醚的摩尔数换算为克；用实际得到的醚质量（由密度求得）除以理论质量即得产率；')],
  'fs-idm49726752-solution': [
   ('Then compare the amount of Cr to the amount of acid present. Cr is the limiting reactant.',
    '再比较 Cr 的量与现有酸的量。Cr 是限量反应物。')],
 },
 5: {
  'fs-idm60138800-solution': [
   ('The temperature of 1 gram of burning wood is approximately the same for both a match and a bonfire. This is an intensive property and depends on the material (wood). However, the overall amount of produced heat depends on the amount of material; this is an extensive property. The amount of wood in a bonfire is much greater than that in a match; the total amount of produced heat is also much greater, which is why we can sit around a bonfire to stay warm, but a match would not provide enough heat to keep us from getting cold.',
    '一根火柴和一堆篝火中，每 1 克燃烧木材的温度大致相同。这是强度性质，取决于材料（木材）本身。然而产生的总热量取决于材料的量，这是广度性质。篝火中的木材远多于火柴，总放热量也大得多，所以人们可以围坐篝火取暖，而一根火柴提供的热量远远不够。')],
  'fs-idp23764656-solution': [
   ('We assume that the density of water is 1.0 g/cm 3 (1 g/mL) and that it takes as much energy to keep the water at 85 °F as to heat it from 72 °F to 85 °F. We also assume that only the water is going to be heated.',
    '假设水的密度为 1.0 g/cm 3（1 g/mL），且把水维持在 85 °F 所需能量与将其从 72 °F 加热到 85 °F 相同；同时假设只有水被加热。')],
  'fs-idm72048864-solution': [
   ('more heat would be lost to the coffee cup and the environment and so Δ T for the water would be lesser and the calculated q would be lesser',
    '更多热量会散失到咖啡杯和环境中，因而水的 Δ T 更小，算得的 q 也更小')],
  'fs-idm40185072-solution': [
   ('since taking the calorimeter’s heat capacity into account will compensate for the thermal energy transferred to the solution from the calorimeter; this approach includes the calorimeter itself, along with the solution, as “surroundings”:',
    '因为计入量热计的热容可补偿量热计向溶液传递的热能；这种做法把量热计本身与溶液一并视为“环境”：'),
   ('since both q solution and q calorimeter are negative, including the latter term ( q rxn ) will yield a greater value for the heat of the dissolution',
    '由于 q solution 和 q calorimeter 均为负值，纳入后一项后所得 q rxn 对应更大的溶解热数值')],
  'fs-idp181957264-solution': [
   ('On the assumption that the best rocket fuel is the one that gives off the most heat, B 2 H 6 is the prime candidate.',
    '若假定放热最多的火箭燃料最佳，则 B 2 H 6 是首选。')],
 },
 6: {
  'fs-idp24507936-solution': [
   ('According to classical mechanics, the Rutherford model predicts a miniature “solar system” with electrons moving about the nucleus in circular or elliptical orbits that are confined to planes.',
    '按经典力学，卢瑟福模型预示一个微型“太阳系”：电子沿限于平面内的圆形或椭圆轨道绕核运动。'),
   ('If the requirements of classical electromagnetic theory that electrons in such orbits would emit electromagnetic radiation are ignored, such atoms would be stable.',
    '若忽略经典电磁理论中关于此类轨道上的电子会辐射电磁波的要求，这样的原子便可以是稳定的。')],
  'fs-idp68295120-solution': [
   ('The Bohr model assumes that the electrons move in circular orbits that have quantized energies, angular momentum, and radii that are specified by a single quantum number, n = 1, 2, 3, …, but this quantization is an ad hoc assumption made by Bohr to incorporate quantization into an essentially classical mechanics description of the atom.',
    '玻尔模型假设电子在圆轨道上运动，其能量、角动量和半径由单一量子数 n = 1, 2, 3, … 决定并量子化；但这种量子化是玻尔为在本质上是经典力学的原子描述中引入量子化而作的特设假设。')],
  'fs-idm127368704-solution': [
   ('n determines the general range for the value of energy and the probable distances that the electron can be from the nucleus.',
    'n 决定能量值的大致范围以及电子离核的可能距离。'),
   ('l determines the shape of the orbital.', 'l 决定轨道的形状。'),
   ('m 1 determines the orientation of the orbitals of the same l value with respect to one another.',
    'm 1 决定相同 l 值的各轨道彼此之间的取向。'),
   ('m s determines the spin of an electron.', 'm s 决定电子的自旋。')],
 },
 7: {
  'fs-idm118463568-solution': [
   ('The protons in the nucleus do not change during normal chemical reactions. Only the outer electrons move. Positive charges form when electrons are lost.',
    '在普通化学反应中，原子核内的质子不变，只有外层电子发生转移。失去电子即形成正电荷。')],
  'fs-idm12035200-solution': [
   ('Two valence electrons per Pb atom are transferred to Cl atoms; the resulting Pb 2+ ion has a 6 s 2 valence shell configuration. Two of the valence electrons in the HCl molecule are shared, and the other six are located on the Cl atom as lone pairs of electrons.',
    '每个 Pb 原子把两个价电子转移给 Cl 原子；所得 Pb 2+ 离子的价电子层排布为 6 s 2 。HCl 分子中有两个价电子被共用，其余六个以孤对电子形式位于 Cl 原子上。')],
  'fs-idp30217376-solution': [
   ('CO has the strongest carbon-oxygen bond because there is a triple bond joining C and O. CO 2 has double bonds.',
    'CO 的碳氧键最强，因为 C 与 O 之间为三键；CO 2 中为双键。')],
  'fs-idp12625232-solution': [
   ('When two electrons are removed from the valence shell, the Ca radius loses the outermost energy level and reverts to the lower n = 3 level, which is much smaller in radius.',
    '失去价电子层的两个电子后，Ca 失去最外能级，回到半径小得多的 n = 3 能级。'),
   ('The +2 charge on calcium pulls the oxygen much closer compared with K, thereby increasing the lattice energy relative to a less charged ion.',
    '与 K 相比，钙的 +2 电荷把氧拉得更近，从而比电荷较低的离子产生更大的晶格能。')],
  'fs-idp29388832-solution': [
   ('has a smaller radius than', '的半径小于'), ('has a larger charge than', '的电荷大于'),
   ('have larger charges', '带更大电荷'), ('has a larger charge', '带更大电荷')],
  'fs-idp57252544-solution': [
   ('Both the electron geometry and the molecular structure are', '电子空间构型与分子结构均为'),
   ('octahedral', '八面体'), ('trigonal bipyramid', '三角双锥'), ('linear', '直线形'), ('trigonal planar', '平面三角形')],
  'fs-idp67177072-solution': [
   ('electron-pair geometry:', '电子对空间构型：'), ('molecular structure:', '分子结构：'),
   ('square pyramidal', '四方锥'), ('tetrahedral', '四面体'), ('bent', '折线形'),
   ('square planar', '平面正方形'), ('trigonal pyramidal', '三角锥'),
   ('trigonal bypyramidal', '三角双锥'), ('seesaw', '跷跷板形')],
  'fs-idp123628080-solution': [
   ('electron-pair geometry:', '电子对空间构型：'), ('molecular structure:', '分子结构：'),
   ('trigonal planar', '平面三角形'), ('bent', '折线形'), ('linear', '直线形'),
   ('tetrahedral', '四面体'), ('trigonal pyramidal', '三角锥'),
   ('trigonal bipyramidal', '三角双锥'), ('seesaw', '跷跷板形')],
  'fs-idp16503888-solution': [
   ('tetrahedral', '四面体'), ('trigonal pyramidal', '三角锥'),
   ('bent', '折线形'), ('trigonal planar', '平面三角形'), ('linear', '直线形')],
 },
 8: {
  'fs-idp92773152-solution': [
   ('Similarities: Both types of bonds result from overlap of atomic orbitals on adjacent atoms and contain a maximum of two electrons.',
    '相同点：两类键都由相邻原子的原子轨道重叠形成，最多容纳两个电子。'),
   ('Differences: σ bonds are stronger and result from end-to-end overlap and all single bonds are σ bonds; π bonds between the same two atoms are weaker because they result from side-by-side overlap, and multiple bonds contain one or more π bonds (in addition to a σ bond).',
    '不同点：σ 键较强，由头碰头重叠形成，所有单键都是 σ 键；同一对原子间的 π 键较弱，由肩并肩重叠形成，多重键除一个 σ 键外还含一个或多个 π 键。')],
  'fs-idm21893728-solution': [
   ('The specific average bond distance is the distance with the lowest energy. At distances less than the bond distance, the positive charges on the two nuclei repel each other, and the overall energy increases.',
    '特定平均键长是能量最低时的距离。距离小于键长时，两个原子核的正电荷相互排斥，总能量升高。')],
  'fs-idp84623072-solution': [
   ('Bonding: One σ bond and one π bond. The s orbitals are filled and do not overlap. The p orbitals overlap along the axis to form a σ bond and side-by-side to form the π bond.',
    '成键情况：一个 σ 键和一个 π 键。s 轨道已充满，不参与重叠；p 轨道沿键轴重叠形成 σ 键，肩并肩重叠形成 π 键。')],
  'fs-idp108425904-solution': [
   ('No, two of the p orbitals (one on each N) will be oriented end-to-end and will form a σ bond.',
    '否，其中两个 p 轨道（每个 N 上各一个）将头碰头取向并形成 σ 键。')],
  'fs-idm77916144-solution': [
   ('Hybridization is introduced to explain the geometry of bonding orbitals in valence bond theory.',
    '引入杂化是为了解释价键理论中成键轨道的几何构型。')],
  'fs-idp97605024-solution': [('There are no d orbitals in the valence shell of carbon.', '碳的价电子层中没有 d 轨道。')],
  'fs-idp86297648-solution': [('one lone pair on', '上有 1 对孤对电子'), ('two lone pairs on', '上有 2 对孤对电子'),
    ('three lone pairs on', '上有 3 对孤对电子')],
  'fs-idm9916608-solution': [('Each S has a bent', '每个 S 呈折线形'), ('geometry', '构型'),
    ('Bent', '折线形'), ('Trigonal planar', '平面三角形'), ('Tetrahedral', '四面体')],
  'fs-idp96568912-solution': [('linear', '直线形')],
  'fs-idm32929264-solution': [
   ('P atoms, trigonal pyramidal; S atoms, bent, with two lone pairs; Cl atoms, trigonal pyramidal;',
    'P 原子呈三角锥形；S 原子呈折线形，带两对孤对电子；Cl 原子呈三角锥形；'),
   ('Hybridization about P, S, and Cl is, in all cases,', 'P、S 和 Cl 的杂化方式均为'),
   ('Oxidation states', '氧化态'), ('Formal charges:', '形式电荷：')],
  'fs-idp29495632-solution': [
   ('Phosphorus and nitrogen can form sp 3 hybrids to form three bonds and hold one lone pair in PF 3 and NF 3 , respectively.',
    '磷和氮均可形成 sp 3 杂化轨道，在 PF 3 和 NF 3 中分别形成三个键并容纳一对孤对电子。'),
   ('However, nitrogen has no valence d orbitals, so it cannot form a set of sp 3 d hybrid orbitals to bind five fluorine atoms in NF 5 .',
    '但氮没有价层 d 轨道，无法形成一组 sp 3 d 杂化轨道来与五个氟原子成键生成 NF 5 。'),
   ('Phosphorus has d orbitals and can bind five fluorine atoms with sp 3 d hybrid orbitals in PF 5 .',
    '磷具有 d 轨道，可在 PF 5 中用 sp 3 d 杂化轨道与五个氟原子成键。')],
  'fs-idp80061792-solution': [
   ('A triple bond consists of one σ bond and two π bonds. A σ bond is stronger than a π bond due to greater overlap.',
    '三键由一个 σ 键和两个 π 键组成。由于重叠程度更大，σ 键比 π 键强。')],
  'fs-idp37364832-solution': [
   ('The terminal carbon atom uses sp 3 hybrid orbitals, while the central carbon atom is sp hybridized.',
    '端位碳原子采用 sp 3 杂化轨道，中心碳原子为 sp 杂化。'),
   ('Each of the two π bonds is formed by overlap of a 2 p orbital on carbon and a nitrogen 2 p orbital.',
    '两个 π 键各由碳的 2 p 轨道与氮的 2 p 轨道重叠形成。')],
  'fs-idp118104208-solution': [('delocalized', '离域'), ('localized', '定域')],
  'fs-idp47770992-solution': [
   ('Each of the four electrons is in a separate orbital and overlaps with an electron on an oxygen atom.',
    '这四个电子各占据一个独立轨道，并与氧原子上的一个电子重叠。')],
  'fs-idm165679168-solution': [
   ('Similarities: Both are bonding orbitals that can contain a maximum of two electrons.',
    '相同点：二者都是最多可容纳两个电子的成键轨道。'),
   ('Differences: σ orbitals are end-to-end combinations of atomic orbitals, whereas π orbitals are formed by side-by-side overlap of orbitals.',
    '不同点：σ 轨道由原子轨道头碰头组合而成，π 轨道则由轨道肩并肩重叠形成。'),
   ('Similarities: Both are quantum-mechanical constructs that represent the probability of finding the electron about the atom or the molecule.',
    '相同点：二者都是表示在原子或分子周围找到电子概率的量子力学构造。'),
   ('Differences: ψ for an atomic orbital describes the behavior of only one electron at a time based on the atom.',
    '不同点：原子轨道的 ψ 仅基于该原子描述单个电子的行为。'),
   ('Both are orbitals that can contain two electrons.', '二者都是可容纳两个电子的轨道。')],
  'fs-idm177595920-solution': [
   ('An odd number of electrons can never be paired, regardless of the arrangement of the molecular orbitals. It will always be paramagnetic.',
    '无论分子轨道如何排列，奇数个电子都不可能全部配对，因此总是顺磁性的。')],
  'fs-idm100278000-solution': [
   ('Bonding orbitals have electron density in close proximity to more than one nucleus. The interaction between the bonding positively charged nuclei and negatively charged electrons stabilizes the system.',
    '成键轨道的电子密度靠近一个以上的原子核。带正电的成键原子核与带负电的电子之间的相互作用使体系稳定。')],
  'fs-idm63124960-solution': [
   ('The pairing of the two bonding electrons lowers the energy of the system relative to the energy of the nonbonded electrons.',
    '两个成键电子配对使体系能量低于未成键电子的能量。')],
  'fs-idm111217280-solution': [('bond order =', '键级 ='), ('strongest bond is', '最强的键是')],
  'fs-idm76747104-solution': [
   ('Yes, fluorine is a smaller atom than Li, so atoms in the 2 s orbital are closer to the nucleus and more stable.',
    '是，氟原子比锂原子小，因此 2 s 轨道中的电子更靠近原子核，也更稳定。')],
  'fs-idm133690944-solution': [
   ('N 2 has s-p mixing, so the π orbitals are the last filled in N 2 2+ .',
    'N 2 存在 s-p 混合，因此在 N 2 2+ 中 π 轨道最后被填充。'),
   ('O 2 does not have s-p mixing, so the σ p orbital fills before the π orbitals.',
    'O 2 没有 s-p 混合，因此 σ p 轨道先于 π 轨道被填充。')],
 },
 9: {
  'fs-idm21197344-solution': [
   ('The cutting edge of a knife that has been sharpened has a smaller surface area than a dull knife. Since pressure is force per unit area, a sharp knife will exert a higher pressure with the same amount of force and cut through material more effectively.',
    '磨利刀刃的受力面积比钝刀小。由于压强是单位面积上的力，在相同作用力下，锋利的刀产生的压强更大，因而更容易切开材料。')],
  'fs-idp44372288-solution': [
   ('Lying down distributes your weight over a larger surface area, exerting less pressure on the ice compared to standing up. If you exert less pressure, you are less likely to break through thin ice.',
    '躺下时体重分布在更大的面积上，对冰面的压强比站立时小。压强越小，越不容易压破薄冰。')],
  'fs-idm51193840-solution': [('Earth:', '地球：'), ('Venus:', '金星：')],
  'fs-idm25727664-solution': [
   ('With a closed-end manometer, no change would be observed, since the vaporized liquid would contribute equal, opposing pressures in both arms of the manometer tube.',
    '使用闭端压力计时观察不到变化，因为汽化液体在压力计两臂中产生大小相等、方向相反的压力。'),
   ('However, with an open-ended manometer, a higher pressure reading of the gas would be obtained than expected, since',
    '但使用开端压力计时，测得的气体压强会比预期偏高，因为')],
  'fs-idp16137760-solution': [
   ('As the bubbles rise, the pressure decreases, so their volume increases as suggested by Boyle’s law.',
    '气泡上升时压强减小，因此按波义耳定律其体积增大。')],
  'fs-idm153017968-solution': [
   ('The number of particles in the gas increases as the volume increases.', '气体粒子数随体积增大而增加。'),
   ('temperature, pressure', '温度、压强')],
  'fs-idm150329120-solution': [
   ('The curve would be farther to the right and higher up, but the same basic shape.',
    '曲线会向右上方移动，但基本形状不变。')],
  'fs-idm162722032-solution': [('About', '约')],
  'fs-idm188679440-solution': [('For a gas exhibiting ideal behavior:', '对于表现理想行为的气体：')],
  'fs-idm136587680-solution': [('The pressure decreases by a factor of 3.', '压强减小为原来的三分之一。')],
  'fs-idp86142480-solution': [('Yes', '是')],
  'fs-idp211830176-solution': [
   ('Determine the moles of HgO that decompose; using the chemical equation, determine the moles of O 2 produced by decomposition of this amount of HgO; and determine the volume of O 2 from the moles of O 2 , temperature, and pressure.',
    '求分解的 HgO 的摩尔数；由化学方程式求该量 HgO 分解产生的 O 2 摩尔数；再由 O 2 摩尔数、温度和压强求 O 2 体积。')],
  'fs-idp39473616-solution': [
   ('Determine the molar mass of CCl 2 F 2 . From the balanced equation, calculate the moles of H 2 needed for the complete reaction. From the ideal gas law, convert moles of H 2 into volume.',
    '求 CCl 2 F 2 的摩尔质量；由配平方程式计算完全反应所需 H 2 的摩尔数；再由理想气体定律把 H 2 摩尔数换算为体积。')],
  'fs-idp169761136-solution': [
   ('Balance the equation. Determine the grams of CO 2 produced and the number of moles. From the ideal gas law, determine the volume of gas.',
    '配平方程式；求生成 CO 2 的质量（克）与摩尔数；再由理想气体定律求气体体积。')],
  'fs-idp44111184-solution': [
   ('Effusion can be defined as the process by which a gas escapes through a pinhole into a vacuum.',
    '隙流可定义为气体通过小孔逸入真空的过程。'),
   ('Graham’s law states that with a mixture of two gases A and B:',
    '格雷姆定律指出，对于两种气体 A 和 B 的混合物：'),
   ('Both A and B are in the same container at the same temperature, and therefore will have the same kinetic energy:',
    'A 和 B 处于同一容器、同一温度，因而具有相同的动能：'),
   ('Therefore,', '因此，'),
   ('molar mass of B', 'B 的摩尔质量'), ('molar mass of A', 'A 的摩尔质量')],
  'fs-idm178556768-solution': [
   ('Yes. At any given instant, there are a range of values of molecular speeds in a sample of gas. Any single molecule can speed up or slow down as it collides with other molecules. The average speed of all the molecules is constant at constant temperature.',
    '是。在任一瞬间，气体样品中分子速率都有一定分布。单个分子在与其他分子碰撞时可加速或减速；恒温时所有分子的平均速率保持不变。')],
  'fs-idp16129152-solution': [
   ('Cooling slows the speeds of the He atoms, causing them to behave as though they were heavier.',
    '冷却使 He 原子速率减慢，表现得似乎更重。')],
  'fs-idm124543936-solution': [
   ('The pressure of the gas remains constant.', '气体压强保持不变。'),
   ('The average kinetic energy doubles.', '平均动能加倍。'),
   ('The root mean square speed increases to', '均方根速率增大为原来的'),
   ('times its initial value;', '倍；')],
  'fs-idm150122880-solution': [('equal', '相等'), ('less than', '小于'), ('net lifting capacity =', '净举升能力 =')],
  'fs-idm14870688-solution': [('Gases', '气体'), ('and', '和')],
  'fs-idm29887312-solution': [
   ('The gas behavior most like an ideal gas will occur under the conditions that minimize the chances of significant interactions between the gaseous atoms/molecules, namely, low pressures (fewer atoms/molecules per unit volume) and high temperatures (greater kinetic energies of atoms/molecules make them less susceptible to attractive forces).',
    '最接近理想气体的行为出现在气态原子/分子间显著相互作用机会最少的条件下，即低压（单位体积内粒子数较少）和高温（粒子动能较大，不易受吸引力影响）。'),
   ('The conditions described in (b), high temperature and low pressure, are therefore most likely to yield ideal gas behavior.',
    '因此 (b) 所述的高温低压条件最可能产生理想气体行为。')],
  'fs-idm89275552-solution': [
   ('A straight horizontal line at 1.0;', '在 1.0 处的一条水平直线；'),
   ('When real gases are at low pressures and high temperatures, they behave close enough to ideal gases that they are approximated as such; however, in some cases, we see that at a high pressure and temperature, the ideal gas approximation breaks down and is significantly different from the pressure calculated by the ideal gas equation.',
    '真实气体在低压高温下与理想气体足够接近，可近似处理；但在某些情况下，高温高压时理想气体近似失效，与理想气体方程计算的压强有明显差异。'),
   ('The greater the compressibility, the more the volume matters.', '压缩因子越大，体积的影响越显著。'),
   ('At low pressures, the correction factor for intermolecular attractions is close to 1, and the effect of the volume of the gas molecules is small.',
    '在低压下，分子间吸引力的校正因子接近 1，气体分子自身体积的影响也很小。')],
 },
}

CH1_PAIRS = [
 ('Place a glass of water outside. It will freeze if the temperature is below 0 °C.',
  '把一杯水放在室外；若温度低于 0 °C，水就会结冰。'),
 ('law (states a consistently observed phenomenon, can be used for prediction)',
  '定律（陈述一贯观察到的现象，可用于预测）'),
 ('theory (a widely accepted explanation of the behavior of matter)',
  '理论（对物质行为被广泛接受的解释）'),
 ('hypothesis (a tentative explanation, can be investigated by experimentation)',
  '假设（初步的解释，可通过实验加以检验）'),
 ('Macroscopic. The heat required is determined from macroscopic properties.',
  '宏观的。所需热量由宏观性质决定。'),
 ('Liquids can change their shape (flow); solids can’t. Gases can undergo large volume changes as pressure changes; liquids do not. Gases flow and change volume; solids do not.',
  '液体可以改变形状（流动），固体不能。气体体积会随压强变化而大幅改变，液体则不会。气体既能流动又能改变体积，固体两者都不能。'),
 ('The mixture can have a variety of compositions; a pure substance has a definite composition. Both have the same composition from point to point.',
  '混合物可以有多种组成，纯净物则有确定的组成；二者在各处的组成都是均匀的。'),
 ('Molecules of elements contain only one type of atom; molecules of compounds contain two or more types of atoms. They are similar in that both are comprised of two or more atoms chemically bonded together.',
  '单质分子只含一种原子，化合物分子含两种或更多种原子。二者的共同点是都由两个或两个以上以化学键结合的原子构成。'),
 ('Answers will vary.', '答案因人而异。'),
 ('Sample answer: Gatorade contains water, sugar, dextrose, citric acid, salt, sodium chloride, monopotassium phosphate, and sucrose acetate isobutyrate.',
  '示例答案：佳得乐含水、糖、葡萄糖、柠檬酸、盐、氯化钠、磷酸二氢钾和蔗糖乙酸异丁酸酯。'),
 ('In each case, a molecule consists of two or more combined atoms. They differ in that the types of atoms change from one substance to the next.',
  '每种情况下，分子都由两个或更多结合的原子组成；区别在于不同物质所含原子种类不同。'),
 ('Gasoline (a mixture of compounds), oxygen, and to a lesser extent, nitrogen are consumed. Carbon dioxide and water are the principal products. Carbon monoxide and nitrogen oxides are produced in lesser amounts.',
  '消耗的是汽油（化合物的混合物）、氧气以及少量氮气；主要产物是二氧化碳和水，还生成少量一氧化碳和氮氧化物。'),
 ('Increased as it would have combined with oxygen in the air thus increasing the amount of matter and therefore the mass.',
  '增加，因为它与空气中的氧结合，使物质总量增加，从而质量增加。'),
 ('The mass of the container and contents would decrease as carbon dioxide is a gaseous product and would leave the container.',
  '容器及内容物的质量会减小，因为二氧化碳是气态产物，会逸出容器。'),
 ('The value of an extensive property depends upon the amount of matter being considered, whereas the value of an intensive property is the same regardless of the amount of matter being considered.',
  '广度性质的数值取决于所考虑物质的量，而强度性质的数值与物质的量无关。'),
 ('Being extensive properties, both mass and volume are directly proportional to the amount of substance under study. Dividing one extensive property by another will in effect “cancel” this dependence on amount, yielding a ratio that is independent of amount (an intensive property).',
  '质量和体积都是广度性质，与所研究物质的量成正比。用一个广度性质除以另一个，实际上“抵消”了对量的依赖，得到一个与量无关的比值（即强度性质）。'),
 ('about a yard', '约一码'),
 ('malachite (basic copper carbonate,', '孔雀石（碱式碳酸铜，'),
 ('Density is directly proportional to mass and inversely proportional to volume. Blocks of the same volume will thus show a directly proportional relation between density and mass..',
  '密度与质量成正比、与体积成反比。因此体积相同的方块，其密度与质量呈正比关系。'),
 ('The block mass is 2.76 g, essentially equal to the mass of displaced water (2.8 g) and consistent with Archimedes’ principle of buoyancy.',
  '方块质量为 2.76 g，与排开水的质量（2.8 g）基本相等，符合阿基米德浮力原理。'),
 ('Only two significant figures are justified.', '只有两位有效数字是合理的。'),
 ('Yes, the acid’s volume is 123 mL.', '是的，该酸的体积为 123 mL。'),
 ('in (about 5 ft 3 in.) and', '英寸（约 5 英尺 3 英寸），体重'),
 ('1.5 ft/cubit', '1.5 英尺/腕尺'),
 ('(a) symbolic, microscopic; (b) macroscopic; (c) symbolic, macroscopic; (d) microscopic',
  '(a) 符号的、微观的；(b) 宏观的；(c) 符号的、宏观的；(d) 微观的'),
 ('(a) element; (b) element; (c) compound; (d) mixture; (e) compound; (f) compound; (g) compound; (h) mixture',
  '(a) 单质；(b) 单质；(c) 化合物；(d) 混合物；(e) 化合物；(f) 化合物；(g) 化合物；(h) 混合物'),
 ('(a) physical; (b) chemical; (c) chemical; (d) physical; (e) physical',
  '(a) 物理的；(b) 化学的；(c) 化学的；(d) 物理的；(e) 物理的'),
 ('(a) kilograms; (b) meters; (c) meters/second; (d) kilograms/cubic meter; (e) kelvin; (f) square meters; (g) cubic meters',
  '(a) 千克；(b) 米；(c) 米/秒；(d) 千克/立方米；(e) 开尔文；(f) 平方米；(g) 立方米'),
 ('(a) centi-,', '(a) 厘（centi-），'), ('(b) deci-,', '(b) 分（deci-），'),
 ('(c) Giga-,', '(c) 吉（Giga-），'), ('(d) kilo-,', '(d) 千（kilo-），'),
 ('(e) milli-,', '(e) 毫（milli-），'), ('(f) nano-,', '(f) 纳（nano-），'),
 ('(g) pico-,', '(g) 皮（pico-），'), ('(h) tera-,', '(h) 太（tera-）'),
 ('(a) exact; (b) exact; (c) uncertain; (d) exact; (e) uncertain; (f) uncertain',
  '(a) 准确；(b) 准确；(c) 不确定；(d) 准确；(e) 不确定；(f) 不确定'),
 ('(a) two; (b) three; (c) five; (d) four; (e) six; (f) two; (g) five',
  '(a) 两位；(b) 三位；(c) 五位；(d) 四位；(e) 六位；(f) 两位；(g) 五位'),
 ('(a) Archer X; (b) Archer W; (c) Archer Y', '(a) 弓箭手 X；(b) 弓箭手 W；(c) 弓箭手 Y'),
 ('yes; weight =', '是；重量 ='),
 ('displaced water volume =', '排开水的体积 ='), ('displaced water mass =', '排开水的质量 ='),
]


# 逐块精确覆盖 + 通用句库；按文本节点精确替换
CH_PAIRS = {}
for ch in range(1, 10):
    ov = dict(CH_OVERRIDES.get(ch, {}))
    for bid, pairs in ov.items():
        ov[bid] = list(pairs) + SENT + TERMS
    CH_PAIRS[ch] = ov

# 节点级整句替换：找到包含英文原句的文本节点，将其整体译为中文
def tr_node(en, pairs):
    """跨文本节点替换：整段文本节点串匹配，译文放在首个节点，其余节点清空；保留全部标签与数学标记。"""
    ps = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(ps) if p and not p.startswith('<')]
    if not idx: return en
    S = ''.join(ps[i] for i in idx)
    # 归一化数学标记抽取产生的空格，便于整句精确匹配
    def norm_key(t):
        t = re.sub(r'\s+', ' ', t)
        t = re.sub(r'\s*([×⟶=<>≤≥()])\s*', r'\1', t)
        t = re.sub(r'([A-Za-z])\s+([0-9])', r'\1\2', t)
        t = re.sub(r'([0-9])\s+([A-Za-z])', r'\1\2', t)
        t = re.sub(r'([0-9])\s+([0-9])', r'\1\2', t)
        t = re.sub(r'([A-Za-z])\s+([×⟶=<>≤≥])\s*([A-Za-z0-9])', r'\1\2\3', t)
        return t
    S = norm_key(S)
    norm = S
    changes = []
    for a, b in sorted(pairs, key=lambda x: -len(x[0])):
        start = 0
        while True:
            k = norm.find(norm_key(a), start)
            if k < 0: break
            if any(not (k + len(norm_key(a)) <= c0 or k >= c1) for c0, c1, _ in changes):
                start = k + 1
                continue
            changes.append((k, k + len(norm_key(a)), b))
            start = k + len(norm_key(a))
    if not changes: return en
    changes.sort()
    out, pos = [], 0
    for c0, c1, b in changes:
        out.append(norm[pos:c0]); out.append(b); pos = c1
    out.append(norm[pos:])
    newS = ''.join(out)
    ps[idx[0]] = newS
    for i in idx[1:]: ps[i] = ''
    return ''.join(ps)

# 精确英文原文 → 中文（按实际页面文本节点原文）
EXACT = {
 2: [
  ('Higher-energy α particles that pass near the nucleus will still undergo deflection, but the faster they travel, the less the expected angle of deflection.',
   '能量较高的 α 粒子经过核附近时仍会偏转，但速度越快，预期偏转角越小。')],
 3: [
  ('The two masses have the same numerical value, but the units are different: The molecular mass is the mass of 1 molecule while the molar mass is the mass of 6.022 × × 10 23 molecules.',
   '这两个质量的数值相同，但单位不同：分子质量是一个分子的质量，而摩尔质量是 6.022 × × 10 23 个分子的质量。'),
  ('The Al 2 S 3 sample thus contains the greatest mass of Al.', '因此 Al 2 S 3 样品中铝的质量最大。'),
  ('20.0 g H 2 O represents the least number of molecules since it has the least number of moles.',
   '20.0 g H 2 O 所含分子数最少，因为它的摩尔数最少。'),
  ('Determine the molar mass of KMnO 4 ; determine the number of moles of KMnO 4 in the solution; from the number of moles and the volume of solution, determine the molarity;',
   '求 KMnO 4 的摩尔质量；求溶液中 KMnO 4 的摩尔数；由摩尔数和溶液体积求物质的量浓度；'),
  ('This equation can be rearranged to isolate mass 1 and the given quantities substituted into this equation.',
   '可将该方程变形以解出 mass 1，再代入已知量。')],
 4: [
  ('volume HCl solution', 'HCl 溶液体积'),
  ('The conversion needed is', '所需的换算为')],
 5: [
  ('We assume that the density of water is 1.0 g/cm 3 (1 g/mL) and that it takes as much energy to keep the water at 85 °F as to heat it from 72 °F to 85 °F.',
   '假设水的密度为 1.0 g/cm 3（1 g/mL），且把水维持在 85 °F 所需能量与将其从 72 °F 加热到 85 °F 相同。'),
  ('more heat would be lost to the coffee cup and the environment and so Δ T for the water would be lesser and the calculated q would be lesser',
   '更多热量会散失到咖啡杯和环境中，因而水的 Δ T 更小，算得的 q 也更小'),
  ('since both q solution and q calorimeter are negative, including the latter term ( q rxn ) will yield a greater value for the heat of the dissolution',
   '由于 q solution 和 q calorimeter 均为负值，纳入后一项后所得 q rxn 对应更大的溶解热数值')],
 6: [
  ('If the requirements of classical electromagnetic theory that electrons in such orbits would emit electromagnetic radiation are ignored, such atoms would be stable.',
   '若忽略经典电磁理论中关于此类轨道上的电子会辐射电磁波的要求，这样的原子便可以是稳定的。'),
  ('m 1 determines the orientation of the orbitals of the same l value with respect to one another.',
   'm 1 决定相同 l 值的各轨道彼此之间的取向。'),
  ('m s determines the spin of an electron.', 'm s 决定电子的自旋。'),
  ('Bohr also assumed that electrons orbiting the nucleus normally do not absorb electromagnetic radiation.',
   '玻尔还假设，通常绕核运动的电子不吸收电磁辐射。')],
 7: [
  ('Two valence electrons per Pb atom are transferred to Cl atoms; the resulting Pb 2+ ion has a 6 s 2 valence shell configuration.',
   '每个 Pb 原子把两个价电子转移给 Cl 原子；所得 Pb 2+ 离子的价电子层排布为 6 s 2 。'),
  ('Removal of the 4 s electron in Ca requires more energy than removal of the 4 s electron in K because of the stronger attraction of the nucleus and the extra energy required to pair the two 4 s electrons.',
   '由于原子核吸引力更强，且两个 4 s 电子配对需要额外能量，从 Ca 中移去 4 s 电子比从 K 中移去 4 s 电子需要更多能量。')],
 8: [
  ('Bonding: One σ bond and one π bond.', '成键情况：一个 σ 键和一个 π 键。'),
  ('The s orbitals are filled and do not overlap.', 's 轨道已充满，不参与重叠。'),
  ('The p orbitals overlap along the axis to form a σ bond and side-by-side to form the π bond.',
   'p 轨道沿键轴重叠形成 σ 键，肩并肩重叠形成 π 键。'),
  ('No, two of the p orbitals (one on each N) will be oriented end-to-end and will form a σ bond.',
   '否，其中两个 p 轨道（每个 N 上各一个）将头碰头取向并形成 σ 键。'),
  ('Phosphorus and nitrogen can form sp 3 hybrids to form three bonds and hold one lone pair in PF 3 and NF 3 , respectively.',
   '磷和氮均可形成 sp 3 杂化轨道，在 PF 3 和 NF 3 中分别形成三个键并容纳一对孤对电子。'),
  ('However, nitrogen has no valence d orbitals, so it cannot form a set of sp 3 d hybrid orbitals to bind five fluorine atoms in NF 5 .',
   '但氮没有价层 d 轨道，无法形成一组 sp 3 d 杂化轨道来与五个氟原子成键生成 NF 5 。'),
  ('Phosphorus has d orbitals and can bind five fluorine atoms with sp 3 d hybrid orbitals in PF 5 .',
   '磷具有 d 轨道，可在 PF 5 中用 sp 3 d 杂化轨道与五个氟原子成键。'),
  ('The terminal carbon atom uses sp 3 hybrid orbitals, while the central carbon atom is sp hybridized.',
   '端位碳原子采用 sp 3 杂化轨道，中心碳原子为 sp 杂化。'),
  ('Each of the two π bonds is formed by overlap of a 2 p orbital on carbon and a nitrogen 2 p orbital.',
   '两个 π 键各由碳的 2 p 轨道与氮的 2 p 轨道重叠形成。'),
  ('Differences: ψ for an atomic orbital describes the behavior of only one electron at a time based on the atom.',
   '不同点：原子轨道的 ψ 仅基于该原子描述单个电子的行为。'),
  ('Yes, fluorine is a smaller atom than Li, so atoms in the 2 s orbital are closer to the nucleus and more stable.',
   '是，氟原子比锂原子小，因此 2 s 轨道中的电子更靠近原子核，也更稳定。'),
  ('N 2 has s-p mixing, so the π orbitals are the last filled in N 2 2+ .',
   'N 2 存在 s-p 混合，因此在 N 2 2+ 中 π 轨道最后被填充。'),
  ('O 2 does not have s-p mixing, so the σ p orbital fills before the π orbitals.',
   'O 2 没有 s-p 混合，因此 σ p 轨道先于 π 轨道被填充。')],
 9: [
  ('Determine the moles of HgO that decompose; using the chemical equation, determine the moles of O 2 produced by decomposition of this amount of HgO; and determine the volume of O 2 from the moles of O 2 , temperature, and pressure.',
   '求分解的 HgO 的摩尔数；由化学方程式求该量 HgO 分解产生的 O 2 摩尔数；再由 O 2 摩尔数、温度和压强求 O 2 体积。'),
  ('Determine the molar mass of CCl 2 F 2 . From the balanced equation, calculate the moles of H 2 needed for the complete reaction. From the ideal gas law, convert moles of H 2 into volume.',
   '求 CCl 2 F 2 的摩尔质量；由配平方程式计算完全反应所需 H 2 的摩尔数；再由理想气体定律把 H 2 摩尔数换算为体积。'),
  ('Balance the equation. Determine the grams of CO 2 produced and the number of moles. From the ideal gas law, determine the volume of gas.',
   '配平方程式；求生成 CO 2 的质量（克）与摩尔数；再由理想气体定律求气体体积。'),
  ('At low pressures, the correction factor for intermolecular attractions is close to 1, and the effect of the volume of the gas molecules becomes significant only at high pressures.',
   '在低压下，分子间吸引力的校正因子接近 1，气体分子自身体积的影响只在高压下才显著。')],
}

for ch in range(1, 10):
    slug = f'chapter-{ch}'
    d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
    zh = {'title-' + slug: title_block(slug, '21', f'第 {ch} 章'), 'blk-00001': kicker(f'第 {ch} 章')}
    ov = CH_PAIRS[ch]
    base = CH1_PAIRS if ch == 1 else SENT + TERMS
    for bid, en in by.items():
        if bid.startswith('title-') or bid == 'blk-00001': continue
        pairs = list(ov.get(bid, [])) + list(EXACT.get(ch, [])) + base
        z = tr_node(en, pairs)
        if ch == 1 and bid == 'fs-idm547056-solution': z = z.replace('>physical<', '>物理的<')
        m = re.search(r'aria-label="Go to (\d+)"', z)
        if m: z = z.replace(m.group(0), f'aria-label="前往第 {m.group(1)} 题"')
        zh[bid] = z
    finish(slug, f'第 {ch} 章', zh)
