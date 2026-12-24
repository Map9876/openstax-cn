# -*- coding: utf-8 -*-
import sys
sys.path.insert(0,'tools/translations')
from b054_core import tr, fig, common, finish, load_page

slug='21-3-radioactive-decay'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
zh=common(slug,'21.3','放射性衰变',[
 '识别常见的放射性衰变方式','识别核衰变反应中常见的粒子与能量','书写并配平核衰变方程式',
 '计算衰变过程的动力学参数（包括半衰期）','描述常见的放射性测年技术'],
 '3952d555-bfd0-4527-94d4-17af3703ea9e')
zh['title-'+slug]='<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">21.3 放射性衰变</span></h2>'

def P(bid, pairs): zh[bid]=tr(by[bid],pairs)
def F(bid, cap, alt=None): zh[bid]=fig(by[bid],cap,alt)

P('fs-idp102942608',[
 ('Following the somewhat serendipitous discovery of radioactivity by Becquerel, many prominent scientists began to investigate this new, intriguing phenomenon.',
  '贝克勒尔偶然发现放射性之后，许多著名科学家开始研究这一新奇而引人入胜的现象。'),
 ('Among them were Marie Curie','其中有玛丽·居里'),
 ('(the first woman to win a Nobel Prize, and the only person to win two Nobel Prizes in different sciences—chemistry and physics), who was the first to coin the term “radioactivity,” and Ernest Rutherford',
  '（首位获诺贝尔奖的女性，也是唯一在两个不同科学领域——化学与物理学——两度获诺贝尔奖的人），她首创了“放射性”一词；还有欧内斯特·卢瑟福'),
 ('(of gold foil experiment fame), who investigated and named three of the most common types of radiation.',
  '（以金箔实验闻名），他研究并命名了三种最常见的辐射类型。'),
 ('During the beginning of the twentieth century, many radioactive substances were discovered, the properties of radiation were investigated and quantified, and a solid understanding of radiation and nuclear decay was developed.',
  '20 世纪初，人们发现了许多放射性物质，对辐射的性质进行了研究和定量测定，并建立了对辐射与核衰变的扎实认识。'),
])
P('fs-idp202642016',[
 ('The spontaneous change of an unstable nuclide into another is ',
  '不稳定核素自发转变为另一种核素的过程称为'),
 ('radioactive decay','放射性衰变'),
 ('. The unstable nuclide is called the ', '。这种不稳定核素称为'),
 ('parent nuclide','母核素'),
 ('; the nuclide that results from the decay is known as the ', '；衰变产生的核素称为'),
 ('daughter nuclide','子核素'),
 ('. The daughter nuclide may be stable, or it may decay itself.',
  '。子核素可以是稳定的，也可能继续衰变。'),
 ('The radiation produced during radioactive decay is such that the daughter nuclide lies closer to the band of stability than the parent nuclide, so the location of a nuclide relative to the band of stability can serve as a guide to the kind of decay it will undergo ( ',
  '放射性衰变产生的辐射使子核素比母核素更接近稳定带，因此核素相对于稳定带的位置可作为判断其衰变类型的依据（'),
 (').','）。'),
])
F('CNX_Chem_21_03_Reaction1',
 '铀-238 原子核（母核素）经 α 衰变生成钍-234（子核素）。α 粒子从铀-238 核中带走两个质子（绿色）和两个中子（灰色）。',
 '铀-238 核放出由两个质子和两个中子组成的 α 粒子，转变为钍-234 核的示意图。')
zh['blk-00001']='<h3 data-type="title">放射性衰变的类型</h3>'
P('fs-idp130339440',[
 ('Ernest Rutherford’s experiments involving the interaction of radiation with a magnetic or electric field ( ',
  '欧内斯特·卢瑟福关于辐射与磁场或电场相互作用的实验（'),
 (' ) helped him determine that one type of radiation consisted of positively charged and relatively massive α particles; a second type was made up of negatively charged and much less massive β particles; and a third was uncharged electromagnetic waves, γ rays.',
  '）帮助他确定：一种辐射由带正电且质量较大的 α 粒子组成；第二种由带负电且质量小得多的 β 粒子组成；第三种是不带电的电磁波，即 γ 射线。'),
 ('We now know that α particles are high-energy helium nuclei, β particles are high-energy electrons, and γ radiation compose high-energy electromagnetic radiation.',
  '我们现在知道，α 粒子是高能氦核，β 粒子是高能电子，γ 辐射则是高能电磁辐射。'),
 ('We classify different types of radioactive decay by the radiation produced.',
  '我们按所产生的辐射对放射性衰变的不同类型进行分类。'),
])
F('CNX_Chem_21_03_Radiation',
 'α 粒子被负极板吸引且偏转较小，说明它带正电且质量较大；β 粒子被正极板吸引且偏转较大，说明它带负电且质量较轻；γ 射线不受电场影响，说明它不带电。',
 '辐射通过电场时，α 粒子向负极板轻微偏转，β 粒子向正极板大幅偏转，γ 射线直线穿过。')
P('fs-idm41800032',[
 ('Alpha (α) decay is the emission of an α particle from the nucleus. For example, polonium-210 undergoes α decay:',
  'α 衰变是从原子核放出 α 粒子的过程。例如，钋-210 发生 α 衰变：'),
])
P('fs-idp202270256',[
 ('Alpha decay occurs primarily in heavy nuclei (A &gt; 200, Z &gt; 83).',
  'α 衰变主要发生在重核中（A &gt; 200，Z &gt; 83）。'),
 ('Because the loss of an α particle gives a daughter nuclide with a mass number four units smaller and an atomic number two units smaller than those of the parent nuclide, the daughter nuclide has a larger n:p ratio than the parent nuclide.',
  '由于失去一个 α 粒子使子核素的质量数比母核素小 4、原子序数小 2，因此子核素的 n:p 比大于母核素。'),
 ('If the parent nuclide undergoing α decay lies below the band of stability (refer to ',
  '若发生 α 衰变的母核素位于稳定带下方（参见'),
 (' ), the daughter nuclide will lie closer to the band.',
  '），子核素将更接近稳定带。'),
])
P('fs-idm2875904',[
 ('Beta (β) decay is the emission of an electron from a nucleus. Iodine-131 is an example of a nuclide that undergoes β decay:',
  'β 衰变是从原子核放出电子的过程。碘-131 是发生 β 衰变的核素实例：'),
])
P('fs-idp100287120',[
 ('Beta decay, which can be thought of as the conversion of a neutron into a proton and a β particle, is observed in nuclides with a large n:p ratio.',
  'β 衰变可看作中子转变为质子和 β 粒子的过程，见于 n:p 比偏大的核素。'),
 ('The beta particle (electron) emitted is from the atomic nucleus and is not one of the electrons surrounding the nucleus.',
  '放出的 β 粒子（电子）来自原子核，并非核外电子之一。'),
 ('Such nuclei lie above the band of stability.',
  '这类原子核位于稳定带上方。'),
 ('Emission of an electron does not change the mass number of the nuclide but does increase the number of its protons and decrease the number of its neutrons.',
  '放出电子不改变核素的质量数，但使质子数增加、中子数减少。'),
 ('Consequently, the n:p ratio is decreased, and the daughter nuclide lies closer to the band of stability than did the parent nuclide.',
  '因此 n:p 比降低，子核素比母核素更接近稳定带。'),
])
P('fs-idp8043424',[
 ('Gamma emission (γ emission) is observed when a nuclide is formed in an excited state and then decays to its ground state with the emission of a γ ray, a quantum of high-energy electromagnetic radiation.',
  '当核素以激发态生成、随后通过放出 γ 射线（高能电磁辐射的一个量子）衰变至基态时，可观察到 γ 发射（γ 衰变）。'),
 ('The presence of a nucleus in an excited state is often indicated by an asterisk (*).',
  '原子核处于激发态常用星号（*）表示。'),
 ('Cobalt-60 emits γ radiation and is used in many applications including cancer treatment:',
  '钴-60 放出 γ 辐射，被用于包括癌症治疗在内的许多应用：'),
])
P('fs-idp50313008',[
 ('There is no change in mass number or atomic number during the emission of a γ ray unless the γ emission accompanies one of the other modes of decay.',
  '放出 γ 射线时质量数和原子序数均不改变，除非 γ 发射伴随其他衰变方式发生。'),
])
P('fs-idp18009856',[
 ('Positron emission (β', '正电子发射（β'),
 (' decay ) is the emission of a positron from the nucleus. Oxygen-15 is an example of a nuclide that undergoes positron emission:',
  ' 衰变）是从原子核放出正电子的过程。氧-15 是发生正电子发射的核素实例：'),
])
P('fs-idp125268336',[
 ('Positron emission is observed for nuclides in which the n:p ratio is low.',
  'n:p 比偏低的核素会发生正电子发射。'),
 ('These nuclides lie below the band of stability.', '这类核素位于稳定带下方。'),
 ('Positron decay is the conversion of a proton into a neutron with the emission of a positron.',
  '正电子衰变是质子转变为中子并放出正电子的过程。'),
 ('The n:p ratio increases, and the daughter nuclide lies closer to the band of stability than did the parent nuclide.',
  'n:p 比升高，子核素比母核素更接近稳定带。'),
])
P('fs-idp123320528',[
 ('Electron capture occurs when one of the inner electrons in an atom is captured by the atom’s nucleus.',
  '电子俘获是指原子内层电子之一被原子核俘获的过程。'),
 ('For example, potassium-40 undergoes electron capture:','例如，钾-40 发生电子俘获：'),
])
P('fs-idm42894208',[
 ('Electron capture occurs when an inner shell electron combines with a proton and is converted into a neutron.',
  '电子俘获发生时，内层电子与质子结合并转变为中子。'),
 ('The loss of an inner shell electron leaves a vacancy that will be filled by one of the outer electrons.',
  '内层电子的失去留下空位，将由外层电子填补。'),
 ('As the outer electron drops into the vacancy, it will emit energy.',
  '外层电子跃迁填入空位时会释放能量。'),
 ('In most cases, the energy emitted will be in the form of an X-ray.',
  '多数情况下，释放的能量以 X 射线形式出现。'),
 ('Like positron emission, electron capture occurs for “proton-rich” nuclei that lie below the band of stability.',
  '与正电子发射类似，电子俘获发生于位于稳定带下方的“富质子”核。'),
 ('Electron capture has the same effect on the nucleus as does positron emission: The atomic number is decreased by one and the mass number does not change.',
  '电子俘获对原子核的作用与正电子发射相同：原子序数减 1，质量数不变。'),
 ('This increases the n:p ratio, and the daughter nuclide lies closer to the band of stability than did the parent nuclide.',
  '这使 n:p 比升高，子核素比母核素更接近稳定带。'),
 ('Whether electron capture or positron emission occurs is difficult to predict.',
  '究竟发生电子俘获还是正电子发射难以预测。'),
 ('The choice is primarily due to kinetic factors, with the one requiring the smaller activation energy being the one more likely to occur.',
  '这主要取决于动力学因素，所需活化能较小的过程更可能发生。'),
])
P('fs-idp132245344',[
 ('Figure 21.7 summarizes these types of decay, along with their equations and changes in atomic and mass numbers.',
  '图 21.7 汇总了这些衰变类型及其方程式和原子序数、质量数的变化。'),
])
F('CNX_Chem_21_03_RadioDecay',
 '此表汇总了各类衰变的类型、核反应方程式、表示方式以及质量数或原子序数的变化。',
 '汇总 α 衰变、β 衰变、γ 发射、正电子发射和电子俘获的方程式及质量数、原子序数变化的表格。')
zh['blk-00003']='<h4 data-type="title">PET 扫描</h4>'
P('fs-idp214075136',[
 ('Positron emission tomography (PET) scans use radiation to diagnose and track health conditions and monitor medical treatments by revealing how parts of a patient’s body function ( ',
  '正电子发射断层扫描（PET）利用辐射揭示患者身体各部位的功能，从而诊断和追踪健康状况并监测医疗效果（'),
 (' ). To perform a PET scan, a positron-emitting radioisotope is produced in a cyclotron and then attached to a substance that is used by the part of the body being investigated.',
  '）。进行 PET 扫描时，先在回旋加速器中制得发射正电子的放射性同位素，再将其连接到被检查部位所利用的物质上。'),
 ('This “tagged” compound, or radiotracer, is then put into the patient (injected via IV or breathed in as a gas), and how it is used by the tissue reveals how that organ or other area of the body functions.',
  '这种“标记”化合物即放射性示踪剂，随后导入患者体内（静脉注射或以气体吸入），组织对它的利用方式即可反映该器官或身体其他部位的功能。'),
])
F('CNX_Chem_21_03_PETScan',
 '(a) PET 扫描仪利用辐射提供患者身体某部位功能的图像。所得扫描图可用于健康脑部成像 (b)，也可用于诊断阿尔茨海默病等疾病 (c)。（a 图来源：Jens Maus 作品改编）',
 'PET 扫描仪设备，以及健康大脑与阿尔茨海默病患者大脑的对比扫描图。')
zh['blk-00005']='<h3 data-type="title">放射性衰变系</h3>'
P('fs-idp54304864',[
 ('The naturally occurring radioactive isotopes of the heaviest elements fall into chains of successive disintegrations, or decays, and all the species in one chain constitute a radioactive family, or ',
  '最重元素的天然放射性同位素构成一连串连续的蜕变（衰变）链，同一链中的所有物种组成一个放射性家族，即'),
 ('radioactive decay series','放射性衰变系'),
 ('. Three of these series include most of the naturally radioactive elements of the periodic table.',
  '。其中三个衰变系涵盖了元素周期表中大多数天然放射性元素。'),
 ('They are the uranium series, the actinide series, and the thorium series.',
  '它们是铀系、锕系和钍系。'),
 ('The neptunium series is a fourth series, which is no longer significant on the earth because of the short half-lives of the species involved.',
  '镎系是第四个衰变系，由于其中各物种半衰期很短，在地球上已不再重要。'),
 ('Each series is characterized by a parent (first member) that has a long half-life and a series of daughter nuclides that ultimately lead to a stable end-product—that is, a nuclide on the band of stability ( ',
  '每个衰变系都以半衰期很长的母核（首成员）为起点，经过一系列子核素，最终到达稳定的终产物——即位于稳定带上的核素（'),
 (' ). In all three series, the end-product is a stable isotope of lead.',
  '）。上述三个衰变系的终产物都是铅的稳定同位素。'),
 ('The neptunium series, previously thought to terminate with bismuth-209, terminates with thallium-205.',
  '镎系过去被认为终止于铋-209，实际上终止于铊-205。'),
])
F('CNX_Chem_21_03_DecayS',
 '铀-238 经过由 14 个独立步骤组成的放射性衰变系，最终生成稳定的铅-206。该衰变系包含 8 次 α 衰变和 6 次 β 衰变。',
 '以中子数和质子数为坐标，显示铀-238 经 14 步衰变生成铅-206 的衰变系图。')
zh['blk-00007']='<h3 data-type="title">放射性半衰期</h3>'
P('fs-idp135905344',[
 ('Radioactive decay follows first-order kinetics.', '放射性衰变遵循一级动力学。'),
 ('Since first-order reactions have already been covered in detail in the kinetics chapter, we will now apply those concepts to nuclear decay reactions.',
  '由于动力学章节已详细讨论过一级反应，现在将这些概念应用于核衰变反应。'),
 ('Each radioactive nuclide has a characteristic, constant half-life ( ',
  '每种放射性核素都有其特征性的恒定半衰期（'),
 (' ), the time required for half of the atoms in a sample to decay.',
  '），即样品中一半原子发生衰变所需的时间。'),
 ('An isotope’s half-life allows us to determine how long a sample of a useful isotope will be available, and how long a sample of an undesirable or dangerous isotope must be stored before it decays to a low-enough radiation level that is no longer a problem.',
  '同位素的半衰期使我们能够确定有用同位素样品可使用多久，以及有害或危险同位素样品需存放多久才能衰变到不再构成问题的辐射水平。'),
])
P('fs-idm89252176',[
 ('For example, cobalt-60, an isotope that emits gamma rays used to treat cancer, has a half-life of 5.27 years ( ',
  '例如，用于癌症治疗的 γ 射线发射体钴-60 的半衰期为 5.27 年（'),
 (' ). In a given cobalt-60 source, since half of the ',
  '）。对于给定的钴-60 放射源，由于每 5.27 年有一半的 '),
 (' nuclei decay every 5.27 years, both the amount of material and the intensity of the radiation emitted is cut in half every 5.27 years.',
  ' 核发生衰变，物质量和发射的辐射强度每 5.27 年都减半。'),
 ('(Note that for a given substance, the intensity of radiation that it produces is directly proportional to the rate of decay of the substance and the amount of the substance.)',
  '（注意，对于给定物质，其产生的辐射强度与该物质的衰变速率及物质量成正比。）'),
 ('This is as expected for a process following first-order kinetics.',
  '这符合一级动力学过程的预期。'),
 ('Thus, a cobalt-60 source that is used for cancer treatment must be replaced regularly to continue to be effective.',
  '因此，用于癌症治疗的钴-60 放射源必须定期更换才能保持有效。'),
])
F('CNX_Chem_21_03_HalfLife',
 '钴-60 的半衰期为 5.27 年：5.27 年后（一个半衰期）剩余 50%，10.54 年后（两个半衰期）剩余 25%，15.81 年后（三个半衰期）剩余 12.5%，依此类推。',
 '显示钴-60 随半衰期个数递减的剩余比例曲线图。')
P('fs-idm84262544',[
 ('Since nuclear decay follows first-order kinetics, we can adapt the mathematical relationships used for first-order chemical reactions.',
  '由于核衰变遵循一级动力学，可沿用一级化学反应的数学关系式。'),
 ('We generally substitute the number of nuclei, ', '通常用原子核数 '),
 (' , for the concentration.', ' 代替浓度。'),
 ('If the rate is stated in nuclear decays per second, we refer to it as the activity of the radioactive sample.',
  '若速率以每秒核衰变数表示，则称为放射性样品的活度。'),
 ('The rate for radioactive decay is:','放射性衰变速率为：'),
])
P('fs-idp16246080',[('decay rate = ','衰变速率 = '),('with ','，其中 '),(' = the decay constant for the particular radioisotope',' 为该放射性同位素的衰变常数')])
P('fs-idm22877072',[
 ('The decay constant, ','衰变常数 '),
 (', which is the same as a rate constant discussed in the kinetics chapter.',
  ' 与动力学章节讨论的速率常数含义相同。'),
 ('It is possible to express the decay constant in terms of the half-life, ',
  '可用半衰期 '),
 (' :',' 表示衰变常数：'),
])
P('fs-idp20089360',[('The first-order equations relating amount, ','关联数量 '),(' , and time are:',' 与时间 '),(' 的一级反应方程为：','')])
P('fs-idp61393104',[
 ('where ','其中 '),
 (' is the initial number of nuclei or moles of the isotope, and ',' 为同位素初始的原子核数或物质的量（摩尔），'),
 (' is the number of nuclei/moles remaining at time ',' 为时刻 '),
 (' . ',' 剩余的原子核数/摩尔数。'),
 (' applies these calculations to find the rates of radioactive decay for specific nuclides.',
  '将这些计算应用于求算特定核素的放射性衰变速率。'),
])
zh['blk-00009']='<h4 data-type="title">放射性衰变速率</h4>'
P('fs-idp30533728',[('(a) What is the decay constant for the radioactive disintegration of cobalt-60?',
 '(a) 钴-60 放射性衰变的衰变常数是多少？')])
P('fs-idp132429920',[('(b) Calculate the fraction of a sample of the ','(b) 计算 '),(' isotope that will remain after 15 years.',' 同位素样品在 15 年后剩余的比例。')])
P('fs-idp176097216',[('(c) How long does it take for a sample of ','(c) '),(' to disintegrate to the extent that only 2.0% of the original amount remains?',' 样品需经多长时间才衰变到仅剩原始量的 2.0%？')])
zh['blk-00011']='<h4 data-type="title">解答</h4>'
P('fs-idp141655056',[
 ('(b) The fraction of ','(b) 时刻 '),
 (' that is left after time ',' 之后剩余的 '),
 (' is given by ',' 的比例由 '),
 ('. Rearranging the first-order relationship ',' 给出。将一级关系式 '),
 (' to solve for this ratio yields:', ' 重排以求解该比值，得：'),
])
P('fs-idm19598048',[
 ('The fraction of ',' 在 15.0 年后剩余的比例为 '),
 (' that will remain after 15.0 years is 0.138. Or put another way, ',
  '。换句话说，'),
 (' of the ',' 中原有 '),
 (' originally present will remain after 15 years.',
  ' 在 15 年后仍有 13.8% 保留下来。'),
])
P('fs-idp82234704',[
 ('(c) 2.00% of the original amount of ','(c) 原始量的 2.00% 等于 '),
 (' is equal to ','。将其代入一级动力学的时间方程，得：'),
 ('. Substituting this into the equation for time for first-order kinetics, we have:',''),
])
zh['blk-00013']='<h4 data-type="title">检验你的学习</h4>'
P('fs-idp76857680',[
 ('Because each nuclide has a specific number of nucleons, a particular balance of repulsion and attraction, and its own degree of stability, the half-lives of radioactive nuclides vary widely.',
  '由于每种核素具有特定的核子数、特定的排斥与吸引平衡以及自身的稳定程度，放射性核素的半衰期差异极大。'),
 ('For example: the half-life of ','例如：'),
 (' is 1.9 ',' 的半衰期为 1.9 '),
 (' years; ',' 年；'),
 (' is 24,000 years; ',' 为 24,000 年；'),
 (' is 3.82 days; and element-111 (Rg for roentgenium) is 1.5 ',' 为 3.82 天；111 号元素（錀，Rg）为 1.5 '),
 (' seconds. ',' 秒。'),
 ('The half-lives of a number of radioactive isotopes important to medicine are shown in ',
  '若干对医学重要的放射性同位素的半衰期列于'),
 (', and others are listed in ', '，其他列于'),
 ('.','。'),
])
P('fs-idp14399952',[
 ('>Type<','>类型<'),('>Decay Mode<','>衰变方式<'),('>Half-Life<','>半衰期<'),('>Uses<','>用途<'),
 ('>F-18<','>F-18<'),('>Co-60<','>Co-60<'),('>Tc-99m<','>Tc-99m<'),('>I-131<','>I-131<'),('>Tl-201<','>Tl-201<'),
 ('>β + decay<','>β⁺ 衰变<'),('>β decay, γ decay<','>β 衰变、γ 衰变<'),('>γ decay<','>γ 衰变<'),('>electron capture<','>电子俘获<'),
 ('>110. minutes<','>110. 分钟<'),('>5.27 years<','>5.27 年<'),('>8.01 hours<','>8.01 小时<'),('>8.02 days<','>8.02 天<'),('>73 hours<','>73 小时<'),
 ('>PET scans<','>PET 扫描<'),('>cancer treatment<','>癌症治疗<'),
 ('>scans of brain, lung, heart, bone<','>脑、肺、心脏、骨骼扫描<'),
 ('>thyroid scans and treatment<','>甲状腺扫描与治疗<'),
 ('>heart and arteries scans; cardiac stress tests<','>心脏与动脉扫描；心脏负荷试验<'),
])
zh['blk-00015']='<h3 data-type="title">放射性测年</h3>'
P('fs-idm40273488',[
 ('Several radioisotopes have half-lives and other properties that make them useful for purposes of “dating” the origin of objects such as archaeological artifacts, formerly living organisms, or geological formations.',
  '若干放射性同位素的半衰期及其他性质使它们可用于测定考古文物、曾为生物体的物体或地质构造的起源年代。'),
 ('This process is ','这一过程称为'),
 ('radiometric dating','放射性测年'),
 (' and has been responsible for many breakthrough scientific discoveries about the geological history of the earth, the evolution of life, and the history of human civilization.',
  '，它在地球地质史、生命演化和人类文明史方面带来了许多突破性科学发现。'),
 ('We will explore some of the most common types of radioactive dating and how the particular isotopes work for each type.',
  '我们将介绍最常见的几种放射性测年方法，以及各方法中特定同位素的工作原理。'),
])
zh['blk-00017']='<h4 data-type="title">利用碳-14 进行放射性测年</h4>'
P('fs-idm42065648',[
 ('The radioactivity of carbon-14 provides a method for dating objects that were a part of a living organism.',
  '碳-14 的放射性为测定曾属于生物体的物体年代提供了方法。'),
 ('This method of radiometric dating, which is also called radiocarbon dating or carbon-14 dating, is accurate for dating carbon-containing substances that are up to about 30,000 years old, and can provide reasonably accurate dates up to a maximum of about 50,000 years old.',
  '这种放射性测年法也称放射性碳测年或碳-14 测年，对年代不超过约 30,000 年的含碳物质测定准确，最高可给出约 50,000 年以内较为准确的年代。'),
])
P('fs-idp34827216',[
 ('Naturally occurring carbon consists of three isotopes: ', '天然碳由三种同位素组成：'),
 (', which constitutes about 99% of the carbon on earth; ', '，约占地球上碳的 99%；'),
 (', about 1% of the total; and trace amounts of ', '，约占总量的 1%；以及痕量的 '),
 ('. Carbon-14 forms in the upper atmosphere by the reaction of nitrogen atoms with neutrons from cosmic rays in space:',
  '。碳-14 在高层大气中由氮原子与来自太空宇宙射线的中子反应生成：'),
])
P('fs-idp25818480',[
 ('All isotopes of carbon react with oxygen to produce CO', '碳的所有同位素都与氧反应生成 CO'),
 (' molecules.', ' 分子。'),
 ('The ratio of ',' 与 '),
 (' depends on the ratio of ',' 的比值取决于大气中 '),
 (' in the atmosphere.', ' 与 '),
 ('The natural abundance of ',' 的比值。'),
 (' in the atmosphere is approximately 1 part per trillion; until recently, this has generally been constant over time, as seen is gas samples found trapped in ice.',
  '在大气中的天然丰度约为万亿分之一；直到最近，这一比值总体上随时间保持恒定，这从冰层中封存的气体样品可见一斑。'),
 ('The incorporation of ',' 与 '),
 (' into plants is a regular part of the photosynthesis process, which means that the ',' 被植物吸收是光合作用的常规环节，这意味着活植物中的 '),
 (' ratio found in a living plant is the same as the ',' 比值与大气中的 '),
 (' ratio in the atmosphere.', ' 比值相同。'),
 ('But when the plant dies, it no longer traps carbon through photosynthesis.',
  '但植物死亡后，便不再通过光合作用固定碳。'),
 ('Because ','由于 '),
 (' is a stable isotope and does not undergo radioactive decay, its concentration in the plant does not change.',
  ' 是稳定同位素、不发生放射性衰变，其在植物中的浓度不变。'),
 ('However, carbon-14 decays by β emission with a half-life of 5730 years:',
  '然而碳-14 通过 β 发射衰变，半衰期为 5730 年：'),
])
P('fs-idm11295264',[
 ('Thus, the ','因此，植物死亡后 '),
 (' ratio gradually decreases after the plant dies.', ' 比值逐渐降低。'),
 ('The decrease in the ratio with time provides a measure of the time that has elapsed since the death of the plant (or other organism that ate the plant).',
  '该比值随时间的降低可用于度量植物（或取食该植物的其他生物）死亡后经过的时间。'),
 (' Figure 21.11 visually depicts this process.', ' 图 21.11 直观展示了这一过程。'),
])
F('CNX_Chem_21_03_CarbonDate',
 '植物和动物在存活时吸收稳定的碳-12 和放射性的碳-14，体内二者维持恒定水平。死亡后，碳-14 衰变，残骸中的 C-14:C-12 比值下降。将该比值与生物体内的 C-14:C-12 比值比较，即可确定该生物 living（死亡）至今的时间。',
 '显示活体中碳-14 与碳-12 比值恒定、死亡后碳-14 逐渐减少的示意图。')
F('CNX_Chem_21_03_DSScrolls',
 '碳-14 测年表明，这些死海古卷的纸页是用公元前 100 年至公元 50 年间死亡的植物所制纸张书写或抄录的。',
 '死海古卷残页照片。')
P('fs-idm5880176',[
 ('For example, with the half-life of ','例如，'),
 (' being 5730 years, if the ',' 的半衰期为 5730 年，若考古发掘中某木制品的 '),
 (' ratio in a wooden object found in an archaeological dig is half what it is in a living tree, this indicates that the wooden object is 5730 years old.',
  ' 比值为活树的一半，则表明该木制品已有 5730 年历史。'),
 ('Highly accurate determinations of ', '利用质谱仪，仅需极小样品（少至一毫克）即可对 '),
 (' ratios can be obtained from very small samples (as little as a milligram) by the use of a mass spectrometer.',
  ' 比值进行高准确度测定。'),
])
zh['blk-00019']='<h4 data-type="title">放射性碳测年</h4>'
zh['blk-00021']='<h4 data-type="title">解答</h4>'
P('fs-idp12237584',[
 ('where the subscript 0 represents the time when the plants were cut to make the paper, and the subscript t represents the current time.',
  '其中下标 0 表示植物被割下造纸的时刻，下标 t 表示当前时刻。'),
])
P('fs-idm9913056',[
 ('The decay constant can be determined from the half-life of C-14, 5730 years:',
  '衰变常数可由 C-14 的半衰期 5730 年求得：'),
])
P('fs-idp40647344',[('Substituting and solving, we have:','代入并求解，得：')])
P('fs-idp18759328',[
 ('Therefore, the Dead Sea Scrolls are approximately 1900 years old ( ',
  '因此，死海古卷约有 1900 年历史（'),
 (' ).','）。'),
])
zh['blk-00023']='<h4 data-type="title">检验你的学习</h4>'
zh['blk-00025']='<h4 data-type="title">利用碳-14 以外的核素进行放射性测年</h4>'
P('fs-idp55701552',[
 ('Radioactive dating can also use other radioactive nuclides with longer half-lives to date older events.',
  '放射性测年也可利用半衰期更长的其他放射性核素来测定更久远的事件年代。'),
 ('For example, uranium-238 (which decays in a series of steps into lead-206) can be used for establishing the age of rocks (and the approximate age of the oldest rocks on earth).',
  '例如，铀-238（经一系列步骤衰变为铅-206）可用于确定岩石年龄（以及地球上最古老岩石的近似年龄）。'),
 ('Since U-238 has a half-life of 4.5 billion years, it takes that amount of time for half of the original U-238 to decay into Pb-206.',
  'U-238 的半衰期为 45 亿年，因此原有 U-238 的一半衰变为 Pb-206 需要这么长时间。'),
 ('In a sample of rock that does not contain appreciable amounts of Pb-208, the most abundant isotope of lead, we can assume that lead was not present when the rock was formed.',
  '在不含可观量 Pb-208（铅含量最丰富的同位素）的岩石样品中，可认为岩石形成时不含铅。'),
 ('Therefore, by measuring and analyzing the ratio of U-238:Pb-206, we can determine the age of the rock.',
  '因此，通过测定并分析 U-238:Pb-206 比值，即可确定岩石年龄。'),
 ('This assumes that all of the lead-206 present came from the decay of uranium-238.',
  '这假定所有铅-206 均来自铀-238 的衰变。'),
 ('If there is additional lead-206 present, which is indicated by the presence of other lead isotopes in the sample, it is necessary to make an adjustment.',
  '若还存在额外的铅-206（样品中出现其他铅同位素即表明这一点），则需作校正。'),
 ('Potassium-argon dating uses a similar method.',
  '钾—氩测年采用类似方法。'),
 ('K-40 decays by positron emission and electron capture to form Ar-40 with a half-life of 1.25 billion years.',
  'K-40 经正电子发射和电子俘获衰变为 Ar-40，半衰期为 12.5 亿年。'),
 ('If a rock sample is crushed and the amount of Ar-40 gas that escapes is measured, determination of the Ar-40:K-40 ratio yields the age of the rock.',
  '将岩石样品压碎并测量逸出的 Ar-40 气体量，测定 Ar-40:K-40 比值即可得到岩石年龄。'),
 ('Other methods, such as rubidium-strontium dating (Rb-87 decays into Sr-87 with a half-life of 48.8 billion years), operate on the same principle.',
  '其他方法如铷—锶测年（Rb-87 衰变为 Sr-87，半衰期 488 亿年）遵循相同原理。'),
 ('To estimate the lower limit for the earth’s age, scientists determine the age of various rocks and minerals, making the assumption that the earth is older than the oldest rocks and minerals in its crust.',
  '为估算地球年龄的下限，科学家测定各种岩石和矿物的年龄，并假定地球比地壳中最古老的岩石和矿物更古老。'),
 ('As of 2014, the oldest known rocks on earth are the Jack Hills zircons from Australia, found by uranium-lead dating to be almost 4.4 billion years old.',
  '截至 2014 年，已知地球上最古老的岩石是澳大利亚杰克山锆石，铀—铅测年显示其年龄接近 44 亿年。'),
])
zh['blk-00027']='<h4 data-type="title">岩石的放射性测年</h4>'
zh['blk-00029']='<h4 data-type="title">解答</h4>'
P('fs-idp25854368',[
 ('Because when one mole of U-238 decays, it produces one mole of Pb-206, the amount of U-238 that has undergone radioactive decay since the rock was formed is:',
  '由于每 1 摩尔 U-238 衰变产生 1 摩尔 Pb-206，岩石形成以来已发生放射性衰变的 U-238 量为：'),
])
P('fs-idp142687024',[('The total amount of U-238 originally present in the rock is therefore:','因此岩石中最初存在的 U-238 总量为：')])
P('fs-idm1352480',[('The amount of time that has passed since the formation of the rock is given by:','岩石形成以来经过的时间由下式给出：')])
P('fs-idp188052736',[
 ('with ','其中 '),
 (' representing the original amount of U-238 and ',' 表示 U-238 的原始量，'),
 (' representing the present amount of U-238.', ' 表示 U-238 的现有量。'),
])
P('fs-idp178175456',[
 ('U-238 decays into Pb-206 with a half-life of 4.5 ','U-238 衰变为 Pb-206 的半衰期为 4.5 '),
 (' y, so the decay constant ',' 年，故衰变常数 '),
 (' is:',' 为：'),
])
P('fs-idp46289376',[('Substituting and solving, we have:','代入并求解，得：')])
P('fs-idp8533088',[('Therefore, the rock is approximately 1.7 billion years old.','因此，该岩石约有 17 亿年历史。')])
zh['blk-00031']='<h4 data-type="title">检验你的学习</h4>'
zh['blk-00033']='<h3 data-type="title">脚注</h3>'
P('blk-00035',[
 ('1 The “m” in Tc-99m stands for “metastable,” indicating that this is an unstable, high-energy state of Tc-99.',
  '1 Tc-99m 中的“m”代表“亚稳态”，表示这是 Tc-99 的一种不稳定高能状态。'),
 ('Metastable isotopes emit γ radiation to rid themselves of excess energy and become (more) stable.',
  '亚稳态同位素放出 γ 辐射以释放多余能量，从而变得（更）稳定。'),
])
finish(slug,'放射性衰变',zh)
