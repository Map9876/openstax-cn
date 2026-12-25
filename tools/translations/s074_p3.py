# -*- coding: utf-8 -*-
"""S074 batch part 3: 14-4, 14-5, 14-6."""
import sys
sys.path.insert(0, 'tools/translations')
from s074_core import *

def cite_aria(b):
    b['zh'] = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至参考文献 \1"', b['zh'])
    b['zh'] = re.sub(r'aria-label="Go to Chapter (\d+): ([^"]+)"', r'aria-label="转至第 \1 章：\2"', b['zh'])

def para(b, zh):
    b['zh'] = '<p id="' + b['id'] + '">' + zh + '</p>'
    cite_aria(b)

def fig(b, cap_zh, alt_zh):
    m = {'aria-label="Click to enlarge image of ': 'aria-label="点击放大图片：'}
    if alt_zh:
        for old in re.findall(r'(?:data-alt|alt)="([^"]+)"', b['en']):
            m[old] = alt_zh
        m['Click to enlarge image of ' + re.search(r'data-alt="([^"]+)"', b['en']).group(1)] = '点击放大图片：' + alt_zh
    b['zh'] = fig_localize(b['en'], cap_zh, m)
    cite_aria(b)

# ---------------- 14-4 ----------------
slug = '14-4-using-levels-of-analysis-to-understand-conflict'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
para(B['para-00002'], '1962 年 10 月的 13 天里，全世界屏息注视着一批运往古巴的苏联核弹头，它将美国与苏联推至核战争边缘。为回应美国决定在苏联西南边境国家土耳其部署核武器，苏联开始将多枚核弹头从俄罗斯运往位于佛罗里达以南约 100 英里、墨西哥湾东南缘的古巴岛。这一举动在美国引发的恐惧导致核袭击演练，并使战争威胁持续悬在每一个美国人生活中。由<span data-type="term" class="no-emphasis" id="term-00002" group-by="K">肯尼迪</span>总统领导的美国将如何回应这一表面上的侵略行径？这场持续 13 天的对峙后来被称为<span data-type="term" class="no-emphasis" id="term-00003" group-by="C">古巴导弹危机</span>。<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 25" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000173"><sup class="os-citation-number">25</sup></a>')
para(B['para-00003'], '战争或战争威胁会吸引广大公众的注意，且较之任何其他国际事件，更容易促使人们认真审视并批判性思考国家所作决定。正如你可以把政治学整体拆解为个人、群体、制度、国家与国际关系等层次来加深理解，理解国际关系及行为体决策的一种方法便是运用分析层次；也就是说，你可以选择聚焦互动中的某一特定侧面。为更好理解更大体系中各行为体的动机，有必要分解分析。在国际关系中，可以考察个人层次，聚焦一国领导人所采取的行动；国家层次，聚焦各国的行动；以及全球体系层次，聚焦国家如何与国际组织、非政府行为体和跨国公司互动。国家制定政策，如开战决定，或借助<span data-type="term" class="no-emphasis" id="term-00004" group-by="U">联合国</span>等国际组织通过谈判与订立条约来解决问题，这些政策要么着眼某一特定层次，要么着眼各层次之间的互动方式。当一国的政策决定给另一国带来改变环境的后果、损害第二国或使其必须作出的决策更为复杂时，冲突便发生了。')
fig(B['fig-00001'],
    '我们可以运用三个<span data-type="term" class="no-emphasis" id="term-00001" group-by="l">分析层次</span>考察国际关系：个人、国家与体系。（署名：赖斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可授权）',
    '三个由大到小嵌套的圆表示国际关系中的分析层次：最外圈为体系，中间圈为国家，最内圈为个人。')
para(B['para-00004'], '这些分析层次具有两项用途：它们为理解各国面临的不同问题提供基础，并帮助人们思考一国政策会如何影响国际共同体。每一分析层次的特征与参与者，提供了更整体的方式来描述冲突。')
para(B['para-00006'], '国家层次的分析聚焦各国彼此之间的行动。国家间关系发生在政府间组织、条约与同盟的语境之中。一国的政策选择菜单，取决于该国如何定位自身以及相对于他国想走向何处。本章后文讨论国家行为理论时，你将看到理论如何帮助解释国家所作的政策选择。')
para(B['para-00007'], '正如个人政治行为体必须遵守某些规则一样，生活在一国境内的人民与国际共同体都期待国家维护行为规范，并满足支撑其制度之权力所抱有的期望。')
para(B['para-00008'], '在美国这样的民主国家，国家的<span data-type="term" class="no-emphasis" id="term-00005" group-by="l">合法性</span>来自人民同意。若国家开始以违背人民明确意愿的方式行事，人民便可追究个别行为体的责任并通过投票将其罢免。选民与民选官员之间的关系，是观察个人层次与国家层次之间联系的一种途径。在民主国家，选民与其选出者构成反馈回路：选民的偏好通过民选官员在立法中推动实施的政策得以具体化。')
fig(B['fig-00002'],
    '这张二战时期的海报强调个人在引导国家方面所发挥的作用。（图片来源：“Your right to vote is your opportunity to protect, over here the freedoms for which Americans fight over there”，Chester Raymond Miller／海报：艺术家海报／美国国会图书馆，公有领域）',
    '海报画面中一只手正伸向“企业自由”字样下方的操纵杆。机器上的其他操纵杆还包括“信仰自由”“言论自由”与“新闻自由”。画面下方写着：“你的投票权是你在国内保卫美国人在海外为之奋战的自由的机会。”')
para(B['para-00010'], '全球——或体系——层次的分析考察国家间合作与冲突如何同各国国内环境交织而引发变化。这一层次的显著特征，是试图理解政策转变背后缘由及此类转变对他国产生连锁影响时，需要考虑的变量数量之多。例如，印度和巴基斯坦虽非<span data-type="term" class="no-emphasis" id="term-00008" group-by="U">联合国安理会</span>常任理事国，因而依<span data-type="term" class="no-emphasis" id="term-00009" group-by="U">《联合国宪章》</span><a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 27" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000373"><sup class="os-citation-number">27</sup></a>不得拥有核武器，<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 28" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000473"><sup class="os-citation-number">28</sup></a>但两国一直在发展并维持核武库，将其作为遏制对方公开侵略行为的高层威慑。不断增长的核武库为类似<span data-type="term" class="no-emphasis" id="term-00010" group-by="C">冷战</span>期间美苏之间那种<span data-type="term" class="no-emphasis" id="term-00011" group-by="m">相互确保摧毁</span>的局面铺平了道路。国际共同体通常预期，不应拥有核武器的国家会对其研发保密，在使用上更会严加保密。然而印巴选择不隐藏核武库，且两国都清楚必须避免何种程度的冲突，才不至于刺激对方动用核武。国际共同体对印巴核 buildup 的反应，与对朝鲜核 buildup 的反应明显不同。<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 29" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000573"><sup class="os-citation-number">29</sup></a>由于朝鲜对国际共同体多数成员表现出普遍的不信任与侵略姿态，且其核试验公然违背联合国安理会常任理事国意愿，世界各国视朝鲜行动为对国际体系在无政府与秩序之间微妙界线的公然挑战。印巴已明确表示核武库是最后手段，朝鲜似乎缺乏同等克制。朝鲜承诺一旦感到受威胁便会使用武器，却未就何谓“威胁”给出任何准则。<a href="references" data-type="cite" id="cite-00006" aria-label="转至参考文献 30" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000673"><sup class="os-citation-number">30</sup></a>尽管印度、巴基斯坦与朝鲜在不同程度上均违反国际法，全球共同体选择制裁朝鲜而非印巴，是在惩罚一个在国际共同体看来以非理性方式威胁所有国家的国家。')
B['para-00010']['zh'] = B['para-00010']['zh'].replace('核 buildup', '核力量扩张')
para(B['para-00012'], '分析层次可用于理解制度如何决策。不妨把每一分析层次想象成一枚透镜，政策制定者借此审视针对所面临问题实施某一特定解决方案可能带来的后果。政府也可借分析层次观察某一特定情境可能如何影响本国；每一层次都代表一群有着不同欲求与需求的人。政府在制定并执行政策时，必须努力平衡每一分析层次中各成员偏好与需求。')
para(B['para-00013'], '<span data-type="term" class="no-emphasis" id="term-00012" group-by="C">古巴导弹危机</span>是三个分析层次如何在复杂、潜在或已发生的国际冲突中各自发挥作用的经典例证。')
para(B['para-00015'], '在个人分析层次上，<span data-type="term" class="no-emphasis" id="term-00013" group-by="K">肯尼迪</span>总统既要考虑自身偏好，也要考虑顾问们希望如何处理局势。肯尼迪总统的核心顾问圈<a href="references" data-type="cite" id="cite-00007" aria-label="转至参考文献 31" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000773"><sup class="os-citation-number">31</sup></a>即<span data-type="term" class="no-emphasis" id="term-00014" group-by="E">执行委员会（ExComm）</span>，他们向总统提供对危机的评估与可行方案，体现了个人分析层次的各个侧面。ExComm 中的军方领导人努力在自身偏好（主张大规模武力展示与更具进攻性的应对措施，以彰显美国实力）与对总统本人及其世界观的理解之间取得平衡。为说服总统采纳己方方案而非其他提议，他们需要迎合总统避免长期卷入或局势升级的意愿。对部分 ExComm 成员而言，说服总统相信更激进的回应将带来更决定性的美国胜利、并向苏联领导人传递强硬信号，十分重要。这些成员相信采取强硬立场能打消苏联进一步对美国采取行动的念头。<a href="references" data-type="cite" id="cite-00008" aria-label="转至参考文献 32" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000873"><sup class="os-citation-number">32</sup></a>')
fig(B['fig-00003'],
    '古巴导弹危机期间，执行委员会（ExComm）正在开会。（图片来源：“National Security Council Executive Committee”，白宫照片／约翰·F·肯尼迪总统图书馆暨博物馆，公有领域）',
    '一群身着西装的官员围着会议桌，使用记事本与文件办公。多数人坐着，三人站着。背景墙上挂着乔治·华盛顿的肖像。')
para(B['para-00016'], '在国家层次上，肯尼迪总统须依据苏联的国家偏好——即其政府机构可能凌驾于苏联总理尼基塔·<span data-type="term" class="no-emphasis" id="term-00015" group-by="K">赫鲁晓夫</span>个人意愿之上——来理解苏联动向，从而判断将导弹运往古巴意欲传递何种信息。美国必须审慎权衡冲突升级对美国与苏联人民可能造成的危险。此类升级还可能为其他国家在类似处境下树立先例。')
para(B['para-00017'], '在国际／体系层次上，美苏双方正与时任联合国秘书长吴<span data-type="term" class="no-emphasis" id="term-00016" group-by="T">丹</span>进行非正式秘密谈判。<a href="references" data-type="cite" id="cite-00009" aria-label="转至参考文献 33" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000973"><sup class="os-citation-number">33</sup></a>国际法与规范限制了各国愿意容许他国采取的行动；当核冲突可能不仅威胁对峙双方、更威胁整个世界安全时，尤其如此。吴丹秘书长呼吁美苏尽可能理性思考，并为彼此留出决策空间。')
assert save(slug, d)

# ---------------- 14-5 ----------------
slug = '14-5-the-realist-worldview'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
para(B['para-00002'], '若干重要理论应运而生，用以解释各国看待世界及自身位置的不同方式，并据此理解其所作决定与所选行动路线。主要理论来自三大世界观群组：现实主义世界观、自由主义与社会（建构主义）世界观，以及批判性世界观。本节讨论现实主义及其变体。')
para(B['para-00005'], '在大众文化中，国际关系通常透过现实主义基本原则的滤镜呈现。无论是杰克·瑞恩与联邦调查局合作、冒着生命危险营救被贩毒集团扣押的士兵，还是杰森·伯恩逃离其作为中情局前特工参与秘密行动的经历，国家代表都被描绘为不惜一切代价以自保为要务行事。')
para(B['para-00007'], '<span data-type="term" id="term-00001" group-by="r">现实主义</span>的鲜明特征是强烈的自利取向。依现实主义之见，国家推行政策倡议时抱持独行其是的态度，目标仅为维护自身安全与保障。在现实主义者的思维中，国家是国际体系的首要行为体。现实主义者认为，自利国家会尽力获取更多权力，以增强其按自身利益塑造体系规则的能力。')
para(B['para-00008'], '一般而言，现实主义者相信，国家认为在特定情境下对自身目标与抱负保留部分细节是有利的。其思路是：若一国对自身能力及为达目的愿意走多远完全透明，便易受其他试图利用它的国家攻击。<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 34" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000174"><sup class="os-citation-number">34</sup></a>这种不信任气氛构成现实主义国家的思维底色。由于不能信任他国，现实主义者认为<span data-type="term" class="no-emphasis" id="term-00002" group-by="d">外交</span>与谈判并不可靠，不足以自保。相反，现实主义者力求实施能清晰、有力传递本国自卫能力的政策。')
para(B['para-00009'], '博弈论是一种概念化工具，用以从政治行为体为达成其自认为最优结果所采取的步骤，来理解其动机。第 2 章关于政治行为的一般性讨论<a href="2-introduction" aria-label="转至第 2 章：政治行为即人类行为" data-page-slug="2-introduction" data-page-uuid="c99a970d-3434-4920-8977-d26c8d8fa239" data-page-fragment="">第 2 章：政治行为即人类行为</a>简要介绍了<span data-type="term" id="term-00003" group-by="g">博弈论</span>的概念。基于“行为体在特定博弈或情境中所采取的每一行动都有一定发生概率”这一思路，博弈论有助于阐明国际关系中现实主义的国家战略观。你玩过《风险》或《卡坦岛》这类策略游戏吗？在这类游戏中，玩家力求相对于其他对手攫取最多土地与资源以取胜。在计算应采取何种行动达成目标时，你会尝试预判并考量有关当前局势以及他人可能行动的全部信息。在现实主义视角下，国家在彼此互动中抱有相同心态。')
para(B['para-00003'], '对国家而言，每一决策过程都是一道复杂方程的组成部分，其结果便是国家将采取的行动。国家权衡可能行动路线的风险与回报，为自身目的寻求最大净收益。国家只能依据所掌握的信息进行战略决策——例如关于他国真实动机的情报——若信息有误，所选行动路线便未必能取得预期结果。通过计入国家在计算行动路线时权衡的各 probable 变量之权重，以及预期该行动将带来的收益，便可推算国家针对他国行动作出决定或实施政策的可能性（概率）。')
B['para-00003']['zh'] = B['para-00003']['zh'].replace('各 probable 变量', '各类可能变量')
fig(B['fig-00001'],
    '博弈论可应用于许多情境，例如为结束工人罢工而进行的劳资谈判，对立双方在此谋划策略，以最大化实现其预期结果的机会。（图片来源：“picket line”，Susan Jane Golding／Flickr，CC BY 2.0）',
    '罢工者在城市街道上举牌纠察。')
para(B['para-00010'], '现实主义将国家刻画为理性行为体，意即国家所采取的一切行动或实施的政策，都是其所认定情境结果的函数。现实主义者将国际体系视为一场<span data-type="term" id="term-00004" group-by="z">零和博弈</span>，其基础是体系中所有面向皆为有限。在零和博弈中，一国力图从另一国夺取某物——无论是权力还是实体资源；本质上，我赢即你输，只能有一个赢家。当体系各面向有限时，一国便可控制某项资源的全部，阻止他国获得该资源。你可将这一思路用于日常生活：假设你与朋友都饿着想吃零食，而手边只有一袋薯片。若此情境是零和博弈，先拿到薯片的人便独占全部，另一人一无所获。')
para(B['para-00011'], '<span data-type="term" id="term-00005" group-by="b">均势</span>是现实主义者看待国际体系结构的经典方式。现实主义者眼中的世界，是各国竞相制定有利于自身的体系规则的赛场。由于体系本身无政府，体系内便围绕那些具备能力（无论体系以何种作为权力货币）联合他国的国家形成“极”或权力中心。无政府体系中会出现三种不同的极性：单极、两极与多极。')
para(B['para-00012'], '在<span data-type="term" id="term-00006" group-by="u">单极体系</span>中，一个国家即<span data-type="term" id="term-00007" group-by="h">霸权国</span>，确立自身为决定国际体系规则的主要玩家。凭借最强经济、最大军队或最稳定的政治与社会制度，霸权国得以运用其地位扩展权力。霸权国可能单纯动用军事力量扩张权力，也可能采用较不激进的手段。当霸权国将有利于自身的制度扩展至其他国家时，便鼓励这些国家变得与自己相似。如此一来，霸权国扩大了自身势力范围，其潜在前提是：文化、经济与政治结构相似的国家较不易彼此交战。这些国家虽有诸多相似之处，但在配置生产特定商品或服务所需技能与资源的能力上各不相同。当霸权国扩大势力范围时，也扩大了自身在本不具<span data-type="term" class="no-emphasis" id="term-00008" group-by="c">比较优势</span>的领域获取资源、商品与服务的渠道。比较优势的失衡，正是一国以贸易换取所需商品或服务的动因。')
para(B['para-00013'], '在<span data-type="term" id="term-00009" group-by="b">两极体系</span>中，两个相对实力相当但制度底色不同的国家竞相建立对立的势力范围。这形成两大盟国集团，使处于两极中心的国家得以借体系中其他行为体支持来扩张权力，令两国拥有近似各自为霸权国的实力。在多极世界中，多个国家形成许多较小的势力范围，构成单极或两极体系的缩微版。<span data-type="term" id="term-00010" group-by="m">多极体系</span>中，三个或更多国家拥有相等或相对实力，结构进一步分散。')
para(B['para-00014'], '虽然<span data-type="term" class="no-emphasis" id="term-00011" group-by="a">无政府状态</span>是国际体系固有属性，但在现实主义者看来，一国有动力去营造一个保护自身的环境，亦即均势。理性行为体偏好秩序，秩序使行为体更能把握下一步走向。本质上，国家——尤其是更大、更强、更有力的国家——把无政府状态视为按自身利益与长期目标塑造秩序的机会。国家间均势，是理解谁成功塑造了最利己世界的途径。')
para(B['para-00015'], '从二战至今美俄关系，或许是观察国际体系极性变迁最易理解的方式。二战前，欧洲殖民列强已瓜分世界，美俄则各以较小规模尽力扩展自身触角。二战后，美俄作为经济意识形态光谱两端的两大强国崛起，为霸权相互角逐，由此形成两极世界。冷战期间苏联与美国的互动，展现了国家决策中最优与最劣的一面。冷战是世界史上一段在多条战线上缓慢酝酿的冲突<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 35" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000274"><sup class="os-citation-number">35</sup></a>：苏联与美国从二战中胜出，具备经济实力与政治稳定，得以向国际共同体中的他国施加影响与偏好。')
fig(B['fig-00002'],
    '这张冷战盟友地图展示了两极世界中的势力范围。（图片来源：“Map Of The Cold War”，The1994JMan／Flickr，CC BY 2.0）',
    '一幅冷战地图，标出北约国家、美国其他盟友、华约成员国、与苏联结盟的社会主义国家、苏联其他盟友以及不结盟国家，并标明共产主义或反共产主义游击队的位置。地图上西半球各国（古巴除外）均为北约成员或美国盟友；西欧大部、澳大利亚及非洲南部国家亦多为北约或美国盟友；苏联与许多东欧国家属于华约；中东与西北非若干国家为苏联盟友。')
para(B['para-00016'], '这两个世界大国为全球霸权展开的激烈竞争渗透到社会各个角落：从美国为清除社会与政府各领域疑似的共产主义者而推行的宣传与政策，到太空探索竞赛，后者刺激了科技迅猛发展。在对外关系方面，苏美冲突更为具体，并深陷多场<span data-type="term" id="term-00013" group-by="p">代理人战争</span>——即交战各方分别由对结果有既得利益的两大外部力量支持与资助的冲突。<span data-type="term" class="no-emphasis" id="term-00014" group-by="V">越南战争</span><a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 36" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000374"><sup class="os-citation-number">36</sup></a>中，民选的越南政府与获苏联支持的越共叛军交战；阿富汗冲突中，美国支持阿富汗人抵抗苏联共产党军队占领本国。二者皆为冷战时期代理人战争的实例。')
para(B['para-00017'], '20 世纪 90 年代冷战终结，美国成为霸权国，但这亦带来自身挑战。紧接冷战之后的时期，新独立的前苏联国家向美国寻求资金、政治与军事支持。这正是<span data-type="term" class="no-emphasis" id="term-00015" group-by="h">霸权国</span>的负担：作为冲突胜者，你可能被视为唯一稳定而强大的力量，随之而来的是援助较弱、较不稳国家的责任感。')
para(B['para-00018'], '<span data-type="term" id="term-00016" group-by="s">安全困境</span>是各国受自身利益驱动行事的体系之副产品。当一国实施旨在扩张或巩固自身体系地位的安全政策时，他国可能将这些举动视为挑衅。实施这些政策的国家便面临安全困境：其出于自身安全的政策变化，因在他国看来带有进攻性，可能促使他国出于自身安全先发制人地回应，从而可能令两国或多国间紧张逐步升级。')
para(B['para-00022'], '国际体系中缺乏能就各国行动追究其责任、或向有需要的国家提供一贯利他帮助的制度，这延续了那些自视为国际体系中孤独行为体的国家心态。在当代国际共同体中，现实主义者认为各国抱持独行其是的态度，以最好地维护自身利益。')
para(B['para-00023'], '现实主义学派较新的分支<span data-type="term" id="term-00018" group-by="n">新现实主义</span>（又称<span data-type="term" class="no-emphasis" id="term-00019" group-by="s">结构现实主义</span>），指向在国际关系中取中间路线的国家。<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 37" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000474"><sup class="os-citation-number">37</sup></a>与古典现实主义者一样，新现实主义者视国家为无政府体系中的主要行为体。但与古典现实主义者不同，他们主张推动体系运转的是体系结构，而非领导国家的人。实施契合新现实主义理念政策的国家，试图通过<span data-type="term" class="no-emphasis" id="term-00020" group-by="N">北大西洋公约组织（北约）</span>等跨国安全条约等国际制度来实现所求。')
para(B['para-00025'], '主张以透明避免冲突、维持<span data-type="term" class="no-emphasis" id="term-00022" group-by="s">现状</span>的新现实主义，称为<span data-type="term" id="term-00023" group-by="d">防御性现实主义</span>。<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 38" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000574"><sup class="os-citation-number">38</sup></a>在防御现实主义者看来，国家间持续的不信任及由此产生的政策，制造了不稳定环境，驱使他国彼此冲突。因此这些理论家相信，维持现状——即维持体系内各国当下力量平衡——符合所有国家利益。防御现实主义者视冲突为颠覆现状的破坏性力量，应予避免。他们鼓励国家作出透明政策选择，向他国发出清晰信号：本国视自身为体系一份子，明确支持体系固有的无政府状态，不会采取任何挑战它的行动。')
assert save(slug, d)

# ---------------- 14-6 ----------------
slug = '14-6-the-liberal-and-social-worldview'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
para(B['para-00004'], '作为世界观的自由主义，不同于作为政治<span data-type="term" class="no-emphasis" id="term-00001" group-by="i">意识形态</span>的自由主义。意识形态是个人作出选择的透镜；若此人居于政府权力位置，便借此透镜审视政策选项是否符合自身价值。本章所列各类世界观，则构成各国看待周边政治环境及自身在其中位置的基础。')
para(B['para-00005'], '与现实主义学派相反，信奉<span data-type="term" id="term-00002" group-by="l">自由主义</span>者认为，在制度及其约束内运作、为自身开辟安全空间，从而对整个体系进行投入，是一国确保自身受保护的最佳方式。与其他理论一样，自由主义视国家为国际体系的首要行为体，<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 40" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000175"><sup class="os-citation-number">40</sup></a>但自由主义主张，国内的规则与制度会约束国家行动。因此，国家在决定行动路线时，必须同时考量不断变化的内部与外部因素。最重要的是，自由主义认为国家的动机在于其认定符合国际体系最佳利益之事。')
para(B['para-00006'], '自由主义的一个分支<span data-type="term" id="term-00003" group-by="i">制度主义</span>，认为各国参与的国际制度对国际体系运转不可或缺。<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 41" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000275"><sup class="os-citation-number">41</sup></a>在创建国际制度时——其 mere 存在似乎与无政府体系的预期相悖——各国彼此寻求结成盟友网络，以便在需要时倚仗支持。<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 42" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000375"><sup class="os-citation-number">42</sup></a><span data-type="term" id="term-00004" group-by="c">集体安全</span>即各国结成同盟，以强化联盟内每一成员的安全，并固化这样的观念：任何单一国家都不可能事事独立行动而取胜。此类安排对投入自身保护的资源有限的国家尤为有利。北约正是旨在促进集体安全的现实制度一例。')
B['para-00006']['zh'] = B['para-00006']['zh'].replace('其 mere 存在', '其单纯存在')
B['para-00006']['zh'] = B['para-00006']['zh'].replace('<span data-type="term" id="term-00004" group-by="c">集体安全</span>即各国', '集体安全，即各国')
fig(B['fig-00001'],
    '比利时布鲁塞尔北约总部外飘扬着许多国家的国旗。（图片来源：“170517-D-SW162-3038”，参谋长联席会议主席／美国国防部照片，美国陆军詹姆斯·K·麦坎中士摄／Flickr，CC BY 2.0）',
    '一座大型建筑外飘扬着许多不同国家的国旗。')
para(B['para-00008'], '复杂相互依存<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 43" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000475"><sup class="os-citation-number">43</sup></a>试图在自由主义与现实主义理论之间走出中间道路。<span data-type="term" id="term-00005" group-by="c">复杂相互依存</span>承认国际体系的复杂性——体系各部分（国家、个人、国际组织、非政府组织、跨国公司与非国家行为体）利益相互竞争——并主张为达成共同目标而形成行为体网络。复杂相互依存有三项主要原则：')
B['list-00003']['zh'] = ul_localize(B['list-00003']['en'], {
    'There are many pathways actors can take to achieve their desired ends. These pathways are differentiated based on the abilities of each of the actors.': '行为体达成预期目标可走多条路径。这些路径依各行为体能力不同而有所区别。',
    'All issues are of relatively equal importance to states.': '所有议题对国家而言相对同等重要。',
    'States see the use of force as relatively more costly than any gain it might achieve and so may be inclined to chart paths of cooperation and the use of more stable institutional solutions.<a href="references" data-type="cite" id="cite-00005" aria-label="Go to 44" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000575"><sup class="os-citation-number">44</sup></a>': '国家认为使用武力相对其可能获得的任何收益而言代价更高，因而可能倾向于选择合作路径及更稳定的制度性解决方案。<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 44" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000575"><sup class="os-citation-number">44</sup></a>',
})
para(B['para-00010'], '国际体系既脆弱又高度多变。体系的无政府性质意味着不存在能强迫各国按普遍接受方式行事的 centralized 执法机制。那么，是什么使国家行为保持在适当行为边界之内？各国又如何知道何种行为才算适当？')
B['para-00010']['zh'] = B['para-00010']['zh'].replace(' centralized 执法机制', '集中化执法机制')
para(B['para-00011'], '建构主义<a href="references" data-type="cite" id="cite-00008" aria-label="转至参考文献 47" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000875"><sup class="os-citation-number">47</sup></a>主张，对世界、世界如何运作、何谓权力以及谁掌握权力的共同观念，会形成共同规范——即与他人的预期和行为模式相一致的预期行为模式。对建构主义者而言，这些共同观念及由此产生的规范，是把国际体系维系在一起的黏合剂。其核心上，<span data-type="term" id="term-00007" group-by="c">建构主义</span>关注体系中众多行为体的互动，每一行为体都力求使其他行为体守规矩。依建构主义之见，各国对世界所共有的认知，以及普遍认可若他国以负面眼光看待某国时该国将承受的后果，才是使国家行为不越出适当边界的力量。')
B['para-00011']['zh'] = B['para-00011']['zh'].replace('其核心上，', '本质上，')
para(B['para-00012'], '对建构主义者而言，世界如何运作以及人们如何感知它，并非静止不变。依建构主义之见，普遍接受的世界观决定了谁最有权力传递规范、并影响规范及关于国际体系应如何运作之观念的变化。世界的实然与运作方式影响行为体选择如何行动，而这又创造出将塑造未来世界的规范与认知——可称之为“新常态”。')
para(B['para-00013'], '理解建构主义观点的一个有用途径是运用<span data-type="term" class="no-emphasis" id="term-00008" group-by="l">分析层次</span>。在个人层次上，领导人可能试图运用个人权力与魅力去塑造体系中其他行为体的认知。为改变他国行为以利于自身目的，着力展示自身实力的国家领导人，如弗拉基米尔·<span data-type="term" class="no-emphasis" id="term-00009" group-by="P">普京</span>或<span data-type="term" class="no-emphasis" id="term-00010" group-by="K">金正恩</span>，会力求精心营造其他领导人对自己的印象。')
para(B['para-00014'], '依建构主义之见，各国通过示范行为并施压他国效仿来确立规范。例如，一国国内法的变动会成为该国民族认同的一部分；若某国决定建立社会安全网项目，如向所有儿童开放教育，便可进而施压他国采纳类似政策。采纳相似政策的国家会播下关系的种子，成为其他互动或协定得以建立的基础。')
para(B['para-00015'], '在体系层次上，建构主义再次强调规范的重要性，以及政治行为体力求与规范保持一致的趋势。各国如何识别并评价“民主”国家或“流氓国家”，能够促使某一国家改变自身行为。国际组织可确立具体规则或国家行为预期，进一步施压各国使其行为与世界其他部分保持一致——尤其当身处“圈外”意味着一国可用于支撑自身经济、政治或社会地位的资源更少时。')
para(B['para-00016'], '不妨考察中国、俄罗斯与美国关系的新近发展。随着美国与中俄两国关系日趋紧张，中俄正成为盟友。建构主义者主张，一国如何看待自身——其民族认同——会影响其目标以及如何看待和对待他国。数十年来，美国一直是国际关系中的首要强权，为互动定调。这一格局或许正在改变。当俄罗斯与中国宣布一项广泛（虽为非正式）的协定，宣示友谊并为相互合作打开大门时，美国试图让中国在俄罗斯对乌克兰的强硬立场问题上保持中立的努力似乎已然失败。尽管俄中皆为强势威权政体，但正如经济学家、前国家安全委员会官员安德鲁·<span data-type="term" class="no-emphasis" id="term-00011" group-by="W">韦斯</span>所指出的，它们并非一向视彼此为坚定盟友：“俄罗斯人长期以来俯视中国，认为它是个乏味的乡村社会。如今中国看着俄罗斯会说，‘你有什么用？’”<a href="references" data-type="cite" id="cite-00009" aria-label="转至参考文献 48" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000975"><sup class="os-citation-number">48</sup></a>外交事务分析家罗宾·赖特则认为，这一新联盟“挑战了美国作为全球强权的地位、北约作为国际安全基石的角色，以及自由民主作为世界范本的地位”。<a href="references" data-type="cite" id="cite-00010" aria-label="转至参考文献 49" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001075"><sup class="os-citation-number">49</sup></a>俄中通过改变彼此看法并联合结盟，力图改变自己在世界眼中的形象，甚至或许改变数十年来世界秩序本身的运作方式。')
para(B['para-00017'], '国际关系与国际政治始终处于变化之中，因此掌握尽可能最新信息与分析，对于理解世界正在发生什么至关重要。播客为讨论国际政治最新动态提供了有用资源。可供探索的优质播客包括：')
B['para-00018']['zh'] = '<p id="para-00018"><a href="https://openstax.org/r/podsavetheworld" target="_blank" rel="noopener nofollow" aria-label="转至 Pod Save the World">Pod Save the World</a>（Crooked Media）</p>'
B['para-00019']['zh'] = '<p id="para-00019"><a href="https://openstax.org/r/thelawfarepodcast" target="_blank" rel="noopener nofollow" aria-label="转至 The Lawfare Podcast">The Lawfare Podcast</a>（The Lawfare Institute）</p>'
para(B['para-00022'], '各国必须依靠规范来传达预期行为。规范既可以是反复出现的行为，如现代经济中使用<span data-type="term" id="term-00012" group-by="f">法定货币</span>——由政府发行、价值不与某种商品（如金本位）挂钩的实体货币；也可以是国际法所要求的行动，如联合国安理会在处理国际冲突事务中的角色，或《联合国海洋法公约》禁止国家控制自其大陆架外五海里起算的国际水域。<a href="references" data-type="cite" id="cite-00011" aria-label="转至参考文献 50" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001175"><sup class="os-citation-number">50</sup></a>规范为国家提供了衡量可能行动路线的起点，使其得以判断如何最佳回应正常国家交往过程中可能出现的任何情境。')
assert save(slug, d)
