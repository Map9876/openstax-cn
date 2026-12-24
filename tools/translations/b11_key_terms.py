import sys
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
import re

slug = '11-key-terms'
d = load_page(slug)
# term -> (Chinese term, Chinese definition)
TERMS = {
 'alloy': ('合金', '一种金属元素与一种或多种其他元素组成的固态混合物'),
 'amphiphilic': ('两亲性', '同时具有疏水（非极性）部分和亲水（极性）部分的分子'),
 'boiling point elevation': ('沸点升高', '加入溶质使液体沸点升高的现象'),
 'boiling point elevation constant': ('沸点升高常数', '将沸点升高与溶质质量摩尔浓度相关联的方程中的比例常数；也称沸点升高系数（ebullioscopic constant）'),
 'colligative property': ('依数性', '只取决于溶质粒子浓度的溶液性质'),
 'colloid': ('胶体', '又称胶体分散系；相对较大的固体或液体粒子均匀分散在气体、液体或固体中形成的混合物'),
 'crenation': ('皱缩', '生物细胞因渗透失水而萎缩的过程'),
 'dispersed phase': ('分散相', '胶体中以相对较大的固体或液体粒子形式存在的物质'),
 'dispersion medium': ('分散介质', '胶体粒子分散于其中的固体、液体或气体'),
 'dissociation': ('解离', '离子化合物溶解时伴随的物理过程，化合物中构成它的离子彼此分离'),
 'electrolyte': ('电解质', '溶于水时产生离子的物质'),
 'emulsifying agent': ('乳化剂', '用来稳定某些乳浊液粒子的两亲性物质'),
 'emulsion': ('乳浊液', '由不互溶液体形成的胶体'),
 'freezing point depression': ('凝固点降低', '加入溶质使液体凝固点降低的现象'),
 'freezing point depression constant': ('凝固点降低常数', '又称凝固点降低系数（cryoscopic constant）；将凝固点降低与溶质质量摩尔浓度相关联的方程中的比例常数'),
 'gel': ('凝胶', '液相分散于固相中形成的胶体分散系'),
 'hemolysis': ('溶血', '红细胞因渗透作用吸收过量水分而破裂'),
 'Henry’s law': ('亨利定律', '溶液中溶解气体的浓度与液面上方该气体分压之间的正比关系'),
 'hypertonic': ('高渗的', '渗透压较高的'),
 'hypotonic': ('低渗的', '渗透压较低的'),
 'ideal solution': ('理想溶液', '形成时无能量变化的溶液'),
 'immiscible': ('不互溶的', '相互溶解度极小；通常指液体物质'),
 'ion pair': ('离子对', '由中等静电吸引力结合在一起的溶剂化阴离子/阳离子对'),
 'ion-dipole attraction': ('离子-偶极吸引', '离子与极性分子之间的静电吸引'),
 'isotonic': ('等渗的', '渗透压相等的'),
 'miscible': ('互溶的', '能以任意比例相互溶解；通常指液体物质'),
 'molality (m)': ('质量摩尔浓度', '定义为溶质物质的量与溶剂质量（千克）之比的浓度单位'),
 'nonelectrolyte': ('非电解质', '溶于水时不产生离子的物质'),
 'osmosis': ('渗透', '溶剂分子通过半透膜的扩散'),
 'osmotic pressure (Π)': ('渗透压', '阻止溶剂分子通过半透膜发生整体净转移所需施加的相反压力'),
 'partially miscible': ('部分互溶的', '相互溶解度中等；通常指液体物质'),
 'Raoult’s law': ('拉乌尔定律', '溶液蒸气压与各组分蒸气压及其浓度之间的关系'),
 'saturated': ('饱和的', '浓度等于溶解度；在给定条件下含有可能达到的最大溶质浓度'),
 'semipermeable membrane': ('半透膜', '选择性允许某些离子或分子通过的模型膜'),
 'solubility': ('溶解度', '溶质可溶于水或任何溶剂的程度'),
 'solvation': ('溶剂化', '溶质与溶剂间的分子间吸引力形成新相互作用时放热的process——溶质粒子被溶剂分子包围的过程'),
 'spontaneous process': ('自发过程', '无需外界输入能量即可发生的物理或化学变化'),
 'strong electrolyte': ('强电解质', '溶于水时完全解离或电离的物质'),
 'supersaturated': ('过饱和的', '浓度超过溶解度；处于非平衡状态'),
 'suspension': ('悬浊液', '较大的组分粒子暂时分散但静置后会沉降的非均相混合物'),
 'Tyndall effect': ('丁达尔效应', '胶体分散系对可见光的散射'),
 'unsaturated': ('不饱和的', '浓度低于溶解度'),
 'van’t Hoff factor (i)': ('范特霍夫因子', '溶液中粒子物质的量与溶解的化学式单位物质的量之比'),
 'weak electrolyte': ('弱电解质', '溶于水时仅部分电离的物质'),
}
zh = {'title-11-key-terms': '<h2 data-type="document-title"><span class="os-number">11</span> <span class="os-text">关键术语</span></h2>',
      'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">关键术语</span></h2>'}
for b in d['blocks']:
    if b['tag'] != 'dl': continue
    m = re.search(r'<dt>(.*?)</dt>', b['en'], re.S)
    dd = re.search(r'<dd[^>]*>(.*?)</dd>', b['en'], re.S)
    term = re.sub('<[^>]+>', '', m.group(1)).strip()
    key = term
    if key not in TERMS:
        key = re.sub(r'\s*\(.*?\)$', '', term)
    assert key in TERMS, term
    tzh, dzh = TERMS[key]
    dd_id = re.search(r'id="([^"]+)"', dd.group(0)).group(1)
    zh[b['id']] = f'<dl id="{b["id"]}">\n<dt>{tzh}</dt>\n<dd id="{dd_id}">{dzh}</dd></dl>' 
# fix solvation definition wording
for k,v in list(zh.items()):
    if 'process——' in v:
        zh[k] = v.replace('溶质与溶剂间的分子间吸引力形成新相互作用时放热的process——溶质粒子被溶剂分子包围的过程',
                          '溶质与溶剂间形成分子间吸引力的放热过程，溶质粒子被溶剂分子包围')
save(slug, '关键术语', zh)
