# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from b054_core import tr, fig, title_block, kicker, finish

# ---------------- 20-summary ----------------
slug = '20-summary'
zh = {
    'title-20-summary': title_block(slug, '20', '小结'),
    'blk-00001': kicker('小结'),
}
finish(slug, '小结', zh)

# ---------------- 21-summary ----------------
slug = '21-summary'
d = __import__('b054_core').load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = {
    'title-21-summary': title_block(slug, '21', '小结'),
    'blk-00001': kicker('小结'),
    'fs-idm172997504': tr(by['fs-idm172997504'], [
        ('It is possible to produce new atoms by bombarding other atoms with nuclei or high-speed particles.',
         '用原子核或高速粒子轰击其他原子，可以制造出新的原子。'),
        ('The products of these transmutation reactions can be stable or radioactive.',
         '这些嬗变反应的产物可以是稳定的，也可以具有放射性。'),
        ('A number of artificial elements, including technetium, astatine, and the transuranium elements, have been produced in this way.',
         '包括锝、砹以及超铀元素在内的一批人造元素，都是通过这种方式制得的。'),
    ]),
    'fs-idp16660192': tr(by['fs-idp16660192'], [
        ('We are constantly exposed to radiation from a variety of naturally occurring and human-produced sources.',
         '我们无时无刻不受到来自多种天然和人为来源的辐射照射。'),
        ('This radiation can affect living organisms.', '这种辐射会影响生物体。'),
        ('Ionizing radiation is the most harmful because it can ionize molecules or break chemical bonds, which damages the molecule and causes malfunctions in cell processes.',
         '电离辐射危害最大，因为它能使分子电离或打断化学键，从而损伤分子并导致细胞过程失常。'),
        ('It can also create reactive hydroxyl radicals that damage biological molecules and disrupt physiological processes.',
         '它还能产生活性羟基自由基，损伤生物分子并扰乱生理过程。'),
        ('Radiation can cause somatic or genetic damage, and is most harmful to rapidly reproducing cells.',
         '辐射可造成体细胞损伤或遗传损伤，对快速增殖的细胞危害最大。'),
        ('Types of radiation differ in their ability to penetrate material and damage tissue, with alpha particles the least penetrating but potentially most damaging and gamma rays the most penetrating.',
         '不同种类辐射穿透物质和损伤组织的能力各不相同：α 粒子穿透力最弱但潜在破坏力最强，γ 射线穿透力最强。'),
    ]),
}
finish(slug, '小结', zh)

# ---------------- 21-key-equations ----------------
slug = '21-key-equations'
d = __import__('b054_core').load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = {
    'title-21-key-equations': title_block(slug, '21', '关键方程'),
    'blk-00001': kicker('关键方程'),
    'blk-00003': by['blk-00003'].replace('data-summary="key equations table"', 'data-summary="关键方程表"'),
    'blk-00005': by['blk-00005'].replace('data-summary="key equations table"', 'data-summary="关键方程表"').replace('decay rate = ', '衰变速率 = '),
    'blk-00007': by['blk-00007'].replace('data-summary="key equations table"', 'data-summary="关键方程表"'),
}
finish(slug, '关键方程', zh)

# ---------------- 21-introduction ----------------
slug = '21-introduction'
d = __import__('b054_core').load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
zh = {
    'title-21-introduction': title_block(slug, '21', '引言'),
    'abstract-1': '<ul><li>原子核结构与稳定性</li><li>核反应方程式</li><li>放射性衰变</li><li>嬗变与核能</li><li>放射性同位素的用途</li><li>辐射的生物效应</li></ul>',
    'CNX_Chem_21_00_NuclearMed': fig(by['CNX_Chem_21_00_NuclearMed'],
        '核化学为医学中许多有用的诊断和治疗方法提供了基础，例如这些正电子发射断层扫描（PET）图像。左侧的 PET/计算机断层扫描图像显示肌肉活动；中间的大脑扫描显示成瘾者与非成瘾者大脑中多巴胺信号传导的化学差异；右侧图像展示了 PET 扫描在肿瘤学中用于识别淋巴结转移的应用。',
        '一组四幅医学影像：人体骨骼与肌肉活动的 PET 扫描，吸烟者与非吸烟者、酗酒者与正常人的脑部对比扫描，以及显示咽喉、胸部和头部高代谢区的侧身 PET 扫描。'),
    'blk-00001': '<h2 class="os-title">本章大纲</h2>',
    'blk-00003': tr(by['blk-00003'], [
        ('aria-label="Go to Section 21.1 Nuclear Structure and Stability"', 'aria-label="前往 21.1 节 原子核结构与稳定性"'),
        ('aria-label="Go to Section 21.2 Nuclear Equations"', 'aria-label="前往 21.2 节 核反应方程式"'),
        ('aria-label="Go to Section 21.3 Radioactive Decay"', 'aria-label="前往 21.3 节 放射性衰变"'),
        ('aria-label="Go to Section 21.4 Transmutation and Nuclear Energy"', 'aria-label="前往 21.4 节 嬗变与核能"'),
        ('aria-label="Go to Section 21.5 Uses of Radioisotopes"', 'aria-label="前往 21.5 节 放射性同位素的用途"'),
        ('aria-label="Go to Section 21.6 Biological Effects of Radiation"', 'aria-label="前往 21.6 节 辐射的生物效应"'),
        ('<span class="os-text">Nuclear Structure and Stability</span>', '<span class="os-text">原子核结构与稳定性</span>'),
        ('<span class="os-text">Nuclear Equations</span>', '<span class="os-text">核反应方程式</span>'),
        ('<span class="os-text">Radioactive Decay</span>', '<span class="os-text">放射性衰变</span>'),
        ('<span class="os-text">Transmutation and Nuclear Energy</span>', '<span class="os-text">嬗变与核能</span>'),
        ('<span class="os-text">Uses of Radioisotopes</span>', '<span class="os-text">放射性同位素的用途</span>'),
        ('<span class="os-text">Biological Effects of Radiation</span>', '<span class="os-text">辐射的生物效应</span>'),
    ]),
    'page_242a0400-57dd-4b92-a971-19ed2c94b9c6_titlecreatedbycookbook':
        '<h2 data-type="document-title" id="page_242a0400-57dd-4b92-a971-19ed2c94b9c6_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">引言</span></h2>',
    'fs-idp145142544': tr(by['fs-idp145142544'], [
        ('The chemical reactions that we have considered in previous chapters involve changes in the ',
         '前几章讨论的化学反应涉及所参与物种的'),
        ('electronic', '电子'),
        (' structure of the species involved, that is, the arrangement of the electrons around atoms, ions, or molecules.',
         '结构变化，即原子、离子或分子周围电子的排布发生变化。'),
        ('Nuclear', '原子核'),
        (' structure, the numbers of protons and neutrons within the nuclei of the atoms involved, remains unchanged during chemical reactions.',
         '结构，即所涉原子核内质子数和中子数，在化学反应中保持不变。'),
    ]),
}
finish(slug, '引言', zh)
