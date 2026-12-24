# -*- coding: utf-8 -*-
"""B052 全量补译：直接以英文原块为准重写残留英文的段落，保留全部标签与公式。"""
import json, re, sys
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from b52_qa import check

def R(slug, fixes):
    d=load_page(slug); en={b['id']:b['en'] for b in d['blocks']}
    zh=dict(json.load(open(f'data/translations/chemistry-2e/{slug}.json'))['blocks'])
    for bid, pairs in fixes.items():
        assert bid in zh
    for bid, pairs in fixes.items():
        s=zh[bid]
        for a,b in pairs:
            assert a in s, (slug,bid,a[:90])
            s=s.replace(a,b)
        zh[bid]=s
    save(slug, d['title']['zh'], zh)
    _,left=check(slug)
    print(slug[:18], 'left', len(left))
    for k,w in left: print('  ',k,w[:120])

R('18-7-occurrence-preparation-and-properties-of-nitrogen', {
 'fs-idp20917824': [
  ('The only common reactions at room temperature occur with lithium to form Li<sub>3</sub>N, with certain transition metal complexes, and with hydrogen or oxygen in nitrogen-fixing bacteria.',
   '室温下常见的反应仅有与锂生成 Li<sub>3</sub>N、与某些过渡金属配合物反应，以及在固氮菌中与氢或氧反应。'),
  ('. In this case, nitrogen fixation is the process where organisms convert atmospheric nitrogen into biologically useful chemicals.',
   '的一种。此处固氮作用指生物体将大气氮转化为可利用的化学物质的过程。')
 ],
 'fs-idm122679488': [
  ('Atmospheric nitrogen consists of N<sub>2</sub> molecules, which are very unreactive due to the strong nitrogen-nitrogen triple bond.',
   '大气氮由 N<sub>2</sub> 分子构成，由于氮氮三键很强，极难发生反应。'),
  ('Figure 18.32', '图 18.32'), ('</a>.','</a>。'),
 ],
 'fs-idp52451792': [
  ('Liquid and solid NO both contain N<sub>2</sub>O<sub>2</sub> dimers, like that shown in ', '液态和固态 NO 均含有 N<sub>2</sub>O<sub>2</sub> 二聚体，如'),
  ('Figure 18.34', '图 18.34'), ('</a>. Most', '</a>。多数'),
 ],
 'fs-idp124712112': [
  ('Cooling a mixture of equal parts nitric oxide and nitrogen dioxide to −21 °C produces dinitrogen trioxide, a blue liquid consisting of N<sub>2</sub>O<sub>3</sub> molecules (shown in ',
   '将等份一氧化氮与二氧化氮的混合物冷却至 −21 °C，得到三氧化二氮——一种由 N<sub>2</sub>O<sub>3</sub> 分子组成的蓝色液体（见'),
  ('Figure 18.35', '图 18.35'), ('</a>). Dinitrogen trioxide exists only in the liquid and solid states. When heated, it reverts to a mixture of NO and NO<sub>2</sub>.',
   '）。三氧化二氮仅存在于液态和固态。受热时又分解为 NO 和 NO<sub>2</sub> 的混合物。'),
 ],
 'fs-idp23039360': [
  ('It is also responsible for the dimerization of NO<sub>2</sub>.', '该未成对电子也导致 NO<sub>2</sub> 发生二聚。'),
  ('At low pressures or at high temperatures, nitrogen dioxide has a deep brown color that is due to the presence of the NO<sub>2</sub> molecule.',
   '在低压或高温下，由于存在 NO<sub>2</sub> 分子，二氧化氮呈深棕色。'),
  ('At low temperatures, the color almost entirely disappears as dinitrogen tetraoxide, N<sub>2</sub>O<sub>4</sub>, forms.',
   '低温下生成四氧化二氮 N<sub>2</sub>O<sub>4</sub>，颜色几乎完全消失。'),
 ],
 'fs-idp120707200': [('Dinitrogen pentaoxide, N<sub>2</sub>O<sub>5</sub> (illustrated in ', '五氧化二氮 N<sub>2</sub>O<sub>5</sub>（示于'), ('Figure 18.38', '图 18.38'), ('</a>), is a white solid that is formed by the dehydration of nitric acid by phosphorus(V) oxide (tetraphosphorus decoxide):', '</a>）是白色固体，由五氧化二磷（十氧化四磷）使硝酸脱水制得：')],
 'fs-idp30681184': [('It is unstable above room temperature, decomposing to N<sub>2</sub>O<sub>4</sub> and O<sub>2</sub>.', '它在高于室温时不稳定，分解为 N<sub>2</sub>O<sub>4</sub> 和 O<sub>2</sub>。')],
 'fs-idp68612624': [
  ('Nitrogen(III) oxide, N<sub>2</sub>O<sub>3</sub>, is the anhydride of nitrous acid; HNO<sub>2</sub> forms when N<sub>2</sub>O<sub>3</sub> reacts with water.',
   '三氧化二氮 N<sub>2</sub>O<sub>3</sub> 是亚硝酸的酸酐；N<sub>2</sub>O<sub>3</sub> 与水反应生成 HNO<sub>2</sub>。'),
  ('There are no stable oxyacids containing nitrogen with an oxidation state of 4+; therefore, nitrogen(IV) oxide, NO<sub>2</sub>, disproportionates in one of two ways when it reacts with water.',
   '不存在氮呈 +4 氧化态的稳定含氧酸，因此二氧化氮 NO<sub>2</sub> 与水反应时按两种方式之一发生歧化。'),
  ('In cold water, a mixture of HNO<sub>2</sub> and HNO<sub>3</sub> forms.', '在冷水中生成 HNO<sub>2</sub> 与 HNO<sub>3</sub> 的混合物。'),
  ('At higher temperatures, HNO<sub>3</sub> and NO will form.', '在较高温度下则生成 HNO<sub>3</sub> 和 NO。'),
  ('Nitrogen(V) oxide, N<sub>2</sub>O<sub>5</sub>, is the anhydride of nitric acid; HNO<sub>3</sub> is produced when N<sub>2</sub>O<sub>5</sub> reacts with water:',
   '五氧化二氮 N<sub>2</sub>O<sub>5</sub> 是硝酸的酸酐；N<sub>2</sub>O<sub>5</sub> 与水反应生成 HNO<sub>3</sub>：'),
 ],
 'fs-idp245790208': [('N<sub>2</sub>O is a strong oxidizing agent that decomposes when heated to form nitrogen and oxygen.', 'N<sub>2</sub>O 是强氧化剂，受热分解为氮和氧。')],
})

R('18-8-occurrence-preparation-and-properties-of-phosphorus', {
 'fs-idp5816832': [
  ('The phosphorus distills out of the furnace and is condensed into a solid or burned to form P<sub>4</sub>O<sub>10</sub>. The preparation of many other phosphorus compounds begins with P<sub>4</sub>O<sub>10</sub>.',
   '磷从炉中蒸馏出来，冷凝为固体或燃烧生成 P<sub>4</sub>O<sub>10</sub>。许多其他磷化合物的制备都以 P<sub>4</sub>O<sub>10</sub> 为起点。'),
  ('Phosphorus exhibits oxidation numbers that are unusual for a group 15 element in compounds that contain phosphorus-phosphorus bonds; examples include diphosphorus tetrahydride, H<sub>2</sub>P-PH<sub>2</sub>, and tetraphosphorus trisulfide, P<sub>4</sub>S<sub>3</sub>, illustrated in ',
   '在含磷磷键的化合物中，磷表现出对第 15 族元素而言不寻常的氧化数，例如四氢化二磷 H<sub>2</sub>P-PH<sub>2</sub> 和三硫化四磷 P<sub>4</sub>S<sub>3</sub>（见'),
  ('Figure 18.39', '图 18.39'), ('</a>.', '</a>。'),
 ],
 'fs-idp85748768': [
  ('Phosphorus forms two common oxides, phosphorus(III) oxide (or tetraphosphorus hexaoxide), P<sub>4</sub>O<sub>6</sub>, and phosphorus(V) oxide (or tetraphosphorus decaoxide), P<sub>4</sub>O<sub>10</sub>, both shown in ',
   '磷形成两种常见氧化物：磷(III)氧化物（六氧化四磷）P<sub>4</sub>O<sub>6</sub> 与磷(V)氧化物（十氧化四磷）P<sub>4</sub>O<sub>10</sub>，均示于'),
  ('Figure 18.40', '图 18.40'), ('</a>. Phosphorus(III) oxide is a white crystalline solid with a garlic-like odor. Its vapor is very poisonous. It oxidizes slowly in air and inflames when heated to 70 °C, forming P<sub>4</sub>O<sub>10</sub>. Phosphorus(III) oxide dissolves slowly in cold water to form phosphorous acid, H<sub>3</sub>PO<sub>3</sub>.',
   '）。磷(III)氧化物是带蒜臭的白色晶体固体，其蒸气有剧毒。它在空气中缓慢氧化，加热至 70 °C 时着火生成 P<sub>4</sub>O<sub>10</sub>。磷(III)氧化物在冷水中缓慢溶解，生成亚磷酸 H<sub>3</sub>PO<sub>3</sub>。'),
 ],
 'fs-idm7162480': [
  ('Phosphorus(V) oxide, P<sub>4</sub>O<sub>10</sub>, is a white powder that is prepared by burning phosphorus in excess oxygen.',
   '磷(V)氧化物 P<sub>4</sub>O<sub>10</sub> 是白色粉末，由磷在过量氧气中燃烧制得。'),
  ('Dropping P<sub>4</sub>O<sub>10</sub> into water produces a hissing sound, heat, and orthophosphoric acid:',
   '将 P<sub>4</sub>O<sub>10</sub> 投入水中会发出嘶嘶声并放热，生成正磷酸：'),
 ],
 'fs-idp70568512': [('Phosphorus will react directly with the halogens, forming trihalides, PX<sub>3</sub>, and pentahalides, PX<sub>5</sub>.',
   '磷可直接与卤素反应，生成三卤化磷 PX<sub>3</sub> 和五卤化磷 PX<sub>5</sub>。')],
 'fs-idp182518880': [('The chlorides PCl<sub>3</sub> and PCl<sub>5</sub>, both shown in ', '氯化物 PCl<sub>3</sub> 和 PCl<sub>5</sub>（均示于'), ('Figure 18.41', '图 18.41'), ('</a>, are the most important halides of phosphorus.', '</a>）是磷最重要的卤化物。')],
 'fs-idp21181152': [('Like most other nonmetal halides, both phosphorus chlorides react with an excess of water and yield hydrogen chloride and an oxyacid: PCl<sub>3</sub> yields phosphorous acid H<sub>3</sub>PO<sub>3</sub> and PCl<sub>5</sub> yields phosphoric acid, H<sub>3</sub>PO<sub>4</sub>.',
   '与多数其他非金属卤化物一样，两种氯化磷均与过量水反应生成氯化氢和含氧酸：PCl<sub>3</sub> 生成亚磷酸 H<sub>3</sub>PO<sub>3</sub>，PCl<sub>5</sub> 生成磷酸 H<sub>3</sub>PO<sub>4</sub>。')],
})

R('18-10-occurrence-preparation-and-properties-of-sulfur', {
 'fs-idm222212272': [('Figure 18.58', '图 18.58'), ('</a>. Sulfur is a constituent of many proteins and is essential for life.',
   '</a>。硫是许多蛋白质的组成元素，为生命所必需。')],
 'fs-idm200790848': [('The stable form at room temperature contains eight-membered rings, and so the true formula is S<sub>8</sub>.',
   '室温下稳定的形态含有八元环，因此真实分子式为 S<sub>8</sub>。')],
})

R('18-12-occurrence-preparation-and-properties-of-the-noble-gases', {
 'fs-idm17485520': [('Krypton forms a difluoride, KrF<sub>2</sub>, which is thermally unstable at room temperature.',
   '氪可形成二氟化物 KrF<sub>2</sub>，该物质在室温下热不稳定。')],
 'fs-idm82366128': [
  ('Xenon difluoride, XeF<sub>2</sub>, forms after heating an excess of xenon gas with fluorine gas and then cooling.',
   '将过量氙气与氟气加热后冷却，即生成二氟化氙 XeF<sub>2</sub>。'),
  ('Xenon tetrafluoride, XeF<sub>4</sub>, and xenon hexafluoride, XeF<sub>6</sub>, are prepared in an analogous manner, with a stoichiometric amount of fluorine and an excess of fluorine, respectively.',
   '四氟化氙 XeF<sub>4</sub> 和六氟化氙 XeF<sub>6</sub> 以类似方法制备，分别使用化学计量量的氟和过量氟。'),
 ],
 'fs-idp93560064': [('When XeF<sub>6</sub> reacts with water, a solution of XeO<sub>3</sub> results and the xenon remains in the 6+-oxidation state:',
   'XeF<sub>6</sub> 与水反应生成 XeO<sub>3</sub> 溶液，氙仍保持 +6 氧化态：')],
 'fs-idm5757248': [
  ('Dry, solid xenon trioxide, XeO<sub>3</sub>, is extremely explosive—it will spontaneously detonate. Both XeF<sub>6</sub> and XeO<sub>3</sub> disproportionate in basic solution, producing xenon, oxygen, and salts of the perxenate ion, ',
   '干燥的固态三氧化氙 XeO<sub>3</sub> 极易爆炸，会自发引爆。XeF<sub>6</sub> 和 XeO<sub>3</sub> 在碱性溶液中均发生歧化，生成氙、氧和高氙酸根离子 '),
 ],
 'fs-idm96517872': [('Radon apparently forms RnF<sub>2</sub>—evidence of this compound comes from radiochemical tracer techniques.',
   '氡显然能形成 RnF<sub>2</sub>——该化合物的证据来自放射化学示踪技术。')],
})

# 19-introduction 章节提纲
slug='19-introduction'
d=load_page(slug); en={b['id']:b['en'] for b in d['blocks']}
zh=dict(json.load(open(f'data/translations/chemistry-2e/{slug}.json'))['blocks'])
s=en['blk-00003']
for a,b in [
 ('Occurrence, Preparation, and Properties of Transition Metals and Their Compounds', '过渡金属及其化合物的存在、制备与性质'),
 ('Coordination Chemistry of Transition Metals', '过渡金属的配位化学'),
 ('Spectroscopic and Magnetic Properties of Coordination Compounds', '配位化合物的光谱与磁性质'),
 ('aria-label="Go to Section ', 'aria-label="转到 '),
]:
    s=s.replace(a,b)
zh['blk-00003']=s
save(slug,'引言',zh)
print('19-introduction done')
