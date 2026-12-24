# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page

slug='15-2-lewis-acids-and-bases'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M=lambda bid,i=0: re.findall(r'<math[\s\S]*?</math>',by[bid]['en'])[i]
S=lambda bid,i=0: re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by[bid]['en'])[i]
zh={
 'title-15-2-lewis-acids-and-bases':'<h2 data-type="document-title"><span class="os-number">15</span> <span class="os-text">15.2 路易斯酸碱</span></h2>',
 'abstract-1':'<p>学完本节后，你将能够：</p>',
 'abstract-2':'<ul><li>解释酸碱化学的路易斯模型</li><li>书写加合物与配离子的形成方程式</li><li>进行涉及形成常数的平衡计算</li></ul>',
 'page_7ef9f54c-741b-4311-bbde-d1024521b771_titlecreatedbycookbook':'<h2 data-type="document-title" id="page_7ef9f54c-741b-4311-bbde-d1024521b771_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">15.2</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">路易斯酸碱</span></h2>',
 'para-00001':'<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001':'<ul id="list-00001"><li>解释酸碱化学的路易斯模型</li>\n<li>书写加合物与配离子的形成方程式</li>\n<li>进行涉及形成常数的平衡计算</li></ul>',
 'fs-idp51077712':'<p id="fs-idp51077712">1923 年，G. N. <span data-type="term" class="no-emphasis" id="term-00001" group-by="L">路易斯</span>提出了一种更普适的酸碱行为定义，依据物种接受或给出一对电子并形成配位共价键的能力来判别酸与碱。</p>',
 'fs-idp107912128':'<p id="fs-idp107912128">当成键的两个原子中某一个提供全部成键电子时，即形成<span data-type="term" id="term-00002" group-by="c">配位共价键</span>（或称配价键）。例如，水分子与氢离子结合形成水合氢离子时形成配位共价键；氨分子与氢离子结合形成铵根离子时也形成配位共价键。这两个方程式如下所示。</p>',
 'fs-idp133241888':'<p id="fs-idp133241888">涉及形成配位共价键的反应归入<span data-type="term" id="term-00003" group-by="L">路易斯酸碱化学</span>。给出组成该键的电子对的物种是<span data-type="term" id="term-00004" group-by="L">路易斯碱</span>，接受该电子对的物种是<span data-type="term" id="term-00005" group-by="L">路易斯酸</span>，反应产物是<span data-type="term" id="term-00006" group-by="L">路易斯酸碱加合物</span>。如上两例所示，布伦斯特-劳里酸碱反应是路易斯酸碱反应的一个子类，具体指酸物种为 H<sup>+</sup> 的反应。下面再举几个涉及其他路易斯酸和碱的例子。</p>',
 'fs-idm91313680':'<p id="fs-idm91313680">三氟化硼 BF<sub>3</sub> 中的硼原子价层只有六个电子。由于未达到优先的八隅体，BF<sub>3</sub> 是很强的路易斯酸，能与许多路易斯碱反应；在此反应中氟离子作为路易斯碱，给出一对孤对电子：</p>',
 'fs-idp34388288':'<p id="fs-idp34388288">在下列反应中，两个氨分子（路易斯碱）各向银离子（路易斯酸）给出一对电子：</p>',
 'fs-idm82519616':'<p id="fs-idm82519616">非金属氧化物充当路易斯酸，与作为路易斯碱的氧化物离子反应生成含氧阴离子：</p>',
 'fs-idm48299344':'<p id="fs-idm48299344">许多路易斯酸碱反应是置换反应，即一种路易斯碱从酸碱加合物中置换出另一种路易斯碱，或一种路易斯酸置换出另一种路易斯酸：</p>',
 'fs-idm28146992':'<p id="fs-idm28146992">另一类路易斯酸碱化学涉及配离子（或配位化合物）的形成：由一个中心原子（通常是过渡金属阳离子）被称为<span data-type="term" id="term-00007" group-by="l">配体</span>的离子或分子包围而成。这些配体可以是 H<sub>2</sub>O 或 NH<sub>3</sub> 等中性分子，也可以是 CN<sup>–</sup> 或 OH<sup>–</sup> 等离子。配体通常充当路易斯碱，向中心原子给出一对电子。这类路易斯酸碱反应属于一个更广泛的分支学科——<em data-effect="italics">配位化学</em>，本书另有专章讨论。</p>',
 'fs-idm50768752':'<p id="fs-idm50768752">金属离子与一个或多个配体反应生成配位化合物的平衡常数称为<span data-type="term" id="term-00008" group-by="f">形成常数（<em data-effect="italics">K</em><sub>f</sub>）</span>（有时称稳定常数）。例如，配离子 '+S('fs-idm50768752',0)+'</p>',
 'fs-idm21686128':'<p id="fs-idm21686128">由下述反应生成</p>',
 'fs-idp27469600':'<p id="fs-idp27469600">该反应的形成常数为</p>',
 'fs-idm80631152':'<p id="fs-idm80631152">也可考虑其逆反应（配离子的解离），此时平衡常数为<span data-type="term" id="term-00009" group-by="d">解离常数（<em data-effect="italics">K</em><sub>d</sub>）</span>。根据前述互反反应平衡常数的关系，解离常数是形成常数的数学倒数，<em data-effect="italics">K</em><sub>d</sub> = <em data-effect="italics">K</em><sub>f</sub><sup>–1</sup>。形成常数表见<a href="k-formation-constants-for-complex-ions" aria-label="转到附录 K" data-page-slug="k-formation-constants-for-complex-ions" data-page-uuid="837210f4-02c3-4a18-a1a2-7d3c3477cb5b" data-page-fragment="">附录 K</a>。</p>',
 'fs-idp9510016':'<p id="fs-idp9510016">作为通过形成配离子而促进溶解的例子，我们考察向氯化银与水的混合物中加入氨水时会发生什么。氯化银在水中微溶，产生少量 Ag<sup>+</sup>（[Ag<sup>+</sup>] = 1.3 '+S('fs-idp9510016',0)+' 10<sup>–5</sup> <em data-effect="italics">M</em>）：</p>',
 'fs-idp127318800':'<p id="fs-idp127318800">然而，若水中存在 NH<sub>3</sub>，则可按下式形成配离子 '+S('fs-idp127318800',0)+'</p>',
 'fs-idp22810368':'<p id="fs-idp22810368">其常数为</p>',
 'fs-idm16226016':'<p id="fs-idm16226016">\n该形成常数很大，表明 AgCl 溶解产生的大部分游离银离子会与 NH\n<sub>3</sub>\n结合形成\n'+S('fs-idm16226016',0)+'\n因此，银离子浓度 [Ag\n<sup>+</sup>\n] 降低，氯化银溶解的反应商 [Ag\n<sup>+</sup>\n][Cl\n<sup>−</sup>\n] 降至 AgCl 的溶度积以下：</p>',
 'fs-idm68296832':'<p id="fs-idm68296832">于是更多氯化银溶解。若氨的浓度足够大，所有氯化银都可溶解。</p>',
 'blk-00001':'<h4 data-type="title">配离子的解离</h4>',
 'blk-00003':'<h4 data-type="title">解答</h4>',
 'fs-idp9002560':'<p id="fs-idp9002560">将这些平衡浓度项代入 <em data-effect="italics">K</em><sub>f</sub> 表达式得</p>',
 'fs-idm192455888':'<p id="fs-idm192455888">该平衡常数极大，意味着将解离的配离子量 <em data-effect="italics">x</em> 非常小。假设 <em data-effect="italics">x</em> &lt;&lt; 0.1，可简化上述方程：</p>',
 'fs-idm16239152':'<p id="fs-idm16239152">由于只有 1.1% 的 '+S('fs-idm16239152',0)+' 解离为 Ag<sup>+</sup> 与 NH<sub>3</sub>，因此 <em data-effect="italics">x</em> 很小的假设是合理的。</p>',
 'fs-idp135771888':'<p id="fs-idp135771888">利用该 <em data-effect="italics">x</em> 值及上表 ICE 中的关系，可计算所有物种的平衡浓度：</p>',
 'fs-idm88908448':'<p id="fs-idm88908448">溶液中游离银离子的浓度为 0.0011 <em data-effect="italics">M</em>。</p>',
 'blk-00005':'<h4 data-type="title">检验你的学习</h4>',
}
save(slug,'15.2 路易斯酸碱',zh)
