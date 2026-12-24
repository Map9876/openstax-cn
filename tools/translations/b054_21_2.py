# -*- coding: utf-8 -*-
import sys
sys.path.insert(0,'tools/translations')
from b054_core import tr, fig, common, finish, load_page

slug='21-2-nuclear-equations'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
zh=common(slug,'21.2','核反应方程式',[
 '识别核反应中常见的粒子与能量','书写并配平核反应方程式'],
 '928aa888-145d-44e7-8249-6c08876d50ff')
zh['title-'+slug]='<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">21.2 核反应方程式</span></h2>'

zh['fs-idp10810528']=tr(by['fs-idp10810528'],[
 ('Changes of nuclei that result in changes in their atomic numbers, mass numbers, or energy states are ',
  '导致原子序数、质量数或能态发生变化的原子核变化称为'),
 ('nuclear reactions','核反应'),
 ('. To describe a nuclear reaction, we use an equation that identifies the nuclides involved in the reaction, their mass numbers and atomic numbers, and the other particles involved in the reaction.',
  '。描述核反应时，使用方程式标明反应涉及的核素、它们的质量数和原子序数，以及反应中涉及的其他粒子。'),
])
zh['blk-00001']='<h3 data-type="title">核反应中的粒子类型</h3>'
zh['fs-idm5999248']=tr(by['fs-idm5999248'],[
 ('Many entities can be involved in nuclear reactions. The most common are protons, neutrons, alpha particles, beta particles, positrons, and gamma rays, as shown in ',
  '核反应可涉及多种粒子，最常见的是质子、中子、α 粒子、β 粒子、正电子和 γ 射线，如'),
 ('Protons','质子'),
 ('also represented by the symbol','也用符号'),
 ('and neutrons','和中子'),
 ('are the constituents of atomic nuclei, and have been described previously.',
  '是原子核的组成部分，前面已作介绍。'),
 ('Alpha particles','α 粒子'),
 ('are high-energy helium nuclei.','是高能氦核。'),
 ('Beta particles','β 粒子'),
 ('are high-energy electrons, and gamma rays are photons of very high-energy electromagnetic radiation.',
  '是高能电子，γ 射线则是能量极高的电磁辐射的光子。'),
 ('Positrons','正电子'),
 ('are positively charged electrons (“anti-electrons”).','是带正电的电子（“反电子”）。'),
 ('The subscripts and superscripts are necessary for balancing nuclear equations, but are usually optional in other circumstances.',
  '下标和上标在配平核反应方程式时是必需的，但在其他场合通常可省略。'),
 ('For example, an alpha particle is a helium nucleus (He) with a charge of +2 and a mass number of 4, so it is symbolized ',
  '例如，α 粒子是带 +2 电荷、质量数为 4 的氦核（He），故记作 '),
 ('This works because, in general, the ion charge is not important in the balancing of nuclear equations.',
  '之所以可行，是因为一般而言离子电荷在配平核反应方程式时并不重要。'),
])
zh['CNX_Chem_21_02_Nuclearrxs']=fig(by['CNX_Chem_21_02_Nuclearrxs'],
 '尽管核反应中会遇到许多物种，此表汇总了其中最常见物种的名称、符号、表示方式和描述。',
 '汇总质子、中子、α 粒子、β 粒子、正电子和 γ 射线等常见核反应粒子的名称、符号与描述的表格。')
zh['fs-idp183438528']=tr(by['fs-idp183438528'],[
 ('Note that positrons are exactly like electrons, except they have the opposite charge.',
  '注意，正电子与电子完全相同，只是电荷相反。'),
 ('They are the most common example of ','它们是'),
 ('antimatter','反物质'),
 (', particles with the same mass but the opposite state of another property (for example, charge) than ordinary matter.',
  '最常见的例子：反物质粒子与普通物质粒子质量相同，但某一性质（如电荷）的状态相反。'),
 ('When antimatter encounters ordinary matter, both are annihilated and their mass is converted into energy in the form of gamma rays (γ)',
  '当反物质与普通物质相遇时，两者发生湮灭，其质量按照上一节所见的质能等价方程 E = mc² 转化为以 γ 射线（γ）'),
 ('—and other much smaller subnuclear particles, which are beyond the scope of this chapter—according to the mass-energy equivalence equation E = mc',
  '——以及其他更微小的亚核粒子（超出本章范围）——形式的能量。'),
 ('For example, when a positron and an electron collide, both are annihilated and two gamma ray photons are created:',
  '例如，当一个正电子与一个电子碰撞时，两者湮灭并产生两个 γ 射线光子：'),
])
zh['blk-00003']='<h3 data-type="title">配平核反应</h3>'
zh['fs-idp1433408']=tr(by['fs-idp1433408'],[
 ('A balanced chemical reaction equation reflects the fact that during a chemical reaction, bonds break and form, and atoms are rearranged, but the total numbers of atoms of each element are conserved and do not change.',
  '配平的化学方程式反映出：化学反应中化学键断裂与形成、原子重新排列，但各元素的原子总数守恒不变。'),
 ('A balanced nuclear reaction equation indicates that there is a rearrangement during a nuclear reaction, but of nucleons (subatomic particles within the atoms’ nuclei) rather than atoms.',
  '配平的核反应方程式则表明：核反应中发生重排的是核子（原子核内的亚原子粒子），而非原子。'),
 ('Nuclear reactions also follow conservation laws, and they are balanced in two ways:',
  '核反应同样遵循守恒定律，可从两方面配平：'),
])
zh['fs-idp258853168']=tr(by['fs-idp258853168'],[
 ('The sum of the mass numbers of the reactants equals the sum of the mass numbers of the products.',
  '反应物的质量数之和等于生成物的质量数之和。'),
 ('The sum of the charges of the reactants equals the sum of the charges of the products.',
  '反应物的电荷数之和等于生成物的电荷数之和。'),
])
zh['fs-idp75480592']=tr(by['fs-idp75480592'],[
 ('If the atomic number and the mass number of all but one of the particles in a nuclear reaction are known, we can identify the particle by balancing the reaction.',
  '若已知核反应中所有粒子（除一个外）的原子序数和质量数，就可通过配平反应确定该未知粒子。'),
 ('For instance, we could determine that ', '例如，若已知质子 '),
 (' is a product of the nuclear reaction of ', ' 是两个产物之一，就可确定 '),
 (' and ', ' 与 '),
 (' if we knew that a proton, ', ' 的核反应产物中有 '),
 (' shows how we can identify a nuclide by balancing the nuclear reaction.',
  '展示了如何通过配平核反应来鉴定核素。'),
])
zh['blk-00005']='<h4 data-type="title">核反应方程式的配平</h4>'
zh['blk-00007']='<h4 data-type="title">解答</h4>'
zh['fs-idp25412848']=tr(by['fs-idp25412848'],[
 ('where ', '其中 '),
 (' is the mass number and ', ' 为质量数，'),
 (' is the atomic number of the new nuclide, X.', ' 为新核素 X 的原子序数。'),
 ('Because the sum of the mass numbers of the reactants must equal the sum of the mass numbers of the products:',
  '由于反应物的质量数之和必须等于生成物的质量数之和：'),
])
zh['fs-idp17439568']=tr(by['fs-idp17439568'],[
 ('Similarly, the charges must balance, so:','同理，电荷必须守恒，因此：'),
])
zh['fs-idp127002784']=tr(by['fs-idp127002784'],[
 ('Check the periodic table: The element with nuclear charge = +13 is aluminum. Thus, the product is ',
  '查元素周期表：核电荷为 +13 的元素是铝。因此产物为 '),
])
zh['blk-00009']='<h4 data-type="title">检验你的学习</h4>'
zh['fs-idm5877152']=tr(by['fs-idm5877152'],[
 ('Following are the equations of several nuclear reactions that have important roles in the history of nuclear chemistry:',
  '以下是核化学史上具有重要意义的若干核反应方程式：'),
])
# ul 中五个 li 分别翻译
lis=by['fs-idp95347744'].split('<li>')
out=[lis[0]]
for li in lis[1:]:
    if 'Marie Curie' in li:
        t=tr(li,[
         ('The first naturally occurring unstable element that was isolated, polonium, was discovered by the Polish scientist Marie Curie and her husband Pierre in 1898.',
          '第一个被分离出的天然不稳定元素钋，由波兰科学家玛丽·居里和丈夫皮埃尔于 1898 年发现。'),
         ('It decays, emitting α particles:','它通过放出 α 粒子而衰变：'),
        ])
    elif 'Ernest Rutherford in 1919' in li:
        t=tr(li,[
         ('The first nuclide to be prepared by artificial means was an isotope of oxygen, ',
          '第一个用人工方法制得的核素是氧的同位素 '),
         ('. It was made by Ernest Rutherford in 1919 by bombarding nitrogen atoms with α particles:',
          '。欧内斯特·卢瑟福于 1919 年用 α 粒子轰击氮原子制得：'),
        ])
    elif 'James Chadwick' in li:
        t=tr(li,[
         ('James Chadwick discovered the neutron in 1932, as a previously unknown neutral particle produced along with ',
          '詹姆斯·查德威克于 1932 年发现中子，它是 '),
         (' by the nuclear reaction between ', ' 与 '),
         (' and ', ' 之间的核反应中与 '),
         (' by the nuclear reaction between ', ' 与 '),
         (' together with ', ' 一同产生的未知中性粒子：'),
         (' produced along with ', ' 一同产生的先前未知的中性粒子：'),
        ])
    elif 'Emilio Segre' in li:
        t=tr(li,[
         ('The first element to be prepared that does not occur naturally on the earth, technetium, was created by bombardment of molybdenum by deuterons (heavy hydrogen, ',
          '第一个在地球上不存在于自然界的元素锝，是埃米利奥·塞格雷和卡洛·佩里耶于 1937 年用氘核（重氢，'),
         ('), by Emilio Segre and Carlo Perrier in 1937:', '）轰击钼制得的：'),
        ])
    else:
        t=tr(li,[
         ('The first controlled nuclear chain reaction was carried out in a reactor at the University of Chicago in 1942. One of the many reactions involved was:',
          '第一次可控核链式反应于 1942 年在芝加哥大学的反应堆中实现。其中涉及的众多反应之一是：'),
        ])
    out.append(t)
zh['fs-idp95347744']='<li>'.join(out)
finish(slug,'核反应方程式',zh)
