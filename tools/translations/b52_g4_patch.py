# -*- coding: utf-8 -*-
"""对 18.9 中文块做逐句英文替换（纯中文内直接 replace，不经过 tr 的文本节点过滤）。"""
import json, re, sys
sys.path.insert(0,'tools/translations')
from helpers import save, load_page

slug='18-9-occurrence-preparation-and-compounds-of-oxygen'
zh=dict(json.load(open(f'data/translations/chemistry-2e/{slug}.json'))['blocks'])
def rep(bid, pairs):
    s=zh[bid]
    for a,b in pairs:
        assert a in s, (bid,a[:80],s[:120])
        s=s.replace(a,b)
    zh[bid]=s

rep('fs-idm4087072', [
 ('</span>. The products of 光合作用 may vary, but, in general, the process converts carbon dioxide and water into glucose (a sugar) and oxygen using the energy of light:',
  '</span>的过程不断补充大气中的氧。光合作用的产物可能有所不同，但总体上该过程利用光能将二氧化碳和水转化为葡萄糖（一种糖）与氧气：'),
])
rep('fs-idm13883760', [
 ('), an allotrope of oxygen possessing a distinctive odor, forms. The formation of 臭氧 from oxygen is an endothermic reaction, in which the energy comes from an electrical discharge, heat, or ultraviolet light:',
  '），这是具有特殊气味的氧的同素异形体。氧生成臭氧是吸热反应，能量来自放电、热或紫外光：'),
])
rep('fs-idp94807728', [
 (', containing oxide ions, O<sup>2−</sup>; (2) ', '，含氧离子 O<sup>2−</sup>；(2) '),
 ('per氧化物', '过氧化物'),
 ('hydr氧化物', '氢氧化物'),
 (', containing ', '，含'),
 ('ions, ', '离子 '),
 (' All representative metals form ', ' 所有代表性金属都形成'),
 ('。 Some of the metals of group 2 also form ', '。第 2 族部分金属还形成'),
 (' and the metals of group 1 also form ', '，第 1 族金属还形成'),
 (' and ', ' 与 '),
 ('.', '。'),
])
rep('fs-idp88647200', [
 ('Ionic oxides all contain the oxide ion, a very powerful hydrogen ion acceptor.', '离子型氧化物均含氧离子，它是极强的氢离子接受体。'),
 ('Some equations for these reactions are:', '部分反应方程式如下：'),
])
rep('fs-idp47264016', [
 (' (by reduction of H<sup>+</sup>) in more than small amounts.', '（由 H<sup>+</sup> 还原而来）。'),
 ('Instead, the reduction of nitrogen occurs.', '发生还原的是氮而非氢离子。'),
 ('The products formed depend on the concentration of the acid, the activity of the metal, and the temperature.', '产物取决于酸的浓度、金属的活泼性和温度。'),
 ('Normally, a mixture of nitrates, nitrogen oxides, and various reduction products form.', '通常生成硝酸盐、氮氧化物和各种还原产物的混合物。'),
 ('Less active metals such as copper, silver, and lead reduce concentrated nitric acid primarily to nitrogen dioxide.', '铜、银、铅等较不活泼金属主要将浓硝酸还原为二氧化氮。'),
 ('The reaction of dilute nitric acid with copper produces NO.', '稀硝酸与铜反应生成 NO。'),
 ('In each case, the nitrate salts of the metals crystallize upon evaporation of the resultant solutions.', '各种情况下，蒸发所得溶液即可析出相应金属的硝酸盐。'),
])
rep('fs-idp20480', [
 ('Among the important sulfates are ', '重要硫酸盐包括 '),
 (' and Epsom salts, ', ' 和泻盐 '), ('7H<sub>2</sub>O. Because the ', '7H<sub>2</sub>O。由于 '),
 (' 离子呈酸性，硫酸氢盐（如 NaHSO', ' 离子呈酸性，硫酸氢盐（如 NaHSO'),
 ('NaHSO<sub>4</sub>,）', 'NaHSO<sub>4</sub>）'),
])
rep('fs-idm4279232', [
 ('Sulfur dioxide dissolves in water to form a solution of sulfurous acid, as expected for the oxide of a nonmetal',
  '二氧化硫溶于水形成亚硫酸溶液，这符合非金属氧化物的特征'),
 ('Heating a solution of sulfurous acid expels the sulfur dioxide', '加热亚硫酸溶液会驱出二氧化硫'),
 ('Like other diprotic acids, sulfurous acid ionizes in two steps: The hydrogen sulfite ion, ', '与其他二元酸一样，亚硫酸分两步电离：生成亚硫酸氢根 '),
 (' and the sulfite ion, ', ' 与亚硫酸根 '),
 (' form', '。'),
 ('Sulfurous acid is a moderately strong acid', '亚硫酸是中等强度酸'),
 ('Ionization is about 25% in the first stage, but it is much less in the second (', '第一步电离约 25%，第二步小得多（'),
 (')', '）。'),
 ('1。2', '1.2'), ('6。2', '6.2'),
])
save(slug,'氧的存在、制备与化合物',zh)
ignore={'Flickr','Wikimedia','Midnightcomm','osseous','Clorox','Freons','CFCs','pH','NaOH','NaCl','NaHSO','CaCO','HClO','HBrO','HOCl','HOBr','NaNO','MgSO','HNO','KClO','NaOCl','Mark','limelight','Epsom','Commons'}
bad=[]
for k,v in zh.items():
    txt=re.sub(r'<[^>]+>',' ',v)
    w=[x for x in re.findall(r'[A-Za-z]{4,}',txt) if x not in ignore]
    if w: bad.append((k,w[:12]))
print('remaining:',len(bad))
for k,w in bad: print(' ',k,w)
