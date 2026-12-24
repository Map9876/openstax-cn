import sys, re
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig
slug='12-introduction'
d=load_page(slug)
by={b['id']:b for b in d['blocks']}
zh={
 'title-12-introduction':'<h2 data-type="document-title"><span class="os-number">12</span> <span class="os-text">引言</span></h2>',
 'abstract-1':'<ul><li>化学反应速率</li><li>影响反应速率的因素</li><li>速率方程</li><li>积分速率方程</li><li>碰撞理论</li><li>反应机理</li><li>催化作用</li></ul>',
 'CNX_Chem_12_00_Ectotherm': localize_fig(by['CNX_Chem_12_00_Ectotherm']['en'],
     caption_zh='一只鬣蜥在阳光下晒太阳。随着体温升高，其新陈代谢的化学反应随之加快。',
     alt_zh='照片显示光线明亮处，一只蜥蜴趴在岩石上，可见其头部及部分身体。'),
 'blk-00001':'<h2 class="os-title">本章大纲</h2>',
}
outline = by['blk-00003']['en']
outline = outline.replace('Go to Section 12.1 Chemical Reaction Rates','转到第 12.1 节 化学反应速率')
outline = outline.replace('Go to Section 12.2 Factors Affecting Reaction Rates','转到第 12.2 节 影响反应速率的因素')
outline = outline.replace('Go to Section 12.3 Rate Laws','转到第 12.3 节 速率方程')
outline = outline.replace('Go to Section 12.4 Integrated Rate Laws','转到第 12.4 节 积分速率方程')
outline = outline.replace('Go to Section 12.5 Collision Theory','转到第 12.5 节 碰撞理论')
outline = outline.replace('Go to Section 12.6 Reaction Mechanisms','转到第 12.6 节 反应机理')
outline = outline.replace('Go to Section 12.7 Catalysis','转到第 12.7 节 催化作用')
for en,zhn in [('Chemical Reaction Rates','化学反应速率'),('Factors Affecting Reaction Rates','影响反应速率的因素'),
               ('Rate Laws','速率方程'),('Integrated Rate Laws','积分速率方程'),('Collision Theory','碰撞理论'),
               ('Reaction Mechanisms','反应机理'),('Catalysis','催化作用')]:
    outline = outline.replace('>'+en+'</span>', '>'+zhn+'</span>')
zh['blk-00003']=outline
zh['page_b451b1e5-82ab-48c4-8275-37628dd79df7_titlecreatedbycookbook']='<h2 data-type="document-title" id="page_b451b1e5-82ab-48c4-8275-37628dd79df7_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">引言</span></h2>'
zh['fs-idp115543984']='<p id="fs-idp115543984">照片中的蜥蜴并不只是享受阳光或晒黑皮肤。太阳辐射带来的热量对它的生存至关重要。体温较高的蜥蜴比体温较低的移动得更快，因为使肌肉运动的化学反应在较高温度下发生得更快。体温低的蜥蜴动作迟缓，更容易成为捕食者的猎物。</p>'
zh['fs-idp54243872']='<p id="fs-idp54243872">从烘焙蛋糕到估算桥梁的使用寿命，化学反应速率在理解涉及化学变化的过程中起着重要作用。计划进行某项化学反应时，通常会提出两个问题：第一，“该反应能否生成所需数量的目标产物？”第二，“反应进行得有多快？”若需更深入地研究反应，还常提出第三个问题：“反应进行时发生了哪些具体的分子层面过程？”当需要控制反应的产率或速率时，知道这一问题的答案具有实际意义。</p>'
save(slug,'引言',zh)
