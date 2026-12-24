import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig
slug='12-4-integrated-rate-laws'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
zh={
 'title-12-4-integrated-rate-laws':'<h2 data-type="document-title"><span class="os-number">12</span> <span class="os-text">12.4 积分速率方程</span></h2>',
 'abstract-1':'<p>学完本节后，你将能够：</p>',
 'abstract-2':'<ul><li>解释积分速率方程的形式与作用</li><li>对零级、一级和二级反应进行积分速率方程计算</li><li>用图解方法确定反应级数与速率常数</li><li>运用积分速率方程计算反应半衰期</li></ul>',
 'page_75b26e56-10ff-4bef-b887-3caa982b223a_titlecreatedbycookbook':'<h2 data-type="document-title" id="page_75b26e56-10ff-4bef-b887-3caa982b223a_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">12.4</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">积分速率方程</span></h2>',
 'para-00001':'<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001':'<ul id="list-00001">\n<li>解释积分速率方程的形式与作用</li>\n<li>对零级、一级和二级反应进行积分速率方程计算</li>\n<li>用图解方法确定反应级数与速率常数</li>\n<li>运用积分速率方程计算反应半衰期</li></ul>',
 'fs-idp89497264':'<p id="fs-idp89497264">迄今讨论的速率方程把反应速率与反应物浓度联系起来。我们还可得到每种速率方程的另一种形式，把反应物浓度与时间联系起来，称为<span data-type="term" id="term-00001" group-by="i">积分速率方程</span>。利用积分速率方程，可求经过一段时间后仍存在的反应物或产物量，或估算反应进行到一定程度所需的时间。例如，可用积分速率方程确定放射性物质须贮存多久，其放射性才能衰减到安全水平。</p>',
 'fs-idp93158656':'<p id="fs-idp93158656">借助微积分，可将化学反应的微分速率方程对时间积分，得到一个把反应混合物中反应物或产物量与反应经过时间相联系的方程。根据微分速率方程的复杂程度，该过程可能十分直接，也可能相当复杂。为便于讨论，我们集中考察一级、二级和零级反应所得积分速率方程。</p>',
 'blk-00001':'<h3 data-type="title">一级反应</h3>',
 'fs-idm144782000':'<p id="fs-idm144782000">对简单一级反应（rate = <em data-effect="italics">k</em>[<em data-effect="italics">A</em>]）的速率方程积分，得到描述反应物浓度随时间变化的方程：</p>',
 'fs-idm63176528':'<p id="fs-idm63176528">式中 [<em data-effect="italics">A</em>]<em data-effect="italics">t</em> 为任一时刻 <em data-effect="italics">t</em> 时 <em data-effect="italics">A</em> 的浓度，[<em data-effect="italics">A</em>]<sub>0</sub> 为 <em data-effect="italics">A</em> 的初始浓度，<em data-effect="italics">k</em> 为一级速率常数。</p>',
 'fs-idm512172928':'<p id="fs-idm512172928">为方便数学处理，该方程可重排为其他形式，包括正比与反比形式：</p>',
 'fs-idm352207008':'<p id="fs-idm352207008">以及表示浓度与时间呈线性关系的形式：</p>',
 'blk-00003':'<h4 data-type="title">一级反应的积分速率方程</h4>',
 'fs-idm139703904':'<p id="fs-idm139703904">C<sub>4</sub>H<sub>8</sub> 样品分解 80.0% 需要多长时间？</p>',
 'blk-00005':'<h4 data-type="title">解答</h4>',
 'fs-idm149413632':'<p id="fs-idm149413632">题目未给出 C<sub>4</sub>H<sub>8</sub> 的初始浓度 [<em data-effect="italics">A</em>]<sub>0</sub>，但“80.0% 已分解”这一条件足以求解。设初始浓度为 <em data-effect="italics">x</em>，则分解 80.0% 后的浓度为 0.200<em data-effect="italics">x</em>。将速率方程重排以解出 <em data-effect="italics">t</em> 并代入已知量，得：</p>',
 'blk-00007':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idm29159424':'<p id="fs-idm29159424">该衰变为一级反应，速率常数为 0.138 d<sup>−1</sup>。0.500 <em data-effect="italics">M</em> 的碘-131 溶液中，90% 的 <sup>131</sup>I 衰变为 <sup>131</sup>Xe 需要多少天？</p>',
 'fs-idm132947408':'<p id="fs-idm132947408">在下一个例题中，采用积分速率方程的线性形式较为方便：</p>',
 'fs-idm134557872':'<p id="fs-idm134557872">一级反应的 ln[<em data-effect="italics">A</em>]<sub><em data-effect="italics">t</em></sub> 对 <em data-effect="italics">t</em> 图为直线，斜率为 −<em data-effect="italics">k</em>，<em data-effect="italics">y</em> 截距为 ln[<em data-effect="italics">A</em>]<sub>0</sub>。若一组速率数据按此方式作图<em data-effect="italics">并非</em>直线，则该反应对 <em data-effect="italics">A</em> 不是一级。</p>',
 'blk-00009':'<h4 data-type="title">图解法确定反应级数与速率常数</h4>',
 'blk-00011':'<h4 data-type="title">解答</h4>',
 'fs-idm88773168':'<p id="fs-idm88773168">ln[H<sub>2</sub>O<sub>2</sub>] 对时间的图为直线，表明该反应可用一级速率方程描述。</p>',
 'fs-idm97546480':'<p id="fs-idm97546480">根据一级积分速率方程的线性形式，速率常数等于该图斜率的负值。</p>',
 'fs-idm145444128':'<p id="fs-idm145444128">该直线斜率可由两个不同 <em data-effect="italics">t</em> 值处的 ln[H<sub>2</sub>O<sub>2</sub>] 值求得（最好取靠近直线两端的值）。例如，<em data-effect="italics">t</em> = 0.00 h 时 ln[H<sub>2</sub>O<sub>2</sub>] = 0.000；<em data-effect="italics">t</em> = 24.00 h 时为 −2.772。</p>',
 'blk-00013':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idp73329760':'<p id="fs-idp73329760">ln[<em data-effect="italics">A</em>]<sub><em data-effect="italics">t</em></sub> 对 <em data-effect="italics">t</em> 的图不是直线，说明该反应不是一级：<span data-type="newline"><br></span></p>',
 'blk-00015':'<h3 data-type="title">二级反应</h3>',
 'fs-idm75401888':'<p id="fs-idm75401888">联系二级反应反应物浓度与速率常数的方程可能相当复杂。为以最简方式说明要点，这里只讨论最简单的二级反应，即速率只取决于一种反应物浓度的反应。对此类反应，微分速率方程写作：</p>',
 'fs-idm55886848':'<p id="fs-idm55886848">对这类二级反应，积分速率方程为：</p>',
 'fs-idm19194496':'<p id="fs-idm19194496">式中各项含义与前文定义相同。</p>',
 'blk-00017':'<h4 data-type="title">二级反应的积分速率方程</h4>',
 'fs-idm85057584':'<p id="fs-idm85057584">因此，10.0 min 末剩余 0.179 mol/L 丁二烯，而初始为 0.200 mol/L。</p>',
 'blk-00019':'<h4 data-type="title">解答</h4>',
 'blk-00021':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idm88643152':'<p id="fs-idm88643152">二级反应的积分速率方程具有直线方程的形式：</p>',
 'blk-00023':'<h4 data-type="title">图解法确定反应级数与速率常数</h4>',
 'blk-00025':'<h4 data-type="title">解答</h4>',
 'fs-idm190212352':'<p id="fs-idm190212352">为区分一级与二级反应，绘制 ln[C<sub>4</sub>H<sub>6</sub>]<sub><em data-effect="italics">t</em></sub> 对 <em data-effect="italics">t</em> 的图，并与 @@M@@ 对 <em data-effect="italics">t</em> 的图比较。作图所需数据如下。</p>',
 'fs-idp69115360':'<p id="fs-idp69115360">两幅图见<a href="12-4-integrated-rate-laws#CNX_Chem_12_04_2OrdKin" class="autogenerated-content" aria-label="查看图 12.10">图 12.10</a>，其中清楚显示 ln[C<sub>4</sub>H<sub>6</sub>]<sub><em data-effect="italics">t</em></sub> 对 <em data-effect="italics">t</em> 的图不是直线，因此反应不是一级；而 @@M@@ 对 <em data-effect="italics">t</em> 的图是直线，表明该反应为二级。</p>',
 'fs-idm339836784':'<p id="fs-idm339836784">根据二级积分速率方程，速率常数等于 @@M@@ 对 <em data-effect="italics">t</em> 图的斜率。取 <em data-effect="italics">t</em> = 0 <em data-effect="italics">s</em> 与 <em data-effect="italics">t</em> = 6200 <em data-effect="italics">s</em> 的数据，速率常数估计如下：</p>',
 'blk-00027':'<h4 data-type="title">检验你的学习</h4>',
 'fs-idp122966448':'<p id="fs-idp122966448">是的，@@M@@ 对 <em data-effect="italics">t</em> 的图是直线：</p>',
 'blk-00029':'<h3 data-type="title">零级反应</h3>',
 'fs-idp474768':'<p id="fs-idp474768">对零级反应，微分速率方程为：</p>',
 'fs-idm91448320':'<p id="fs-idm91448320">因此零级反应表现出恒定的反应速率，与反应物浓度无关。这似乎有违直觉，因为反应物浓度为零时速率当然不可能仍为有限值。对本入门教材而言，只需指出：某些反应仅在特定条件下才呈现零级动力学；当这些特定条件不满足时，同一反应会表现出不同的动力学行为，因此有时使用更谨慎的术语<em data-effect="italics">准零级</em>。</p>',
 'fs-idp73236848':'<p id="fs-idp73236848">零级反应的积分速率方程是一个线性函数：</p>',
 'fs-idm99514160':'<p id="fs-idm99514160">零级反应的 [<em data-effect="italics">A</em>] 对 <em data-effect="italics">t</em> 图为直线，斜率为 <em data-effect="italics">−k</em>，<em data-effect="italics">y</em> 截距为 [<em data-effect="italics">A</em>]<sub>0</sub>。<a href="12-4-integrated-rate-laws#CNX_Chem_12_04_AmDecomK" class="autogenerated-content" aria-label="查看图 12.11">图 12.11</a> 给出了氨在两种不同受热固体表面热分解时 [NH<sub>3</sub>] 对 <em data-effect="italics">t</em> 的图。在石英（SiO<sub>2</sub>）表面，浓度随时间呈指数衰减，表明为一级行为；而在钨（W）表面图为直线，表明为零级动力学。</p>',
 'blk-00031':'<h4 data-type="title">图解法确定零级速率常数</h4>',
 'blk-00033':'<h4 data-type="title">解答</h4>',
 'blk-00035':'<h4 data-type="title">检验你的学习</h4>',
 'blk-00037':'<h3 data-type="title">反应的半衰期</h3>',
 'fs-idm99562880':'<p id="fs-idm99562880">反应的<span data-type="term" id="term-00002" group-by="h">半衰期（<em data-effect="italics">t</em><sub>1/2</sub>）</span>是消耗掉给定量反应物的一半所需的时间。在每一个后续半衰期内，剩余反应物浓度的一半被消耗。以过氧化氢分解（<a href="12-1-chemical-reaction-rates" class="autogenerated-content" aria-label="查看图 12.2" data-page-slug="12-1-chemical-reaction-rates" data-page-uuid="19ee5333-b3d6-42c0-9ee6-ca6fcf3b1c62" data-page-fragment="CNX_Chem_12_01_KDataH2O2">图 12.2</a>）为例：第一个半衰期（0.00 至 6.00 h）内，H<sub>2</sub>O<sub>2</sub> 浓度从 1.000 <em data-effect="italics">M</em> 降至 0.500 <em data-effect="italics">M</em>；第二个半衰期（6.00 至 12.00 h）由 0.500 <em data-effect="italics">M</em> 降至 0.250 <em data-effect="italics">M</em>；第三个半衰期由 0.250 <em data-effect="italics">M</em> 降至 0.125 <em data-effect="italics">M</em>。每经过 6.00 h，H<sub>2</sub>O<sub>2</sub> 浓度便减半。过氧化氢分解是一级反应，且可以证明一级反应的半衰期与反应物浓度无关；而其他级数的反应，其半衰期取决于反应物浓度。</p>',
 'blk-00039':'<h4 data-type="title">一级反应</h4>',
 'fs-idp162624':'<p id="fs-idp162624">由积分速率方程可推导出一级反应半衰期与速率常数之间的关系：</p>',
 'fs-idp123084256':'<p id="fs-idp123084256">将这些量代入重排后的积分速率方程并化简，即得半衰期方程：</p>',
 'fs-idm124479504':'<p id="fs-idm124479504">该方程描述了反应半衰期与速率常数 <em data-effect="italics">k</em> 之间预期的反比关系：反应越快，速率常数越大，半衰期越短；反应越慢，速率常数越小，半衰期越长。</p>',
 'blk-00041':'<h4 data-type="title">用半衰期计算一级速率常数</h4>',
 'blk-00043':'<h4 data-type="title">解答</h4>',
 'blk-00045':'<h4 data-type="title">检验你的学习</h4>',
 'blk-00047':'<h4 data-type="title">二级反应</h4>',
 'fs-idm67735584':'<p id="fs-idm67735584">按照与一级反应相同的方法，可由二级反应的积分速率方程推导出半衰期与速率常数、初始浓度之间的关系：</p>',
 'fs-idp69132640':'<p id="fs-idp69132640">或</p>',
 'fs-idp8098000':'<p id="fs-idp8098000">令 <em data-effect="italics">t</em> = <em data-effect="italics">t</em><sub>1/2</sub></p>',
 'fs-idm25226832':'<p id="fs-idm25226832">将 [<em data-effect="italics">A</em>]<sub><em data-effect="italics">t</em></sub> 定义为 [<em data-effect="italics">A</em>]<sub>0</sub> 的一半</p>',
 'fs-idm148624880':'<p id="fs-idm148624880">再代入积分速率方程并化简：</p>',
 'blk-00049':'<h4 data-type="title">零级反应</h4>',
 'fs-idm187241520':'<p id="fs-idm187241520">与其他级数一样，零级反应的半衰期方程也可由积分速率方程推导：</p>',
 'fs-idm115295344':'<p id="fs-idm115295344">与所有级数一样，零级反应的半衰期与其速率常数成反比；不过零级反应的半衰期随初始浓度增大而增大。</p>',
 'fs-idm22269120':'<p id="fs-idm22269120">零级、一级、二级反应的微分与积分速率方程及相应半衰期汇总于<a href="12-4-integrated-rate-laws#fs-idm117482272" class="autogenerated-content" aria-label="查看表 12.2">表 12.2</a>。</p>',
 'blk-00051':'<h4 data-type="title">零级与二级反应的半衰期</h4>',
 'blk-00053':'<h4 data-type="title">解答</h4>',
 'blk-00055':'<h4 data-type="title">检验你的学习</h4>',
}
def fill(bid, s):
    ms = re.findall(r'<span class="os-math-in-para"><math[\s\S]*?</math></span>', by[bid]['en'])
    assert len(ms) == s.count('@@M@@'), (bid, len(ms), s.count('@@M@@'))
    for m in ms: s = s.replace('@@M@@', m, 1)
    return f'<p id="{bid}">{s}</p>'
zh['fs-idp68803280']=fill('fs-idp68803280','该“二聚”反应在一定条件下为二级反应，速率常数为 5.76 @@M@@ 10<sup>−2</sup> L mol<sup>−1</sup> min<sup>−1</sup>。若丁二烯初始浓度为 0.200 <em data-effect="italics">M</em>，10.0 min 后浓度是多少？')
zh['fs-idm25993952']=fill('fs-idm25993952','该方程中已知三个量：[<em data-effect="italics">A</em>]<sub>0</sub> = 0.200 mol/L，<em data-effect="italics">k</em> = 5.76 @@M@@ 10<sup>−2</sup> L/mol/min，<em data-effect="italics">t</em> = 10.0 min，故可解出第四个量 [<em data-effect="italics">A</em>]：')
zh['fs-idm67290896']=fill('fs-idm67290896','二级反应的 @@M@@ 对 <em data-effect="italics">t</em> 图为直线，斜率为 <em data-effect="italics">k</em>，<em data-effect="italics">y</em> 截距为 @@M@@。若图不是直线，则反应不是二级。')
for bid in ['fs-idm190212352','fs-idp69115360','fs-idm339836784','fs-idp122966448']:
    zh[bid]=fill(bid, zh[bid][len('<p id="'+bid+'">'):-4])
zh['fs-idp33747664']=fill('fs-idp33747664','引入半衰期定义（记作 @@M@@），要求此时 <em data-effect="italics">A</em> 的浓度为其初始浓度的一半：@@M@@ @@M@@')
zh['fs-idp132272768']=fill('fs-idp132272768','将时间与浓度限定为半衰期所定义的值：@@M@@ 与 @@M@@ 代入零级积分速率方程，得：')

# Table 12.2 localized (preserve math)
en_tbl = by['fs-idm117482272']['en']
tbl = en_tbl
for en,zhn in [('>Zero-Order<','>零级<'),('>First-Order<','>一级<'),('>Second-Order<','>二级<'),
               ('>rate law<','>速率方程<'),('>units of rate constant<','>速率常数单位<'),
               ('>integrated rate law<','>积分速率方程<'),('>plot needed for linear fit of rate data<','>速率数据线性拟合所需作图<'),
               ('>relationship between slope of linear plot and rate constant<','>直线斜率与速率常数的关系<'),
               ('>half-life<','>半衰期<'),('>vs. <','> 对 <'),('−slope','−斜率'),('slope','斜率'),
               ('data-summary="This table contains four columns','data-summary="本表包含四列')]:
    tbl = tbl.replace(en, zhn)
zh['fs-idm117482272']=tbl

FIG={
 'CNX_Chem_12_04_FrstOKin':'ln[H<sub>2</sub>O<sub>2</sub>] 与时间呈线性关系，说明过氧化氢分解为一级反应。',
 'CNX_Chem_12_04_2OrdKin':'两幅图分别给出 C<sub>4</sub>H<sub>6</sub> 二聚反应的一级与二级作图；二级作图（右）呈线性趋势，表明反应遵循二级动力学。',
 'CNX_Chem_12_04_AmDecomK':'氨在钨（W）表面分解为零级反应，而在石英（SiO<sub>2</sub>）表面为一级反应。',
}
for k,v in FIG.items(): zh[k]=localize_fig(by[k]['en'],caption_zh=v)
save(slug,'12.4 积分速率方程',zh)
