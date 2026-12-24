# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from b056_core import load_page, tr_all, title_block, kicker, finish

slug = 'chapter-1'
by = {b['id']: b['en'] for b in load_page(slug)['blocks']}
G = [
 ('Place a glass of water outside. It will freeze if the temperature is below 0 °C.',
  '把一杯水放在室外；若温度低于 0 °C，水就会结冰。'),
 ('law (states a consistently observed phenomenon, can be used for prediction)',
  '定律（陈述一贯观察到的现象，可用于预测）'),
 ('theory (a widely accepted explanation of the behavior of matter)',
  '理论（对物质行为被广泛接受的解释）'),
 ('hypothesis (a tentative explanation, can be investigated by experimentation)',
  '假设（初步的解释，可通过实验加以检验）'),
 ('(a) symbolic, microscopic; (b) macroscopic; (c) symbolic, macroscopic; (d) microscopic',
  '(a) 符号的、微观的；(b) 宏观的；(c) 符号的、宏观的；(d) 微观的'),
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
 ('(a) element; (b) element; (c) compound; (d) mixture; (e) compound; (f) compound; (g) compound; (h) mixture',
  '(a) 单质；(b) 单质；(c) 化合物；(d) 混合物；(e) 化合物；(f) 化合物；(g) 化合物；(h) 混合物'),
 ('In each case, a molecule consists of two or more combined atoms. They differ in that the types of atoms change from one substance to the next.',
  '每种情况下，分子都由两个或更多结合的原子组成；区别在于不同物质所含原子种类不同。'),
 ('Gasoline (a mixture of compounds), oxygen, and to a lesser extent, nitrogen are consumed. Carbon dioxide and water are the principal products. Carbon monoxide and nitrogen oxides are produced in lesser amounts.',
  '消耗的是汽油（化合物的混合物）、氧气以及少量氮气；主要产物是二氧化碳和水，还生成少量一氧化碳和氮氧化物。'),
 ('Increased as it would have combined with oxygen in the air thus increasing the amount of matter and therefore the mass.',
  '增加，因为它与空气中的氧结合，使物质总量增加，从而质量增加。'),
 ('The mass of the container and contents would decrease as carbon dioxide is a gaseous product and would leave the container.',
  '容器及内容物的质量会减小，因为二氧化碳是气态产物，会逸出容器。'),
 ('(a) physical; (b) chemical; (c) chemical; (d) physical; (e) physical',
  '(a) 物理的；(b) 化学的；(c) 化学的；(d) 物理的；(e) 物理的'),
 ('The value of an extensive property depends upon the amount of matter being considered, whereas the value of an intensive property is the same regardless of the amount of matter being considered.',
  '广度性质的数值取决于所考虑物质的量，而强度性质的数值与物质的量无关。'),
 ('Being extensive properties, both mass and volume are directly proportional to the amount of substance under study. Dividing one extensive property by another will in effect “cancel” this dependence on amount, yielding a ratio that is independent of amount (an intensive property).',
  '质量和体积都是广度性质，与所研究物质的量成正比。用一个广度性质除以另一个，实际上“抵消”了对量的依赖，得到一个与量无关的比值（即强度性质）。'),
 ('about a yard', '约一码'),
 ('(a) kilograms; (b) meters; (c) meters/second; (d) kilograms/cubic meter; (e) kelvin; (f) square meters; (g) cubic meters',
  '(a) 千克；(b) 米；(c) 米/秒；(d) 千克/立方米；(e) 开尔文；(f) 平方米；(g) 立方米'),
 ('(a) centi-,', '(a) 厘（centi-），'), ('(b) deci-,', '(b) 分（deci-），'),
 ('(c) Giga-,', '(c) 吉（Giga-），'), ('(d) kilo-,', '(d) 千（kilo-），'),
 ('(e) milli-,', '(e) 毫（milli-），'), ('(f) nano-,', '(f) 纳（nano-），'),
 ('(g) pico-,', '(g) 皮（pico-），'), ('(h) tera-,', '(h) 太（tera-）'),
 ('malachite (basic copper carbonate,', '孔雀石（碱式碳酸铜，'),
 ('Density is directly proportional to mass and inversely proportional to volume. Blocks of the same volume will thus show a directly proportional relation between density and mass..',
  '密度与质量成正比、与体积成反比。因此体积相同的方块，其密度与质量呈正比关系。'),
 ('displaced water volume =', '排开水的体积 ='), ('displaced water mass =', '排开水的质量 ='),
 ('The block mass is 2.76 g, essentially equal to the mass of displaced water (2.8 g) and consistent with Archimedes’ principle of buoyancy.',
  '方块质量为 2.76 g，与排开水的质量（2.8 g）基本相等，符合阿基米德浮力原理。'),
 ('(a) exact; (b) exact; (c) uncertain; (d) exact; (e) uncertain; (f) uncertain',
  '(a) 准确；(b) 准确；(c) 不确定；(d) 准确；(e) 不确定；(f) 不确定'),
 ('(a) two; (b) three; (c) five; (d) four; (e) six; (f) two; (g) five',
  '(a) 两位；(b) 三位；(c) 五位；(d) 四位；(e) 六位；(f) 两位；(g) 五位'),
 ('(a) Archer X; (b) Archer W; (c) Archer Y', '(a) 弓箭手 X；(b) 弓箭手 W；(c) 弓箭手 Y'),
 ('Only two significant figures are justified.', '只有两位有效数字是合理的。'),
 ('yes; weight =', '是；重量 ='),
 ('Yes, the acid’s volume is 123 mL.', '是的，该酸的体积为 123 mL。'),
 ('in (about 5 ft 3 in.) and', '英寸（约 5 英尺 3 英寸），体重'),
 ('1.5 ft/cubit', '1.5 英尺/腕尺'),
]
zh = {'title-chapter-1': title_block(slug, '21', '第 1 章'), 'blk-00001': kicker('第 1 章')}
for bid, en in by.items():
    if bid.startswith('title-') or bid == 'blk-00001': continue
    z = tr_all(en, G)
    if bid == 'fs-idm547056-solution': z = z.replace('>physical<', '>物理的<')
    if bid == 'fs-idm34987968-solution': z = z.replace('aria-label="Go to 1"', 'aria-label="前往第 1 题"')
    zh[bid] = z
finish(slug, '第 1 章', zh)
