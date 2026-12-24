import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page

# --- 14-key-terms ---
slug='14-key-terms'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
TERMS = {
 'fs-idm26650176':('酸解离','指质子从酸转移至水、生成水合氢离子和该酸的共轭碱的反应'),
 'fs-idp86058640':('酸解离常数（<em data-effect="italics">K</em><sub>a</sub>）','酸解离反应的平衡常数'),
 'fs-idp67176144':('酸碱指示剂','其共轭形体使溶液呈现不同颜色的弱酸或弱碱；用于目视判断溶液 pH'),
 'fs-idm64563696':('酸性','[H<sub>3</sub>O<sup>+</sup>] &gt; [OH<sup>−</sup>] 的溶液'),
 'fs-idp140545888':('两性质子物质','在布伦斯特-劳里酸碱反应中可以给出质子，也可以接受质子的物质'),
 'fs-idp12571968':('两性物质','既能作为酸又能作为碱的物质'),
 'fs-idp12573120':('自偶电离','相同物质之间反应生成离子产物的反应；对水而言，该反应涉及质子转移，生成水合氢离子和氢氧根离子'),
 'fs-idp46883520':('碱解离','指质子从水转移至碱、生成氢氧根离子和该碱的共轭酸的反应'),
 'fs-idp86060672':('碱解离常数（<em data-effect="italics">K</em><sub>b</sub>）','碱解离反应的平衡常数'),
 'fs-idm111671584':('碱性','[H<sub>3</sub>O<sup>+</sup>] &lt; [OH<sup>−</sup>] 的溶液'),
 'fs-idp43874496':('布伦斯特-劳里酸','质子给予体'),
 'fs-idp89677040':('布伦斯特-劳里碱','质子接受体'),
 'fs-idp88495904':('缓冲溶液','含可观量弱酸-弱碱对的混合物；加入少量酸或碱时其 pH 能抵抗变化'),
 'fs-idp88494848':('缓冲容量','向一定体积缓冲溶液中加入酸或碱，使其 pH 发生显著变化（通常改变一个 pH 单位）之前所能加入的量'),
 'fs-idp67177296':('变色范围','可观察到指示剂颜色变化的 pH 区间'),
 'fs-idp41345504':('共轭酸','碱得到一个质子后形成的物质'),
 'fs-idp41346656':('共轭碱','酸失去一个质子后形成的物质'),
 'fs-idp88439392':('二元酸','每个分子含两个可电离氢原子的酸'),
 'fs-idm124847888':('二元碱','能接受两个质子的碱'),
 'fs-idm71412016':('亨德森-哈塞尔巴尔赫方程','酸解离常数表达式的对数形式，便于计算缓冲溶液的 pH'),
 'fs-idp9778624':('水的离子积常数（<em data-effect="italics">K</em><sub>w</sub>）','水的自偶电离的平衡常数'),
 'fs-idm94080720':('拉平效应','溶质在给定溶剂中的酸碱强度受限于该溶剂特征酸、碱物种（在水中分别为水合氢离子和氢氧根离子）的现象'),
 'fs-idp98784944':('一元酸','每个分子含一个可电离氢原子的酸'),
 'fs-idp143891408':('中性','描述 [H<sub>3</sub>O<sup>+</sup>] = [OH<sup>−</sup>] 的溶液'),
 'fs-idm94074528':('含氧酸','具有酸性的三元化合物，其分子含有一个与一个或多个 O 原子键合的中心非金属原子，其中至少一个 O 原子与可电离的 H 原子键合'),
 'fs-idm94073376':('电离百分数','已电离酸的浓度与酸的初始浓度之比，以百分数表示'),
 'fs-idm103907536':('pH','溶液中水合氢离子浓度的对数度量'),
 'fs-idp46966768':('pOH','溶液中氢氧根离子浓度的对数度量'),
 'fs-idm63142976':('分步电离','多元酸通过依次失去质子而电离的过程'),
 'fs-idp67179744':('滴定曲线','样品的某项性质（如 pH）随加入滴定剂体积变化的曲线图'),
 'fs-idm25629392':('三元酸','每个分子含三个可电离氢原子的酸'),
}
zh={}
for b in d['blocks']:
    en=b['en']
    m=re.search(r'(<dl\b[^>]*>\s*<dt>)([\s\S]*?)(</dt>\s*<dd\b[^>]*>)([\s\S]*?)(</dd></dl>)',en)
    if m:
        dt_zh,dd_zh=TERMS[b['id']]
        zh[b['id']]=m.group(1)+dt_zh+m.group(3)+dd_zh+m.group(5)
zh['title-14-key-terms']='<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">关键术语</span></h2>'
zh['blk-00001']='<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键术语</span></h2>'
save(slug,'关键术语',zh)

# --- 14-key-equations ---
slug='14-key-equations'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M = lambda bid, i: re.findall(r'<math[\s\S]*?</math>', by[bid]['en'])[i]
zh={
 'title-14-key-equations':'<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">关键方程</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键方程</span></h2>',
 'blk-00003':'<table data-id="key-equations-table" class="unnumbered unstyled" data-summary="key equations table" data-label="" role="presentation"><tbody>\n<tr><td><em data-effect="italics">K</em><sub>w</sub> = [H<sub>3</sub>O<sup>+</sup>][OH<sup>−</sup>] = 1.0 '+M('blk-00003',0)+' 10<sup>−14</sup>（25 °C 时）</td>\n</tr>\n</tbody></table>',
 'blk-00005':'<table data-id="key-equations-table0" class="unnumbered unstyled" data-summary="key equations table" data-label="" role="presentation"><tbody>\n<tr><td>'+M('blk-00005',0)+'</td>\n</tr>\n<tr><td>pOH = −log[OH<sup>−</sup>]</td>\n</tr>\n<tr><td>[H<sub>3</sub>O<sup>+</sup>] = 10<sup>−pH</sup></td>\n</tr>\n<tr><td>[OH<sup>−</sup>] = 10<sup>−pOH</sup></td>\n</tr>\n<tr><td>pH + pOH = p<em data-effect="italics">K</em><sub>w</sub> = 14.00（25 °C 时）</td></tr>\n</tbody></table>',
 'blk-00007':None, 'blk-00009':None,
}
ms7=re.findall(r'<math[\s\S]*?</math>',by['blk-00007']['en'])
z7='<table data-id="key-equations-table1" class="unnumbered unstyled" data-summary="key equations table" data-label="" role="presentation"><tbody>\n'
z7+='<tr><td>'+ms7[0]+'</td>\n</tr>\n'
z7+='<tr><td>'+ms7[1]+'</td>\n</tr>\n'
z7+='<tr><td><em data-effect="italics">K</em><sub>a</sub> '+ms7[2]+' <em data-effect="italics">K</em><sub>b</sub> = 1.0 '+ms7[3]+' 10<sup>−14</sup> = <em data-effect="italics">K</em><sub>w</sub></td>\n</tr>\n'
z7+='<tr><td>'+ms7[4].replace('<mtext>Percent ionization</mtext>','<mtext>电离百分数</mtext>')+'</td>\n</tr>\n</tbody></table>'
zh['blk-00007']=z7
ms9=re.findall(r'<math[\s\S]*?</math>',by['blk-00009']['en'])
zh['blk-00009']='<table data-id="key-equations-table2" class="unnumbered unstyled" data-summary="key equations table" data-label="" role="presentation"><tbody>\n<tr><td>p<em data-effect="italics">K</em><sub>a</sub> = −log <em data-effect="italics">K</em><sub>a</sub></td>\n</tr>\n<tr><td>p<em data-effect="italics">K</em><sub>b</sub> = −log <em data-effect="italics">K</em><sub>b</sub></td>\n</tr>\n<tr><td>'+ms9[0]+'</td>\n</tr>\n</tbody></table>'
save(slug,'关键方程',zh)
