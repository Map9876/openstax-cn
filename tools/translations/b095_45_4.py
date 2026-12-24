# -*- coding: utf-8 -*-
from b095_core import load, save, text_nodes, p, ul, fig, tab, abstract

slug = '45-4-population-dynamics-and-regulation'
B = {b['id']: b['en'] for b in load(slug)['blocks']}
Z = {
 'title-45-4-population-dynamics-and-regulation': text_nodes(B['title-45-4-population-dynamics-and-regulation'], ['45 种群动态与调节']),
 'page_2ca2c793-cfda-45e7-bd68-771bea4e1cf6_titlecreatedbycookbook': text_nodes(B['page_2ca2c793-cfda-45e7-bd68-771bea4e1cf6_titlecreatedbycookbook'], ['45.4', '种群动态与调节']),
 'blk-00001': text_nodes(B['blk-00001'], ['密度制约调节']),
 'blk-00003': text_nodes(B['blk-00003'], ['非密度制约调节及其与密度制约因素的相互作用']),
 'blk-00005': text_nodes(B['blk-00005'], ['猛犸象为何灭绝？']),
 'blk-00007': text_nodes(B['blk-00007'], ['<em data-effect="italics">K</em> 选择与 <em data-effect="italics">r</em> 选择物种的生活史']),
 'blk-00009': text_nodes(B['blk-00009'], ['生活史的现代理论']),
 'blk-00011': text_nodes(B['blk-00011'], ['脚注']),
}
A = abstract('学完本节后，你将能够：', [
 '举例说明生境的环境容纳量可能如何变化',
 '比较并对比密度制约调节与非密度制约调节，并举例说明',
 '举出野生动物种群中指数增长与逻辑斯谛增长的例子',
 '描述自然选择与环境适应如何导致特定生活史格局的演化',
])
Z['abstract-1'], Z['abstract-2'] = A['abstract-1'], A['abstract-2']
Z['para-00001'] = p(B['para-00001'], '学完本节后，你将能够：')
Z['list-00001'] = ul(B['list-00001'], A['abstract-2'] and [
 '举例说明生境的环境容纳量可能如何变化',
 '比较并对比密度制约调节与非密度制约调节，并举例说明',
 '举出野生动物种群中指数增长与逻辑斯谛增长的例子',
 '描述自然选择与环境适应如何导致特定生活史格局的演化',
])
Z['fs-idm41957168'] = p(B['fs-idm41957168'], '种群增长的逻辑斯谛模型虽然在许多自然种群中有效且是有用的模型，但它只是对真实世界种群动态的简化。该模型隐含假设环境容纳量不变，而事实并非如此。环境容纳量逐年变化：例如有些夏季炎热干燥，另一些则寒冷潮湿；在许多地区，冬季的环境容纳量远低于夏季。此外，地震、火山和火灾等自然事件会改变环境，从而改变其容纳量。再者，种群通常并非孤立存在，它们会参与种间竞争，即与其他物种共享环境并争夺相同资源。这些因素对于理解特定种群如何增长同样重要。')
Z['fs-idm114798496'] = p(B['fs-idm114798496'], '自然界以多种方式调节种群增长。这些方式分为密度制约因素（某时刻种群密度影响增长率和死亡率）和非密度制约因素（无论种群密度如何都影响死亡率）。注意，前一类因素对种群的作用取决于因素开始作用时的种群密度。保护生物学家希望同时理解这两类因素，因为这有助于管理种群、防止灭绝或种群过剩。')
Z['fs-idm87430832'] = p(B['fs-idm87430832'], '大多数密度制约因素属生物因素，包括捕食、种间和种内竞争、废物积累以及寄生虫等引起的疾病。通常种群越密集，死亡率越高。例如，在种内和种间竞争期间，个体的繁殖率往往降低，从而减缓种群增长。此外，猎物密度低会增加捕食者的死亡率，因为捕食者更难找到食物来源。')
Z['fs-idm21187472'] = p(B['fs-idm21187472'], '密度制约调节的一个例子见图 45.11，来自针对人及其他哺乳动物寄生虫——人蛔虫（Ascaris lumbricoides）的研究。<sup id="footnote-ref1" data-type="footnote-number"><a href="45-4-population-dynamics-and-regulation#fs-idm16051536" role="doc-noteref" epub:type="noteref" aria-label="前往脚注 3" data-type="footnote-link">3</a></sup> 寄生虫种群越密集，繁殖力越低：所含虫卵越少。一种可能解释是，在更密集的种群中（因资源有限）雌虫体型更小，而较小雌虫产卵更少。这一假说在 2009 年的研究中得到检验并被否定，该研究显示雌虫体重并无影响。<sup id="footnote-ref2" data-type="footnote-number"><a href="45-4-population-dynamics-and-regulation#fs-idm92850624" role="doc-noteref" epub:type="noteref" aria-label="前往脚注 4" data-type="footnote-link">4</a></sup> 该生物繁殖力密度制约的真正原因仍不清楚，有待进一步研究。').replace('aria-label="View Figure 45.11"', 'aria-label="查看图 45.11"').replace('>Figure 45.11</a>', '>图 45.11</a>')
Z['fig-ch45_04_01'] = fig(B['fig-ch45_04_01'],
 '在该线虫种群中，繁殖力（虫卵数）随种群密度增加而下降。<sup id="footnote-ref3" data-type="footnote-number"><a href="45-4-population-dynamics-and-regulation#fs-idm216780800" role="doc-noteref" epub:type="noteref" aria-label="前往脚注 5" data-type="footnote-link">5</a></sup>',
 '以虫数为横轴、每只雌虫产卵数为纵轴的繁殖力曲线：起初迅速下降，在 30 至 50 条虫之间趋于平稳。')
Z['fs-idm212800768'] = p(B['fs-idm212800768'], '许多通常为物理或化学性质的因素（非生物因素）会不受种群密度影响地改变种群死亡率，包括天气、自然灾害和污染。一只鹿可能因森林火灾而死，无论该区域恰好有多少只鹿。无论种群密度高低，其存活概率相同。严寒的冬季天气也一样。')
Z['fs-idm180301888'] = p(B['fs-idm180301888'], '在真实情境中，种群调节非常复杂，密度制约因素与非密度制约因素会相互作用。一个密集种群若因某种环境因素以非密度制约方式减少，其恢复方式与稀疏种群不同。例如，受严冬影响的鹿群，若剩余可用于繁殖的鹿更多，恢复得就更快。')
Z['eip-322'] = p(B['eip-322'], '人们很容易在 6500 万年前恐龙为何灭绝的讨论中迷失方向：是撞击在现代墨西哥海岸附近的陨石所致，还是某种尚未明了的长期气候周期？科学家仍在持续探索这些及其他假说。')
Z['fs-idm258113408'] = p(B['fs-idm258113408'], '猛犸象灭绝的时间要晚得多，当时它们与解剖学上和现代人无异的人类共享地球（图 45.12）。猛犸象在孤立岛屿种群中一直存活到公元前 1700 年左右。我们从西伯利亚及其他北方地区冰层中发现的冻尸了解到许多关于它们的知识。科学家已测定其至少 50% 的基因组，认为猛犸象与现代象的基因相似度达 98% 至 99%。').replace('aria-label="View Figure 45.12"', 'aria-label="查看图 45.12"').replace('>Figure 45.12</a>', '>图 45.12</a>')
Z['fig-ch45_04_02'] = fig(B['fig-ch45_04_02'],
 '三张图片包括：(a) 1916 年美国自然历史博物馆的猛犸象群壁画，(b) 世界上唯一一只标本猛犸象，藏于俄罗斯圣彼得堡动物学博物馆，(c) 2007 年在西伯利亚发现的、名为 Lyuba 的一月龄幼象。（图片来源：a：Charles R. Knight 修改；b：“Tanapon”/Flickr 修改；c：Matt Howry 修改）',
 '三幅猛犸象图像：为覆盖长毛、具长牙的象形动物；(a) 为雪中行走的猛犸象壁画，(b) 为博物馆展柜中的标本猛犸象，(c) 为展柜中的幼象木乃伊。')
Z['fs-idm224130976'] = p(B['fs-idm224130976'], '人们普遍认为气候变化与人类狩猎导致其灭绝。2008 年一项研究估计，气候变化使猛犸象的分布范围从 4.2 万年前的 300 万平方英里缩小到 6000 年前的 31 万平方英里。<sup id="footnote-ref4" data-type="footnote-number"><a href="45-4-population-dynamics-and-regulation#fs-idm14756560" role="doc-noteref" epub:type="noteref" aria-label="前往脚注 6" data-type="footnote-link">6</a></sup> 人类猎捕这些动物也有充分文献记载。2012 年一项研究表明，这些宏伟生物的灭绝并非由单一因素造成。<sup id="footnote-ref5" data-type="footnote-number"><a href="45-4-population-dynamics-and-regulation#fs-idm118270592" role="doc-noteref" epub:type="noteref" aria-label="前往脚注 7" data-type="footnote-link">7</a></sup> 除人类狩猎、气候变化和栖息地缩减外，这些科学家证明另一个重要因素是 2 万年前最后一个冰期人类经白令海峡迁徙至北美。')
Z['fs-idm133176480'] = p(B['fs-idm133176480'], '繁殖策略在生活史中起关键作用，但无法解释资源有限和竞争等重要因素。用这些因素对种群增长的调节，可以引入种群生物学中的一个经典概念：<em data-effect="italics">K</em> 选择物种与 <em data-effect="italics">r</em> 选择物种。')
Z['fs-idm74640608'] = p(B['fs-idm74640608'], '这一概念涉及物种的繁殖策略、生境和行为，尤其是获取资源与照料幼体的方式，也包括寿命和存活因素。种群生物学家将物种归为 <em data-effect="italics">K</em> 选择与 <em data-effect="italics">r</em> 选择两大类，不过这两类实际上是一个连续谱的两端。')
Z['fs-idm76032816'] = p(B['fs-idm76032816'], '<em data-effect="italics">K</em> 选择物种是受稳定、可预测环境选择的物种。<em data-effect="italics">K</em> 选择物种的种群往往生活在接近环境容纳量的水平（故称 <em data-effect="italics">K</em> 选择），此时种内竞争激烈。这类物种后代少而大、妊娠期长，且常对后代提供长期照料（表 45.2）。虽然出生时体型较大，但后代相对无助且未发育成熟，到成年时必须发展出竞争自然资源的技能。对植物而言，科学家对亲代抚育的理解更宽泛：果实发育所需时间或在植株上留存的时间，决定了距离下一次繁殖事件的间隔。<em data-effect="italics">K</em> 选择物种的例子包括灵长类（含人类）、大象以及橡树等植物（图 45.13a）。').replace('aria-label="View Table 45.2"', 'aria-label="查看表 45.2"').replace('>Table 45.2</a>', '>表 45.2</a>').replace('aria-label="View Figure 45.13"', 'aria-label="查看图 45.13"').replace('>Figure 45.13</a>', '>图 45.13</a>')
Z['fs-idm169833952'] = p(B['fs-idm169833952'], '橡树生长非常缓慢，平均需 20 年才结出第一批种子即橡子。单株可产生多达 5 万颗橡子，但发芽率低，因为许多橡子腐烂或被松鼠等动物吃掉。某些年份橡树会结出异常多的橡子，依橡树物种不同，这可能呈两年或三年的周期（<em data-effect="italics">r</em> 选择）。')
Z['fs-idm30441648'] = p(B['fs-idm30441648'], '由于橡树要长成大树并历经多年才开始结橡子，它将能量预算的很大比例投入生长和维持。树的高度和体型使其在争夺主要能量资源——阳光的竞争中压倒其他植物。此外，当它繁殖时，会产生大而富含能量的种子，这些种子利用自身能量储备迅速扎根成活（<em data-effect="italics">K</em> 选择）。')
Z['fs-idm115714080'] = p(B['fs-idm115714080'], '相比之下，<em data-effect="italics">r</em> 选择物种产生大量小型后代（故以 <em data-effect="italics">r</em> 命名，见表 45.2）。这种策略常见于不可预测或不断变化的环境。<em data-effect="italics">r</em> 选择动物不提供长期亲代抚育，后代出生时相对成熟且能自给自足。<em data-effect="italics">r</em> 选择物种的例子包括水母等海洋无脊椎动物以及蒲公英等植物（图 45.13b）。蒲公英种子小而借风远距离传播；同时产生大量种子，以确保至少部分落在适宜环境。落在不适宜环境中的种子因能量含量低而很难存活。注意，存活并不一定取决于种子自身储存的能量。').replace('aria-label="View Table 45.2"', 'aria-label="查看表 45.2"').replace('>Table 45.2</a>', '>表 45.2</a>').replace('aria-label="View Figure 45.13"', 'aria-label="查看图 45.13"').replace('>Figure 45.13</a>', '>图 45.13</a>')
Z['tab-ch45_04_01'] = tab(B['tab-ch45_04_01'],
 [['<em data-effect="italics">K</em> 选择物种的特征', ''], ['<em data-effect="italics">r</em> 选择物种的特征 ', '']],
 [['成熟晚'], ['成熟早'], ['寿命更长'], ['寿命更短'], ['亲代抚育更多'], ['亲代抚育更少'],
  ['竞争更激烈'], ['竞争较弱'], ['后代较少'], ['后代较多'], ['后代较大'], ['后代较小']])
Z['fig-ch45_04_03'] = fig(B['fig-ch45_04_03'],
 '(a) 大象寿命长、成熟晚、对少量后代提供长期亲代抚育，被视为 <em data-effect="italics">K</em> 选择物种。橡树产生许多不受亲代抚育的后代，但依据其长寿和晚熟也被归为 <em data-effect="italics">K</em> 选择物种。(b) 蒲公英和水母均成熟早、寿命短、产生大量无亲代抚育的后代，被视为 <em data-effect="italics">r</em> 选择物种。',
 'A 部分为 K 选择物种，展示橡树与大象照片；B 部分为 r 选择物种，展示蒲公英与水母照片。')
Z['blk-00013'] = ul(B['blk-00013'], [
 '3 N.A. Croll 等，“The Population Biology and Control of <em data-effect="italics">Ascaris lumbricoides</em> in a Rural Community in Iran”，《皇家热带医学与卫生学会会报》76 卷第 2 期（1982）：187–197，doi:10.1016/0035-9203(82)90272-3。',
 '4 Martin Walker 等，“Density-Dependent Effects on the Weight of Female <em data-effect="italics">Ascaris lumbricoides</em> Infections of Humans and its Impact on Patterns of Egg Production”，《寄生虫与媒介》2 卷第 11 期（2009 年 2 月），doi:10.1186/1756-3305-2-11。',
 '5 N.A. Croll 等，“The Population Biology and Control of <em data-effect="italics">Ascaris lumbricoides</em> in a Rural Community in Iran”，《皇家热带医学与卫生学会会报》76 卷第 2 期（1982）：187–197，doi:10.1016/0035-9203(82)90272-3。',
 '6 David Nogués-Bravo 等，“Climate Change, Humans, and the Extinction of the Woolly Mammoth”，《公共科学图书馆·生物学》6 卷（2008 年 4 月）：e79，doi:10.1371/journal.pbio.0060079。',
 '7 G.M. MacDonald 等，“Pattern of Extinction of the Woolly Mammoth in Beringia”，《自然·通讯》3 卷第 893 期（2012 年 6 月），doi:10.1038/ncomms1881。',
])
save(slug, '种群动态与调节', Z)
