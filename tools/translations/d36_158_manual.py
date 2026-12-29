# -*- coding: utf-8 -*-
"""D36-158: curated manual translations for blocks not covered by the corpus, plus quality fixes."""

MANUAL = {
'12-introduction': {
 'fs-idp234888272': '化学的诸多能力之一，是预测某一过程在给定条件下是否会发生。热力学研究化学与物理过程中能量与功的关系，它让我们能够判断某一变化是自发还是非自发——自发变化在适当条件下无需持续外界干预即可发生；非自发变化则必须借助外界持续输入能量才能进行。本章将探讨用于作出这类判断的热力学判据。',
},
'12-summary': {
 'fs-idp119937936': '化学与物理过程在一定条件下具有沿某一方向自然发生的趋势。自发过程无需外界持续输入能量即可发生，而非自发过程则需要这样的能量输入。经历自发过程的系统，其能量可能增加也可能减少，但系统内物质和／或能量的分布方式必然发生改变。',
 'fs-idm12417328': '熵（<em data-effect="italics">S</em>）是一种状态函数，可与系统的微观状态数（系统可能的排布方式数）以及可逆热与开尔文温度之比相联系。它可视为系统中物质和／或能量分散或分布程度的度量，常被描述为系统“无序度”的表征。',
 'fs-idm1916912': '对给定物质，熵随相态而变化：<em data-effect="italics">S</em><sub>固体</sub> &lt; <em data-effect="italics">S</em><sub>液体</sub> &lt; <em data-effect="italics">S</em><sub>气体</sub>。在给定温度下，对处于相同物理状态的不同物质，较重的原子或较复杂的分子通常熵更大。系统受热以及形成溶液时，熵都会增大。利用这些规律可以判断熵变Δ<em data-effect="italics">S</em>的正负号。',
 'fs-idp116042384': '热力学第二定律指出，自发过程使宇宙的熵增加，即 <em data-effect="italics">S</em><sub>univ</sub> &gt; 0。若 Δ<em data-effect="italics">S</em><sub>univ</sub> &lt; 0，则该过程非自发；若 Δ<em data-effect="italics">S</em><sub>univ</sub> = 0，则系统处于平衡。热力学第三定律将 0 K 下完美纯净晶体的熵定为零。此时晶体只有一种微观状态（<em data-effect="italics">W</em> = 1），故 <em data-effect="italics">S</em> = <em data-effect="italics">k</em> ln <em data-effect="italics">W</em> = 0。',
 'fs-idm197297904': '吉布斯自由能（<em data-effect="italics">G</em>）是仅用系统自身量定义的状态函数，可用于预测过程的自发性。计算自由能变化有多种可行的方法。',
},
'13-introduction': {
 'page_4c2a35c8-ed8c-429c-9e49-25e0d3003bdc_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_4c2a35c8-ed8c-429c-9e49-25e0d3003bdc_titlecreatedbycookbook" data-rex-keep="true">引言</h2>',
 'fs-idp51855856': '想象一片满是日光浴者和游泳者的海滩。晒太阳的人觉得太热时，便进入海浪中游泳降温；游泳者游累后，便回到沙滩休息。只要往返海滩与海水的速率相等，沙滩上和水中的人数就保持不变，形成动态平衡。同样，当可逆化学反应的正反应速率与逆反应速率相等时，反应物与产物的浓度也保持不变，体系达到化学平衡。',
 'fs-id1167299508841': '现在我们已经充分理解了化学与物理变化，可据此判断任一给定过程：',
 'fs-id1167296136723': '<ol id="fs-id1167296136723" type="1">\n<li>该过程是吸热还是放热</li>\n<li>该过程伴随着熵的增加还是减小</li>\n<li>该过程是自发的、非自发的，还是我们所说的处于平衡的过程</li></ol>',
 'fs-id1167299569802': '回顾可知，当某反应的 Δ<em data-effect="italics">G</em> 为零时，我们认为自由能变化为零，即没有可用于做有用功的自由能。这是否意味着 Δ<em data-effect="italics">G</em> = 0 的反应完全停止？并非如此。正如动态平衡中正向与逆向过程仍在以相等速率持续进行一样，处于平衡的过程同样如此。Δ<em data-effect="italics">G</em> = 0 仅说明系统已无净变化趋势。',
 'fs-id1167296156886': '在下面的说明中，我们用 <em data-effect="italics">Q</em> 泛指任一反应物或产物的浓度或压强。当反应物与产物的浓度和压强都处于平衡值时，<em data-effect="italics">Q</em> 称为平衡常数 <em data-effect="italics">K</em>。',
 'fs-id1167296157132': '现在考察自由能变化与平衡常数之间的联系。基本关系式为：',
 'fs-id1167296157399': '我们还知道，<em data-effect="italics">K</em> 的表达式在非平衡条件下可作为反应商 <em data-effect="italics">Q</em> 使用。此处的定义关系为',
 'blk-00005': '不带右上标时，Δ<em data-effect="italics">G</em> 可对任意一组浓度计算求得。',
 'fs-id1167299731582': '注意，由于 <em data-effect="italics">Q</em> 是产物与反应物的质量作用比，反应由左向右进行时，随着反应物浓度减小，产物浓度增加，直至 <em data-effect="italics">Q = K</em>，此时 Δ<em data-effect="italics">G</em> 变为零：<span data-type="newline"><br></span>\n<span class="os-math-in-para">0 = Δ<em data-effect="italics">G</em>° + <em data-effect="italics">RT</em> ln <em data-effect="italics">K</em></span>，这一关系可化简为 <em data-effect="italics">Q</em> 与 <em data-effect="italics">K</em> 的定义联系。',
 'fs-id1167299679770': '因此，可以清楚地看到：当反应趋近平衡时，Δ<em data-effect="italics">G</em> 的值趋于零。',
 'fs-id1167299786035': '现在，回想 Δ<em data-effect="italics">G</em>° 与 Δ<em data-effect="italics">H</em>° 符号之间的联系：',
 'blk-00007': '<table data-id="fs-id1167299748444" class="unnumbered unstyled" data-summary="." data-label="" role="presentation">\n  <tbody>\n<tr>\n  <td>Δ<em data-effect="italics">H</em>°</td>\n  <td>Δ<em data-effect="italics">S</em>°</td>\n  <td>结果</td>\n</tr>\n<tr>\n  <td>负</td>\n  <td>正</td>\n  <td>总是自发</td>\n</tr>\n<tr>\n  <td>正</td>\n  <td>负</td>\n  <td>永不自发</td>\n</tr>\n<tr>\n  <td>正</td>\n  <td>正</td>\n  <td>高温下自发</td>\n</tr>\n<tr>\n  <td>负</td>\n  <td>负</td>\n  <td>低温下自发</td>\n</tr>\n</tbody>\n</table>',
 'blk-00009': '只有最后两种情形存在一个临界点，使过程由自发转为非自发（或相反）；在这些情形下，变化发生时过程必定经过平衡。自由能变化与平衡常数之间的联系是一个重要概念，我们将在后续各节中进一步展开。平衡过程的自由能变化为零，而过程偏离这一零点便会产生重新建立平衡的驱动力，这一事实是理解化学反应与相变行为的基础。',
},
'13-summary': {
 'fs-idp125631520': '当正向与逆向过程以相等速率进行时，可逆反应即处于平衡。化学平衡是动态过程，其特征是反应物与产物物种的量保持恒定。',
 'fs-idp116522496': '均相平衡是指所有组分处于同一相的平衡；多相平衡是指组分分布在两个或两个以上相中的平衡。',
 'fs-idp7945600': '处于平衡的系统可因温度、浓度以及在某些情况下体积与压强的改变而受到扰动。系统对这些扰动的响应由勒夏特列原理描述：受到扰动平衡系统会向着抵消扰动并重新建立平衡的方向移动。催化剂能同时加快可逆过程正、逆两个方向的反应速率，从而加快达到平衡的速率，但并不改变平衡组成。',
 'fs-idp273866592': '计算平衡常数和／或平衡浓度对许多实际应用都有价值。使用初始浓度（Initial）、浓度变化量（Change）与平衡浓度（Equilibrium）（缩写为 ICE）的数学策略，适用于多类平衡计算。我们还知道，Δ<em data-effect="italics">G</em> 为负值表示过程自发；Δ<em data-effect="italics">G</em> 为正值表示过程非自发；Δ<em data-effect="italics">G</em> = 0 表示系统处于平衡。',
},
'14-summary': {
 'fs-idp58752272': '水溶液中水合氢离子与氢氧根离子的浓度通常分别用对数形式的 pH 与 pOH 值表示。在 25 °C 时，水的自偶电离平衡要求任何水溶液中 pH 与 pOH 之和等于 14。溶液中水合氢离子与氢氧根离子的相对浓度决定其酸碱性：酸性（[H<sub>3</sub>O<sup>+</sup>] &gt; [OH<sup>−</sup>]）、碱性（[H<sub>3</sub>O<sup>+</sup>] &lt; [OH<sup>−</sup>]）或中性（[H<sub>3</sub>O<sup>+</sup>] = [OH<sup>−</sup>]）。',
 'fs-idm223364480': '酸与碱的相对强弱反映在其电离常数的大小上：酸或碱越强，其电离常数越大。共轭酸碱对的强弱之间存在互反关系：酸越强，其共轭碱越弱。水对溶于其中的酸或碱起拉平效应，与之完全反应生成水特有的水合氢离子和氢氧根离子（即水中能存在的最强酸与最强碱）。',
 'fs-idp3314288': '组成盐的离子可能具有酸性或碱性，溶于水时电离从而产生酸性或碱性溶液。酸性阳离子通常是弱碱的共轭酸，碱性阴离子通常是弱酸的共轭碱。许多金属离子溶于水时与水分子键合，生成可充当酸的配离子。',
 'fs-idm21286928': '含有一个以上可电离质子的酸称为多元酸。这类酸发生分步电离反应，每次只转移一个质子。多元酸的电离常数随每一步依次减小；这种减小通常足够大，使得可以分别处理各步进行简单的平衡计算。',
 'fs-idm115041904': '含有可观量弱共轭酸碱对的溶液称为缓冲溶液。加入少量酸或碱时，缓冲溶液的 pH 仅发生微小变化。加入大量酸或碱则可能超过缓冲容量，耗尽其中一种共轭组分，使缓冲作用失效。',
 'fs-idp77329840': '酸碱滴定的滴定曲线通常以 pH 对加入滴定剂体积作图。这些曲线有助于选择合适的酸碱指示剂，从而准确判断滴定终点。',
},
'15-introduction': {
 'fs-idm92459840': '矿物萤石 CaF<sub>2</sub>（<a href="15-introduction#CNX_Chem_15_00_Fluorite" class="autogenerated-content">图 15.1</a>）是氟的主要来源。它在自然界中以晶体形式存在，其溶解度受溶液中离子平衡的控制。本章将把前面建立的平衡原理推广到其他反应类别：沉淀与溶解平衡、路易斯酸碱以及多重平衡。',
},
}

MANUAL.setdefault('11-5-colloids', {}).update({
 'CNX_Chem_11_05_oilspill': '<div class="os-figure" id="CNX_Chem_11_05_oilspill"><figure data-id="CNX_Chem_11_05_oilspill" class="ui-has-child-figcaption">\n<span data-type="media" id="fs-idm61187488" data-alt="图 a 为一幅卫星图像，插图指出美国南部墨西哥湾沿岸；图 b 为一架飞机向受油污污染的水面喷洒药剂的照片；图 c 为一个由 6 个黑色碳原子、2 个红色氧原子和 14 个白色氢原子组成的分子。">\n<button type="button" aria-label="点击放大：图 a 为一幅卫星图像，插图指出美国南部墨西哥湾沿岸；图 b 为一架飞机向受油污污染的水面喷洒药剂的照片；图 c 为一个由 6 个黑色碳原子、2 个红色氧原子和 14 个白色氢原子组成的分子。" class="image-button-wrapper"><img src="/apps/image-cdn/v1/f=webp/apps/archive/20260604.144757/resources/5df171fe901b0d74f9b3b552990cea276827c96a" data-media-type="image/jpeg" alt="图 a 为一幅卫星图像，插图指出美国南部墨西哥湾沿岸；图 b 为一架飞机向受油污污染的水面喷洒药剂的照片；图 c 为一个由 6 个黑色碳原子、2 个红色氧原子和 14 个白色氢原子组成的分子。"></button>\n<span class="os-caption-container"><span class="os-title-label">图 </span><span class="os-number">11.34</span><span class="os-divider"> </span><span class="os-caption">“深水地平线”漏油事件中的分散剂应用：(a) 美国国家航空航天局卫星图像显示墨西哥湾浮油；(b) 飞机喷洒分散剂 Corexit；(c) 2-丁氧基乙醇的分子结构。（图片来源 a：“NASA, FT2, demis.nl”/Wikimedia Commons 修改；b：“NASA/MODIS Rapid Response Team”/Wikimedia Commons 修改）</span></span>\n</figure></div>',
 'fs-idm87795520': '<p id="fs-idm87795520">1857 年制备的一些金溶胶至今仍保持完整（粒子未聚结沉降），这说明许多胶体具有长期稳定性。</p>',
 'fs-idm168546112': '<p id="fs-idm168546112">弗雷德里克·科特雷尔（Frederick Cottrell）1877 年生于加利福尼亚州奥克兰，自幼如饥似渴地阅读教科书，16 岁便从高中毕业。随后他进入加州大学伯克利分校，三年内取得学士学位。他将在奥克兰高中任化学教师时1200美元年薪中省下的钱用于赴柏林师从诺贝尔奖得主雅各布斯·亨里克斯·范特霍夫、赴莱比锡师从另一位诺贝尔奖得主威廉·奥斯特瓦尔德攻读化学。获得物理化学博士学位后，他回到美国在加州大学伯克利分校任教。他还曾担任杜邦公司顾问，期间发明了静电除尘器——一种通过去除空气中胶体粒子来抑制空气污染的设备。科特雷尔将发明收益用于资助一家非营利研究机构，以支持科学研究。</p>',
 'fs-idm105104': '<p id="fs-idm105104">果胶是来自果汁的一种碳水化合物，是制作果冻的重要成胶物质。硅胶是水合二氧化硅的胶体分散系，由稀盐酸加入稀硅酸钠溶液制得。便携式固体燃料凝胶（Canned Heat）则是将酒精与醋酸钙饱和水溶液混合制成的可燃凝胶。</p>',
})

MANUAL.setdefault('13-3-shifting-equilibria-le-chateliers-principle', {}).update({
 
 'fs-idm216311520': '<p id="fs-idm216311520">若加入反应物（使反应商的分母增大）或移去产物（使分子减小），则 <em data-effect="italics">Q<sub>c</sub></em> &lt; <em data-effect="italics">K<sub>c</sub></em>，平衡向右移动。注意，引起这一扰动的三种不同方式会使平衡混合物的组成产生不同变化：若加入 H<sub>2</sub>，右移将消耗 I<sub>2</sub> 并生成 HI，重新建立平衡时混合物中 H<sub>2</sub> 和 HI 的浓度高于此前，而 I<sub>2</sub> 浓度较低；若加入 I<sub>2</sub>，新平衡混合物中 I<sub>2</sub> 和 HI 浓度较高而 H<sub>2</sub> 浓度较低；最后，若移去 HI，新平衡混合物中 H<sub>2</sub> 和 I<sub>2</sub> 浓度较高而 HI 浓度较低。尽管组成不同，扰动前后平衡常数的值仍相同（依据质量作用定律）。同样的逻辑也适用于移去反应物或加入产物的扰动，此时 <em data-effect="italics">Q<sub>c</sub></em> &gt; <em data-effect="italics">K<sub>c</sub></em>，平衡向左移动。</p>',
 'fs-idm185045808': '<p id="fs-idm185045808">打开碳酸饮料容器时，加压的 CO<sub>2</sub> 从顶部空间逸出，可听到嘶嘶声。这使溶解平衡向左移动，导致溶解的 CO<sub>2</sub> 浓度降低，并继而引起水解与电离平衡同样向左移动。对消费者而言幸运的是，溶解平衡通常重新建立得较慢，因此饮料仍能在溶解二氧化碳浓度足以保持可口风味时被享用。一旦各平衡重新建立，CO<sub>2</sub>(<em data-effect="italics">aq</em>) 浓度便显著降低，饮料便呈现俗称“跑气”的特殊口感。</p>',
 'fs-idp156642144': '<p id="fs-idp156642144">升高系统温度相当于增加某反应物的量，因此平衡向右移动；降低系统温度同样会使平衡向左移动。对于放热过程，热可视为反应的产物，因而观察到相反的温度依赖性。</p>',
})

MANUAL.setdefault('14-6-buffers', {}).update({
 'fs-idm103629216': '<p id="fs-idm103629216"><span data-type="term" id="term-00002" group-by="b">缓冲容量</span>是指向一定体积的缓冲溶液中加入酸或碱、直至 pH 发生显著变化（通常为一个单位）之前所能加入的量。缓冲容量取决于缓冲混合物中弱酸及其共轭碱的含量。例如，1 L 含 1.0 M 乙酸与 1.0 M 乙酸钠的溶液，其缓冲容量大于 1 L 含 0.10 M 乙酸与 0.10 M 乙酸钠的溶液，尽管两者 pH 相同。前一种溶液缓冲容量更大，是因为它含有更多的乙酸与乙酸根离子。</p>',
 'fs-idp65661488': '<p id="fs-idp65661488">因此，加入的强酸或强碱被有效转化为缓冲对中弱得多的酸或碱（H<sub>3</sub>O<sup>+</sup> 转化为 H<sub>2</sub>CO<sub>3</sub>，OH<sup>−</sup> 转化为 HCO<sub>3</sub><sup>−</sup>）。人体血液的 pH 因而维持在非常接近该缓冲对 pKa 所决定的数值，本例中为 7.35。血液 pH 的正常波动通常小于 0.1，而 pH 变化达到 0.4 或更大很可能致命。</p>',
 'fs-idp6637456': '<p id="fs-idp6637456">卡尔·阿尔伯特·哈塞尔巴尔赫（Karl Albert Hasselbalch，1874–1962）是丹麦医生兼化学家。1904 年，他与克里斯蒂安·玻尔（Christian Bohr）合著论文描述了玻尔效应：血液中血红蛋白结合氧的能力与血液酸度及二氧化碳浓度呈反向关系。pH 标度由另一位丹麦人瑟伦森（Sørensen）于 1909 年提出；1912 年，哈塞尔巴尔赫发表了血液 pH 的测量数据。1916 年，哈塞尔巴尔赫用对数形式表达亨德森方程，与 pH 的对数标度相一致，由此诞生了亨德森-哈塞尔巴尔赫方程。</p>',
 'fs-idm136676864': '<p id="fs-idm136676864">运动时肌肉中会产生乳酸。乳酸进入血液后被 HCO<sub>3</sub><sup>−</sup> 离子中和，生成 H<sub>2</sub>CO<sub>3</sub>。随后酶加速过量碳酸分解为二氧化碳和水，经呼吸排出体外。事实上，除了碳酸盐缓冲系统对血液 pH 的调节作用外，人体还借助呼吸调节血液 pH：若血液 pH 下降过多，呼吸加深加快便通过肺部排出 CO<sub>2</sub>，推动平衡使 [H<sub>3</sub>O<sup>+</sup>] 降低；若血液碱性过强，呼吸变缓则使血中 CO<sub>2</sub> 浓度升高，推动平衡向相反方向移动，使 [H<sup>+</sup>] 增大，恢复适宜的 pH。</p>',
})

MANUAL.setdefault('14-introduction', {}).update({
 'fs-idp162964256': '<p id="fs-idp162964256">液态水对地球上的生命至关重要，而涉及水特征离子 H<sup>+</sup> 与 OH<sup>−</sup> 的化学在自然界与社会中随处可见。如本书前文所述，酸碱化学涉及氢离子由给予体（酸）向接受体（碱）的转移。这些 H<sup>+</sup> 转移反应是可逆的，酸碱体系所建立的平衡在从天坑形成（<a href="14-introduction#CNX_Chem_14_00_Sinkhole" class="autogenerated-content">图 14.1</a>）到人体氧气输送等各种现象中都起着关键作用。本章将进一步探讨酸碱化学，重点讨论这一重要反应类别的平衡问题。</p>',
})

MANUAL.setdefault('12-4-free-energy', {}).update({
 'fs-idm236757664': '<p id="fs-idm236757664">然而，如本章前文所述，这样的条件并不现实。此外，用于从自发过程提取功的技术（如电池）效率绝不可能达到 100%，因此这些过程实际所做的功总小于理论最大值。类似的推理也适用于非自发过程：其自由能变化表示为使该过程发生而必须对系统所做的最小功。</p>',
 'fs-idm243247344': '<p id="fs-idm243247344">上述利用生成自由能计算反应自由能变化的方法之所以可行，是因为 Δ<em data-effect="italics">G</em> 是状态函数；此法类似于用 Hess 定律计算焓变（见热化学章节）。以水的汽化为例：</p>',
 'fs-idm243360800': '<p id="fs-idm243360800">此法也可用于通过将非自发反应与自发反应耦合而使前者得以发生的情形。例如，由硫化锌制取金属锌在热力学上是不利的，其 Δ<em data-effect="italics">G</em>° 为正值：</p>',
})

MANUAL.setdefault('13-1-chemical-equilibria', {}).update({
 'fs-idm323556016': '<p id="fs-idm323556016">反应开始时（<em data-effect="italics">t</em> = 0），反应物 N<sub>2</sub>O<sub>4</sub> 的浓度有限，而产物 NO<sub>2</sub> 的浓度为零，故正反应以有限速率进行，逆反应速率为零。随时间推移，N<sub>2</sub>O<sub>4</sub> 被消耗、浓度下降，NO<sub>2</sub> 生成、浓度上升（<a href="13-1-chemical-equilibria#CNX_Chem_13_01_equilibrium" class="autogenerated-content">图 13.2 b</a>）。反应物浓度降低使正反应速率减慢，产物浓度升高使逆反应速率加快（图 13.2 c）。这一过程持续进行，直到正、逆反应速率相等，此时反应达到平衡，其特征是反应物与产物浓度保持恒定（图 13.2 b 与图 13.2 c 中的阴影区域）。需要强调的是，化学平衡是动态的：处于平衡的反应并未“停止”，而是正、逆两个方向仍以相同速率进行。这种动态本质对于理解本章及后续各章所讨论的平衡行为至关重要。</p>',
})

MANUAL.setdefault('14-7-acid-base-titrations', {}).update({
 'fs-idm224614176': '<p id="fs-idm224614176"><a href="14-7-acid-base-titrations#CNX_Chem_14_07_titration2" class="autogenerated-content">图 14.20</a> 中弱酸滴定曲线表明，三种指示剂中只有一种适用于终点判断。若在此滴定中使用甲基橙，溶液会在较大的体积区间（0–6 mL）内缓慢地由红变橙再变黄，在到达等量点（25 mL）之前很久就已完成变色。若使用石蕊，变色从加入 7–8 mL 滴定剂后开始，并在等量点前不久结束。而酚酞的变色区间恰好覆盖了等量点处 pH 的突跃：在等量点附近极小的体积区间内，可观察到由无色变为粉红色的敏锐变色。</p>',
})

MANUAL.setdefault('12-2-entropy', {}).update({
 'fs-idm305735232': '<p id="fs-idm305735232">使用<a href="http://openstax.org/l/16freemotion" target="_blank" rel="noopener nofollow" aria-label="打开交互式模拟">交互式模拟器</a>，可直观观察若干不同原子与分子中粒子位置及运动自由度对物理状态和温度的依赖关系。</p>',
 'fs-idm140480768': '<p id="fs-idm140480768">(a) 正；固体溶解使溶液中可自由移动的离子增多。(b) 负；液体变为排列更有序的固体。(c) 正；较为有序的固体变为气体。(d) 正；气态物种的量净增加。</p>',
})

MANUAL.setdefault('13-2-equilibrium-constants', {}).update({
 'fs-idp96400256': '<p id="fs-idp96400256">(a) <em data-effect="italics">Q<sub>c</sub></em> = 6.45 × 10<sup>3</sup>，正向。(b) <em data-effect="italics">Q<sub>c</sub></em> = 0.23，逆向。(c) <em data-effect="italics">Q<sub>c</sub></em> = 0，正向。</p>',
})
