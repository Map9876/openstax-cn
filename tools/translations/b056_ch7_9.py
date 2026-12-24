# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from b056_helper import build

# ---------------- Chapter 7 ----------------
ov7 = {
 'fs-idm118463568-solution': ([
  ('The protons in the nucleus do not change during normal chemical reactions. Only the outer electrons move. Positive charges form when electrons are lost.',
   '在普通化学反应中，原子核内的质子不变，只有外层电子发生转移。失去电子即形成正电荷。'),
 ], True),
 'fs-idp63165504-solution': ([
  ('P, I, Cl, and O would form anions because they are nonmetals. Mg, In, Cs, Pb, and Co would form cations because they are metals.',
   'P、I、Cl 和 O 是非金属，会形成阴离子；Mg、In、Cs、Pb 和 Co 是金属，会形成阳离子。'),
 ], True),
 'fs-idp49074848-solution': ([
  ('NaCl consists of discrete ions arranged in a crystal lattice, not covalently bonded molecules.',
   'NaCl 由排列在晶格中的分立离子组成，并非以共价键结合的分子。'),
 ], True),
 'fs-idp119456432-solution': ([('ionic:', '离子化合物：'), ('covalent:', '共价化合物：')], True),
 'fs-idp52580272-solution': ([('eight electrons:', '8 个电子：'), ('no electrons', '无电子')], True),
 'fs-idp15556576-solution': ([
  ('In this case, the Lewis structure is inadequate to depict the fact that experimental studies have shown two unpaired electrons in each oxygen molecule.',
   '在这种情况下，路易斯结构不足以表示实验研究已证实的每个氧分子含两个未成对电子这一事实。'),
 ], True),
 'fs-idm12035200-solution': ([
  ('Two valence electrons per Pb atom are transferred to Cl atoms; the resulting Pb 2+ ion has a 6 s 2 valence shell configuration. Two of the valence electrons in the HCl molecule are shared, and the other six are located on the Cl atom as lone pairs of electrons.',
   '每个 Pb 原子把两个价电子转移给 Cl 原子；所得 Pb 2+ 离子的价电子层排布为 6 s 2 。HCl 分子中有两个价电子被共用，其余六个以孤对电子形式位于 Cl 原子上。'),
 ], True),
 'fs-idm70503056-solution': ([
  ('Each bond includes a sharing of electrons between atoms. Two electrons are shared in a single bond; four electrons are shared in a double bond; and six electrons are shared in a triple bond.',
   '每个键都包含原子间共用电子：单键共用两个电子，双键共用四个电子，三键共用六个电子。'),
 ], True),
 'fs-idp30217376-solution': ([
  ('CO has the strongest carbon-oxygen bond because there is a triple bond joining C and O. CO 2 has double bonds.',
   'CO 的碳氧键最强，因为 C 与 O 之间为三键；CO 2 中为双键。'),
 ], True),
 'fs-idp27867056-solution': ([
  ('The structure that gives zero formal charges is consistent with the actual structure:',
   '使形式电荷均为零的结构与实际结构一致：'),
 ], True),
 'fs-idp28520976-solution': ([
  ('The greater bond energy is in the figure on the left. It is the more stable form.',
   '左图所示结构的键能更大，因而是更稳定的形式。'),
 ], True),
 'fs-idp19660960-solution': ([('The S–F bond in SF 4 is stronger.', 'SF 4 中的 S–F 键更强。')], True),
 'fs-idm22310960-solution': ([('The C–C single bonds are longest.', 'C–C 单键最长。')], True),
 'fs-idp12625232-solution': ([
  ('When two electrons are removed from the valence shell, the Ca radius loses the outermost energy level and reverts to the lower n = 3 level, which is much smaller in radius.',
   '失去价电子层的两个电子后，Ca 失去最外能级，回到半径小得多的 n = 3 能级。'),
  ('The +2 charge on calcium pulls the oxygen much closer compared with K, thereby increasing the lattice energy relative to a less charged ion.',
   '与 K 相比，钙的 +2 电荷把氧拉得更近，从而比电荷较低的离子产生更大的晶格能。'),
 ], True),
 'fs-idp55219680-solution': ([
  ('both ions in MgO have twice the charge of the ions in LiF; the bond length is very similar and both have the same structure; a quadrupling of the energy is expected based on the equation for lattice energy',
   'MgO 中两种离子的电荷都是 LiF 中离子的两倍；键长非常接近且结构相同；按晶格能方程，预期能量增大为四倍'),
 ], True),
 'fs-idp29388832-solution': ([
  ('has a smaller radius than', '的半径小于'), ('has a larger charge than', '的电荷大于'),
  ('have larger charges', '带更大电荷'), ('has a larger charge', '带更大电荷'),
 ], True),
 'fs-idp14744000-solution': ([
  ('The placement of the two sets of unpaired electrons in water forces the bonds to assume a tetrahedral arrangement, and the resulting HOH molecule is bent.',
   '水中两组未成对电子的排布迫使键采取四面体取向，因此 HOH 分子呈折线形。'),
  ('The HBeH molecule (in which Be has only two electrons to bond with the two electrons from the hydrogens) must have the electron pairs as far from one another as possible and is therefore linear.',
   'HBeH 分子（Be 只有两个电子与来自两个氢的电子成键）中电子对须尽可能远离，故呈直线形。'),
 ], True),
 'fs-idm2043120-solution': ([
  ('Space must be provided for each pair of electrons whether they are in a bond or are present as lone pairs.',
   '无论成键电子对还是孤对电子，都需要占据一定空间。'),
  ('Electron-pair geometry considers the placement of all electrons. Molecular structure considers only the bonding-pair geometry.',
   '电子对空间构型考虑所有电子的排布；分子结构只考虑成键电子对的几何构型。'),
 ], True),
 'fs-idp170194320-solution': ([
  ('As long as the polar bonds are compensated (for example. two identical atoms are found directly across the central atom from one another), the molecule can be nonpolar.',
   '只要极性键彼此抵消（例如中心原子两侧正对处为两个相同原子），分子就可以是非极性的。'),
 ], True),
 'fs-idp57252544-solution': ([('octahedral', '八面体'), ('trigonal bipyramid', '三角双锥'),
  ('linear', '直线形'), ('trigonal planar', '平面三角形')], True),
 'fs-idp67177072-solution': ([('electron-pair geometry:', '电子对空间构型：'), ('molecular structure:', '分子结构：'),
  ('square pyramidal', '四方锥'), ('tetrahedral', '四面体'), ('bent', '折线形'),
  ('square planar', '平面正方形'), ('trigonal pyramidal', '三角锥'),
  ('trigonal bypyramidal', '三角双锥'), ('seesaw', '跷跷板形')], True),
 'fs-idp123628080-solution': ([('electron-pair geometry:', '电子对空间构型：'), ('molecular structure:', '分子结构：'),
  ('trigonal planar', '平面三角形'), ('bent', '折线形'), ('linear', '直线形'),
  ('tetrahedral', '四面体'), ('trigonal pyramidal', '三角锥'),
  ('trigonal bipyramidal', '三角双锥'), ('seesaw', '跷跷板形')], True),
 'fs-idp87226080-solution': ([('All of these molecules and ions contain polar bonds.',
  '所有这些分子和离子都含极性键。'), ('have dipole moments.', '具有偶极矩。')], True),
 'fs-idp60611664-solution': ([('all have dipole moments.', '都具有偶极矩。')], True),
 'fs-idp164286384-solution': ([('nonpolar', '非极性')], True),
 'fs-idp16503888-solution': ([('tetrahedral', '四面体'), ('trigonal pyramidal', '三角锥'),
  ('bent', '折线形'), ('trigonal planar', '平面三角形'), ('linear', '直线形')], True),
 'fs-idp122940912-solution': ([
  ('includes three regions of electron density (all are bonds with no lone pairs); the shape is trigonal planar;',
   '含三个电子密度区域（均为成键电子对，无孤对电子），形状为平面三角形；'),
  ('has only two regions of electron density (all bonds with no lone pairs); the shape is linear',
   '只有两个电子密度区域（均为成键电子对，无孤对电子），形状为直线形'),
 ], True),
 'fs-idp73458400-solution': ([
  ('The Lewis structure is made from three units, but the atoms must be rearranged:',
   '该路易斯结构由三个单元组成，但原子必须重新排列：'),
 ], True),
 'fs-idp56829344-solution': ([('The molecular dipole points away from the hydrogen atoms.', '分子偶极指向背离氢原子的方向。')], True),
 'fs-idp17379424-solution': ([
  ('The structures are very similar. In the model mode, each electron group occupies the same amount of space, so the bond angle is shown as 109.5°. In the “real” mode, the lone pairs are larger, causing the hydrogens to be compressed. This leads to the smaller angle of 104.5°.',
   '两种结构非常相似。在模型模式中，每个电子基团占据相同空间，因此键角显示为 109.5°；在“真实”模式中，孤对电子占据更大空间，使氢原子受到挤压，从而键角减小为 104.5°。'),
 ], True),
}
build(7, ov7)

# ---------------- Chapter 8 ----------------
ov8 = {
 'fs-idp92773152-solution': ([
  ('Similarities: Both types of bonds result from overlap of atomic orbitals on adjacent atoms and contain a maximum of two electrons.',
   '相同点：两类键都由相邻原子的原子轨道重叠形成，最多容纳两个电子。'),
  ('Differences: σ bonds are stronger and result from end-to-end overlap and all single bonds are σ bonds; π bonds between the same two atoms are weaker because they result from side-by-side overlap, and multiple bonds contain one or more π bonds (in addition to a σ bond).',
   '不同点：σ 键较强，由头碰头重叠形成，所有单键都是 σ 键；同一对原子间的 π 键较弱，由肩并肩重叠形成，多重键除一个 σ 键外还含一个或多个 π 键。'),
 ], True),
 'fs-idm21893728-solution': ([
  ('The specific average bond distance is the distance with the lowest energy. At distances less than the bond distance, the positive charges on the two nuclei repel each other, and the overall energy increases.',
   '特定平均键长是能量最低时的距离。距离小于键长时，两个原子核的正电荷相互排斥，总能量升高。'),
 ], True),
 'fs-idp84623072-solution': ([
  ('Bonding: One σ bond and one π bond. The s orbitals are filled and do not overlap. The p orbitals overlap along the axis to form a σ bond and side-by-side to form the π bond.',
   '成键情况：一个 σ 键和一个 π 键。s 轨道已充满，不参与重叠；p 轨道沿键轴重叠形成 σ 键，肩并肩重叠形成 π 键。'),
 ], True),
 'fs-idp108425904-solution': ([
  ('No, two of the p orbitals (one on each N) will be oriented end-to-end and will form a σ bond.',
   '否，其中两个 p 轨道（每个 N 上各一个）将头碰头取向并形成 σ 键。'),
 ], True),
 'fs-idm77916144-solution': ([
  ('Hybridization is introduced to explain the geometry of bonding orbitals in valence bond theory.',
   '引入杂化是为了解释价键理论中成键轨道的几何构型。'),
 ], True),
 'fs-idp97605024-solution': ([('There are no d orbitals in the valence shell of carbon.', '碳的价电子层中没有 d 轨道。')], True),
 'fs-idp86297648-solution': ([('trigonal planar', '平面三角形'), ('trigonal pyramidal', '三角锥'),
  ('T-shaped', 'T 形'), ('one lone pair on', '上有 1 对孤对电子'), ('two lone pairs on', '上有 2 对孤对电子'),
  ('three lone pairs on', '上有 3 对孤对电子')], True),
 'fs-idm9916608-solution': ([('Each S has a bent', '每个 S 呈折线形'), ('Bent', '折线形'),
  ('Trigonal planar', '平面三角形'), ('Tetrahedral', '四面体')], True),
 'fs-idp96568912-solution': ([('linear', '直线形')], True),
 'fs-idm32929264-solution': ([('P atoms, trigonal pyramidal; S atoms, bent, with two lone pairs; Cl atoms, trigonal pyramidal;',
  'P 原子呈三角锥形；S 原子呈折线形，带两对孤对电子；Cl 原子呈三角锥形；'),
  ('Hybridization about P, S, and Cl is, in all cases,', 'P、S 和 Cl 的杂化方式均为'),
  ('Oxidation states', '氧化态'), ('Formal charges:', '形式电荷：')], True),
 'fs-idp29495632-solution': ([
  ('Phosphorus and nitrogen can form sp 3 hybrids to form three bonds and hold one lone pair in PF 3 and NF 3 , respectively.',
   '磷和氮均可形成 sp 3 杂化轨道，在 PF 3 和 NF 3 中分别形成三个键并容纳一对孤对电子。'),
  ('However, nitrogen has no valence d orbitals, so it cannot form a set of sp 3 d hybrid orbitals to bind five fluorine atoms in NF 5 .',
   '但氮没有价层 d 轨道，无法形成一组 sp 3 d 杂化轨道来与五个氟原子成键生成 NF 5 。'),
  ('Phosphorus has d orbitals and can bind five fluorine atoms with sp 3 d hybrid orbitals in PF 5 .',
   '磷具有 d 轨道，可在 PF 5 中用 sp 3 d 杂化轨道与五个氟原子成键。'),
 ], True),
 'fs-idp80061792-solution': ([
  ('A triple bond consists of one σ bond and two π bonds. A σ bond is stronger than a π bond due to greater overlap.',
   '三键由一个 σ 键和两个 π 键组成。由于重叠程度更大，σ 键比 π 键强。'),
 ], True),
 'fs-idp37364832-solution': ([
  ('The terminal carbon atom uses sp 3 hybrid orbitals, while the central carbon atom is sp hybridized.',
   '端位碳原子采用 sp 3 杂化轨道，中心碳原子为 sp 杂化。'),
  ('Each of the two π bonds is formed by overlap of a 2 p orbital on carbon and a nitrogen 2 p orbital.',
   '两个 π 键各由碳的 2 p 轨道与氮的 2 p 轨道重叠形成。'),
 ], True),
 'fs-idp118104208-solution': ([('delocalized', '离域'), ('localized', '定域')], True),
 'fs-idp47770992-solution': ([
  ('Each of the four electrons is in a separate orbital and overlaps with an electron on an oxygen atom.',
   '这四个电子各占据一个独立轨道，并与氧原子上的一个电子重叠。'),
 ], True),
 'fs-idm165679168-solution': ([
  ('Similarities: Both are bonding orbitals that can contain a maximum of two electrons.',
   '相同点：二者都是最多可容纳两个电子的成键轨道。'),
  ('Differences: σ orbitals are end-to-end combinations of atomic orbitals, whereas π orbitals are formed by side-by-side overlap of orbitals.',
   '不同点：σ 轨道由原子轨道头碰头组合而成，π 轨道则由轨道肩并肩重叠形成。'),
  ('Similarities: Both are quantum-mechanical constructs that represent the probability of finding the electron about the atom or the molecule.',
   '相同点：二者都是表示在原子或分子周围找到电子概率的量子力学构造。'),
 ], True),
 'fs-idm177595920-solution': ([
  ('An odd number of electrons can never be paired, regardless of the arrangement of the molecular orbitals. It will always be paramagnetic.',
   '无论分子轨道如何排列，奇数个电子都不可能全部配对，因此总是顺磁性的。'),
 ], True),
 'fs-idm100278000-solution': ([
  ('Bonding orbitals have electron density in close proximity to more than one nucleus. The interaction between the bonding positively charged nuclei and negatively charged electrons stabilizes the system.',
   '成键轨道的电子密度靠近一个以上的原子核。带正电的成键原子核与带负电的电子之间的相互作用使体系稳定。'),
 ], True),
 'fs-idm63124960-solution': ([
  ('The pairing of the two bonding electrons lowers the energy of the system relative to the energy of the nonbonded electrons.',
   '两个成键电子配对使体系能量低于未成键电子的能量。'),
 ], True),
 'fs-idm111217280-solution': ([('bond order =', '键级 ='), ('strongest bond is', '最强的键是')], True),
 'fs-idm76747104-solution': ([
  ('Yes, fluorine is a smaller atom than Li, so atoms in the 2 s orbital are closer to the nucleus and more stable.',
   '是，氟原子比锂原子小，因此 2 s 轨道中的电子更靠近原子核，也更稳定。'),
 ], True),
 'fs-idm133690944-solution': ([
  ('N 2 has s-p mixing, so the π orbitals are the last filled in N 2 2+ .',
   'N 2 存在 s-p 混合，因此在 N 2 2+ 中 π 轨道最后被填充。'),
  ('O 2 does not have s-p mixing, so the σ p orbital fills before the π orbitals.',
   'O 2 没有 s-p 混合，因此 σ p 轨道先于 π 轨道被填充。'),
 ], True),
}
build(8, ov8)

# ---------------- Chapter 9 ----------------
ov9 = {
 'fs-idm21197344-solution': ([
  ('The cutting edge of a knife that has been sharpened has a smaller surface area than a dull knife. Since pressure is force per unit area, a sharp knife will exert a higher pressure with the same amount of force and cut through material more effectively.',
   '磨利刀刃的受力面积比钝刀小。由于压强是单位面积上的力，在相同作用力下，锋利的刀产生的压强更大，因而更容易切开材料。'),
 ], True),
 'fs-idp44372288-solution': ([
  ('Lying down distributes your weight over a larger surface area, exerting less pressure on the ice compared to standing up. If you exert less pressure, you are less likely to break through thin ice.',
   '躺下时体重分布在更大的面积上，对冰面的压强比站立时小。压强越小，越不容易压破薄冰。'),
 ], True),
 'fs-idm35019472-solution': ([('torr drop', '托的下降')], True),
 'fs-idm25727664-solution': ([
  ('With a closed-end manometer, no change would be observed, since the vaporized liquid would contribute equal, opposing pressures in both arms of the manometer tube.',
   '使用闭端压力计时观察不到变化，因为汽化液体在压力计两臂中产生大小相等、方向相反的压力。'),
  ('However, with an open-ended manometer, a higher pressure reading of the gas would be obtained than expected, since',
   '但使用开端压力计时，测得的气体压强会比预期偏高，因为'),
 ], True),
 'fs-idp16137760-solution': ([
  ('As the bubbles rise, the pressure decreases, so their volume increases as suggested by Boyle’s law.',
   '气泡上升时压强减小，因此按波义耳定律其体积增大。'),
 ], True),
 'fs-idm153017968-solution': ([
  ('The number of particles in the gas increases as the volume increases.', '气体粒子数随体积增大而增加。'),
  ('temperature, pressure', '温度、压强'),
 ], True),
 'fs-idm150329120-solution': ([
  ('The curve would be farther to the right and higher up, but the same basic shape.',
   '曲线会向右上方移动，但基本形状不变。'),
 ], True),
 'fs-idm162722032-solution': ([('About', '约')], True),
 'fs-idm188679440-solution': ([('For a gas exhibiting ideal behavior:', '对于表现理想行为的气体：')], True),
 'fs-idm136587680-solution': ([('The pressure decreases by a factor of 3.', '压强减小为原来的三分之一。')], True),
 'fs-idp211830176-solution': ([
  ('Determine the moles of HgO that decompose; using the chemical equation, determine the moles of O 2 produced by decomposition of this amount of HgO; and determine the volume of O 2 from the moles of O 2 , temperature, and pressure.',
   '求分解的 HgO 的摩尔数；由化学方程式求该量 HgO 分解产生的 O 2 摩尔数；再由 O 2 摩尔数、温度和压强求 O 2 体积。'),
 ], True),
 'fs-idp39473616-solution': ([
  ('Determine the molar mass of CCl 2 F 2 . From the balanced equation, calculate the moles of H 2 needed for the complete reaction. From the ideal gas law, convert moles of H 2 into volume.',
   '求 CCl 2 F 2 的摩尔质量；由配平方程式计算完全反应所需 H 2 的摩尔数；再由理想气体定律把 H 2 摩尔数换算为体积。'),
 ], True),
 'fs-idp169761136-solution': ([
  ('Balance the equation. Determine the grams of CO 2 produced and the number of moles. From the ideal gas law, determine the volume of gas.',
   '配平方程式；求生成 CO 2 的质量（克）与摩尔数；再由理想气体定律求气体体积。'),
 ], True),
 'fs-idp44111184-solution': ([
  ('Effusion can be defined as the process by which a gas escapes through a pinhole into a vacuum.',
   '隙流可定义为气体通过小孔逸入真空的过程。'),
  ('Graham’s law states that with a mixture of two gases A and B:',
   '格雷姆定律指出，对于两种气体 A 和 B 的混合物：'),
  ('Both A and B are in the same container at the same temperature, and therefore will have the same kinetic energy:',
   'A 和 B 处于同一容器、同一温度，因而具有相同的动能：'),
  ('Therefore,', '因此，'),
  ('molar mass of B', 'B 的摩尔质量'), ('molar mass of A', 'A 的摩尔质量'),
 ], True),
 'fs-idm178556768-solution': ([
  ('Yes. At any given instant, there are a range of values of molecular speeds in a sample of gas. Any single molecule can speed up or slow down as it collides with other molecules. The average speed of all the molecules is constant at constant temperature.',
   '是。在任一瞬间，气体样品中分子速率都有一定分布。单个分子在与其他分子碰撞时可加速或减速；恒温时所有分子的平均速率保持不变。'),
 ], True),
 'fs-idp16129152-solution': ([
  ('Cooling slows the speeds of the He atoms, causing them to behave as though they were heavier.',
   '冷却使 He 原子速率减慢，表现得似乎更重。'),
 ], True),
 'fs-idm124543936-solution': ([
  ('The pressure of the gas remains constant.', '气体压强保持不变。'),
  ('The average kinetic energy doubles.', '平均动能加倍。'),
  ('The root mean square speed increases to', '均方根速率增大为原来的'),
  ('times its initial value;', '倍；'),
 ], True),
 'fs-idm150122880-solution': ([('equal', '相等'), ('less than', '小于'),
  ('net lifting capacity =', '净举升能力 =')], True),
 'fs-idm14870688-solution': ([('Gases', '气体'), ('and', '和')], True),
 'fs-idm29887312-solution': ([
  ('The gas behavior most like an ideal gas will occur under the conditions that minimize the chances of significant interactions between the gaseous atoms/molecules, namely, low pressures (fewer atoms/molecules per unit volume) and high temperatures (greater kinetic energies of atoms/molecules make them less susceptible to attractive forces).',
   '最接近理想气体的行为出现在气态原子/分子间显著相互作用机会最少的条件下，即低压（单位体积内粒子数较少）和高温（粒子动能较大，不易受吸引力影响）。'),
  ('The conditions described in (b), high temperature and low pressure, are therefore most likely to yield ideal gas behavior.',
   '因此 (b) 所述的高温低压条件最可能产生理想气体行为。'),
 ], True),
 'fs-idm89275552-solution': ([
  ('A straight horizontal line at 1.0;', '在 1.0 处的一条水平直线；'),
  ('When real gases are at low pressures and high temperatures, they behave close enough to ideal gases that they are approximated as such; however, in some cases, we see that at a high pressure and temperature, the ideal gas approximation breaks down and is significantly different from the pressure calculated by the ideal gas equation.',
   '真实气体在低压高温下与理想气体足够接近，可近似处理；但在某些情况下，高温高压时理想气体近似失效，与理想气体方程计算的压强有明显差异。'),
  ('The greater the compressibility, the more the volume matters.',
   '压缩因子越大，体积的影响越显著。'),
 ], True),
}
build(9, ov9)
