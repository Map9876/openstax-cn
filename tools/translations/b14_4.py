import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig
slug='14-4-hydrolysis-of-salts'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M = lambda bid, i: re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>', by[bid]['en'])[i]
zh={
 'title-14-4-hydrolysis-of-salts':'<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">14.4 盐的水解</span></h2>',
 'abstract-1':'<p>学完本节后，你将能够：</p>',
 'abstract-2':'<ul><li>预测盐溶液呈酸性、碱性还是中性</li><li>计算盐溶液中各物种的浓度</li><li>描述水合金属离子的酸解离</li></ul>',
 'page_df527820-3877-419d-97a3-62386ce24df9_titlecreatedbycookbook':'<h2 data-type="document-title" id="page_df527820-3877-419d-97a3-62386ce24df9_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">14.4</span> <span class="os-divider"> </span> <span data-type="" itemprop="" class="os-text">盐的水解</span></h2>',
 'para-00001':'<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001':'<ul id="list-00001"><li>预测盐溶液呈酸性、碱性还是中性</li> <li>计算盐溶液中各物种的浓度</li> <li>描述水合金属离子的酸解离</li></ul>',
 'blk-00001':'<h3 data-type="title">含酸性离子的盐</h3>',
 'fs-idm649972064':'<p id="fs-idm649972064">盐是由阳离子与阴离子组成的离子化合物，其中任一离子都可能与水发生酸解离或碱解离反应。因此，盐的水溶液呈酸性、碱性还是中性，取决于其组成离子的相对酸碱强弱。例如，氯化铵溶于水后按下式解离：</p>',
 'fs-idm240546096':'<p id="fs-idm240546096">铵根离子是碱氨 NH<sub>3</sub> 的共轭酸，其酸解离（或<em data-effect="italics">酸水解</em>）反应可表示为：</p>',
 'fs-idm238452464':'<p id="fs-idm238452464">由于氨是弱碱，<em data-effect="italics">K</em><sub>b</sub> 可测而有 <em data-effect="italics">K</em><sub>a</sub> &gt; 0（铵根离子为弱酸）。</p>',
 'fs-idm249820848':'<p id="fs-idm249820848">氯离子是盐酸的共轭碱，故其碱解离（或<em data-effect="italics">碱水解</em>）反应可表示为：</p>',
 'fs-idm656133776':'<p id="fs-idm656133776">由于 HCl 是强酸，<em data-effect="italics">K</em><sub>a</sub> 大得无法测量而 <em data-effect="italics">K</em><sub>b</sub> ≈ 0（氯离子不发生明显水解）。</p>',
 'fs-idm212824304':'<p id="fs-idm212824304">因此，氯化铵溶于水得到含弱酸阳离子（'+M('fs-idm212824304',0)+'）与惰性阴离子（Cl<sup>−</sup>）的溶液，呈酸性。</p>',
 'blk-00003':'<h4 data-type="title">酸性盐溶液 pH 的计算</h4>',
 'blk-00005':'<h4 data-type="title">解答</h4>',
 'fs-idm169484640':'<p id="fs-idm169484640">利用所给信息，为此体系建立 ICE 表：</p>',
 'fs-idm175121360':'<p id="fs-idm175121360">将这些平衡浓度项代入 <em data-effect="italics">K</em><sub>a</sub> 表达式得</p>',
 'fs-idm252541328':'<p id="fs-idm252541328">假设 <em data-effect="italics">x</em> &lt;&lt; 0.233，简化方程并求解 <em data-effect="italics">x</em>：</p>',
 'fs-idm228289760':'<p id="fs-idm228289760">ICE 表将 x 定义为水合氢离子摩尔浓度，故 pH 计算如下：</p>',
 'blk-00007':'<h4 data-type="title">检验你的学习</h4>',
 'blk-00009':'<h3 data-type="title">含碱性离子的盐</h3>',
 'fs-idm119438896':'<p id="fs-idm119438896">作为另一个例子，考虑乙酸钠溶于水：</p>',
 'fs-idm237096048':'<p id="fs-idm237096048">钠离子不发生明显的酸解离或碱解离，对溶液 pH 无影响。从其化学式不含氢、氧原子来看这一点似乎显而易见，但某些溶解的金属离子却表现为弱酸，本章后文将作讨论。</p>',
 'fs-idm249385760':'<p id="fs-idm249385760">由于乙酸是弱酸，其 <em data-effect="italics">K</em><sub>a</sub> 可测而 <em data-effect="italics">K</em><sub>b</sub> &gt; 0（乙酸根离子为弱碱）。</p>',
 'blk-00011':'<h4 data-type="title">弱酸强碱盐溶液中的平衡</h4>',
 'blk-00013':'<h4 data-type="title">解答</h4>',
 'fs-idm121126768':'<p id="fs-idm121126768">将已知数值代入 <em data-effect="italics">K</em><sub>b</sub> 表达式得</p>',
 'blk-00015':'<h4 data-type="title">检验你的学习</h4>',
 'blk-00017':'<h3 data-type="title">同时含酸性与碱性离子的盐</h3>',
 'fs-idp31152':'<p id="fs-idp31152">有些盐同时由酸性离子和碱性离子组成，其溶液 pH 取决于这两种物种的相对强弱。同样，有些盐只含一种两性质子离子，该离子酸性与碱性特征的相对强弱决定其对溶液 pH 的影响。对这两类盐，比较 <em data-effect="italics">K</em><sub>a</sub> 与 <em data-effect="italics">K</em><sub>b</sub> 值即可预测溶液的酸碱性，如下例所示。</p>',
 'blk-00019':'<h4 data-type="title">判断盐的酸性或碱性</h4>',
 'fs-idp65280880':'<p id="fs-idp65280880">(b) NaHCO<sub>3</sub></p>',
 'fs-idm82359664':'<p id="fs-idm82359664">(c) Na<sub>2</sub>HPO<sub>4</sub></p>',
 'fs-idm18348400':'<p id="fs-idm18348400">(d) NH<sub>4</sub>F</p>',
 'blk-00021':'<h4 data-type="title">解答</h4>',
 'blk-00023':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idm75225328':'<p id="fs-idm75225328">(b) CaCl<sub>2</sub></p>',
 'fs-idm290933120':'<p id="fs-idm290933120">(c) KH<sub>2</sub>PO<sub>4</sub></p>',
 'fs-idm223869584':'<p id="fs-idm223869584">(d) (NH<sub>4</sub>)<sub>2</sub>CO<sub>3</sub></p>',
 'blk-00025':'<h3 data-type="title">水合金属离子的解离</h3>',
 'fs-idm252144288':'<p id="fs-idm252144288">与上述例子中的第 1、2 族金属离子（Na<sup>+</sup>、Ca<sup>2+</sup> 等）不同，某些金属离子在水溶液中表现为酸。这些离子溶解后并非只是被水分子松散地溶剂化，而是与固定数目的水分子以共价键结合形成配离子（见配位化学一章）。例如，硝酸铝溶于水的常规表示式为：</p>',
 'fs-idm252419632':'<p id="fs-idm252419632">不过，铝(III)离子实际上与六个水分子反应生成稳定的配离子，因此更明确的溶解过程表示为：</p>',
 'fs-idm137552288':'<p id="fs-idm137552288">该过程产生的共轭碱中还带有另外五个已配位、能充当酸的水分子，因而质子可依次或分步转移，如下列几个方程式所示：</p>',
 'fs-idp8711664':'<p id="fs-idp8711664">这是多元酸的一个例子，也是本章后一节讨论的主题。</p>',
 'fs-idm98756192':'<p id="fs-idm98756192">由于 <em data-effect="italics">K</em><sub>b</sub> &gt;&gt; <em data-effect="italics">K</em><sub>a</sub>，溶液呈碱性。</p>',
 'fs-idm167123728':'<p id="fs-idm167123728">除碱金属（第 1 族）和部分碱土金属（第 2 族）外，大多数其他金属离子溶于水后都会在不同程度上发生酸解离。这些配离子的酸性通常随金属离子电荷增大、半径减小而增强。下面列出其他几种酸性金属离子的第一步酸解离方程式：</p>',
 'blk-00027':'<h4 data-type="title">[Al(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> 的水解</h4>',
 'blk-00029':'<h4 data-type="title">解答</h4>',
 'blk-00031':'<p><span data-type="newline"><br></span> 用所给信息建立 ICE 表：<span data-type="newline"><br></span></p>',
 'blk-00033':'<p><span data-type="newline"><br></span> 将平衡浓度表达式代入电离常数方程得：<span data-type="newline"><br></span></p>',
 'blk-00037':'<p><span data-type="newline"><br></span> 假设 <em data-effect="italics">x</em> &lt;&lt; 0.10，求解简化方程得：<span data-type="newline"><br></span></p>',
 'blk-00039':'<p><span data-type="newline"><br></span> ICE 表定义 <em data-effect="italics">x</em> 等于水合氢离子浓度，故 pH 计算为<span data-type="newline"><br></span></p>',
 'blk-00043':'<h4 data-type="title">检验你的学习</h4>',
}
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idm248142864']['en'])
zh['fs-idm248142864']='<p id="fs-idm248142864">乙酸根离子 '+ms[0]+' 是乙酸 CH<sub>3</sub>CO<sub>2</sub>H 的共轭碱，故其碱解离（或<em data-effect="italics">碱水解</em>）反应可表示为：</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idm248895632']['en'])
zh['fs-idm248895632']='<p id="fs-idm248895632">乙酸钠溶于水得到含惰性阳离子（Na<sup>+</sup>）与弱碱阴离子 '+ms[0]+' 的溶液，呈碱性。</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idm45670544']['en'])
zh['fs-idm45670544']='<p id="fs-idm45670544">由上式解出乙酸摩尔浓度得 [CH<sub>3</sub>CO<sub>2</sub>H] = 1.1 '+ms[0]+' 10<sup>−5</sup> <em data-effect="italics">M</em>。</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idm168102384']['en'])
zh['fs-idm168102384']='<p id="fs-idm168102384">(b) Na<sup>+</sup> 阳离子是惰性的，不影响溶液 pH；而 '+ms[0]+' 阴离子是两性质子物质。'+ms[1]+' 的 <em data-effect="italics">K</em><sub>a</sub> 为 4.7 '+ms[2]+' 10<sup>−11</sup>，其 <em data-effect="italics">K</em><sub>b</sub> 为 '+ms[3]+'</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idp9214400']['en'])
zh['fs-idp9214400']='<p id="fs-idp9214400">(c) Na<sup>+</sup> 阳离子是惰性的，不影响溶液 pH，而 '+ms[0]+' 阴离子是两性质子物质。'+ms[1]+' 的 <em data-effect="italics">K</em><sub>a</sub> 为 4.2 '+ms[2]+' 10<sup>−13</sup>，</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idp53880096']['en'])
zh['fs-idp53880096']='<p id="fs-idp53880096">其 <em data-effect="italics">K</em><sub>b</sub> 为 '+ms[0]+' 由于 <em data-effect="italics">K</em><sub>b</sub> &gt;&gt; <em data-effect="italics">K</em><sub>a</sub>，溶液呈碱性。</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idp10452272']['en'])
zh['fs-idp10452272']='<p id="fs-idp10452272">(d) '+ms[0]+' 离子呈酸性（见上文讨论），F<sup>−</sup> 离子呈碱性（弱酸 HF 的共轭碱）。比较两者电离常数：'+ms[1]+' 的 <em data-effect="italics">K</em><sub>a</sub> 为 5.6 '+ms[2]+' 10<sup>−10</sup>，F<sup>−</sup> 的 <em data-effect="italics">K</em><sub>b</sub> 为 1.6 '+ms[3]+' 10<sup>−11</sup>，故溶液呈酸性，因为 <em data-effect="italics">K</em><sub>a</sub> &gt; <em data-effect="italics">K</em><sub>b</sub>。</p>'
ms=re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>',by['fs-idm251913856']['en'])
zh['fs-idm251913856']='<p id="fs-idm251913856">如<a href="14-4-hydrolysis-of-salts#CNX_Chem_14_04_hydronium" class="autogenerated-content" aria-label="查看图 14.13">图 14.13</a> 所示，'+ms[0]+' 离子中中心 Al 原子与六个水分子的 O 原子成键。因此配位水分子的 O–H 键比未配位水分子极性更强，使配位水分子更易给出氢离子：</p>'
zh['CNX_Chem_14_04_hydronium']=localize_fig(by['CNX_Chem_14_04_hydronium']['en'],
 caption_zh='铝离子与水反应时，水合铝离子成为弱酸。',
 alt_zh='用球棍模型表示反应：左侧方括号内为中心灰色原子与六个红色原子键合，每个红色原子连有两个较小的白色原子，括号右上标 3+，标注 [Al(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup>；括号外右侧为 H<sub>2</sub>O 的空间填充模型（一个红色中心球连两个弯曲排列的小白球）。双向箭头右侧为类似结构但少一个白色原子、右上标 2+ 的 [Al(H<sub>2</sub>O)<sub>5</sub>OH]<sup>2+</sup>，以及标注 H<sub>3</sub>O<sup>+</sup> 的空间填充模型（红色中心球连三个小白球）。')
save(slug,'14.4 盐的水解',zh)
