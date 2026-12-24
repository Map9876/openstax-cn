import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
slug='14-1-bronsted-lowry-acids-and-bases'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M = lambda bid, i: re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>', by[bid]['en'])[i]
zh={
 'title-14-1-bronsted-lowry-acids-and-bases':'<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">14.1 布伦斯特-劳里酸碱理论</span></h2>',
 'abstract-1':'<p>学完本节后，你将能够：</p>',
 'abstract-2':'<ul><li>根据布伦斯特-劳里定义鉴别酸、碱及共轭酸碱对</li><li>写出酸和碱的解离反应方程式</li><li>利用水的离子积常数计算水合氢离子和氢氧根离子浓度</li><li>描述两性质子物质的酸碱行为</li></ul>',
 'page_2417915b-962d-4273-8f79-a8744124a6a5_titlecreatedbycookbook':'<h2 data-type="document-title" id="page_2417915b-962d-4273-8f79-a8744124a6a5_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">14.1</span> <span class="os-divider"> </span> <span data-type="" itemprop="" class="os-text">布伦斯特-劳里酸碱理论</span></h2>',
 'para-00001':'<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001':'<ul id="list-00001">\n<li>根据布伦斯特-劳里定义鉴别酸、碱及共轭酸碱对</li>\n<li>写出酸和碱的解离反应方程式</li>\n<li>利用水的离子积常数计算水合氢离子和氢氧根离子浓度</li>\n<li>描述两性质子物质的酸碱行为</li></ul>',
 'fs-idm196456848':'<p id="fs-idm196456848">酸碱反应这一类反应已被研究了很长时间。1680 年，罗伯特·<span data-type="term" class="no-emphasis" id="term-00001" group-by="B">玻意耳</span>报道了酸溶液的性质，包括能溶解多种物质、改变某些天然染料的颜色，以及与碱（碱性）溶液接触后失去这些性质。18 世纪，人们认识到酸有酸味，能与石灰石反应放出一种气态物质（现已知为 CO<sub>2</sub>），并能与碱作用生成中性物质。1815 年，汉弗莱·<span data-type="term" class="no-emphasis" id="term-00002" group-by="D">戴维</span>证明氢是酸的基本组成成分，对现代酸碱概念的发展作出了重大贡献。大约同一时期，约瑟夫·路易·盖-吕萨克认为酸是能中和碱的物质，这两类物质只能彼此相对地定义。1884 年，斯万特·<span data-type="term" class="no-emphasis" id="term-00003" group-by="A">阿伦尼乌斯</span>将酸定义为溶于水能产生氢阳离子（现公认是水合氢离子）的化合物，将碱定义为溶于水能产生氢氧根阴离子的化合物，再次强调了氢的重要性。</p>',
 'fs-idm26037424':'<p id="fs-idm26037424">约翰内斯·布伦斯特与托马斯·劳里于 1923 年提出了更普遍的描述，以氢离子 H<sup>+</sup> 的转移来定义酸和碱。（注意，这些氢离子常简称为<em data-effect="italics">质子</em>，因为由最丰富的氢同位素 <sup>1</sup>H 衍生的阳离子仅由这一亚原子粒子构成。）向另一化合物给出质子的化合物称为<span data-type="term" id="term-00004" group-by="B">布伦斯特-劳里酸</span>，接受质子的化合物称为<span data-type="term" id="term-00005" group-by="B">布伦斯特-劳里碱</span>。因此，酸碱反应就是质子从给予体（酸）转移到接受体（碱）的过程。</p>',
 'fs-idm56373376':'<p id="fs-idm56373376"><em data-effect="italics">共轭对</em>的概念有助于描述布伦斯特-劳里酸碱反应（以及其他可逆反应）。当酸给出 H<sup>+</sup> 后，剩余的物质称为该酸的<strong>共轭碱</strong>，因为它在逆反应中作为质子接受体发生反应。同样，碱接受 H<sup>+</sup> 后转变为它的<strong>共轭酸</strong>。水与氨的反应说明了这一思想。在正反应方向，水作为酸向氨给出质子，随后成为氢氧根离子 OH<sup>−</sup>（水的共轭碱）；氨作为碱接受该质子，成为铵根离子 '+M('fs-idm56373376',0)+'（氨的共轭酸）。在逆反应方向，氢氧根离子作为碱从铵根离子接受质子，此时铵根离子作为酸。</p>',
 'fs-idm59705584':'<p id="fs-idm59705584">布伦斯特-劳里酸与水的反应称为<span data-type="term" id="term-00006" group-by="a">酸解离</span>。例如，氟化氢溶于水并解离时，质子从氟化氢分子转移到水分子，生成水合氢离子和氟离子：</p>',
 'fs-idm185234272':'<p id="fs-idm185234272">某物质从水分子接受质子时发生<span data-type="term" id="term-00007" group-by="B">碱解离</span>。在下例中，吡啶分子 C<sub>5</sub>NH<sub>5</sub> 溶于水时发生碱解离，生成氢氧根离子和吡啶鎓离子：</p>',
 'eip-304':'<p id="eip-304">上述解离反应表明，水既可充当碱（如与氟化氢的反应），也可充当酸（如与氨的反应）。既能给出质子又能接受质子的物质称为<span data-type="term" id="term-00008" group-by="a">两性质子物质</span>，或更广义地称为<span data-type="term" id="term-00009" group-by="a">两性物质</span>——后者也可用于按布伦斯特-劳里以外定义下的酸和碱。下列方程式表示两种两性质子物质（碳酸氢根离子与水）可能发生的两种酸碱反应：</p>',
 'fs-idp176970528':'<p id="fs-idp176970528">第一个方程式表示碳酸氢根作为酸、水作为碱的反应，第二个方程式表示碳酸氢根作为碱、水作为酸的反应。将碳酸氢盐加入水中时，这两个平衡同时建立，所得溶液的组成可通过本章后文所述的适当平衡计算确定。</p>',
 'fs-idm206801664':'<p id="fs-idm206801664">在液态下，两性质子物质的分子之间也可彼此反应，以下以水为例：</p>',
 'fs-idm114594272':'<p id="fs-idm114594272">相同分子相互反应生成离子的过程称为<span data-type="term" id="term-00010" group-by="a">自偶电离</span>。液态水发生自偶电离的程度极小；25 °C 时，大约每十亿个水分子中只有两个发生电离。水自偶电离的程度反映在其平衡常数即<span data-type="term" id="term-00011" group-by="i">水的离子积常数 <em data-effect="italics">K</em><sub>w</sub></span> 的数值上：</p>',
 'fs-idp31161136':'<p id="fs-idp31161136">纯水的微弱电离反映在平衡常数很小这一点上；25 °C 时 <em data-effect="italics">K</em><sub>w</sub> = 1.0 '+M('fs-idp31161136',0)+' 10<sup>−14</sup>。该过程为吸热过程，因此电离程度以及水合氢离子和氢氧根离子的浓度随温度升高而增大。例如，100 °C 时 <em data-effect="italics">K</em><sub>w</sub> 约为 5.6 '+M('fs-idp31161136',1)+' 10<sup>−13</sup>，大约是 25 °C 时数值的 50 倍。</p>',
 'blk-00001':'<h4 data-type="title">纯水中的离子浓度</h4>',
 'blk-00003':'<h4 data-type="title">解答</h4>',
 'fs-idm95588864':'<p id="fs-idm95588864">因此：</p>',
 'fs-idm157262416':'<p id="fs-idm157262416">水合氢离子浓度与氢氧根离子浓度相同，均为 1.0 '+M('fs-idm157262416',0)+' 10<sup>−7</sup> <em data-effect="italics">M</em>。</p>',
 'blk-00005':'<h4 data-type="title">检验你的学习</h4>',
 'blk-00007':'<h4 data-type="title">[H<sub>3</sub>O<sup>+</sup>] 与 [OH<sup>−</sup>] 的反比关系</h4>',
 'blk-00009':'<h4 data-type="title">解答</h4>',
 'fs-idm132298320':'<p id="fs-idm132298320">以计算缺失的平衡浓度。</p>',
 'fs-idm216521216':'<p id="fs-idm216521216">重排 <em data-effect="italics">K</em><sub>w</sub> 表达式可知，[OH<sup>−</sup>] 与 [H<sub>3</sub>O<sup>+</sup>] 成反比：</p>',
 'fs-idm156698544':'<p id="fs-idm156698544">与纯水相比，酸溶液中水合氢离子浓度较高（源于酸的解离），氢氧根离子浓度则成比例地较低。这可用勒夏特列原理解释：水合氢离子浓度增加所带来的扰动使水的自偶电离平衡向左移动。</p>',
 'fs-idm215254096':'<p id="fs-idm215254096">将离子浓度代入 <em data-effect="italics">K</em><sub>w</sub> 表达式即可验证此计算，得到预期数值：</p>',
 'blk-00011':'<h4 data-type="title">检验你的学习</h4>',
 'blk-00013':'<h4 data-type="title">表示两性物质的酸碱行为</h4>',
 'fs-idm108563136':'<p id="fs-idm108563136">(a) 作为酸与 OH<sup>−</sup> 反应</p>',
 'fs-idm65200656':'<p id="fs-idm65200656">(b) 作为碱与 HI 反应</p>',
 'blk-00015':'<h4 data-type="title">解答</h4>',
 'fs-idp141113152':'<p id="fs-idp141113152">(b) '+M('fs-idp141113152',0)+'</p>',
 'blk-00017':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idm102000320':'<p id="fs-idm102000320">(a) 作为碱与 HBr 反应</p>',
 'fs-idm68486720':'<p id="fs-idm68486720">(b) 作为酸与 OH<sup>−</sup> 反应</p>',
}
save(slug,'14.1 布伦斯特-劳里酸碱理论',zh)
