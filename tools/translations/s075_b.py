# -*- coding: utf-8 -*-
"""S075 part B: 15-introduction, 15-1, 15-2, 15-3."""
import sys
sys.path.insert(0, 'tools/translations')
from s075_core import *

# ---------------- 15-introduction ----------------
slug = '15-introduction'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 class="os-title">本章大纲</h2>'
B['blk-00003']['zh'] = sub_all_tags(B['blk-00003']['en'], 'span', {t[1]: t[2] for t in OUTLINE_15})
B['page_6704cc33-473c-4b16-8ebe-3aee49664d79_titlecreatedbycookbook']['zh'] = '<h2 data-type="document-title" id="page_6704cc33-473c-4b16-8ebe-3aee49664d79_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>'
fig(B['fig-00001'],
    '据塞舌尔新闻社称，印度洋黄鳍金枪鱼是全球过度捕捞最严重的金枪鱼。在欧洲联盟与众多非政府组织的压力下，印度洋金枪鱼委员会成员国于 2021 年开会讨论捕捞方式的可持续性。<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 1" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000177"><sup class="os-citation-number">1</sup></a> 照片中，买卖双方在摩加迪沙的一处市场就不同品种金枪鱼的价格进行议价。（图片来源：“2013_03_16_Somalia_Fishing m”，AMISOM Public Information／Flickr，公有领域）',
    {'People wearing open-toed sandals are just visible at the edges of a photograph of four freshly caught fish laid out on a dirt floor. One person points at one of the fish.': '一张照片展示四条刚捕捞的鱼摆放在泥土地上，画面边缘可见穿着露趾凉鞋的人，其中一人指向其中一条鱼。'})
para(B['para-00001'], '没有任何个人或国家“拥有”海洋及其中的野生动物。它们是共享且有限的资源。过度捕捞是不可持续的全球性问题，尤其是在技术进步使一次即可捕捞数千条鱼的今天。唯有建立规则，鱼类才能继续成为后代的食物与收入来源。')
para(B['para-00002'], '在主权国家体系中，管理海鱼等国际资源并非易事。如前文章节所述，<span data-type="term" id="term-00001" group-by="s">国家主权</span>指国家享有独立固有权，以及制定并采取其认为符合本国国家利益之政策与行动的权利。管理国际资源需要妥善应对主权国家对资源的主张、理解依赖资源谋生的个人需求，并考虑资源未来的可持续性。任何单一国家都无法独自完成这一切。')
assert save(slug, d)

# ---------------- 15-1 ----------------
slug = '15-1-the-problem-of-global-governance'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['list-00001']['zh'] = ul_localize(B['list-00001']['en'], {
    'Define <em data-effect="italics">global governance</em>.': '界定<em data-effect="italics">全球治理</em>。',
    'Define and give examples of collective goods and the tragedy of the commons.': '界定集体物品与公地悲剧并举例说明。',
    'Discuss global governance as a response to the anarchic nature of the international system.': '讨论全球治理作为对国际体系无政府性质的回应。',
    'Identify the actors involved in global governance.': '识别参与全球治理的行为体。',
})
para(B['para-00003'], '国家并非孤立运作，而是存在于主权国家组成的全球共同体之中。与所有共同体一样，每一行为体都有自身动机或目标，并受更广阔的共享环境影响。尽管国际体系是无政府的——即不存在促进国家间和平与繁荣的至高国际权威——但各国实现这些目标的努力在某种程度上都依赖体系中其他国家的行动。国际共同体认识到繁荣与安全需要共同行动，便制定行为规则与规范，为无政府体系提供一定结构。这种<span data-type="term" id="term-00001" group-by="g">全球治理</span>是主权国家在国际共同体中积累权利与义务的过程。它提供“和平与安全、冲突的公正与调解机制、运转良好的市场以及贸易与工业的统一标准”，<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 2" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000178"><sup class="os-citation-number">2</sup></a>帮助各国即便在<span data-type="term" class="no-emphasis" id="term-00002" group-by="a">无政府状态</span>下也能蓬勃发展。')
para(B['para-00004'], '与其他共同体一样，国际体系面临说服个别成员为 solving 共同问题承担责任的 task。当个别成员反而能从加剧这些问题的行为中获利时，这一任务尤其困难。当有限资源存在争夺、 access  inherently 难以限制，且各国把自身短期经济生存置于更广泛的长期共同体利益（通常称为<span data-type="term" id="term-00004" group-by="c">集体物品</span>）之上时，<span data-type="term" id="term-00003" group-by="t">公地悲剧</span><a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 3" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000278"><sup class="os-citation-number">3</sup></a>便发生了。个别国家有动机采取行动，为自身利益攫取这些物品，而这可能对他国造成负面影响。例如，各国可能优先为使用最廉价能源的制造工厂节省成本，即便这会持续损害共同环境。以中国为例，其快速工业化大幅提升了经济规模与人民生活水平；但在此过程中，中国成为全球空气污染最大排放国。空气污染无法被限制在排放国边界之内，而清洁空气是一种集体物品。像空气污染这类国际问题，若一国为减轻自身加剧问题之影响而采取行动，邻国却不采取类似行动，该国努力便可能失效，这正体现了公地悲剧的复杂性。')
B['para-00004']['zh'] = (B['para-00004']['zh'].replace('为 solving 共同问题承担责任的 task', '为解决共同问题承担责任的任务')
    .replace(' access  inherently 难以限制', '且准入天然难以限制'))
B['blk-00003']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">公地悲剧</span></h4>'
para(B['para-00006'], '国际体系的无政府性质，使劝服各国认识自身对共同问题的贡献并为自身行为负责更加复杂。集体物品惠及所有人，无论其是否参与提供；而若其他国家已经在推进此事，便很难激励个别国家为获取这些物品作出牺牲——这种现象称为<span data-type="term" class="no-emphasis" id="term-00005" group-by="f">搭便车</span>，<a href="6-introduction" aria-label="转至第 6 章：群体政治活动的基础" data-page-slug="6-introduction" data-page-uuid="8da270e1-1e60-4e26-9d62-7ba1b2d897a9" data-page-fragment="">第 6 章：群体政治活动的基础</a>将作更深入探讨。通过全球治理，国际共同体在维护国际体系所依托的国家主权原则的同时，帮助国家与人民获得这些公共物品。')
assert save(slug, d)

# ---------------- 15-2 ----------------
slug = '15-2-international-law'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['list-00001']['zh'] = ul_localize(B['list-00001']['en'], {
    'Define and identify sources of international law.': '界定国际法并识别其渊源。',
    'Explain how state sovereignty informs international law.': '解释国家主权如何塑造国际法。',
    'Differentiate between the International Court of Justice (ICJ) and the International Criminal Court (ICC).': '区分国际法院（ICJ）与国际刑事法院（ICC）。',
    'Discuss the development of key areas of international law, including the law of the sea, the Geneva Conventions, and human rights law.': '讨论国际法关键领域的发展，包括海洋法、《日内瓦公约》与人权法。',
})
HEADINGS.update({
 'How Does International Law Establish the Rights and Obligations of States?': '国际法如何确立国家的权利与义务？',
 'Examples of International Law': '国际法的实例',
 'How Is International Law Enforced?': '国际法如何执行？',
 'How Does International Law Contribute to Global Governance?': '国际法如何为全球治理作出贡献？',
})
for b in d['blocks']:
    if b['tag'] in ('h3','h4') and b['id'].startswith('blk-'):
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip()
        if key in HEADINGS:
            b['zh'] = re.sub(r'(<h[34][^>]*>)([\s\S]*?)(</h[34]>)', lambda x, z=HEADINGS[key]: x.group(1) + z + x.group(3), b['en'])
para(B['para-00002'], '国际法是一套宽泛约束国际体系的正式与非正式规则，为国家与非国家行为体的行为设定界限。在缺乏中央全球政府的情况下，<span data-type="term" id="term-00001" group-by="i">国际法</span>通过规定规范与设定行为预期，在提高国际关系可预测性、缓解体系<span data-type="term" class="no-emphasis" id="term-00002" group-by="a">无政府状态</span>方面发挥关键作用。它便利国家在空气与海洋等“公共”场域互动，并有助于促进和平、减轻冲突影响。国际法规范航空旅行、商业、海事法、人权、武器研发与使用以及环境等领域。')
para(B['para-00003'], '国际法并不载于某一本书或某一份文件；它是国际条约、其他国际协定以及<span data-type="term" class="no-emphasis" id="term-00003" group-by="c">习惯法</span>的总和，后者源自国家长期形成的实践（见<a href="11-introduction" aria-label="转至第 11 章：法院与法律" data-page-slug="11-introduction" data-page-uuid="db0fc97a-e822-4512-a8ec-d09a1d4f1f03" data-page-fragment="">第 11 章：法院与法律</a>）。国际法的产生，或出于功能需要，如国际运输、商业或通信；或出于对道德行为与非道德行为的广泛共识，如人权与战争法议题。')
para(B['para-00004'], '有两个法院裁断国际法：<span data-type="term" id="term-00004" group-by="I">国际法院</span>（ICJ）对国与国之间的争端拥有管辖权；<span data-type="term" id="term-00005" group-by="I">国际刑事法院</span>（ICC）则对个人犯罪行为（如战争罪或种族灭绝罪）拥有管辖权。<span data-type="term" class="no-emphasis" id="term-00006" group-by="E">欧洲联盟</span>与<span data-type="term" class="no-emphasis" id="term-00007" group-by="W">世界贸易组织</span>等其他一些国际组织，也设有裁断成员国之间争端的法律体系。')
para(B['para-00005'], '对国家主权的承认构成国际法的基础。通常，主权国家自愿订立其认为能在某方面惠及自身的协定，并明知签署条约即同意其条款，包括对本国行为的义务与约束。<span data-type="term" id="term-00008" group-by="U">联合国</span>（UN）是汇集全球几乎全部国家以促和平与稳定的全球性组织，其保存着覆盖国际关系所有可想象议题的 500 多项现行条约。<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 4" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000179"><sup class="os-citation-number">4</sup></a>签约国可监督或惩处未履行条约义务的国家。如此，条约的每一个主权缔约方都能确保依协定条款受到公平对待，并获得应得利益。')
para(B['para-00007'], '国际法发展尤为成熟的三个领域是<span data-type="term" class="no-emphasis" id="term-00013" group-by="l">海洋法</span>、<span data-type="term" class="no-emphasis" id="term-00014" group-by="G">《日内瓦公约》</span>与<span data-type="term" class="no-emphasis" id="term-00015" group-by="h">人权法</span>。它们展示了功能需要与道德义务如何推动国际法发展，并帮助国家获取全球性物品。')
para(B['para-00008'], '联合国于 1958 年召开首次海洋法会议。<span data-type="term" class="no-emphasis" id="term-00016" group-by="U">《联合国海洋法公约》</span>（UNCLOS）于 1982 年签署、1994 年生效。除其他事项外，该公约明确了各国边界向海洋的延伸范围、水中鱼类“归属”何方，以及谁有权使用海上航道。UNCLOS 规定了国家在航运、捕鱼、沉船与文化遗产以及海洋环境保护等领域的“权利、自由与义务”。<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 5" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000279"><sup class="os-citation-number">5</sup></a>')
para(B['para-00009'], '所有联合国会员国均签署《日内瓦公约》——一系列编纂国际人道法的条约与议定书。在<span data-type="term" class="no-emphasis" id="term-00017" group-by="I">红十字国际委员会</span>（ICRC）的努力下，第一部《日内瓦公约》于 1864 年签署，允许非战斗人员在战场上救治伤员。现有四项日内瓦公约——第四项确立了战争罪的法律定义——均聚焦于在武装冲突中保护平民与战俘。')
B['blk-00007']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">前联合国大使苏珊·赖斯谈《日内瓦公约》与美国红十字会课程</span></h4>'
para(B['para-00011'], '《日内瓦公约》构成更广泛的国际人权法体系的基础，后者包含九项核心人权条约，其适用超出战时行为。这些条约承认人民“不可剥夺的权利”，并将危害人类罪编入法典。它们呼吁所有国家防止<span data-type="term" id="term-00018" group-by="g">种族灭绝</span>——将其界定为“意图全部或局部毁灭某一民族、族群、种族或宗教团体而实施的行为”<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 6" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000379"><sup class="os-citation-number">6</sup></a>——并惩处实施者。')
para(B['para-00012'], '所有联合国会员国均批准了九项核心人权条约中的至少一项，80% 批准了四项或更多，接受国际法下尊重、保护与促进人权的义务与职责。<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 7" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000479"><sup class="os-citation-number">7</sup></a>2001 年，国际社会提出一项名为<span data-type="term" id="term-00019" group-by="R">保护责任（R2P）</span>的原则，为保护人权而进行的国际干预提供正当性依据。这一原则源于国际社会对 1994 年卢旺达种族灭绝及 20 世纪 90 年代前南斯拉夫“种族清洗”期间袖手旁观的震惊；2005 年，各国领导人在联合国世界首脑会议上一致同意采纳 R2P。<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 8" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000579"><sup class="os-citation-number">8</sup></a>R2P 背后的理念是：“国家主权伴随着保护本国人民的义务；若国家不愿或不能履行，责任便转移至国际社会，由其运用外交、人道主义及其他手段保护这些人。”<a href="references" data-type="cite" id="cite-00006" aria-label="转至参考文献 9" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000679"><sup class="os-citation-number">9</sup></a>R2P 要求各国政府防止危害人类罪；若其不作为，则规定联合国安理会可介入保护处于风险中的人群。')
B['blk-00009']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">国际人权律师阿迈勒·克鲁尼</span></h4>'
para(B['para-00014'], '执行国际法需要国家的意愿与力量。这之所以困难，原因众多，包括敌对对抗的风险、对宝贵国际关系可能造成的损害，以及不愿以介入内政干涉国家主权。对于发生在本国疆域内的国际人权法违反行为，国家很少受到惩处。')
para(B['para-00015'], '2017 年起，缅甸政府针对少数民族罗兴亚人发起行动；此后多年，观察人士指控该政府焚毁村庄并实施系统性强奸与酷刑，违反缅甸已签署的人权条约。在这类政府于本国境内违反国际法的情形下，国际社会可能不愿或无力强制执行条约义务。<a href="references" data-type="cite" id="cite-00007" aria-label="转至参考文献 10" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000779"><sup class="os-citation-number">10</sup></a>遭受这些人权侵害的群体通常既无政治权力也无军事力量，即便国际社会广泛认定国际法遭到破坏，只要不愿伸出援手，他们便几乎无从求助。')
para(B['para-00016'], '国际法是全球治理的“司法部门”。在一国之内，只要必要时行政部门有能力执行判决，司法裁决便具有意义。由于全球治理体系不存在行政部门，国际法难以执行。有时强国会决定执行国际法，但这并无保证，且往往取决于权力失衡（强国比弱国更容易逃脱不遵守的后果）、国家利益（与强国结盟的国家可能比敌对国更容易逃脱后果），以及制止不良行为的难易程度。')
fig(B['fig-00001'],
    '1990 年 8 月，伊拉克领导人萨达姆·<span data-type="term" class="no-emphasis" id="term-00022" group-by="H">侯赛因</span>入侵科威特，违反国际法。联合国安理会设定 1991 年 1 月 15 日为伊拉克撤军最后期限。1 月 17 日，由美国领导的 39 国联合国联盟发动<span data-type="term" class="no-emphasis" id="term-00023" group-by="O">“沙漠风暴行动”</span>，迫使伊拉克撤出科威特，并表明“对军事侵略不容忍，以及强化国际凝聚力、国际法与包括联合国在内的自由制度”。<a href="references" data-type="cite" id="cite-00008" aria-label="转至参考文献 11" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000879"><sup class="os-citation-number">11</sup></a>照片中，伊拉克军队撤离科威特后，士兵与平民高举美国、英国、沙特与科威特国旗庆祝。（图片来源：“American, British, Saudi and Kuwaiti flags are held aloft by celebrating soldiers and civilians following the retreat of Iraqi forces from Kuwait as a result of Operation Desert Storm”，Cw02 Ed Bailey／美国国防部、美军新闻处，公有领域）',
    {'Civilians and coalition military forces crowd together, holding aloft Kuwaiti, Saudi Arabian, British, and American flags.': '平民与联军士兵挤在一起，高举科威特、沙特阿拉伯、英国与美国的旗帜。'})
B['blk-00013']['zh'] = '<h4 data-type="title">国际法院（ICJ）</h4>'
para(B['para-00017'], '<span data-type="term" class="no-emphasis" id="term-00024" group-by="I">国际法院</span>（ICJ），又称世界法院，总部设于荷兰海牙的<span data-type="term" class="no-emphasis" id="term-00025" group-by="P">和平宫</span>。国际法院是联合国最初设立的司法机构。')
fig(B['fig-00002'],
    '海牙和平宫是国际法院所在地。（图片来源：“和平宫”，Cliché Lybil Ber／维基共享资源，CC BY 4.0）',
    {'A large brick building is surrounded by brick walls and iron gates. A tall clock tower rises on the left side of the building. A field of colorful flowers blooms in front of the building and gates.': '一座大型砖砌建筑由砖墙与铁门环绕，建筑左侧耸立高大的钟楼，建筑与大门前盛开着五彩花丛。'})
B['blk-00015']['zh'] = '<h4 data-type="title">国际刑事法院（ICC）</h4>'
para(B['para-00019'], '当严重人权罪行发生在一国内部群体之间、未跨越国界时，惩处尤为困难，因为国家主权原则保护内政。1994 年卢旺达种族灭绝及 20 世纪 90 年代初前南斯拉夫“种族清洗”之后，联合国设立国际刑事法庭，以助将肇事者绳之以法并终结<span data-type="term" id="term-00026" group-by="i">有罪不罚</span>，即对犯罪行为不予惩处的状态。鉴于这些临时且针对特定议题的法庭所带来的成本与后勤负担，1998 年联合国《罗马规约》设立常设的国际刑事法院（ICC）以审理此类案件。')
para(B['para-00020'], '国际刑事法院旨在处理国际法院管辖范围之外的问题，特别是将涉嫌种族灭绝罪、战争罪与危害人类罪的个人绳之以法。2018 年，ICC 的管辖权扩展至侵略罪。迄今，ICC 已审理 30 起案件，并正在调查多起其他案件。<a href="references" data-type="cite" id="cite-00010" aria-label="转至参考文献 13" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001079"><sup class="os-citation-number">13</sup></a>')
assert save(slug, d)

# ---------------- 15-3 ----------------
slug = '15-3-the-united-nations-and-global-intergovernmental-organizations-igos'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
for b in d['blocks']:
    if b['tag'] in ('h3','h4') and b['id'].startswith('blk-'):
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip()
        if key in HEADINGS:
            b['zh'] = re.sub(r'(<h[34][^>]*>)([\s\S]*?)(</h[34]>)', lambda x, z=HEADINGS[key]: x.group(1) + z + x.group(3), b['en'])
B['list-00001']['zh'] = ul_localize(B['list-00001']['en'], {
    'Define <em data-effect="italics">intergovernmental organizations</em> and discuss their role in global governance.': '界定<em data-effect="italics">政府间组织</em>并讨论其在全球治理中的作用。',
    'Discuss the purpose and history of the United Nations.': '讨论联合国的宗旨与历史。',
    'Describe the structure of the United Nations.': '描述联合国的组织结构。',
    'Explain the role of peacekeepers.': '解释维和人员的作用。',
    'Analyze the sources and limits of the power of the United Nations.': '分析联合国权力的来源与局限。',
})
para(B['para-00002'], '政府间组织（IGOs）是由成员国组成、以正式协定维系的组织。自第二次世界大战以来，<span data-type="term" id="term-00001" group-by="i">政府间组织</span>的数量急剧增加。即便个别国家利益可能推动其采取与共同目标不符的行动，IGOs 仍帮助国际共同体聚焦议题并协调行动。各成员国政府选派代表，在 IGO 会议上代表本国利益。')
para(B['para-00003'], '政府间组织有数十个。本节聚焦全球性 IGO——即向世界各地国家开放成员资格的组织。全球 IGO 的活动范围差异极大，从<span data-type="term" class="no-emphasis" id="term-00002" group-by="I">国际民用航空组织</span>与<span data-type="term" class="no-emphasis" id="term-00003" group-by="I">国际海道测量组织</span>等技术性组织，到<span data-type="term" class="no-emphasis" id="term-00004" group-by="I">美洲热带金枪鱼委员会</span>这类目标具体而狭窄的组织。有些全球 IGO 成员相对较少，而全球最大的 IGO——<span data-type="term" class="no-emphasis" id="term-00005" group-by="U">联合国</span>——拥有全球 195 个获承认主权国家中的 193 个，<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 16" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000180"><sup class="os-citation-number">16</sup></a><span data-type="term" class="no-emphasis" id="term-00006" group-by="W">世界贸易组织</span>则有 164 个成员。<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 17" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000280"><sup class="os-citation-number">17</sup></a>')
para(B['para-00004'], '凭借遍布全球的影响范围，联合国对全球治理的贡献超过其他任何 IGO。自 1945 年成立以来，随着主权国家数量增加，其成员不断扩大。最新成员是黑山与南苏丹。<span data-type="term" class="no-emphasis" id="term-00007" group-by="H">教廷</span>与巴勒斯坦为无投票权的“观察员”成员。<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 18" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000380"><sup class="os-citation-number">18</sup></a>联合国处理国际关系中一切可设想的议题，从和平与安全到移民与难民、法律、粮食、发展、能源与人权等。数十个较小的全球 IGO 设于联合国框架之内。')
B['blk-00003']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">联合国虚拟导览</span></h4>'
para(B['para-00007'], '联合国创立于第二次世界大战之后，旨在确保国际和平与稳定。1919 年，结束一战的<span data-type="term" class="no-emphasis" id="term-00009" group-by="T">《凡尔赛条约》</span>建立了名为<span data-type="term" id="term-00010" group-by="L">国际联盟</span>的全球 IGO。国联旨在促进世界各国友好关系并惩处侵略。为威慑侵略，国联运用<span data-type="term" id="term-00011" group-by="c">集体安全</span>原则，要求成员国对任何他国的侵略行为共同报复。由于美国参议院拒绝批准《凡尔赛条约》，美国未加入国际联盟。最终，国联未能有效惩处侵略国，扩张主义强国日本、德国与意大利均在二战前退出国联。')
para(B['para-00008'], '虽然有人把一战结束不到 20 年即爆发二战视为国联理念失败，但二战盟国领导人将这场战争视为需要更强大全球组织的证据，并据此创建联合国。美国总统富兰克林·D·<span data-type="term" class="no-emphasis" id="term-00012" group-by="R">罗斯福</span>承诺美国加入并支持，美国国会亦同意加入联合国。国联采取行动须全体成员一致同意，而联合国多数决议仅需多数票通过；和平与安全、接纳新会员及预算事项则须三分之二多数。联合国最初有 51 个会员国，多数来自欧洲。')
para(B['para-00009'], '由于联合国部分建立在成员国<span data-type="term" class="no-emphasis" id="term-00013" group-by="s">主权</span>原则之上，它并非、也不可能成为对成员拥有最高权威的“世界政府”。未经成员国同意，联合国决定对其不具约束力。与国际法一样，联合国通过为成员国设定义务与行为规范促进全球治理。<span data-type="term" class="no-emphasis" id="term-00014" group-by="U">《联合国宪章》</span>承认主权国家的权利及其作为国际共同体成员应尽的义务，同时强调多边合作是所有人和平与繁荣的基石。成员国承诺以和平方式解决争端，并维护与支持联合国决定。《宪章》规定联合国可介入制止侵略行为或和平威胁，成员国仅在自卫时方可使用武力。')
B['para-00010']['zh'] = ('<p id="para-00010"><a href="https://openstax.org/r/the-un-website" target="_blank" rel="noopener nofollow" aria-label="转至联合国网站">联合国网站</a>展示该组织的口号：“在一个健康的星球上实现和平、尊严与平等。”联合国的三大总体目标是促进和平、保障人权以及实现以环境保护为重点的可持续发展——在一个由各自只关心自身生存与福祉的主权国家组成的体系中，这些都是难以实现的集体物品。</p>')
para(B['para-00011'], '为践行“使后代免遭战祸”的目标，<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 19" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000480"><sup class="os-citation-number">19</sup></a>联合国自 20 世纪 40 年代末起便在国家间冲突地区开展维和行动。')
para(B['para-00012'], '1948 年，联合国会员国签署<span data-type="term" class="no-emphasis" id="term-00015" group-by="U">《世界人权宣言》</span>（UNDHR），阐明宗教自由、家庭选择自由与旅行自由等原则。它成为全球保护人权的基础性文件。<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 20" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000580"><sup class="os-citation-number">20</sup></a>')
fig(B['fig-00001'],
    '美国第一夫人<span data-type="term" class="no-emphasis" id="term-00016" group-by="E">埃莉诺·罗斯福</span>是美国总统富兰克林·罗斯福之妻，担任起草《世界人权宣言》代表团的主席。<a href="references" data-type="cite" id="cite-00006" aria-label="转至参考文献 21" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000680"><sup class="os-citation-number">21</sup></a>（图片来源：“Eleanor Roosevelt holding poster of the Universal Declaration of Human Rights (in English), Lake Success, New York. November 1949”，FDR Presidential Library &amp; Museum／Flickr，CC BY 2.0）',
    {'Eleanor Roosevelt displays a large poster with the text of the Universal Declaration of Human Rights in English.': '埃莉诺·罗斯福展示一张印有英文《世界人权宣言》全文的大幅海报。'})
para(B['para-00015'], '联合国由六个主要机构组成：大会、安全理事会、经济及社会理事会、秘书处、托管理事会与国际法院。此外，数十个相关 IGO 与联合国协同或在其主持下开展工作。<a href="references" data-type="cite" id="cite-00007" aria-label="转至参考文献 22" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000780"><sup class="os-citation-number">22</sup></a>国际法院已在上文讨论；本节转向其余五个联合国主要机构。')
fig(B['fig-00002'],
    '联合国由六个主要机构组成。（署名：赖斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可授权）',
    {'An organizer shows the main bodies of the United Nations: the General Assembly, the Security Council, the Economic and Social Council, the Trusteeship Council, the International Court of Justice, and the Secretariat. The Trusteeship Council was suspended in 1994.': '一张结构图展示联合国的六个主要机构：大会、安全理事会、经济及社会理事会、托管理事会、国际法院与秘书处；托管理事会已于 1994 年暂停运作。'})
B['blk-00009']['zh'] = '<h4 data-type="title">联合国大会</h4>'
B['blk-00011']['zh'] = '<h4 data-type="title">安全理事会</h4>'
para(B['para-00017'], '<span data-type="term" id="term-00019" group-by="S">安全理事会</span>承担联合国最关键的缔造和平工作。安理会由 15 个理事国组成：10 个由大会选举产生、任期两年；另 5 个常任理事国席位，即<span data-type="term" id="term-00020" group-by="P">安理会常任理事国五国（P5）</span>，属于二战战胜国及联合国主要缔造者——美国、英国、法国、俄罗斯与中华人民共和国。P5 对安理会任何行动拥有否决权。即便安理会其他 14 国赞同某项行动，P5 中任一国否决即可阻止该行动。接纳联合国新会员须获安理会 9 个理事国赞成票，且 P5 无人行使否决权。')
para(B['para-00018'], '尽管联合国大会规模扩大三倍以上，安理会结构仅变更过一次，即 1965 年理事国由 11 个增至 15 个。关于将安理会扩大至 15 国以上的讨论持续不断，有人主张扩大 P5，因为安理会没有来自拉丁美洲、非洲或中东的常任代表。')
B['blk-00013']['zh'] = '<h4 data-type="title">经济及社会理事会</h4>'
para(B['para-00020'], '<span data-type="term" id="term-00021" group-by="E">经济及社会理事会（ECOSOC）</span>是应对世界共同体所面临集体问题的全球治理政策主要推动者。前秘书长达格·<span data-type="term" class="no-emphasis" id="term-00022" group-by="H">哈马舍尔德</span>解释道：“安理会主要在于解决冲突……而经济及社会理事会主要在于消除冲突的根源。”<a href="references" data-type="cite" id="cite-00008" aria-label="转至参考文献 23" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000880"><sup class="os-citation-number">23</sup></a>ECOSOC 职责涵盖经济与社会议题，其名下设有数十个下属机构，包括区域发展机构与专门议题组织。ECOSOC 尤其关注“发展”，即通过经济扩张与改善获取较富裕国家普遍享有的资源（如电力、卫生设施、教育与医疗）来提高世界各地人民生活水平。近年来，ECOSOC 聚焦如何在追求经济繁荣的过程中纳入环境保护，这一概念称为<span data-type="term" id="term-00023" group-by="s">可持续发展</span>。')
B['blk-00015']['zh'] = '<h4 data-type="title">秘书处</h4>'
B['blk-00017']['zh'] = '<h4 data-type="title">托管理事会</h4>'
para(B['para-00024'], '联合国的主要使命是通过增强透明度、为各国提供和平解决争端的论坛，以及开展旨在缓解冲突根源的项目来维护和平。安理会可向冲突地区派遣联合国代表——部队、警察、观察员与文职人员。<span data-type="term" id="term-00027" group-by="U">联合国维和人员</span>应交战各方请求、并经安理会授权部署。联合国部署维和人员遵循三项指导原则：1）当事方同意；2）公正；3）除自卫或捍卫安理会授权外不使用武力。<a href="references" data-type="cite" id="cite-00010" aria-label="转至参考文献 25" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001080"><sup class="os-citation-number">25</sup></a>')
fig(B['fig-00003'],
    '联合国维和人员常被称为“蓝盔”。（图片来源：“Over 200 Nepalese peacekeepers arrive in Juba”，Isaac Billy／联合国照片，CC BY 2.0；照片由美国和平研究所提供，<a href="https://www.usip.org" aria-label="转至 www.usip.org" data-bare-link="true">www.usip.org</a>）',
    {'A group of United Nations Peacekeepers stand together wearing camouflage and bright blue helmets with the letters U N on the side.': '一群联合国维和人员身着迷彩服、头戴侧面印有“UN”字样的亮蓝色头盔站在一起。'})
para(B['para-00026'], '众多政府间组织致力于处理特定全球议题。有些组织如<span data-type="term" class="no-emphasis" id="term-00028" group-by="W">世界贸易组织</span>（WTO）与<span data-type="term" class="no-emphasis" id="term-00029" group-by="I">国际原子能机构</span>（IAEA）独立运作，但与联合国共享信息并协助支持联合国使命。全球 IGO 如<span data-type="term" class="no-emphasis" id="term-00030" group-by="U">万国邮政联盟</span>（UPU）与<span data-type="term" class="no-emphasis" id="term-00031" group-by="W">世界气象组织</span>（WMO）则是在联合国框架内运作的<a href="https://openstax.org/r/specialized-agencies-operating" target="_blank" rel="noopener nofollow" aria-label="转至在联合国框架内运作的专门机构">专门机构</a>。这些机构自主行事，拥有各自的章程、领导人、总部与官僚组织。')
B['para-00027']['zh'] = ('<p id="para-00027"><a href="15-3-the-united-nations-and-global-intergovernmental-organizations-igos#table-00001" class="autogenerated-content" aria-label="查看表 15.1">表 15.1</a>概述三个最重要的全球 IGO 的使命、成就与目标：<span data-type="term" class="no-emphasis" id="term-00032" group-by="W">世界卫生组织</span>（WHO）、<span data-type="term" class="no-emphasis" id="term-00033" group-by="W">世界银行</span>与世界贸易组织（WTO）。三者分别致力于全球卫生、经济发展与国际贸易等集体物品议题，为国家行为提供准则，鼓励并促进各国共享信息与数据，并在政策制定上开展合作。</p>')
B['blk-00023']['zh'] = sub_text(B['blk-00023']['en'], {
    'IGO': '政府间组织', 'Primary Purpose': '主要宗旨', 'Activities': '主要活动',
    'Notable Accomplishments': '重要成就', 'Current Goals': '当前目标',
    'World Health Organization (WHO)': '世界卫生组织（WHO）',
    'To track and combat disease and improve health worldwide': '追踪并防控疾病，改善全球健康',
    'Public health education, immunization campaigns, data gathering, and coordination of international health initiatives such as pandemic response': '公共卫生教育、免疫接种运动、数据收集，以及协调应对大流行等国际卫生倡议',
    'Elimination of smallpox, near-elimination of polio, dramatic reductions of malaria and yellow fever': '消灭天花、基本消灭脊髓灰质炎，大幅降低疟疾与黄热病发病率',
    '“Triple Billion” Goal: one billion more people benefiting from universal health coverage, one billion more people better protected from health emergencies, one billion more people enjoying better health and well-being': '“三个十亿”目标：再让十亿人受益于全民健康覆盖、十亿人更好地免受突发卫生事件侵害、十亿人享有更良好的健康与福祉',
    'World Bank': '世界银行',
    'To create sustainable economic growth in the poorest countries by investing in human capital and ending extreme poverty': '通过投资人力资本与消除极端贫困，在最贫困国家实现可持续经济增长',
    'Funds projects designed to alleviate poverty and help people around the world have access to food, water, education, health care, sanitation, transportation, and energy': '资助减贫项目，帮助世界各地人民获得食物、水、教育、医疗、卫生设施、交通与能源',
    'Provided millions with access to health services, improved electric and water systems, improved highways, child immunizations, and teacher training': '使数百万人获得医疗服务，改善电力与供水系统、公路、儿童免疫接种及教师培训',
    'To end extreme poverty (decrease the percentage of people living on less than $1.90 a day to no more than 3% by 2030) and to promote shared prosperity (promote income growth of the bottom 40% of the population in each country)': '消除极端贫困（到 2030 年将每日生活费低于 1.90 美元的人口比例降至不超过 3%）并促进共享繁荣（促进各国收入最低 40% 人口的收入增长）',
    'World Trade Organization (WTO)': '世界贸易组织（WTO）',
    'To open trade worldwide and provide a forum for trade negotiations and to settle disputes': '开放全球贸易，提供贸易谈判与争端解决论坛',
    'Sets rules for global trade and helps countries avoid costly and dangerous trade wars': '制定全球贸易规则，帮助各国避免代价高昂且危险的贸易战',
    'Increased world trade and decreased average tariffs; increased income of members': '扩大世界贸易、降低平均关税，提高成员收入',
    'To help trade flow smoothly, freely, and predictably': '促进贸易顺畅、自由、可预期地流动',
})
cite_aria(B['blk-00023'])
para(B['para-00029'], '在政府间组织中，主权国家代表自身利益，把各自文化与理念带入全球治理讨论，而 IGO 干预成员国国内事务的能力有限。尽管 IGO 的宗旨是帮助国家合作，并努力协调各国行动以追求集体物品，但在多数情形下，国家仍将自身愿望与利益置于更广阔的国际共同体之上。例如，理想状态下所有国家应共同惩处侵略国以促进集体安全；实践中，各国往往无法就何谓侵略达成一致，或不愿追究盟友责任。同样，若所有国家通力合作、汇集资源，全球贫困或许更易消除，但多数国家急于把繁荣收益留给自己，只拨出财富的一小部分援助他国。拒绝封控或推广疫苗接种的国家可能延长 COVID-19 大流行，即便其他国家依照世卫组织指南采取行动加以控制。')
para(B['para-00030'], '资金是制约联合国效能的另一因素。联合国会员国按相对于其他会员国的财富水平缴纳会费。美国承担联合国 22% 的经常预算开支及近 28% 的维和预算。中国目前在维和预算中缴纳第二高的份额，占 15%。<a href="references" data-type="cite" id="cite-00018" aria-label="转至参考文献 33" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001880"><sup class="os-citation-number">33</sup></a>')
B['blk-00027']['zh'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">谈谈世贸组织</span></h4>'
assert save(slug, d)
