# -*- coding: utf-8 -*-
from b088_core import load, save, nodes, fig, p

slug = '37-4-regulation-of-hormone-production'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {
 'title-37-4-regulation-of-hormone-production': '<h2 data-type="document-title"><span class="os-number">37</span> <span class="os-text">37.4 激素产生的调节</span></h2>',
 'abstract-1': '<p>读完本节后，你将能够完成以下目标：</p>',
 'abstract-2': '<ul><li>解释激素产生如何受到调节</li><li>讨论控制体内激素水平的不同刺激</li></ul>',
 'page_9d3b9c3b-c37c-459c-8a5a-e95bb13ab02d_titlecreatedbycookbook':
   '<h2 data-type="document-title" id="page_9d3b9c3b-c37c-459c-8a5a-e95bb13ab02d_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">37.4</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">激素产生的调节</span></h2>',
 'para-00001': '<p id="para-00001">读完本节后，你将能够完成以下目标：</p>',
 'list-00001': '<ul id="list-00001">\n<li>解释激素产生如何受到调节</li>\n<li>讨论控制体内激素水平的不同刺激</li></ul>',
 'fs-idm63107616': nodes(B['fs-idm63107616'], [
   '激素的产生与释放主要受负反馈控制。在负反馈系统中，刺激引发某种物质的释放；一旦该物质达到一定水平，便发出信号停止进一步释放，从而将血液中激素浓度维持在较窄范围内。例如，腺垂体向甲状腺发出信号使其释放甲状腺激素；血中这些激素水平升高后，便会向 下丘脑和腺垂体反馈，抑制其继续向甲状腺发出信号，如', '图 37.14', ' 所示。内分泌腺受刺激合成并释放激素的机制有三种：体液性刺激、激素性刺激和神经性刺激。',
 ]).replace('aria-label="View Figure 37.14"', 'aria-label="查看图 37.14"'),
 'fig-ch37_04_01': fig(B['fig-ch37_04_01'],
   '腺垂体刺激甲状腺释放甲状腺激素 T<sub>3</sub> 和 T<sub>4</sub>。血中这些激素水平升高后反馈至下丘脑和腺垂体，抑制其继续向甲状腺发出信号。（来源：Mikael Häggström 作品的修改版）',
   '下丘脑分泌促甲状腺激素释放激素，使腺垂体分泌促甲状腺激素（TSH）。TSH 使甲状腺分泌甲状腺激素 T3 和 T4，从而提高代谢、促进生长发育。在负反馈环路中，T3 和 T4 抑制下丘脑和垂体的激素分泌，终止信号。'),
 'fs-idm203603168': '<p id="fs-idm203603168">甲状腺功能亢进是指甲状腺活动过度；甲状腺功能减退是指甲状腺活动不足。以下两位患者最可能患哪种疾病？</p>',
 'fs-idm245544800': '<p id="fs-idm245544800">患者 A 的症状包括体重增加、畏寒、心率偏低和疲劳。</p>',
 'fs-idm11446432': '<p id="fs-idm11446432">患者 B 的症状包括体重减轻、大量出汗、心率加快和入睡困难。</p>',
 'blk-00001': '<h3 data-type="title">体液性刺激</h3>',
 'blk-00003': '<h3 data-type="title">激素性刺激</h3>',
 'blk-00005': '<h3 data-type="title">神经性刺激</h3>',
}
save(slug, '37.4 激素产生的调节', z)
