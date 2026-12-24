# -*- coding: utf-8 -*-
"""对残留英文的若干块做精确整句覆盖（保留全部 HTML/MathML 标记）。"""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from b056_core import finish, title_block, kicker, load_page

# (英文原文, 中文译文) 直接作用于块内连续文本节点串
OVERRIDE = {
 2: {
  'fs-idm61727056-solution': [
   ('(b)Higher-energy α particles that pass near the nucleus will still undergo deflection, but the faster they travel, the less the expected angle of deflection.',
    '(b)能量较高的 α 粒子经过核附近时仍会偏转，但速度越快，预期偏转角越小。'),
   ('(c)If the nucleus is smaller, the positive charge is smaller and the expected deflections are smaller—both in terms of how closely the α particles pass by the nucleus undeflected and the angle of deflection.',
    '(c)若原子核更小，正电荷更小，预期偏转也更小——无论 α 粒子不发生偏转而靠近核通过的程度，还是偏转角都更小。'),
  ],
 },
 3: {
  'fs-idm26500064-solution': [
   ('Determine the molar mass of KMnO4; determine the number of moles of KMnO4in the solution; from the number of moles and the volume of solution, determine the molarity;',
    '求 KMnO 4 的摩尔质量；求溶液中 KMnO 4 的摩尔数；由摩尔数和溶液体积求物质的量浓度；'),
  ],
 },
 5: {
  'fs-idm72048864-solution': [
   ('lesser; more heat would be lost to the coffee cup and the environment and so ΔT for the water would be lesser and the calculated q would be lesser',
    '更小；更多热量会散失到咖啡杯和环境中，因而水的 Δ T 更小，算得的 q 也更小'),
  ],
  'fs-idm40185072-solution': [
   ('greater, since taking the calorimeter’s heat capacity into account will compensate for the thermal energy transferred to the solution from the calorimeter; this approach includes the calorimeter itself, along with the solution, as “surroundings”:',
    '更大，因为计入量热计的热容可补偿量热计向溶液传递的热能；这种做法把量热计本身与溶液一并视为“环境”：'),
   ('since both qsolution and qcalorimeter are negative, including the latter term(qrxn)will yield a greater value for the heat of the dissolution',
    '由于 q solution 和 q calorimeter 均为负值，纳入后一项后所得 q rxn 对应更大的溶解热数值'),
  ],
 },
 6: {
  'fs-idp24507936-solution': [
   ('If the requirements of classical electromagnetic theory that electrons in such orbits would emit electromagnetic radiation are ignored, such atoms would be stable, having constant energy and angular momentum, but would not emit any visible light(contrary to observation).',
    '若忽略经典电磁理论中关于此类轨道上的电子会辐射电磁波的要求，这样的原子便可以是稳定的，具有恒定的能量和角动量，但不会发出任何可见光（与观察相反）。'),
   ('If classical electromagnetic theory is applied, then the Rutherford atom would emit electromagnetic radiation of continually increasing frequency(contrary to the observed discrete spectra), thereby losing energy until the atom collapsed in an absurdly short time',
    '若应用经典电磁理论，卢瑟福原子将发射频率不断升高的电磁辐射（与观测到的分立光谱相反），不断损失能量，直至在极短时间内坍缩'),
  ],
  'fs-idp68295120-solution': [
   ('Bohr also assumed that electrons orbiting the nucleus normally do not emit or absorb electromagnetic radiation, but do so when the electron switches to a different orbit.',
    '玻尔还假设，通常绕核运动的电子既不发射也不吸收电磁辐射，只有在电子切换到另一轨道时才会发生。'),
   ('In the quantum mechanical model, the electrons do not move in precise orbits(such orbits violate the Heisenberg uncertainty principle)and, instead, a probabilistic interpretation of the electron’s position at any given instant is used',
    '在量子力学模型中，电子并不沿确定轨道运动（此类轨道违反海森堡不确定性原理），而是用概率分布来描述任一时刻电子的位置'),
  ],
  'fs-idm127368704-solution': [
   ('ms determines the spin of an electron.', 'ms 决定电子的自旋。'),
  ],
 },
 7: {
  'fs-idp12625232-solution': [
   ('Removal of the4s electron in Ca requires more energy than removal of the4s electron in K because of the stronger attraction of the nucleus and the extra energy required to break the pairing of the electrons.',
    '由于原子核吸引力更强，且打破电子配对需要额外能量，从 Ca 中移去 4 s 电子比从 K 中移去 4 s 电子需要更多能量。'),
   ('The second ionization energy for K requires that an electron be removed from a lower energy level, where the attraction is much stronger from the nucleus for the electron.',
    'K 的第二电离能需要从更低能级移去电子，那里原子核对电子的吸引力强得多。'),
   ('In addition, energy is required to unpair two electrons in a full orbital.',
    '此外，使充满轨道中的两个电子解除配对也需要能量。'),
   ('For Ca, the second ionization potential requires removing only a lone electron in the exposed outer energy level.',
    '对 Ca 而言，第二电离势只需移去暴露在外层能级中的单个电子。'),
  ],
 },
 8: {
  'fs-idp29495632-solution': [
   ('Phosphorus and nitrogen can form sp3hybrids to form three bonds and hold one lone pair in PF3and NF3, respectively.',
    '磷和氮均可形成 sp 3 杂化轨道，在 PF 3 和 NF 3 中分别形成三个键并容纳一对孤对电子。'),
   ('However, nitrogen has no valence d orbitals, so it cannot form a set of sp3d hybrid orbitals to bind five fluorine atoms in NF5.',
    '但氮没有价层 d 轨道，无法形成一组 sp 3 d 杂化轨道来与五个氟原子成键生成 NF 5 。'),
   ('Phosphorus has d orbitals and can bind five fluorine atoms with sp3d hybrid orbitals in PF5.',
    '磷具有 d 轨道，可在 PF 5 中用 sp 3 d 杂化轨道与五个氟原子成键。'),
  ],
  'fs-idm165679168-solution': [
   ('Differences: Bonding orbitals result in holding two or more atoms together. Antibonding orbitals have the effect of destabilizing any bonding that has occurred.',
    '不同点：成键轨道使两个或更多原子结合在一起；反键轨道则使已形成的键不稳定。'),
  ],
  'fs-idm133690944-solution': [
   ('N2has s-p mixing, so the π orbitals are the last filled in N22+.N22+.',
    'N 2 存在 s-p 混合，因此在 N 2 2+ 中 π 轨道最后被填充。'),
   ('O2does not have s-p mixing, so the σp orbital fills before the π orbitals.',
    'O 2 没有 s-p 混合，因此 σ p 轨道先于 π 轨道被填充。'),
  ],
 },
 9: {
  'fs-idp211830176-solution': [
   ('Determine the moles of HgO that decompose; using the chemical equation, determine the moles of O2produced by decomposition of this amount of HgO; and determine the volume of O2from the moles of O2, temperature, and pressure.',
    '求分解的 HgO 的摩尔数；由化学方程式求该量 HgO 分解产生的 O 2 摩尔数；再由 O 2 摩尔数、温度和压强求 O 2 体积。'),
  ],
  'fs-idp39473616-solution': [
   ('Determine the molar mass of CCl2F2. From the balanced equation, calculate the moles of H2needed for the complete reaction. From the ideal gas law, convert moles of H2into volume.',
    '求 CCl 2 F 2 的摩尔质量；由配平方程式计算完全反应所需 H 2 的摩尔数；再由理想气体定律把 H 2 摩尔数换算为体积。'),
  ],
  'fs-idm89275552-solution': [
   ('At low pressures, the correction factor for intermolecular attractions is more significant, and the effect of the volume of the gas molecules on Z would be a small lowering compressibility.',
    '在低压下，分子间吸引力的校正因子更为显著，气体分子自身体积对压缩因子 Z 的影响只是轻微的降低。'),
   ('At higher pressures, the effect of the volume of the gas molecules themselves on Z would increase compressibility',
    '在较高压力下，气体分子自身体积对 Z 的影响会增大压缩性'),
  ],
 },
}

EXTRA = {
 2: {'fs-idm61727056-solution': [
   ('The Rutherford atom has a small, positively charged nucleus, so most α particles will pass through empty space far from the nucleus and be undeflected. Those α particles that pass near the nucleus will be deflected from their paths due to positive-positive repulsion. The more directly toward the nucleus the α particles are headed, the larger the deflection angle will be.',
    '卢瑟福原子模型有一个很小的带正电原子核，因此大多数 α 粒子会穿过远离原子核的空旷区域而不发生偏转。靠近原子核的 α 粒子会因同号电荷相斥而偏离原路径；越是对准原子核入射，偏转角越大。')]},
 6: {'fs-idp24507936-solution': [
   ('Both involve a relatively heavy nucleus with electrons moving around it, although strictly speaking, the Bohr model works only for one-electron atoms or ions.',
    '两者都涉及一个较重的原子核以及绕核运动的电子，不过严格来说，玻尔模型只适用于单电子原子或离子。'),
   ('According to classical mechanics, the Rutherford model predicts a miniature “solar system” with electrons moving about the nucleus in circular or elliptical orbits that are confined to planes.',
    '按经典力学，卢瑟福模型预示一个微型“太阳系”：电子沿限于平面内的圆形或椭圆轨道绕核运动。')],
   'fs-idp68295120-solution': [
   ('Both models have a central positively charged nucleus with electrons moving about the nucleus in accordance with the Coulomb electrostatic potential.',
    '两个模型都有位于中心的带正电原子核，电子按照库仑静电势绕核运动。'),
   ('The Bohr model assumes that the electrons move in circular orbits that have quantized energies, angular momentum, and radii that are specified by a single quantum number, n=1, 2, 3, …, but this quantization is an ad hoc assumption made by Bohr to incorporate quantization into an essentially classical mechanics description of the atom.',
    '玻尔模型假设电子在圆轨道上运动，其能量、角动量和半径由单一量子数 n = 1, 2, 3, … 决定并量子化；但这种量子化是玻尔为在本质上是经典力学的原子描述中引入量子化而作的特设假设。')],
   'fs-idm127368704-solution': [
   ('n determines the general range for the value of energy and the probable distances that the electron can be from the nucleus.',
    'n 决定能量值的大致范围以及电子离核的可能距离。'),
   ('l determines the shape of the orbital.', 'l 决定轨道的形状。'),
   ('m1determines the orientation of the orbitals of the same l value with respect to one another.',
    'm 1 决定相同 l 值的各轨道彼此之间的取向。')]},
 7: {'fs-idp12625232-solution': [
   ('When two electrons are removed from the valence shell, the Ca radius loses the outermost energy level and reverts to the lower n=3level, which is much smaller in radius.',
    '失去价电子层的两个电子后，Ca 失去最外能级，回到半径小得多的 n = 3 能级。'),
   ('The +2charge on calcium pulls the oxygen much closer compared with K, thereby increasing the lattice energy relative to a less charged ion.',
    '与 K 相比，钙的 +2 电荷把氧拉得更近，从而比电荷较低的离子产生更大的晶格能。')]},
 8: {'fs-idm165679168-solution': [
   ('Similarities: Both are bonding orbitals that can contain a maximum of two electrons.',
    '相同点：二者都是最多可容纳两个电子的成键轨道。'),
   ('Differences: σ orbitals are end-to-end combinations of atomic orbitals, whereas π orbitals are formed by side-by-side overlap of orbitals.',
    '不同点：σ 轨道由原子轨道头碰头组合而成，π 轨道则由轨道肩并肩重叠形成。'),
   ('Similarities: Both are quantum-mechanical constructs that represent the probability of finding the electron about the atom or the molecule.',
    '相同点：二者都是表示在原子或分子周围找到电子概率的量子力学构造。'),
   ('Differences: ψ for an atomic orbital describes the behavior of only one electron at a time based on the atom.',
    '不同点：原子轨道的 ψ 仅基于该原子描述单个电子的行为。'),
   ('For a molecule, ψ represents a mathematical combination of atomic orbitals.',
    '对于分子，ψ 表示原子轨道的数学组合。'),
   ('Similarities: Both are orbitals that can contain two electrons.',
    '相同点：二者都是可容纳两个电子的轨道。')]},
 9: {'fs-idm89275552-solution': [
   ('A straight horizontal line at1.0;', '在 1.0 处的一条水平直线；'),
   ('When real gases are at low pressures and high temperatures, they behave close enough to ideal gases that they are approximated as such; however, in some cases, we see that at a high pressure and temperature, the ideal gas approximation breaks down and is significantly different from the pressure calculated by the ideal gas equation.',
    '真实气体在低压高温下与理想气体足够接近，可近似处理；但在某些情况下，高温高压时理想气体近似失效，与理想气体方程计算的压强有明显差异。'),
   ('The greater the compressibility, the more the volume matters.',
    '压缩因子越大，体积的影响越显著。')]},
}
for ch, ov in EXTRA.items():
    for bid, pairs in ov.items():
        OVERRIDE.setdefault(ch, {}).setdefault(bid, [])
        OVERRIDE[ch][bid] = pairs + OVERRIDE[ch][bid]

EXTRA2 = {
 2: {'fs-idm61727056-solution': [
   ('If the nucleus is larger, the positive charge is larger and the expected deflections are larger—more α particles will be deflected, and the deflection angles will be larger.',
    '若原子核更大，正电荷更大，预期偏转也更大——更多 α 粒子将发生偏转，且偏转角更大。'),
   ('The paths followed by the α particles match the predictions from (a), (b), and (c).',
    'α 粒子所经路径与 (a)、(b)、(c) 的预测一致。')]},
 6: {'fs-idp24507936-solution': [
   ('If classical electromagnetic theory is applied, then the Rutherford atom would emit electromagnetic radiation of continually increasing frequency (contrary to the observed discrete spectra), thereby losing energy until the atom collapsed in an absurdly short time (contrary to the observed long-term stability of atoms).',
    '若应用经典电磁理论，卢瑟福原子将发射频率不断升高的电磁辐射（与观测到的分立光谱相反），不断损失能量，直至在极短时间内坍缩（与观测到的原子长期稳定性相反）。'),
   ('The Bohr model retains the classical mechanics view of circular orbits confined to planes having constant energy and angular momentum, but restricts these to quantized values dependent on a single quantum number, n.',
    '玻尔模型保留了经典力学中限于平面内、具有恒定能量和角动量的圆轨道图像，但将其限制为依赖单一量子数 n 的量子化取值。'),
   ('The orbiting electron in Bohr’s model is assumed not to emit any electromagnetic radiation while moving about the nucleus in its stationary orbits, but the atom can emit or absorb electromagnetic radiation when the electron changes from one orbit to another.',
    '玻尔模型假定，电子在定态轨道上绕核运动时不发射电磁辐射，只有当电子从一个轨道跃迁到另一轨道时，原子才会发射或吸收电磁辐射。'),
   ('Because of the quantized orbits, such “quantum jumps” will produce discrete spectra, in agreement with observations.',
    '由于轨道是量子化的，这类“量子跃迁”会产生分立光谱，与观测结果一致。')],
   'fs-idp68295120-solution': [
   ('with a mathematical function ψ called a wavefunction that can be used to determine the electron’s spatial probability distribution.',
    '并用称为波函数的数学函数 ψ 来确定电子的空间概率分布。'),
   ('These wavefunctions, or orbitals, are three-dimensional stationary waves that can be specified by three quantum numbers that arise naturally from their underlying mathematics (no ad hoc assumptions required):',
    '这些波函数即轨道，是三维驻波，可由其底层数学自然导出的三个量子数确定（无需特设假设）：'),
   ('the principal quantum number, n (the same one used by Bohr), which specifies shells such that orbitals having the same n all have the same energy and approximately the same spatial extent;',
    '主量子数 n（与玻尔所用的相同），它规定电子层，使 n 相同的轨道具有相同能量和近似相同的空间范围；'),
   ('the angular momentum quantum number l, which is a measure of the orbital’s angular momentum and corresponds to the orbitals’ general shapes, as well as specifying subshells such that orbitals having the same l (and n) all have the same energy;',
    '角动量量子数 l，它是轨道角动量的量度，对应轨道的大致形状，并规定亚层，使 l（和 n）相同的轨道具有相同能量；'),
   ('and the orientation quantum number m, which is a measure of the z component of the angular momentum and corresponds to the',
    '以及取向量子数 m，它是角动量 z 分量的量度，对应于')]},
 7: {'fs-idp12625232-solution': [
   ('(d) In Al, the removed electron is relatively unprotected and unpaired in a p orbital. The higher energy for Mg mainly reflects the unpairing of the 2s electron.',
    '(d) 在 Al 中，被移去的电子位于 p 轨道，受屏蔽较小且未成对。Mg 的第二电离能较高，主要反映 2 s 电子的解除配对所需能量。')]},
 9: {'fs-idm89275552-solution': [
   ('At higher pressures, the effect of the volume of the gas molecules themselves on Z would increase compressibility (see Figure 9.35).',
    '在较高压力下，气体分子自身体积对 Z 的影响会增大压缩性（见图 9.35）。'),
   ('(d) Once again, at low pressures, the effect of intermolecular attractions on Z would be more important than the correction factor for the volume of the gas molecules themselves, though perhaps still small.',
    '(d) 同样，在低压下，分子间吸引力对 Z 的影响比气体分子自身体积的校正项更重要，尽管可能仍然较小。'),
   ('At higher pressures and low temperatures, the effect of intermolecular attractions would be larger. See Figure 9.35.',
    '在较高压力和较低温度下，分子间吸引力的影响会更大。见图 9.35。')]},
}
for ch, ov in EXTRA2.items():
    for bid, pairs in ov.items():
        OVERRIDE.setdefault(ch, {}).setdefault(bid, [])
        OVERRIDE[ch][bid] = pairs + OVERRIDE[ch][bid]

EXTRA3 = {
 6: {'fs-idp68295120-solution': [
   ('and corresponds to the orientations of the orbitals.',
    '并对应轨道的空间取向。'),
   ('The Bohr model gives the same expression for the energy as the quantum mechanical expression and, hence, both properly account for hydrogen’s discrete spectrum (an example of getting the right answers for the wrong reasons, something that many chemistry students can sympathize with), but gives the wrong expression for the angular momentum (Bohr orbits necessarily all have non-zero angular momentum, but some quantum orbitals [s orbitals] can have zero angular momentum).',
    '玻尔模型给出的能量表达式与量子力学表达式相同，因而二者都能正确解释氢的分立光谱（这是“理由错误却答案正确”的一个例子，许多化学学生对此应有共鸣），但玻尔模型给出的角动量表达式是错误的（玻尔轨道的角动量必然非零，而某些量子轨道［s 轨道］的角动量可以为零）。'),
   ('and the orientation quantum number m, which is a measure of the z component of the angular momentum',
    '以及取向量子数 m，它是角动量 z 分量的量度')]},
}
for ch, ov in EXTRA3.items():
    for bid, pairs in ov.items():
        OVERRIDE.setdefault(ch, {}).setdefault(bid, [])
        OVERRIDE[ch][bid] = pairs + OVERRIDE[ch][bid]

# 与 b056_ch_all.py 一致的归一化函数
def norm_key(t):
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\s*([×⟶=<>≤≥()])\s*', r'\1', t)
    t = re.sub(r'([A-Za-z])\s+([0-9])', r'\1\2', t)
    t = re.sub(r'([0-9])\s+([A-Za-z])', r'\1\2', t)
    t = re.sub(r'([0-9])\s+([0-9])', r'\1\2', t)
    return t

def apply(en, pairs):
    ps = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(ps) if p and not p.startswith('<')]
    if not idx: return en
    S = norm_key(''.join(ps[i] for i in idx))
    changes = []
    for a, b in sorted(pairs, key=lambda x: -len(x[0])):
        na = norm_key(a)
        start = 0
        while True:
            k = S.find(na, start)
            if k < 0: break
            if any(not (k + len(na) <= c0 or k >= c1) for c0, c1, _ in changes):
                start = k + 1; continue
            changes.append((k, k + len(na), b))
            start = k + len(na)
    if not changes: return en
    changes.sort()
    out, pos = [], 0
    for c0, c1, b in changes:
        out.append(S[pos:c0]); out.append(b); pos = c1
    out.append(S[pos:])
    newS = ''.join(out)
    ps[idx[0]] = newS
    for i in idx[1:]: ps[i] = ''
    return ''.join(ps)

for ch, ov in OVERRIDE.items():
    slug = f'chapter-{ch}'
    d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
    zh = {'title-' + slug: title_block(slug, '21', f'第 {ch} 章'), 'blk-00001': kicker(f'第 {ch} 章')}
    for bid, en in by.items():
        if bid.startswith('title-') or bid == 'blk-00001': continue
        z = apply(en, ov.get(bid, []))
        if not ov.get(bid):
            z = json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))['blocks']
            z = [x['zh'] for x in z if x['id'] == bid][0]
        m = re.search(r'aria-label="Go to (\d+)"', z)
        if m: z = z.replace(m.group(0), f'aria-label="前往第 {m.group(1)} 题"')
        zh[bid] = z
    finish(slug, f'第 {ch} 章', zh)
