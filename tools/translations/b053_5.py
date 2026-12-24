# -*- coding: utf-8 -*-
"""B053: 19 习题"""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from b053_helpers import tr, finish

S = '19-exercises'
D = json.load(open(f'data/books/chemistry-2e/pages/{S}.json'))
BY = {b['id']: b['en'] for b in D['blocks']}
zh = {
 'title-19-exercises': '<h2 data-type="document-title"><span class="os-number">19</span> <span class="os-text">习题</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">习题</span></h2>',
}
def put(bid, pairs):
    z = tr(BY[bid], pairs)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转到第 \1 题"', z)
    zh[bid] = z

put('fs-idm34794864', [('Write the electron configurations for each of the following elements:', '写出下列每种元素的电子排布：')])
put('fs-idm199963584', [('Write the electron configurations for each of the following elements and its ions:', '写出下列每种元素及其离子的电子排布：')])
put('fs-idm288603488', [('Write the electron configurations for each of the following elements and its 3+ ions:', '写出下列每种元素及其 3+ 离子的电子排布：')])
put('fs-idm214633568', [('Why are the lanthanoid elements not found in nature in their elemental forms?', '为什么镧系元素在自然界中不以单质形式存在？')])
put('fs-idm253555440', [('Which of the following elements is most likely to be used to prepare La by the reduction of La', '下列哪一种元素最可能用于还原 La'), (' : Al, C, or Fe? Why?', ' 制备 La：Al、C 还是 Fe？为什么？')])
put('fs-idm218726816', [('Which of the following is the strongest oxidizing agent:', '下列哪一种是最强的氧化剂：'), (' or ', ' 或 ')])
put('fs-idm55665632', [('Which of the following elements is most likely to form an oxide with the formula MO', '下列哪一种元素最可能形成化学式为 MO'), (' : Zr, Nb, or Mo?', ' 的氧化物：Zr、Nb 还是 Mo？')])
put('fs-idm111525376', [('The following reactions all occur in a blast furnace. Which of these are redox reactions?', '下列反应均发生在高炉中。其中哪些是氧化还原反应？')])
put('fs-idm18229584', [('Why is the formation of slag useful during the smelting of iron?', '炼铁过程中炉渣的形成有何作用？')])
put('fs-idm217294976', [('Would you expect an aqueous manganese(VII) oxide solution to have a pH greater or less than 7.0? Justify your answer.', '你认为锰(VII)氧化物的水溶液 pH 大于还是小于 7.0？说明理由。')])
put('fs-idm275914944', [
 ('Iron(II) can be oxidized to iron(III) by dichromate ion, which is reduced to chromium(III) in acid solution.', '在酸性溶液中，铁(II)可被重铬酸根氧化为铁(III)，重铬酸根则被还原为铬(III)。'),
 ('A 2.5000-g sample of iron ore is dissolved and the iron converted into iron(II).', '将 2.5000 g 铁矿石样品溶解，并使铁全部转化为铁(II)。'),
 ('Exactly 19.17 mL of 0.0100 ', '滴定恰好消耗 19.17 mL 0.0100 '),
 (' is required in the titration. What percentage of the ore sample was iron?', ' 溶液。矿石样品中铁的质量分数是多少？'),
])
put('fs-idm244521968', [
 ('How many cubic feet of air at a pressure of 760 torr and 0 °C is required per ton of Fe', '在 760 torr 和 0 °C 下，每吨 Fe'),
 (' into iron in a blast furnace? For this exercise, assume air is 19% oxygen by volume.', ' 在高炉中还原为铁需要多少立方英尺空气？本题假设空气中氧的体积分数为 19%。'),
 (' to convert that Fe', '，将相应量的 Fe'),
])
put('fs-idm194249072', [('Find the potentials of the following electrochemical cell:', '求下列电化学电池的电动势：')])
put('fs-idm34793568', [
 ('A 2.5624-g sample of a pure solid alkali metal chloride is dissolved in water and treated with excess silver nitrate.', '将 2.5624 g 纯碱金属氯化物固体溶于水，加入过量硝酸银。'),
 ('The resulting precipitate, filtered and dried, weighs 3.03707 g.', '所得沉淀经过滤、干燥后重 3.03707 g。'),
 ('What was the percent by mass of chloride ion in the original compound? What is the identity of the salt?', '原化合物中氯离子的质量分数是多少？该盐是什么？'),
])
put('fs-idm174368176', [
 ('The standard reduction potential for the reaction ', '反应 '),
 (' is about 1.8 V. The reduction potential for the reaction ', ' 的标准还原电位约为 1.8 V。反应 '),
 (' is +0.1 V. Calculate the cell potentials to show whether the complex ions, ', ' 的还原电位为 +0.1 V。计算电池电位，判断配离子 '),
 (' and/or ', ' 和/或 '),
 (' can be oxidized to the corresponding cobalt(III) complex by oxygen.', ' 能否被氧气氧化为相应的钴(III)配合物。'),
])
put('fs-idm227700352', [('Predict the products of each of the following reactions.', '预测下列各反应的产物。'), ('(Note: In addition to using the information in this chapter, also use the knowledge you have accumulated at this stage of your study, including information on the prediction of reaction products.)', '（提示：除本章信息外，还应运用此前积累的知识，包括反应产物预测的相关内容。）')])
put('fs-idp5436656', [('Predict the products of each of the following reactions.', '预测下列各反应的产物。'), ('(Note: In addition to using the information in this chapter, also use the knowledge you have accumulated at this stage of your study, including information on the prediction of reaction products.)', '（提示：除本章信息外，还应运用此前积累的知识，包括反应产物预测的相关内容。）')])
put('fs-idm38015264', [('Describe the electrolytic process for refining copper.', '描述电解精炼铜的过程。')])
put('fs-idm278997680', [
 ('Predict the products of the following reactions and balance the equations.', '预测下列反应的产物并配平方程式。'),
 ('Zn is added to a solution of Cr', '将 Zn 加入酸性 Cr'),
 (' in acid.', ' 溶液中。'),
 ('FeCl', '将 FeCl'),
 (' is added to a solution containing an excess of ', ' 加入含过量 '),
 (' in hydrochloric acid.', ' 的盐酸溶液中。'),
 (' is added to ', ' 加入酸性溶液中的 '),
 (' in acid solution.', ' 中。'),
 ('Mn is heated with CrO', 'Mn 与 CrO'),
 ('CrO is added to 2HNO', 'CrO 加入水中 2HNO'),
 (' in water.', ' 中。'),
 ('FeCl', '将 FeCl'),
 (' is added to an aqueous solution of NaOH.', ' 加入 NaOH 水溶液。'),
])
put('fs-idm343897728', [('What is the gas produced when iron(II) sulfide is treated with a nonoxidizing acid?', '硫化亚铁与非氧化性酸反应生成的气体是什么？')])
put('fs-idm232829984', [
 ('Predict the products of each of the following reactions and then balance the chemical equations.', '预测下列各反应的产物，然后配平化学方程式。'),
 ('Fe is heated in an atmosphere of steam.', 'Fe 在水蒸气气氛中加热。'),
 ('NaOH is added to a solution of Fe(NO', '将 NaOH 加入 Fe(NO'),
 ('FeSO', '将 FeSO'),
 (' is added to an acidic solution of KMnO', ' 加入 KMnO'),
 ('Fe is added to a dilute solution of H', '将 Fe 加入稀 H'),
 ('A solution of Fe(NO', 'Fe(NO'),
 (' is allowed to stand in air.', ' 溶液在空气中静置。'),
 ('FeCO', '将 FeCO'),
 (' is added to a solution of HClO', ' 加入 HClO'),
 ('Fe is heated in air.', 'Fe 在空气中加热。'),
])
put('fs-idm34789456', [('Balance the following equations by oxidation-reduction methods; note that three elements change oxidation state.', '用氧化还原法配平下列方程式；注意有三种元素发生氧化态变化。')])
put('fs-idm186858848', [
 ('Dilute sodium cyanide solution is slowly dripped into a slowly stirred silver nitrate solution.', '将稀氰化钠溶液缓慢滴入不断搅拌的硝酸银溶液中。'),
 ('A white precipitate forms temporarily but dissolves as the addition of sodium cyanide continues.', '先暂时生成白色沉淀，随着氰化钠继续加入沉淀又溶解。'),
 ('Use chemical equations to explain this observation. Silver cyanide is similar to silver chloride in its solubility.', '用化学方程式解释这一现象。氰化银的溶解性与氯化银相似。'),
])
put('fs-idm229701136', [('Predict which will be more stable, ', '预测 '), (' or ', ' 或 '), (', and explain.', ' 哪一个更稳定，并说明理由。')])
put('fs-idm159717440', [
 ('Give the oxidation state of the metal for each of the following oxides of the first transition series.', '给出下列第一过渡系各氧化物中金属的氧化态。'),
 ('(Hint: Oxides of formula M', '（提示：化学式为 M'),
 (' are examples of mixed valence compounds in which the metal ion is present in more than one oxidation state.', ' 的氧化物是混合价化合物的例子，其中金属离子以不止一种氧化态存在。'),
 ('It is possible to write these compound formulas in the equivalent format MO·M', '可将这些化学式写成等价形式 MO·M'),
 (', to permit estimation of the metal’s two oxidation states.)', '，以便估算金属的两种氧化态。）'),
])
put('fs-idp274048752', [
 ('Indicate the coordination number for the central metal atom in each of the following coordination compounds:', '指出下列各配位化合物中中心金属原子的配位数：'),
 ('(py = pyridine, C', '（py = 吡啶，C'),
 (')', '）'),
 ('(en = ethylenediamine, C', '（en = 乙二胺，C'),
])
put('fs-idp104672160', [
 ('Give the coordination numbers and write the formulas for each of the following, including all isomers where appropriate:', '给出下列各项的配位数并写出化学式，适当时包括所有异构体：'),
 ('tetrahydroxozincate(II) ion (tetrahedral)', '四羟基合锌(II)酸根离子（四面体）'),
 ('hexacyanopalladate(IV) ion', '六氰合钯(IV)酸根离子'),
 ('dichloroaurate(I) ion (note that aurum is Latin for "gold")', '二氯合金(I)酸根离子（注意 aurum 是拉丁语“金”）'),
 ('diamminedichloroplatinum(II)', '二氨二氯合铂(II)'),
 ('potassium diamminetetrachlorochromate(III)', '二氨四氯合铬(III)酸钾'),
 ('hexaamminecobalt(III) hexacyanochromate(III)', '六氨合钴(III)六氰合铬(III)'),
 ('dibromobis(ethylenediamine) cobalt(III) nitrate', '二溴二(乙二胺)合钴(III)硝酸盐'),
])
put('fs-idp39533248', [
 ('Give the coordination number for each metal ion in the following compounds:', '给出下列化合物中各金属离子的配位数：'),
 ('(note that CO', '（注意 CO'),
 (' is bidentate in this complex)', ' 在此配合物中为双齿配体）'),
 (' (square planar)', '（平面正方形）'),
])
put('fs-idp90286032', [
 ('Sketch the structures of the following complexes. Indicate any ', '画出下列配合物的结构草图，并指出可能存在的 '),
 (' and optical isomers.', ' 与旋光异构体。'),
 (' (square planar)', '（平面正方形）'),
 (' (square planar, py = pyridine, C', '（平面正方形，py = 吡啶，C'),
 (' (tetrahedral)', '（四面体）'),
 ('(note that ', '（注意 '),
 (' is the bidentate oxalate ion, ', ' 是双齿草酸根离子，'),
])
put('fs-idp227628256', [
 ('Draw diagrams for any ', '画出下列配合物可能存在的 '),
 (' and optical isomers that could exist for the following (en is ethylenediamine):', '、反式及旋光异构体（en 为乙二胺）：'),
])
put('fs-idp56403008', [('Name each of the compounds or ions given in Exercise ', '命名练习 '), (' , including the oxidation state of the metal.', ' 中给出的各化合物或离子，并注明金属的氧化态。')])
put('fs-idp68940112', [('Name each of the compounds or ions given in Exercise ', '命名练习 '), ('.', ' 中给出的各化合物或离子。')])
put('fs-idp128290992', [
 ('Specify whether the following complexes have isomers.', '指出下列配合物是否存在异构体。'),
 ('tetrahedral', '四面体'),
 ('trigonal bipyramidal', '三角双锥'),
])
put('fs-idp171762128', [('Predict whether the carbonate ligand ', '预测碳酸根配体 '), (' will coordinate to a metal center as a monodentate, bidentate, or tridentate ligand.', ' 将以单齿、双齿还是三齿配体方式与金属中心配位。')])
put('fs-idp58805216', [('Draw the geometric, linkage, and ionization isomers for ', '画出 '), ('.', ' 的几何异构体、键合异构体和电离异构体。')])
put('fs-idp10092432', [('Determine the number of unpaired electrons expected for ', '根据晶体场理论，确定 '), (' and for ', ' 和 '), (' in terms of crystal field theory.', ' 中预期的未成对电子数。')])
put('fs-idm37116640', [
 ('Draw the crystal field diagrams for ', '画出 '),
 (' and ', ' 和 '),
 ('. State whether each complex is high spin or low spin, paramagnetic or diamagnetic, and compare Δ', ' 的晶体场图。说明各配合物是高自旋还是低自旋、顺磁性还是抗磁性，并比较 Δ'),
 (' to P for each complex.', ' 与 P 的大小。'),
])
put('fs-idp114608016', [('Give the oxidation state of the metal, number of ', '给出 '), (' electrons, and the number of unpaired electrons predicted for ', ' 中金属的氧化态、d 电子数及预测的未成对电子数。'), (' d', ' d')])
put('fs-idm101258848', [
 ('The anhydrous solid CoCl', '无水固体 CoCl'),
 (' is blue in color.', ' 呈蓝色。'),
 ('Because it readily absorbs water from the air, it is used as a humidity indicator to monitor if equipment (such as a cell phone) has been exposed to excessive levels of moisture.', '由于它易从空气中吸水，常用作湿度指示剂，以监测设备（如手机）是否暴露于过高湿度。'),
 ('Predict what product is formed by this reaction, and how many unpaired electrons this complex will have.', '预测该反应生成的产物，以及该配合物含有多少个未成对电子。'),
])
put('fs-idm27949808', [('Is it possible for a complex of a metal in the transition series to have six unpaired electrons? Explain.', '过渡系金属的配合物是否可能有六个未成对电子？请解释。')])
put('fs-idm68207472', [('How many unpaired electrons are present in each of the following?', '下列每种配合物中有多少个未成对电子？'), ('(high spin)', '（高自旋）'), ('(low spin)', '（低自旋）')])
put('fs-idm69573120', [
 ('Explain how the diphosphate ion, ', '解释二磷酸根离子 '),
 (', can function as a water softener that prevents the precipitation of Fe', ' 如何作为软水剂，阻止 Fe'),
 (' as an insoluble iron salt.', ' 以难溶铁盐形式沉淀。'),
])
put('fs-idm80796144', [
 ('For complexes of the same metal ion with no change in oxidation number, the stability increases as the number of electrons in the ', '对于氧化数不变的同一金属离子的配合物，稳定性随 '),
 (' orbitals increases. Which complex in each of the following pairs of complexes is more stable?', ' 轨道中电子数增加而升高。下列各对配合物中哪一个更稳定？'),
 (' or ', ' 或 '),
])
put('fs-idm97074240', [
 ('Trimethylphosphine, P(CH', '三甲基膦 P(CH'),
 (', can act as a ligand by donating the lone pair of electrons on the phosphorus atom.', ' 可通过磷原子上的孤对电子充当配体。'),
 ('If trimethylphosphine is added to a solution of nickel(II) chloride in acetone, a blue compound that has a molecular mass of approximately 270 g and contains 21.5% Ni, 26.0% Cl, and 52.5% P(CH', '将三甲基膦加入氯化镍(II)的丙酮溶液中，可分离出一种蓝色化合物，其相对分子质量约为 270，含 21.5% Ni、26.0% Cl 和 52.5% P(CH'),
 (' can be isolated. This blue compound does not have any isomeric forms. What are the geometry and molecular formula of the blue compound?', '。该蓝色化合物不存在任何异构体。其几何构型和分子式是什么？'),
])
put('fs-idm108706608', [('Would you expect the complex ', '你认为配合物 '), (' to have any unpaired electrons? Any isomers?', ' 是否有未成对电子？是否有异构体？')])
put('fs-idm148355248', [('Would you expect ', '你认为 '), (' to be diamagnetic or paramagnetic? Explain your reasoning.', ' 是抗磁性还是顺磁性？说明理由。')])
put('fs-idm6313120', [('Would you expect salts of the gold(I) ion, ', '你认为金(I)离子 '), (', to be colored? Explain.', ' 的盐是否有颜色？请解释。')])
put('fs-idm142568112', [('[CuCl', '[CuCl'), (' is green.', ' 呈绿色。'), (' is blue.', ' 呈蓝色。'), ('Which absorbs higher-energy photons? Which is predicted to have a larger crystal field splitting?', '哪一个吸收能量更高的光子？哪一个预计具有更大的晶体场分裂？')])

finish(S, '习题', zh)

# 跨标签残留修正
FIX5 = {
 'fs-idm244521968': [
  ('per ton of Fe', '每吨 Fe'),
 ],
 'fs-idm34789456': [
  ('Balance the following equations by oxidation-reduction methods; note that ', '用氧化还原法配平下列方程式；注意有'),
  ('three', '三种'),
  (' elements change oxidation state.', '元素发生氧化态变化。'),
 ],
 'fs-idm159717440': [
  ('Oxides of formula M', '化学式为 M'),
  (' are examples of ', ' 的氧化物是'),
  ('mixed valence compounds', '混合价化合物'),
  (' in which the metal ion is present in more than one oxidation state.', '的例子，其中金属离子以不止一种氧化态存在。'),
 ],
 'fs-idp104672160': [
  ('dichloroaurate(I) ion (note that ', '二氯合金(I)酸根离子（注意 '),
  ('aurum', 'aurum'),
  (' is Latin for "gold")', ' 是拉丁语“金”）'),
 ],
 'fs-idp90286032': [
  ('cis', '顺式（cis）'),
  ('trans', '反式（trans）'),
 ],
 'fs-idp227628256': [
  ('cis', '顺式（cis）'),
  ('trans', '反式（trans）'),
 ],
 'fs-idp56403008': [
  ('Name each of the compounds or ions given in ', '命名练习 '),
  ('Exercise ', ''),
  (' , including the oxidation state of the metal.', ' 中给出的各化合物或离子，并注明金属的氧化态。'),
 ],
 'fs-idp68940112': [
  ('Name each of the compounds or ions given in ', '命名练习 '),
  ('Exercise ', ''),
  ('.', ' 中给出的各化合物或离子。'),
 ],
 'fs-idp171762128': [
  ('will coordinate to a metal center as a monodentate, bidentate, or tridentate ligand.', '将以单齿、双齿还是三齿配体方式与金属中心配位。'),
 ],
 'fs-idm37116640': [
  ('. State whether each complex is high spin or low spin, paramagnetic or diamagnetic, and compare ', '。说明各配合物是高自旋还是低自旋、顺磁性还是抗磁性，并比较 '),
  (' to P for each complex.', ' 与 P 的大小。'),
 ],
 'fs-idm142568112': [
  ('is blue.', '呈蓝色。'),
 ],
 'fs-idm232829984': [
  (' and HNO', ' 与 HNO'),
  (' is allowed to stand in air.', ' 溶液在空气中静置。'),
 ],
 'fs-idm278997680': [
  ('FeCl', 'FeCl'),
  (' is added to an aqueous solution of NaOH.', ' 加入 NaOH 水溶液。'),
 ],
}
for bid, pairs in FIX5.items():
    z = zh[bid]
    for a,b in pairs:
        if a in z: z = z.replace(a,b)
    zh[bid] = z
# 最终整块清理
FULL5 = {
 'fs-idp56403008': '<div data-type="problem" id="fs-idp56403008">\n<a class="os-number" href="chapter-19" aria-label="转到第 31 题" data-page-slug="chapter-19" data-page-uuid="66f1ec15-d032-5183-bc51-b892c2c53201" data-page-fragment="fs-idp39161552-solution">31</a><span class="os-divider">. </span>\n<div class="os-problem-container">\n<p id="fs-idp174791264">命名<a href="19-exercises#fs-idp104842000" class="autogenerated-content" aria-label="转到练习 19.28">练习 19.28</a> 中给出的各化合物或离子，并注明金属的氧化态。</p></div></div>',
 'fs-idp68940112': '<div data-type="problem" id="fs-idp68940112">\n<span class="os-number">32</span><span class="os-divider">. </span>\n<div class="os-problem-container">\n<p id="fs-idp57091024">命名<a href="19-exercises#fs-idp55630960" class="autogenerated-content" aria-label="转到练习 19.30">练习 19.30</a> 中给出的各化合物或离子。</p></div></div>',
 'fs-idm34789456': '<div data-type="problem" id="fs-idm34789456">\n<span class="os-number">22</span><span class="os-divider">. </span>\n<div class="os-problem-container">\n<p id="fs-idm37125264">用氧化还原法配平下列方程式；注意有<em data-effect="italics">三种</em>元素发生氧化态变化。<span data-type="newline"><br></span>\n<span class="os-math-in-para"><math display="block"><semantics><mrow><mrow><msub><mtext>Co</mtext><mrow><mo>(</mo><msub><mtext>NO</mtext><mn>3</mn></msub><msub><mrow></mrow><mn>2</mn></msub><mo>)</mo></mrow></msub><msub><mrow></mrow><mn>2</mn></msub><mo stretchy="false">(</mo><mi>s</mi><mo stretchy="false">)</mo><mo>⟶</mo><msub><mtext>Co</mtext><mn>2</mn></msub><msub><mtext>O</mtext><mn>3</mn></msub><mo stretchy="false">(</mo><mi>s</mi><mo stretchy="false">)</mo><mo>+</mo><msub><mtext>NO</mtext><mn>2</mn></msub><mo stretchy="false">(</mo><mi>g</mi><mo stretchy="false">)</mo><mo>+</mo><msub><mtext>O</mtext><mn>2</mn></msub><mo stretchy="false">(</mo><mi>g</mi><mo stretchy="false">)</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mrow><msub><mtext>Co</mtext><mrow><mo>(</mo><msub><mtext>NO</mtext><mn>3</mn></msub><msub><mrow></mrow><mn>2</mn></msub><mo>)</mo></mrow></msub><msub><mrow></mrow><mn>2</mn></msub><mo stretchy="false">(</mo><mi>s</mi><mo stretchy="false">)</mo><mo>⟶</mo><msub><mtext>Co</mtext><mn>2</mn></msub><msub><mtext>O</mtext><mn>3</mn></msub><mo stretchy="false">(</mo><mi>s</mi><mo stretchy="false">)</mo><mo>+</mo><msub><mtext>NO</mtext><mn>2</mn></msub><mo stretchy="false">(</mo><mi>g</mi><mo stretchy="false">)</mo><mo>+</mo><msub><mtext>O</mtext><mn>2</mn></msub><mo stretchy="false">(</mo><mi>g</mi><mo stretchy="false">)</mo></mrow></mrow></annotation-xml></semantics></math></span></p>\n</div></div>',
}
# 22 题数学块直接沿用原文数学，仅替换英文题干
z22 = BY['fs-idm34789456']
m22 = re.search(r'(<span class="os-math-in-para">[\s\S]*?</span>)', z22)
if m22:
    FULL5['fs-idm34789456'] = '<div data-type="problem" id="fs-idm34789456">\n<span class="os-number">22</span><span class="os-divider">. </span>\n<div class="os-problem-container">\n<p id="fs-idm37125264">用氧化还原法配平下列方程式；注意有<em data-effect="italics">三种</em>元素发生氧化态变化。<span data-type="newline"><br></span>\n' + m22.group(1) + '</p>\n</div></div>'
zh.update(FULL5)
finish(S, '习题', zh)

# 最后清理
zh['fs-idm37116640'] = zh['fs-idm37116640'].replace('. State whether each complex is high spin or low spin, paramagnetic or diamagnetic, 和 compare ', '。说明各配合物是高自旋还是低自旋、顺磁性还是抗磁性，并比较 ')
zh['fs-idp227628256'] = zh['fs-idp227628256'].replace(',、反式及旋光异构体', '及旋光异构体')
zh['fs-idp90286032'] = zh['fs-idp90286032'].replace('<em data-effect="italics">顺式（cis）</em>, <em data-effect="italics">反式（trans）</em>, 与旋光异构体', '<em data-effect="italics">顺式</em>、<em data-effect="italics">反式</em>及旋光异构体')
zh['fs-idm278997680'] = zh['fs-idm278997680'].replace('将 将 FeCl', '将 FeCl').replace('(d) Mn 与 CrO<sub>3</sub>.', '(d) Mn 与 CrO<sub>3</sub> 加热。').replace('(e) CrO 加入酸性溶液中的 2HNO<sub>3</sub> 中。', '(e) 将 CrO 加入 2HNO<sub>3</sub> 水溶液中。')
zh['fs-idm232829984'] = zh['fs-idm232829984'].replace('Fe(NO<sub>3</sub>)<sub>3</sub>.', 'Fe(NO<sub>3</sub>)<sub>3</sub> 溶液中。').replace('KMnO<sub>4</sub>.', 'KMnO<sub>4</sub> 酸性溶液中。').replace('H<sub>2</sub>SO<sub>4</sub>.', 'H<sub>2</sub>SO<sub>4</sub> 溶液中。').replace('HClO<sub>4</sub>.', 'HClO<sub>4</sub> 溶液中。')
zh['fs-idm244521968'] = zh['fs-idm244521968'].replace('每吨 Fe<sub>2</sub>O<sub>3</sub> ，将相应量的 Fe<sub>2</sub>O<sub>3</sub> 在高炉中还原为铁', '每吨 Fe<sub>2</sub>O<sub>3</sub>，使其在高炉中还原为铁')
finish(S, '习题', zh)
