# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0,'tools/translations')
from b054_core import tr, tr_cross, fig, common, finish, load_page

slug='21-4-transmutation-and-nuclear-energy'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
zh=common(slug,'21.4','嬗变与核能',[
 '描述超铀核素的合成','解释核裂变与核聚变过程','联系临界质量与核链式反应的概念',
 '概述核裂变反应堆与核聚变反应堆的基本要求'],
 '642a0e3e-a83d-4a0f-8898-feba31e555bd')
zh['title-'+slug]='<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">21.4 嬗变与核能</span></h2>'

def P(bid, pairs): zh[bid]=tr_cross(by[bid],pairs)
def T(bid, pairs): zh[bid]=tr(by[bid],pairs)
def F(bid, cap, alt=None): zh[bid]=fig(by[bid],cap,alt)

P('fs-idm164645616',[
 ('After the discovery of radioactivity, the field of nuclear chemistry was created and developed rapidly during the early twentieth century. A slew of new discoveries in the 1930s and 1940s, along with World War II, combined to usher in the Nuclear Age in the mid-twentieth century. Scientists learned how to create new substances, and certain isotopes of certain elements were found to possess the capacity to produce unprecedented amounts of energy, with the potential to cause tremendous damage during war, as well as produce enormous amounts of power for society’s needs during peace.',
  '发现放射性之后，核化学领域在 20 世纪初创立并迅速发展。20 世纪 30 年代和 40 年代的一系列新发现，加上第二次世界大战，共同开启了 20 世纪中叶的核时代。科学家学会了制造新物质，并发现某些元素的特定同位素能够产生前所未有的巨大能量，既可能在战争中造成毁灭性破坏，也可能在和平时期为社会需求提供巨量电力。'),
])
zh['blk-00001']='<h3 data-type="title">核素的合成</h3>'
P('fs-idp8018320',[
 ('Nuclear transmutation is the conversion of one nuclide into another. It can occur by the radioactive decay of a nucleus, or the reaction of a nucleus with another particle. The first manmade nucleus was produced in Ernest Rutherford’s laboratory in 1919 by a transmutation reaction, the bombardment of one type of nuclei with other nuclei or with neutrons. Rutherford bombarded nitrogen atoms with high-speed α particles from a natural radioactive isotope of radium and observed protons resulting from the reaction:',
  '核嬗变是一种核素转变为另一种核素的过程，可由原子核的放射性衰变引起，也可由原子核与另一粒子的反应引起。第一个人造原子核于 1919 年在欧内斯特·卢瑟福的实验室中通过嬗变反应制得，即用其他原子核或中子轰击一种原子核。卢瑟福用天然放射性镭同位素放出的高速 α 粒子轰击氮原子，观察到反应中产生质子：'),
])
P('fs-idm149290720',[
 ('The 8 17 O 8 17 O and 1 1 H 1 1 H nuclei that are produced are stable, so no further (nuclear) changes occur.',
  '生成的 8 17 O 8 17 O 和 1 1 H 1 1 H 核都是稳定的，因此不再发生进一步的核变化。'),
])
P('fs-idm208566640',[
 ('To reach the kinetic energies necessary to produce transmutation reactions, devices called particle accelerators are used. These devices use magnetic and electric fields to increase the speeds of nuclear particles. In all accelerators, the particles move in a vacuum to avoid collisions with gas molecules. When neutrons are required for transmutation reactions, they are usually obtained from radioactive decay reactions or from various nuclear reactions occurring in nuclear reactors. The Chemistry in Everyday Life feature that follows discusses a famous particle accelerator that made worldwide news.',
  '为达到引发嬗变反应所需的动能，需使用称为粒子加速器的装置。这类装置利用磁场和电场提高核粒子的速度。在所有加速器中，粒子均在真空中运动，以避免与气体分子碰撞。当嬗变反应需要中子时，通常从放射性衰变反应或核反应堆中发生的各种核反应获得。接下来的“生活中的化学”专栏将介绍一台曾轰动世界的著名粒子加速器。'),
])
zh['blk-00003']='<h4 data-type="title">CERN 粒子加速器</h4>'
P('fs-idp30135024',[
 ('Located near Geneva, the CERN (“Conseil Européen pour la Recherche Nucléaire,” or European Council for Nuclear Research) Laboratory is the world’s premier center for the investigations of the fundamental particles that make up matter. It contains the 27-kilometer (17 mile) long, circular Large Hadron Collider (LHC), the largest particle accelerator in the world (Figure 21.13). In the LHC, particles are boosted to high energies and are then made to collide with each other or with stationary targets at nearly the speed of light. Superconducting electromagnets are used to produce a strong magnetic field that guides the particles around the ring. Specialized, purpose-built detectors observe and record the results of these collisions, which are then analyzed by CERN scientists using powerful computers.',
  '位于日内瓦附近的 CERN（“欧洲核子研究组织”）实验室是世界顶尖的基本粒子研究机构。它拥有周长 27 公里（17 英里）的环形大型强子对撞机（LHC），这是世界上最大的粒子加速器（图 21.13）。在 LHC 中，粒子被加速到极高能量，随后以接近光速相互碰撞或与固定靶碰撞。超导电磁铁产生强磁场，引导粒子沿环形轨道运行。专门建造的探测器观测并记录这些碰撞的结果，再由 CERN 科学家使用高性能计算机加以分析。'),
])
F('CNX_Chem_21_04_CERN','图中显示大型强子对撞机的一小段，工作人员正沿其通道行进。（来源：Christophe Delaere）',
  '大型强子对撞机隧道内部，工作人员沿管道行走。')
P('fs-idm212810400',[
 ('Famous physicist Brian Cox talks about his work on the Large Hadron Collider at CERN, providing an entertaining and engaging tour of this massive project and the physics behind it.',
  '著名物理学家布莱恩·考克斯讲述他在 CERN 大型强子对撞机上的工作，生动有趣地带领读者游览这一庞大工程及其背后的物理学。'),
])
P('fs-idm137219600',[
 ('Prior to 1940, the heaviest-known element was uranium, whose atomic number is 92. Now, many artificial elements have been synthesized and isolated, including several on such a large scale that they have had a profound effect on society. One of these—element 93, neptunium (Np)—was first made in 1940 by McMillan and Abelson by bombarding uranium-238 with neutrons. The reaction creates unstable uranium-239, with a half-life of 23.5 minutes, which then decays into neptunium-239. Neptunium-239 is also radioactive, with a half-life of 2.36 days, and it decays into plutonium-239. The nuclear reactions are:',
  '1940 年以前，已知最重的元素是原子序数 92 的铀。如今，许多人造元素已被合成并分离出来，其中若干种的生产规模之大已对社会产生深远影响。其中之一——93 号元素镎（Np）——由麦克米伦和阿贝尔森于 1940 年用中子轰击铀-238 首次制得。该反应生成不稳定的铀-239（半衰期 23.5 分钟），随后衰变为镎-239。镎-239 同样具有放射性（半衰期 2.36 天），并进一步衰变为钚-239。核反应如下：'),
])
P('fs-idm319341104',[
 ('Plutonium is now mostly formed in nuclear reactors as a byproduct during the fission of U-235. Additional neutrons are released during this fission process (see the next section), some of which combine with U-238 nuclei to form uranium-239; this undergoes β decay to form neptunium-239, which in turn undergoes β decay to form plutonium-239 as illustrated in the preceding three equations. These processes are summarized in the equation:',
  '钚如今主要在核反应堆中作为 U-235 裂变的副产物生成。该裂变过程（见下一节）会释放额外中子，其中一部分与 U-238 核结合生成铀-239；后者经 β 衰变生成镎-239，再经 β 衰变生成钚-239，如前面三个方程式所示。这些过程可总括为：'),
])
P('fs-idm188198128',[
 ('Heavier isotopes of plutonium—Pu-240, Pu-241, and Pu-242—are also produced when lighter plutonium nuclei capture neutrons. Some of this highly radioactive plutonium is used to produce military weapons, and the rest presents a serious storage problem because they have half-lives from thousands to hundreds of thousands of years.',
  '较轻的钚核俘获中子还会生成更重的钚同位素——Pu-240、Pu-241 和 Pu-242。部分这种高放射性钚被用于制造军用武器，其余则带来严重的储存难题，因为它们的半衰期从数千年到数十万年不等。'),
])
P('fs-idm202710144',[
 ('Although they have not been prepared in the same quantity as plutonium, many other synthetic nuclei have been produced. Nuclear medicine has developed from the ability to convert atoms of one type into other types of atoms. Radioactive isotopes of several dozen elements are currently used for medical applications. The radiation produced by their decay is used to image or treat various organs or portions of the body, among other uses.',
  '尽管制备量不及钚，人们还合成了许多其他人造原子核。核医学正是源于将一种原子转变为另一种原子的能力。目前有数十种元素的放射性同位素用于医学，其衰变产生的辐射被用于对身体各器官或部位进行成像或治疗等用途。'),
])
P('fs-idm110032080',[
 ('The elements beyond element 92 (uranium) are called transuranium elements. As of this writing, 22 transuranium elements have been produced and officially recognized by IUPAC; several other elements have formation claims that are waiting for approval. Some of these elements are shown in Table 21.3.',
  '92 号元素（铀）之后的元素称为超铀元素。截至撰稿时，已有 22 种超铀元素被制得并获 IUPAC 正式认可；另有若干元素的合成申报尚待批准。其中部分元素列于表 21.3。'),
])
# 表 21.3：仅翻译表头与元素名称列，保留元素符号与核反应
T('fs-idm128006320',[
 ('>Name<','>名称<'),('>Symbol<','>符号<'),('>Atomic Number<','>原子序数<'),('>Reaction<','>反应<'),
 ('>americium<','>镅<'),('>curium<','>锔<'),('>californium<','>锎<'),
 ('>einsteinium<','>锿<'),('>mendelevium<','>钔<'),('>nobelium<','>锘<'),
 ('>rutherfordium<','>𬬻<'),('>seaborgium<','>𬭳<'),('>meitnerium<','>鿏<'),
 ('data-summary="Name Symbol Atomic Number Reaction americium Am 95','data-summary="超铀元素名称、符号、原子序数及制备反应"'),
])
zh['blk-00005']='<h3 data-type="title">核裂变</h3>'
P('fs-idm313917616',[
 ('Many heavier elements with smaller binding energies per nucleon can decompose into more stable elements that have intermediate mass numbers and larger binding energies per nucleon—that is, mass numbers and binding energies per nucleon that are closer to the “peak” of the binding energy graph near 56 (see Figure 21.3). Sometimes neutrons are also produced. This decomposition is called fission, the breaking of a large nucleus into smaller pieces. The breaking is rather random with the formation of a large number of different products. Fission usually does not occur naturally, but is induced by bombardment with neutrons. The first reported nuclear fission occurred in 1939 when three German scientists, Lise Meitner, Otto Hahn, and Fritz Strassman, bombarded uranium-235 atoms with slow-moving neutrons that split the U-238 nuclei into smaller fragments that consisted of several neutrons and elements near the middle of the periodic table. Since then, fission has been observed in many other isotopes, including most actinide isotopes that have an odd number of neutrons. A typical nuclear fission reaction is shown in Figure 21.14.',
  '许多每核子平均结合能较小的较重元素，可分解为质量数居中、每核子平均结合能更大的更稳定元素——即质量数和每核子平均结合能更接近结合能曲线在 56 附近“峰顶”的元素（见图 21.3）。有时还会放出中子。这种分解称为裂变，即大原子核碎裂为较小的核。碎裂过程相当随机，会生成大量不同产物。裂变通常不会自然发生，而是由中子轰击诱发。首次有报道的核裂变发生于 1939 年，三位德国科学家莉泽·迈特纳、奥托·哈恩和弗里茨·斯特拉斯曼用慢速中子轰击铀-235 原子，使铀核分裂为若干中子及元素周期表中部附近元素的较小碎片。此后，在许多其他同位素中也观察到裂变，包括大多数中子数为奇数的锕系同位素。一个典型的核裂变反应见图 21.14。'),
])
F('CNX_Chem_21_04_Fission1',
 '当一个慢中子撞击可裂变的 U-235 核时，它被吸收并形成不稳定的 U-236 核。随后 U-236 核迅速碎裂为两个较小的核（此例中为 Ba-141 和 Kr-92），同时放出若干个中子（通常为两三个），并释放极大的能量。',
 '慢中子被 U-235 吸收形成 U-236，随即裂变为 Ba-141、Kr-92 和若干个中子并释放能量的示意图。')
P('fs-idm70978352',[
 ('Among the products of Meitner, Hahn, and Strassman’s fission reaction were barium, krypton, lanthanum, and cerium, all of which have nuclei that are more stable than uranium-235. Since then, hundreds of different isotopes have been observed among the products of fissionable substances. A few of the many reactions that occur for U-235, and a graph showing the distribution of its fission products and their yields, are shown in Figure 21.15. Similar fission reactions have been observed with other uranium isotopes, as well as with a variety of other isotopes such as those of plutonium.',
  '迈特纳、哈恩和斯特拉斯曼裂变反应的产物包括钡、氪、镧和铈，它们的核都比铀-235 更稳定。此后，在可裂变物质的产物中已观察到数百种不同同位素。U-235 众多反应中的少数几个，以及显示其裂变产物分布和产率的图，见图 21.15。在其他铀同位素以及钚等多种同位素中也观察到了类似的裂变反应。'),
])
F('CNX_Chem_21_04_Fission2',
 '(a) U-235 的核裂变产生一系列裂变产物。(b) U-235 较大的裂变产物通常是一个质量数约 85–105 的同位素，以及另一个质量数约比它大 50% 的同位素，即约 130–150。',
 'U-235 裂变产物质量数分布图，显示 85–105 与 130–150 两个峰。')
P('fs-idm199179680',[
 ('A tremendous amount of energy is produced by the fission of heavy elements. For instance, when one mole of U-235 undergoes fission, the products weigh about 0.2 grams less than the reactants; this “lost” mass is converted into a very large amount of energy, about 1.8 × × 10 10 kJ per mole of U-235. Nuclear fission reactions produce incredibly large amounts of energy compared to chemical reactions. The fission of 1 kilogram of uranium-235, for example, produces about 2.5 million times as much energy as is produced by burning 1 kilogram of coal.',
  '重元素裂变释放出巨大的能量。例如，当 1 摩尔 U-235 发生裂变时，产物比反应物轻约 0.2 克；这份“损失”的质量转化为约 1.8 × 10¹⁰ kJ（每摩尔 U-235）的巨大能量。与化学反应相比，核裂变反应产生的能量大得惊人：例如，1 千克铀-235 裂变释放的能量约为燃烧 1 千克煤的 250 万倍。'),
])
P('fs-idm187374960',[
 ('As described earlier, when undergoing fission U-235 produces two “medium-sized” nuclei, and two or three neutrons. These neutrons may then cause the fission of other uranium-235 atoms, which in turn provide more neutrons that can cause fission of even more nuclei, and so on. If this occurs, we have a nuclear chain reaction (see Figure 21.16). On the other hand, if too many neutrons escape the bulk material without interacting with a nucleus, then no chain reaction will occur.',
  '如前所述，U-235 裂变产生两个“中等大小”的核以及两三个中子。这些中子又可引起其他铀-235 原子裂变，进而提供更多中子引发更多核裂变，如此继续。若过程持续下去，便形成核链式反应（见图 21.16）。另一方面，若有太多中子未与原子核相互作用便逸出大块材料，则不会发生链式反应。'),
])
F('CNX_Chem_21_04_ChnReact1',
 '大原子核（如 U-235）裂变产生两三个中子，每个中子都能按所示反应引发另一原子核裂变。若此过程持续，即发生核链式反应。',
 '一个 U-235 裂变放出中子并依次引发多个 U-235 裂变的链式反应示意图。')
P('fs-idm210900592',[
 ('Material that can sustain a nuclear fission chain reaction is said to be fissile or fissionable. (Technically, fissile material can undergo fission with neutrons of any energy, whereas fissionable material requires high-energy neutrons.) Nuclear fission becomes self-sustaining when the number of neutrons produced by fission equals or exceeds the number of neutrons absorbed by splitting nuclei plus the number that escape into the surroundings. The amount of a fissionable material that will support a self-sustaining chain reaction is a critical mass. An amount of fissionable material that cannot sustain a chain reaction is a subcritical mass. An amount of material in which there is an increasing rate of fission is known as a supercritical mass. The critical mass depends on the type of material: its purity, the temperature, the shape of the sample, and how the neutron reactions are controlled (Figure 21.17).',
  '能够维持核裂变链式反应的材料称为易裂变或可裂变材料。（严格地说，易裂变材料可被任意能量的中子引发裂变，而可裂变材料需要高能中子。）当裂变产生的中子数等于或超过分裂核吸收的中子数与逸散到环境中的中子数之和时，核裂变便可自持。能够维持自持链式反应的可裂变材料量称为临界质量；不能维持链式反应的量称为亚临界质量；裂变速率不断增加的材料量称为超临界质量。临界质量取决于材料种类、纯度、温度、样品形状以及中子反应的控制方式（图 21.17）。'),
])
F('CNX_Chem_21_04_CritMass',
 '(a) 在亚临界质量中，易裂变材料太小，过多中子逸出材料，因而不会发生链式反应。(b) 在临界质量中，足够多的中子在易裂变材料中诱发裂变，形成链式反应。',
 '对比亚临界质量中子逸散与临界质量维持链式反应的示意图。')
P('fs-idm26833280',[
 ('An atomic bomb (Figure 21.18) contains several pounds of fissionable material, 92 235 U 92 235 U or 94 239 Pu , 94 239 Pu , a source of neutrons, and an explosive device for compressing it quickly into a small volume. When fissionable material is in small pieces, the proportion of neutrons that escape through the relatively large surface area is great, and a chain reaction does not take place. When the small pieces of fissionable material are brought together quickly to form a body with a mass larger than the critical mass, the relative number of escaping neutrons decreases, and a chain reaction and explosion result.',
  '原子弹（图 21.18）含有数磅可裂变材料（92 235 U 92 235 U 或 94 239 Pu 94 239 Pu）、中子源以及将其迅速压缩到小体积的爆炸装置。当可裂变材料分成小块时，经较大表面积逸出的中子比例很高，链式反应无法发生。当这些小块迅速合拢形成质量大于临界质量的整体时，逸出中子的相对数目减少，从而引发链式反应和爆炸。'),
])
F('CNX_Chem_21_04_FissnBomb',
 '(a) 1945 年 8 月 6 日摧毁广岛的核裂变弹由两块亚临界质量的 U-235 组成，用常规炸药将一块射入另一块，从而形成核爆炸所需的临界质量。(b) 1945 年 8 月 9 日摧毁长崎的钚弹由一个空心钚球组成，用常规炸药迅速压缩，使中心钚浓度超过核爆炸所需的临界质量。',
 '广岛铀弹的“枪式”合拢结构与长崎钚弹的内爆压缩结构示意图。')
zh['blk-00007']='<h4 data-type="title">裂变反应堆</h4>'
P('fs-idm211204656',[
 ('Chain reactions of fissionable materials can be controlled and sustained without an explosion in a nuclear reactor (Figure 21.19). Any nuclear reactor that produces power via the fission of uranium or plutonium by bombardment with neutrons must have at least five components: nuclear fuel consisting of fissionable material, a nuclear moderator, reactor coolant, control rods, and a shield and containment system. We will discuss these components in greater detail later in the section. The reactor works by separating the fissionable nuclear material such that a critical mass cannot be formed, controlling both the flux and absorption of neutrons to allow shutting down the fission reactions. In a nuclear reactor used for the production of electricity, the energy released by fission reactions is trapped as thermal energy and used to boil water and produce steam. The steam is used to turn a turbine, which powers a generator for the production of electricity.',
  '在核反应堆中，可裂变材料的链式反应可以被控制并持续进行而不发生爆炸（图 21.19）。任何通过中子轰击使铀或钚裂变来发电的核反应堆都至少需要五个部件：由可裂变材料构成的核燃料、中子慢化剂、反应堆冷却剂、控制棒以及屏蔽与安全壳系统。本节稍后将详细讨论这些部件。反应堆通过分隔易裂变核材料使临界质量无法形成，并控制中子通量与吸收以关闭裂变反应。在用于发电的核反应堆中，裂变释放的能量以热能形式被收集，用于烧水产生蒸汽；蒸汽推动汽轮机，进而带动发电机发电。'),
])
F('CNX_Chem_21_04_NuclearPwr',
 '(a) 圣路易斯奥比斯波附近的迪亚布罗峡谷核电站是加利福尼亚州目前唯一在运的核电站。穹顶为反应堆安全壳，棕色建筑内装有发电汽轮机，海水用于冷却。(b) 迪亚布罗峡谷采用压水堆发电，这是全球几种在役裂变堆设计之一。堆芯核裂变产生的能量在封闭加压系统中加热水，热量产生蒸汽驱动汽轮机发电。（a 图来源：“Mike” Michael L. Baird 作品改编；b 图来源：美国核管理委员会）',
 '迪亚布罗峡谷核电站外观及压水堆发电流程示意图。')
zh['blk-00009']='<h3 data-type="title">核燃料</h3>'
P('fs-idm201280112',[
 ('Nuclear fuel consists of a fissionable isotope, such as uranium-235, which must be present in sufficient quantity to provide a self-sustaining chain reaction. In the United States, uranium ores contain from 0.05–0.3% of the uranium oxide U 3 O 8 ; the uranium in the ore is about 99.3% nonfissionable U-238 with only 0.7% fissionable U-235. Nuclear reactors require a fuel with a higher concentration of U-235 than is found in nature; it is normally enriched to have about 5% of uranium mass as U-235. At this concentration, it is not possible to achieve the supercritical mass necessary for a nuclear explosion. Uranium can be enriched by gaseous diffusion (the only method currently used in the US), using a gas centrifuge, or by laser separation.',
  '核燃料由可裂变同位素（如铀-235）组成，其含量必须足以维持自持链式反应。在美国，铀矿含 0.05–0.3% 的氧化铀 U 3 O 8 ；矿石中的铀约 99.3% 为不可裂变的 U-238，仅 0.7% 为可裂变的 U-235。核反应堆所需的燃料中 U-235 浓度须高于天然丰度，通常浓缩至铀质量的约 5%。在此浓度下不可能达到核爆炸所需的超临界质量。铀可通过气体扩散法（美国目前唯一使用的方法）、气体离心法或激光分离法进行浓缩。'),
])
zh['blk-00011']='<h3 data-type="title">核慢化剂</h3>'
zh['blk-00013']='<h3 data-type="title">反应堆冷却剂</h3>'
zh['blk-00015']='<h3 data-type="title">控制棒</h3>'
P('fs-idm24991392',[
 ('Nuclear reactors use control rods (Figure 21.20) to control the fission rate of the nuclear fuel by adjusting the number of slow neutrons present to keep the rate of the chain reaction at a safe level. Control rods are made of boron, cadmium, hafnium, or other elements that are able to absorb neutrons. Boron-10, for example, absorbs neutrons by a reaction that produces lithium-7 and alpha particles:',
  '核反应堆使用控制棒（图 21.20），通过调节慢中子数目来控制核燃料的裂变速率，使链式反应维持在安全水平。控制棒由硼、镉、铪或其他能吸收中子的元素制成。例如，硼-10 通过生成锂-7 和 α 粒子的反应吸收中子：'),
])
P('fs-idm103571680',[
 ('When control rod assemblies are inserted into the fuel element in the reactor core, they absorb a larger fraction of the slow neutrons, thereby slowing the rate of the fission reaction and decreasing the power produced. Conversely, if the control rods are removed, fewer neutrons are absorbed, and the fission rate and energy production increase. In an emergency, the chain reaction can be shut down by fully inserting all of the control rods into the nuclear core between the fuel rods.',
  '当控制棒组件插入堆芯燃料元件之间时，会吸收更大比例的慢中子，从而减慢裂变速率并降低输出功率。反之，抽出控制棒时吸收的中子减少，裂变速率和能量产出增加。紧急情况下，可将所有控制棒完全插入燃料棒之间的堆芯以关闭链式反应。'),
])
F('CNX_Chem_21_04_ControlRod',
 '(a) 所示核反应堆堆芯包含 (b) 所示的燃料与控制棒组件。（来源：E. Generalic 作品改编，http://glossary.periodni.com/glossary.php?en=control+rod）',
 '核反应堆堆芯与燃料棒、控制棒组件照片。')
zh['blk-00017']='<h3 data-type="title">屏蔽与安全壳系统</h3>'
P('fs-idm145034464',[
 ('During its operation, a nuclear reactor produces neutrons and other radiation. Even when shut down, the decay products are radioactive. In addition, an operating reactor is thermally very hot, and high pressures result from the circulation of water or another coolant through it. Thus, a reactor must withstand high temperatures and pressures, and must protect operating personnel from the radiation. Reactors are equipped with a containment system (or shield) that consists of three parts:',
  '核反应堆运行时产生中子及其他辐射，即使停堆后衰变产物仍具放射性。此外，运行中的反应堆温度极高，水或其他冷却剂循环会产生高压。因此反应堆必须耐高温高压，并保护操作人员免受辐射。反应堆配备由三部分组成的屏蔽（安全壳）系统：'),
])
P('fs-idm145807312',[
 ('The reactor vessel, a steel shell that is 3–20-centimeters thick and, with the moderator, absorbs much of the radiation produced by the reactor',
  '反应堆压力容器：厚 3–20 厘米的钢壳，与慢化剂一同吸收反应堆产生的大部分辐射'),
 ('A main shield of 1–3 meters of high-density concrete','主屏蔽层：1–3 米厚的高密度混凝土'),
 ('A personnel shield of lighter materials that protects operators from γ rays and X-rays',
  '人员屏蔽层：由较轻材料构成，保护操作人员免受 γ 射线和 X 射线照射'),
])
P('fs-idp10678448',[
 ('In addition, reactors are often covered with a steel or concrete dome that is designed to contain any radioactive materials might be released by a reactor accident.',
  '此外，反应堆常罩以钢制或混凝土穹顶，用以包容反应堆事故可能释放的任何放射性物质。'),
])
P('fs-idm153414256',[
 ('Nuclear power plants are designed in such a way that they cannot form a supercritical mass of fissionable material and therefore cannot create a nuclear explosion. But as history has shown, failures of systems and safeguards can cause catastrophic accidents, including chemical explosions and nuclear meltdowns (damage to the reactor core from overheating). The following Chemistry in Everyday Life feature explores three infamous meltdown incidents.',
  '核电站的设计使其无法形成可裂变材料的超临界质量，因此不可能发生核爆炸。但历史表明，系统与安全措施失效仍可能引发灾难性事故，包括化学爆炸和堆芯熔毁（堆芯因过热而损坏）。接下来的“生活中的化学”专栏将探讨三起著名的熔毁事故。'),
])
zh['blk-00019']='<h4 data-type="title">核事故</h4>'
P('fs-idm111615776',[
 ('The importance of cooling and containment are amply illustrated by three major accidents that occurred with the nuclear reactors at nuclear power generating stations in the United States (Three Mile Island), the former Soviet Union (Chernobyl), and Japan (Fukushima).',
  '美国三里岛、前苏联切尔诺贝利和日本福岛三座核电站发生的重大事故，充分说明了冷却与安全壳的重要性。'),
])
P('fs-idm111615392',[
 ('In March 1979, the cooling system of the Unit 2 reactor at Three Mile Island Nuclear Generating Station in Pennsylvania failed, and the cooling water spilled from the reactor onto the floor of the containment building. After the pumps stopped, the reactors overheated due to the high radioactive decay heat produced in the first few days after the nuclear reactor shut down. The temperature of the core climbed to at least 2200 °C, and the upper portion of the core began to melt. In addition, the zirconium alloy cladding of the fuel rods began to react with steam and produced hydrogen:',
  '1979 年 3 月，宾夕法尼亚州三里岛核电站 2 号机组的冷却系统失效，冷却水从反应堆溢出到安全壳建筑地面。水泵停转后，反应堆因停堆最初几天产生的强放射性衰变热而过热。堆芯温度升至至少 2200 °C，堆芯上部开始熔化。此外，燃料棒的锆合金包壳开始与水蒸气反应并产生氢气：'),
])
P('fs-idm226605200',[
 ('The hydrogen accumulated in the confinement building, and it was feared that there was danger of an explosion of the mixture of hydrogen and air in the building. Consequently, hydrogen gas and radioactive gases (primarily krypton and xenon) were vented from the building. Within a week, cooling water circulation was restored and the core began to cool. The plant was closed for nearly 10 years during the cleanup process.',
  '氢气在安全壳建筑内积聚，人们担心氢气与空气混合物有爆炸危险，因此将氢气和放射性气体（主要是氪和氙）从建筑中排出。一周内冷却水循环恢复，堆芯开始降温。电站因清理工作停运近 10 年。'),
])
P('fs-idm70819920',[
 ('Although zero discharge of radioactive material is desirable, the discharge of radioactive krypton and xenon, such as occurred at the Three Mile Island plant, is among the most tolerable. These gases readily disperse in the atmosphere and thus do not produce highly radioactive areas. Moreover, they are noble gases and are not incorporated into plant and animal matter in the food chain. Effectively none of the heavy elements of the core of the reactor were released into the environment, and no cleanup of the area outside of the safety building was necessary (Figure 21.21).',
  '尽管最好做到放射性物质零排放，但像三里岛电站那样排放放射性氪和氙属于最可接受的情形。这些气体易在大气中扩散，不会形成高放射性区域；而且它们是稀有气体，不会进入食物链的动植物体内。堆芯的重元素实际上没有释放到环境中，安全壳外区域也无需清理（图 21.21）。'),
])
F('CNX_Chem_21_04_3MileIslnd',
 '(a) 2010 年三里岛照片中，左侧为受损 2 号机组残留结构，右侧为未受事故影响的 1 号机组，至今仍在发电。(b) 1979 年事故数日后，吉米·卡特总统视察了 2 号机组控制室。',
 '三里岛核电站 2010 年外观及 1979 年卡特总统视察控制室的照片。')
P('fs-idm203575296',[
 ('Another major nuclear accident involving a reactor occurred in April 1986, at the Chernobyl Nuclear Power Plant in Ukraine, which was still a part of the former Soviet Union. While operating at low power during an unauthorized experiment with some of its safety devices shut off, one of the reactors at the plant became unstable. Its chain reaction became uncontrollable and increased to a level far beyond what the reactor was designed for. The steam pressure in the reactor rose to between 100 and 500 times the full power pressure and ruptured the reactor. Because the reactor was not enclosed in a containment building, a large amount of radioactive material spewed out, and additional fission products were released, as the graphite (carbon) moderator of the core ignited and burned. The fire was controlled, but over 200 plant workers and firefighters developed acute radiation sickness and at least 32 soon died from the effects of the radiation. It is predicted that about 4000 more deaths will occur among emergency workers and former Chernobyl residents from radiation-induced cancer and leukemia. The reactor has since been encapsulated in steel and concrete, a now-decaying structure known as the sarcophagus. Almost 30 years later, significant radiation problems still persist in the area, and Chernobyl largely remains a wasteland.',
  '另一起涉及反应堆的重大核事故发生于 1986 年 4 月，地点是当时仍属前苏联的乌克兰切尔诺贝利核电站。在关闭部分安全装置进行未经授权的低功率试验时，其中一台反应堆失稳，链式反应失控并升至远超设计水平的功率。堆内蒸汽压力升至满功率压力的 100 至 500 倍，导致反应堆破裂。由于该反应堆没有安全壳建筑，大量放射性物质喷出；堆芯石墨（碳）慢化剂起火燃烧，又释放出更多裂变产物。大火被控制后，200 多名电站工作人员和消防员出现急性辐射病，至少 32 人很快因辐射致死。据预测，应急人员和原切尔诺贝利居民中还将有约 4000 人死于辐射诱发的癌症和白血病。该反应堆此后被钢和混凝土封存，形成如今逐渐老化的“石棺”结构。近 30 年后，该地区仍存在严重辐射问题，切尔诺贝利基本仍是一片荒地。'),
])
P('fs-idm188013392',[
 ('In 2011, the Fukushima Daiichi Nuclear Power Plant in Japan was badly damaged by a 9.0-magnitude earthquake and resulting tsunami. Three reactors up and running at the time were shut down automatically, and emergency generators came online to power electronics and coolant systems. However, the tsunami quickly flooded the emergency generators and cut power to the pumps that circulated coolant water through the reactors. High-temperature steam in the reactors reacted with zirconium alloy to produce hydrogen gas. The gas escaped into the containment building, and the mixture of hydrogen and air exploded. Radioactive material was released from the containment vessels as the result of deliberate venting to reduce the hydrogen pressure, deliberate discharge of coolant water into the sea, and accidental or uncontrolled events.',
  '2011 年，日本福岛第一核电站因 9.0 级地震及 ensuing 海啸严重受损。当时运行中的三台反应堆自动停堆，应急发电机启动为电气和冷却系统供电。然而海啸很快淹没应急发电机，切断了循环冷却水泵的电源。堆内高温蒸汽与锆合金反应生成氢气，氢气逸入安全壳建筑，氢气与空气混合物发生爆炸。放射性物质因减压排放、有意向海中排放冷却水以及意外失控事件而从安全壳容器中释放。'),
])
P('fs-idm28149168',[
 ('An evacuation zone around the damaged plant extended over 12.4 miles away, and an estimated 200,000 people were evacuated from the area. All 48 of Japan’s nuclear power plants were subsequently shut down, remaining shuttered as of December 2014. Since the disaster, public opinion has shifted from largely favoring to largely opposing increasing the use of nuclear power plants, and a restart of Japan’s atomic energy program is still stalled (Figure 21.22).',
  '受损电站周围的疏散区延伸至 12.4 英里以外，估计约 20 万人被撤离。日本全部 48 座核电站随后停运，截至 2014 年 12 月仍处于关闭状态。灾难之后，公众舆论从大多支持转为大多反对增加核电站使用，日本原子能计划的重启仍停滞不前（图 21.22）。'),
])
F('CNX_Chem_21_04_Fukushima',
 '(a) 事故后必须清除受污染废物；(b) 在受到大量放射性沉降影响的区域周围设立了疏散区。（a 图来源：“Live Action Hero”/Flickr 作品改编）',
 '福岛核电站事故后清理受污染废物与设立疏散区的照片。')
P('fs-idp45909184',[
 ('The energy produced by a reactor fueled with enriched uranium results from the fission of uranium as well as from the fission of plutonium produced as the reactor operates. As discussed previously, the plutonium forms from the combination of neutrons and the uranium in the fuel. In any nuclear reactor, only about 0.1% of the mass of the fuel is converted into energy. The other 99.9% remains in the fuel rods as fission products and unused fuel. All of the fission products absorb neutrons, and after a period of several months to a few years, depending on the reactor, the fission products must be removed by changing the fuel rods. Otherwise, the concentration of these fission products would increase and absorb more neutrons until the reactor could no longer operate.',
  '以浓缩铀为燃料的反应堆所产生的能量，既来自铀的裂变，也来自反应堆运行过程中生成的钚的裂变。如前所述，钚由中子与燃料中的铀结合而成。在任何核反应堆中，燃料质量仅约 0.1% 转化为能量，其余 99.9% 以裂变产物和未用燃料形式留在燃料棒中。所有裂变产物都吸收中子，因此根据反应堆类型，每隔数月至数年必须通过更换燃料棒移除裂变产物；否则这些裂变产物浓度上升、吸收更多中子，直至反应堆无法继续运行。'),
])
P('fs-idm28146592',[
 ('Spent fuel rods contain a variety of products, consisting of unstable nuclei ranging in atomic number from 25 to 60, some transuranium elements, including plutonium and americium, and unreacted uranium isotopes. The unstable nuclei and the transuranium isotopes give the spent fuel a dangerously high level of radioactivity. The long-lived isotopes require thousands of years to decay to a safe level. The ultimate fate of the nuclear reactor as a significant source of energy in the United States probably rests on whether or not a politically and scientifically satisfactory technique for processing and storing the components of spent fuel rods can be developed.',
  '乏燃料棒含有多种产物：原子序数从 25 到 60 的不稳定核、包括钚和镅在内的若干超铀元素，以及未反应的铀同位素。不稳定核与超铀同位素使乏燃料具有危险的高放射性，长寿命同位素需数千年才能衰变到安全水平。核反应堆能否在美国继续作为重要能源，最终可能取决于能否开发出在政治和科学上都令人满意的乏燃料棒组分处理与储存技术。'),
])
zh['blk-00021']='<h3 data-type="title">核聚变与聚变反应堆</h3>'
P('fs-idm69471456',[
 ('The process of converting very light nuclei into heavier nuclei is also accompanied by the conversion of mass into large amounts of energy, a process called fusion. The principal source of energy in the sun is a net fusion reaction in which four hydrogen nuclei fuse and produce one helium nucleus and two positrons. This is a net reaction of a more complicated series of events:',
  '将极轻的原子核转变为较重原子核的过程同样伴随质量向大量能量的转化，这一过程称为聚变。太阳的主要能量来源是一个净聚变反应：四个氢核聚变生成一个氦核和两个正电子。这是一系列更为复杂过程的净反应：'),
])
P('fs-idm178516816',[
 ('A helium nucleus has a mass that is 0.7% less than that of four hydrogen nuclei; this lost mass is converted into energy during the fusion. This reaction produces about 3.6 × × 10 11 kJ of energy per mole of 2 4 He 2 4 He produced. This is somewhat larger than the energy produced by the nuclear fission of one mole of U-235 (1.8 × × 10 10 kJ), and over 3 million times larger than the energy produced by the (化学) combustion of one mole of octane (5471 kJ).',
  '一个氦核的质量比四个氢核小 0.7%；这份损失的质量在聚变中转化为能量。每生成 1 摩尔 2 4 He 2 4 He 约释放 3.6 × 10¹¹ kJ 能量，略高于 1 摩尔 U-235 核裂变释放的能量（1.8 × 10¹⁰ kJ），并超过 1 摩尔辛烷（化学）燃烧放热（5471 kJ）的 300 万倍。'),
])
# 修正上面误替换的中文括号
zh['fs-idm178516816']=zh['fs-idm178516816'].replace('(化学) combustion','（化学）燃烧')
P('fs-idm244318448',[
 ('It has been determined that the nuclei of the heavy isotopes of hydrogen, a deuteron, 1 2 H 1 2 H and a triton, 1 3 H , 1 3 H , undergo fusion at extremely high temperatures (thermonuclear fusion). They form a helium nucleus and a neutron:',
  '已确定氢的重同位素核——氘核 1 2 H 1 2 H 和氚核 1 3 H , 1 3 H ——在极高温度下发生聚变（热核聚变），生成一个氦核和一个中子：'),
])
P('fs-idp29836288',[
 ('This change proceeds with a mass loss of 0.0188 amu, corresponding to the release of 1.69 × × 10 9 kilojoules per mole of 2 4 He 2 4 He formed. The very high temperature is necessary to give the nuclei enough kinetic energy to overcome the very strong repulsive forces resulting from the positive charges on their nuclei so they can collide.',
  '该变化伴随 0.0188 amu 的质量损失，相当于每生成 1 摩尔 2 4 He 2 4 He 释放 1.69 × 10⁹ 千焦能量。极高温度是必要的，它使原子核获得足够动能以克服核内正电荷产生的强排斥力，从而能够相互碰撞。'),
])
P('fs-idm168712784',[
 ('Useful fusion reactions require very high temperatures for their initiation—about 15,000,000 K or more. At these temperatures, all molecules dissociate into atoms, and the atoms ionize, forming plasma. These conditions occur in an extremely large number of locations throughout the universe—stars are powered by fusion. Humans have already figured out how to create temperatures high enough to achieve fusion on a large scale in thermonuclear weapons. A thermonuclear weapon such as a hydrogen bomb contains a nuclear fission bomb that, when exploded, gives off enough energy to produce the extremely high temperatures necessary for fusion to occur.',
  '有用的聚变反应引发需要极高温度——约 15,000,000 K 或更高。在此温度下，所有分子解离为原子，原子电离形成等离子体。宇宙中极大量场所具备这种条件——恒星正是由聚变提供能量。人类已经掌握如何在热核武器中创造足够高的温度以大规模实现聚变。氢弹等热核武器内含一颗核裂变弹，爆炸时释放足够能量以产生聚变所需的极高温度。'),
])
P('fs-idm26188048',[
 ('Another much more beneficial way to create fusion reactions is in a fusion reactor, a nuclear reactor in which fusion reactions of light nuclei are controlled. Because no solid materials are stable at such high temperatures, mechanical devices cannot contain the plasma in which fusion reactions occur. Two techniques to contain plasma at the density and temperature necessary for a fusion reaction are currently the focus of intensive research efforts: containment by a magnetic field and by the use of focused laser beams (Figure 21.23). A number of large projects are working to attain one of the biggest goals in science: getting hydrogen fuel to ignite and produce more energy than the amount supplied to achieve the extremely high temperatures and pressures that are required for fusion. At the time of this writing, there are no self-sustaining fusion reactors operating in the world, although small-scale controlled fusion reactions have been run for very brief periods.',
  '引发聚变更有益的方式是在聚变反应堆中——这是一种控制轻核聚变反应的核反应堆。由于没有任何固体材料能在如此高温下保持稳定，机械装置无法容纳发生聚变的等离子体。目前在聚变所需密度和温度下约束等离子体的两项技术是当前重点研究方向：磁场约束和聚焦激光束约束（图 21.23）。若干大型项目正致力于实现科学界最宏伟的目标之一：使氢燃料点火并产生比达成聚变所需极高温度和压力所投入的更多的能量。截至撰稿时，世界上尚无自持运行的聚变反应堆，尽管小规模受控聚变反应已短暂实现。'),
])
F('CNX_Chem_21_04_Fusion',
 '(a) 图为国际热核聚变实验堆（ITER）模型。ITER 目前正在法国南部建设，预计 2027 年完工，将成为世界最大的实验性托卡马克核聚变反应堆，目标是实现大规模持续能量产出。(b) 2012 年，劳伦斯利弗莫尔国家实验室的国家点火装置短暂产生超过 500,000,000,000 瓦（500 太瓦，500 TW）的峰值功率，并输送 1,850,000 焦耳（1.85 MJ）能量，这是迄今最大的激光能量，相当于全美国任一时刻用电功率的 1000 倍。尽管仅持续数十亿分之一秒，192 束激光仍达到了核聚变点火所需条件。图中显示激光发射前的靶丸。（a 图来源：Stephan Mosel 作品改编）',
 'ITER 托卡马克装置模型与国家点火装置激光打靶前的靶丸照片。')
finish(slug,'嬗变与核能',zh)
