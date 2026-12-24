# -*- coding: utf-8 -*-
import json, re, sys
sys.path.insert(0,'tools/translations')
from helpers import save, load_page

slug='18-key-terms'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
TERMS={
 'acid anhydride': ('酸酐', '与水反应生成酸或酸性溶液的化合物'),
 'alkaline earth metal': ('碱土金属', '元素周期表第 2 族的金属（铍、镁、钙、锶、钡、镭）；均为活泼的二价金属，形成碱性氧化物'),
 'allotropes': ('同素异形体', '同一元素在相同物理状态下具有不同化学结构的两种或多种形式'),
 'amorphous': ('无定形的', '如玻璃一类三维结构没有规则重复组分的固态物质；是固体但不是晶体'),
 'base anhydride': ('碱酐', '对酸表现为碱的金属氧化物'),
 'bicarbonate anion': ('碳酸氢根离子', '碳酸氢根离子 '),
 'bismuth': ('铋', '第 15 族中最重的元素；反应性低于其他代表性金属的金属'),
 'borate': ('硼酸盐', '含硼氧键的化合物，其化学结构中通常包含硼氧簇或链'),
 'carbonate': ('碳酸盐', '含碳酸根阴离子 '),
 'chemical reduction': ('化学还原法', '使用还原剂制备代表性金属的方法'),
 'chlor-alkali process': ('氯碱法', '同时合成氯气与氢氧化钠的电解过程'),
 'disproportionation reaction': ('歧化反应', '单一反应物同时被还原和被氧化的化学反应；该物质既是还原剂又是氧化剂'),
 'Downs cell': ('唐斯电解槽', '用于由熔融氯化钠工业制备金属钠（及氯气）的电化学槽'),
 'Frasch process': ('弗拉施法', '从巨大地下矿藏中开采游离硫的重要方法'),
 'Haber process': ('哈伯法', '由氮和氢生产氨的主要工业过程；使用铁催化剂并提高温度与压力'),
 'halide': ('卤化物', '含第 17 族元素呈 −1 氧化态阴离子的化合物（氟离子 F<sup>−</sup>、氯离子 Cl<sup>−</sup>、溴离子 Br<sup>−</sup>、碘离子 I<sup>−</sup>）'),
 'Hall–Héroult cell': ('霍尔-埃鲁电解槽', '用于从熔融冰晶石中的氧化铝溶液分离纯铝的电解装置'),
 'hydrogen carbonate': ('碳酸氢盐', '碳酸 H<sub>2</sub>CO<sub>3</sub> 的盐（含阴离子 '),
 'hydrogen halide': ('卤化氢', '氢与卤素形成的二元化合物：HF、HCl、HBr 和 HI'),
 'hydrogen sulfate': ('硫酸氢根', '硫酸氢根离子'),
 'hydrogen sulfite': ('亚硫酸氢根', '亚硫酸氢根离子'),
 'hydrogenation': ('氢化', '加成氢气（H<sub>2</sub>）以还原化合物'),
 'hydroxide': ('氢氧化物', '金属与氢氧根离子 OH<sup>−</sup> 或羟基 −OH 形成的化合物'),
 'interhalogen': ('卤素互化物', '由两种或多种不同卤素形成的化合物'),
 'metal (representative)': ('代表性金属', '第 1、2、12、13、14、15、16 族的金属元素原子，通过失去外层 <em data-effect="italics">s</em> 或 <em data-effect="italics">p</em> 轨道电子形成离子化合物'),
 'metalloid': ('类金属', '性质介于金属与非金属之间的元素；通常是半导体'),
 'nitrate': ('硝酸根', '硝酸根离子；硝酸的盐'),
 'nitrogen fixation': ('固氮作用', '由分子氮生成含氮化合物的过程'),
 'Ostwald process': ('奥斯特瓦尔德法', '将氨转化为硝酸的工业过程'),
 'oxide': ('氧化物', '氧与另一种元素或原子团形成的二元化合物，通常含 O<sup>2−</sup> 离子或 –O–、=O 基团'),
 'ozone': ('臭氧', '氧的同素异形体；O<sub>3</sub>'),
 'passivation': ('钝化', '金属表面覆盖具保护性的不活泼氧化物或其他化合物膜，构成化学反应的屏障；物理或化学去除该钝化膜后，金属即表现其预期化学活性'),
 'peroxide': ('过氧化物', '含两个相连氧原子的分子，或含过氧阴离子 '),
 'photosynthesis': ('光合作用', '光能促使水与二氧化碳反应生成碳水化合物和氧气的过程；使光合生物得以储存能量'),
 'Pidgeon process': ('皮江法', '通过氧化镁与硅的热反应生产镁的化学还原法'),
 'polymorph': ('多晶型', '晶体结构的变化，使所得化合物具有不同的物理性质'),
 'representative element': ('代表性元素', '<em data-effect="italics">s</em> 和 <em data-effect="italics">p</em> 轨道正在填充的元素'),
 'representative metal': ('代表性金属', '代表性元素中的金属'),
 'silicate': ('硅酸盐', '含硅氧键的化合物，视其他成键元素而定，硅酸根四面体可连接成环、层或三维网络'),
 'sulfate': ('硫酸根', '硫酸根离子'),
 'sulfite': ('亚硫酸根', '亚硫酸根离子'),
 'superoxide': ('超氧化物', '含超氧阴离子 '),
}
zh={
 'title-18-key-terms':'<h2 data-type="document-title"><span class="os-number">18</span> <span class="os-text">关键术语</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键术语</span></h2>',
}
for b in d['blocks']:
    if b['tag'] != 'dl': continue
    m=re.search(r'(<dl\b[^>]*>\s*<dt>)([\s\S]*?)(</dt>\s*<dd\b[^>]*>)([\s\S]*?)(</dd></dl>)', b['en'])
    assert m, b['id']
    term, defen = m.group(2), m.group(4)
    assert term in TERMS, term
    dt, dd = TERMS[term]
    # 保留原定义中的 MathML 公式
    dd = dd.replace(' ', ' ')
    zh[b['id']] = m.group(1)+dt+m.group(3)+dd+m.group(5)
# 直接构造含 MathML 的条目定义（保留原公式）
def math_of(en):
    ms=re.findall(r'<math[\s\S]*?</math>', en)
    assert ms
    return ms[0]

for bid, prefix, suffix in [
 ('fs-idm122363760', '碳酸氢根阴离子 ', ''),
 ('fs-idm4412224', '含碳酸根阴离子 ', '，常由二氧化碳与碱反应生成'),
 ('fs-idm108042736', '碳酸 H<sub>2</sub>CO<sub>3</sub> 的盐（含阴离子 ', '，其中一个氢原子已被取代）；酸式碳酸盐；亦称碳酸氢根离子'),
 ('fs-idm172459680', '', ' 离子'),
 ('fs-idm9967920', '', ' 离子'),
 ('fs-idp53118608', '', ' 离子；硝酸的盐'),
 ('fs-idp16504016', '含两个相连氧原子的分子，或含过氧阴离子 ', ''),
 ('fs-idp28656816', '', ' 离子'),
 ('fs-idm7360848', '', ' 离子'),
 ('fs-idp57744816', '含超氧阴离子 ', ' 的氧化物'),
]:
    m=re.search(r'(<dl\b[^>]*>\s*<dt>)([\s\S]*?)(</dt>\s*<dd\b[^>]*>)([\s\S]*?)(</dd></dl>)', by[bid])
    zh[bid]=m.group(1)+re.sub(r'<dt>.*?</dt>', '<dt>'+TERMS[re.sub(r'<[^>]+>','',m.group(2))][0]+'</dt>', m.group(1)+m.group(2)+m.group(3))[len(m.group(1)):len(m.group(1))+len(m.group(2))]+m.group(3)+prefix+math_of(m.group(4))+suffix+m.group(5)
# 简化：上述正则切分较绕，直接按原块替换 dt/dd 文本
for bid, prefix, suffix in [
 ('fs-idm122363760', '碳酸氢根阴离子 ', ''),
 ('fs-idm4412224', '含碳酸根阴离子 ', '，常由二氧化碳与碱反应生成'),
 ('fs-idm108042736', '碳酸 H<sub>2</sub>CO<sub>3</sub> 的盐（含阴离子 ', '，其中一个氢原子已被取代）；酸式碳酸盐；亦称碳酸氢根离子'),
 ('fs-idm172459680', '', ' 离子'),
 ('fs-idm9967920', '', ' 离子'),
 ('fs-idp53118608', '', ' 离子；硝酸的盐'),
 ('fs-idp16504016', '含两个相连氧原子的分子，或含过氧阴离子 ', ''),
 ('fs-idp28656816', '', ' 离子'),
 ('fs-idm7360848', '', ' 离子'),
 ('fs-idp57744816', '含超氧阴离子 ', ' 的氧化物'),
]:
    en=by[bid]
    m=re.search(r'(<dt>)([\s\S]*?)(</dt>\s*<dd\b[^>]*>)([\s\S]*?)(</dd></dl>)', en)
    dt_zh=TERMS[m.group(2)][0]
    zh[bid]=m.group(1)+dt_zh+m.group(3)+prefix+math_of(m.group(4))+suffix+m.group(5)

for bid, v in zh.items():
    if bid.startswith(('title','blk')): continue
    assert not re.search(r'[A-Za-z]{4,}', re.sub(r'<[^>]+>',' ',v)), (bid, re.sub(r'<[^>]+>',' ',v)[:200])
ids=[b['id'] for b in d['blocks']]
assert set(ids)==set(zh), (set(ids)-set(zh), set(zh)-set(ids))
save(slug,'关键术语',zh)
