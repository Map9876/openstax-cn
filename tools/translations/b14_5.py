import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
slug='14-5-polyprotic-acids'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M = lambda bid, i: re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>', by[bid]['en'])[i]
zh={
 'title-14-5-polyprotic-acids':'<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">14.5 多元酸</span></h2>',
 'abstract-1':'<p>学完本节后，你将能够：</p>',
 'abstract-2':'<ul><li>将前面引入的平衡概念推广到能给出或接受多个质子的酸和碱</li></ul>',
 'page_6ef9fbf2-7ff5-430d-9847-cbcc21045286_titlecreatedbycookbook':'<h2 data-type="document-title" id="page_6ef9fbf2-7ff5-430d-9847-cbcc21045286_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">14.5</span> <span class="os-divider"> </span> <span data-type="" itemprop="" class="os-text">多元酸</span></h2>',
 'para-00001':'<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001':'<ul id="list-00001">\n<li>将前面引入的平衡概念推广到能给出或接受多个质子的酸和碱</li></ul>',
 'fs-idp98649872':'<p id="fs-idp98649872">酸按每个分子在反应中能给出的质子数分类。像 HCl、HNO<sub>3</sub>、HCN 这类每个分子含一个可电离氢原子的酸称为<span data-type="term" id="term-00001" group-by="m">一元酸</span>。它们与水的反应为：</p>',
 'fs-idp136804288':'<p id="fs-idp136804288">乙酸 CH<sub>3</sub>CO<sub>2</sub>H 虽含四个氢原子，却也是一元酸，因为只有羧基（COOH）上的氢原子能与碱反应：</p>',
 'fs-idp199141696':'<p id="fs-idp199141696">类似地，一元碱是只能接受一个质子的碱。</p>',
 'fs-idp13686896':'<p id="fs-idp13686896"><span data-type="term" id="term-00002" group-by="D">二元酸</span>每个分子含两个可电离氢原子，其电离分两步进行。第一步电离的程度总是大于第二步。例如强酸硫酸的电离如下：</p>',
 'fs-idp137460528':'<p id="fs-idp137460528">所有多元酸都发生这种<span data-type="term" id="term-00003" group-by="s">分步电离</span>过程。碳酸 H<sub>2</sub>CO<sub>3</sub> 是一种弱二元酸，其第一步电离少量生成水合氢离子和碳酸氢根离子。</p>',
 'fs-idp84456096':'<p id="fs-idp84456096">碳酸氢根离子也可作为酸，它进一步电离生成水合氢离子和碳酸根离子，但数量更少。</p>',
 'fs-idm68059056':'<p id="fs-idm68059056">若弱二元酸的第一电离常数至少比第二电离常数大 20 倍，则可先单独处理第一步电离并计算其产生的各物种浓度，再计算后续电离产生的物种浓度。下面的例题演示了这一方法。</p>',
 'blk-00001':'<h4 data-type="title">二元酸的电离</h4>',
 'blk-00003':'<h4 data-type="title">解答</h4>',
 'blk-00005':'<p><span data-type="newline"><br></span> 利用所给信息，为第一步建立 ICE 表：<span data-type="newline"><br></span></p>',
 'blk-00007':'<p><span data-type="newline"><br></span> 将平衡浓度代入平衡方程：<span data-type="newline"><br></span></p>',
 'blk-00009':'<p><span data-type="newline"><br></span> 假设 <em data-effect="italics">x</em> &lt;&lt; 0.033，求解简化方程得<span data-type="newline"><br></span></p>',
 'blk-00011':'<p><span data-type="newline"><br></span> ICE 表将 <em data-effect="italics">x</em> 定义为碳酸氢根离子摩尔浓度及水合氢离子摩尔浓度：<span data-type="newline"><br></span></p>',
 'fs-idm162694608':'<p id="fs-idm162694608">利用上面算出的碳酸氢根离子浓度，对第二步电离进行类似的平衡计算：</p>',
 'blk-00013':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idm49318672':'<p id="fs-idm49318672"><span data-type="term" id="term-00004" group-by="t">三元酸</span>是含三个可电离氢原子的酸，磷酸即为一例：</p>',
 'fs-idp15743456':'<p id="fs-idp15743456">与二元酸的例子一样，每一步后续电离都不如前一步彻底，这反映在分步酸电离常数逐次减小上。这是多元酸的一般特征，相邻电离常数常相差约 10<sup>5</sup> 至 10<sup>6</sup> 倍。</p>',
 'fs-idp108834896':'<p id="fs-idp108834896">这三个解离反应看起来似乎会使 H<sub>3</sub>PO<sub>4</sub> 溶液中平衡浓度的计算变得复杂。然而，由于相邻电离常数相差 10<sup>5</sup> 至 10<sup>6</sup> 倍，各电离反应伴随的浓度微小变化差异很大，因而可以采用简化数学假设与处理，如上例所示。</p>',
 'fs-idm225165120':'<p id="fs-idm225165120">多元碱能接受一个以上氢离子。碳酸根离子是<span data-type="term" id="term-00005" group-by="d">二元碱</span>的一个例子，因为它能接受两个质子，如下所示。与多元酸类似，注意电离常数随电离步骤递减。同样，涉及多元碱的平衡计算遵循与多元酸相同的方法。</p>',
}
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idm74401760']['en'])
zh['fs-idm74401760']='<p id="fs-idm74401760">'+ms[0]+' 比 '+ms[1]+' 大 10<sup>4</sup> 倍，因此 H<sub>2</sub>CO<sub>3</sub> 是溶液中水合氢离子的主要来源。这意味着 H<sub>2</sub>CO<sub>3</sub> 电离生成的 '+ms[2]+' 只有很少一部分继续电离产生水合氢离子（和碳酸根离子），因而在纯 H<sub>2</sub>CO<sub>3</sub> 水溶液中 H<sub>3</sub>O<sup>+</sup> 与 '+ms[3]+' 的浓度实际上相等。</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idp167647504']['en'])
zh['fs-idp167647504']='<p id="fs-idp167647504">总结：平衡时 [H<sub>2</sub>CO<sub>3</sub>] = 0.033 <em data-effect="italics">M</em>；'+ms[0]+' = 1.2 '+ms[1]+' 10<sup>−4</sup>；'+ms[2]+' '+ms[3]+'</p>'
save(slug,'14.5 多元酸',zh)
