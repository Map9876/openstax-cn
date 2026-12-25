# -*- coding: utf-8 -*-
"""S075 part A: 14-7, 14-summary, 14-key-terms, 14-review-questions, 14-suggested-readings."""
import sys
sys.path.insert(0, 'tools/translations')
from s075_core import *

# ---------------- 14-7 ----------------
slug = '14-7-critical-worldviews'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00003']['zh'] = B['blk-00003']['en'].replace('Marxism', '马克思主义')
B['blk-00005']['zh'] = B['blk-00005']['en'].replace('Feminism', '女性主义')
B['list-00001']['zh'] = ul_localize(B['list-00001']['en'], {
    'Explain Marxism, including its fundamental concepts and possible limitations or critiques.': '解释马克思主义，包括其核心概念及可能的局限或批评。',
    'Explain feminism, including its fundamental concepts and possible limitations or critiques.': '解释女性主义，包括其核心概念及可能的局限或批评。',
})
para(B['para-00002'], '回顾前文，一国的政策决定植根于它对世界结构、自身在更大体系中的位置，以及为巩固并提升相对他国地位所需条件的总体认知。关于国际规范和国际关系理论的讨论，往往由掌权者的视角主导。那些认为体系从根本上不公的人，则发展出替代性理论来解释国家在国际体系中的行为方式。')
para(B['para-00003'], '<span data-type="term" id="term-00001" group-by="M">马克思主义</span><a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 51" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000176"><sup class="os-citation-number">51</sup></a>是作为对欧洲列强帝国主义行动助推下资本主义兴起的回应而产生的。卡尔·<span data-type="term" class="no-emphasis" id="term-00002" group-by="M">马克思</span>主张，控制一国<span data-type="term" class="no-emphasis" id="term-00003" group-by="f">生产要素</span>的人<strong>—</strong>即土地与物质资源、劳动力、投资于经济设施与流程所需的资本，以及推动经济增长与多样化的创业精神与创造力——对该国的社会规范拥有过多支配力。依马克思之见，从长远看，掌权者力求建立制度，进一步固化人口的阶级分层，使财富留在上层阶级，而给下层阶级的个人晋升留下重大障碍。马克思主义国家力求促进全体人民平等，使每个人都有同等机会增进自身财富与成功。这类国家 seeks 建立这样一种国际体系：各社会向内投资，着力发展自身力量与生产资料，使生产国从这些产品中获益最多，以造福本国公民。')
B['para-00003']['zh'] = B['para-00003']['zh'].replace('这类国家 seeks 建立', '这类国家力求建立')
para(B['para-00004'], '<span data-type="term" id="term-00004" group-by="d">依附理论</span><a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 52" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000276"><sup class="os-citation-number">52</sup></a>的支持者认为，国际体系中各国的分层围绕<span data-type="term" id="term-00005" group-by="c">核心国家</span>与<span data-type="term" id="term-00006" group-by="p">边缘国家</span>展开。这一观点被称为<span data-type="term" id="term-00007" group-by="c">核心—边缘模型</span>。<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 53" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000376"><sup class="os-citation-number">53</sup></a>美国与英国等核心国家比多数国家更发达，拥有更稳定的政治与社会制度以及更高阶的经济体系。这些国家依赖发展中（即昔日所谓第三世界）国家——边缘国家——后者富含核心国家维持自身地位所需的可开采资源。前文曾讨论比较优势与贸易作为国际关系的基础；依附理论则认为，能够生产更高阶商品与服务（如机械、计算机等技术先进产品）的国家，更利于长期保护自身权力。为固化这一优势，核心国家有动机让边缘国家维持政治与社会动荡，以便以最低成本攫取所需资源。')
para(B['para-00006'], '女性主义理论倡导全体人民平等，不论生理性别或社会性别。依<span data-type="term" id="term-00008" group-by="f">女性主义理论</span>之见，国际关系的传统观点将国家视为国际体系的主要行为体，<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 54" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000476"><sup class="os-citation-number">54</sup></a>而女性主义传统认为国家自诞生起便由男性及男性视角主导，因而本质上是男性化的制度。据此，国际关系传统上聚焦于冲突与安全等“硬性政策”议题，并主要关注男性的行动，而把发展与社会项目获取等议题降为二等议题。第二次世界大战结束时，女性在社会中的角色发生巨大转变，随之而来的是国家政策优先事项向纳入更多社会项目转变。此后，政府中担任要职的女性人数稳步增加。斯里兰卡的西丽玛沃·<span data-type="term" class="no-emphasis" id="term-00009" group-by="B">班达拉奈克</span>等女性——她是首位当选首相的女性——在国内推出聚焦妇女与儿童健康、安全与福利的政策，与国家安全及军事参与议题并行，从而使这些政策在国际舞台上获得更多关注。')
fig(B['fig-00001'],
    '1960 年当选时，斯里兰卡的西丽玛沃·班达拉奈克成为世界上首位女性总理。（图片来源：“Sirimavo Bandaranaike, Prime Minister of Ceylon and member of the Sri Lanka (Freedom) Party, head-and shoulders portrait, seated at desk, facing left”，United Press International (UPI)／美国国会图书馆，公有领域）',
    {'Sirimavo Bandaranaike sits at a desk holding a pen over a small stack of papers.': '西丽玛沃·班达拉奈克坐在书桌前，手持钢笔，面前放着一叠薄薄的文件。'})
para(B['para-00007'], '贫困、婴儿与孕产妇死亡率、教育机会以及针对女性的暴力等议题，已在联合国等组织中成为对话更核心的部分。随着越来越多女性参与决策过程，曾被视为“女性议题”的领域正被公认为影响所有人的议题，也是支撑充满活力、持续增长与繁荣社会所必须应对的议题。')
assert save(slug, d)

# ---------------- 14-summary ----------------
slug = '14-summary'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">本章小结</span></h2>'
para(B['para-00024'], '国家及其他制度运用军事、经济与政治权力，试图塑造国际环境结构，使之与自身偏好一致。政治行为体可能以激进方式使用上述每一种权力杠杆，例如一国派兵入侵另一国，或干预他国选举；也可能在外交、承认与文化交流等较为友好的互动中运用软实力。这些行为体实现其偏好目标的成败程度，反映了它们相对于国际体系其他成员的力量。')
para(B['para-00013'], '国家是拥有地理边界与政府体系的政治实体，其统治得到被治理人民及整个国际体系的合法性承认。国家可联合组成国际组织以解决共同问题。实力更强的国家往往在国际组织中施加更大影响。当国家不能或不愿解决共同国际问题时，非政府组织可能出面介入尝试解决。')
para(B['para-00010'], '在国际关系中，主权是一国在国际体系中自主规划道路的能力。在主权国家体系中，不存在 overarching 的统治权威——没有正式等级——因而存在无政府状态：每个国家追求自身目标，而这些目标可能与其他主权国家的目标相冲突。这种对权力与支配地位的内在推拉，是这一体系的核心；在此体系中，国家会抵制任何看似削弱其主权的组织或制度。')
B['para-00010']['zh'] = B['para-00010']['zh'].replace(' overarching 的统治权威', '至高无上的统治权威')
para(B['para-00019'], '在多个组织争夺有限共同资源、主权国家可从多种行动路线中选择的体系里，冲突是自然组成部分。在冲突时刻，诸多因素共同影响国家如何行动决策的复杂情境下，理解其决策形成的一种方法便是运用分析层次，分解个人、国家与全球层次所涉及的动机、目标与资源。')
para(B['para-00027'], '现实主义是一种将国家置于体系中心的国际关系理论。在现实主义看来，国家选择推行以维护本国安全为核心的政策。实力最强的国家往往对体系中其他国家影响最大，并在全球安全中扮演最重要角色。除非存在一个实力远超所有其他国家的国家，现实主义者将维持世界秩序描述为需要两个或更多大国及其势力范围之间的均势。')
para(B['para-00025'], '自由主义作为国际关系理论，将国家视为更大体系的一部分，与其他各类制度协同运作，营造使所有人和国家受益的环境。在自由主义看来，国家合作实现集体安全。建构主义者则认为，这些互动所发生的体系始终处于变化之中，其状况取决于国家如何看待自身、如何看待他国、如何看待整个体系，以及各国普遍遵循的体系规范——而这些规范通常深受最强国影响。')
para(B['para-00009'], '正如最强国往往主导国际体系，掌权者的视角也往往主导国际关系研究。女性主义与马克思主义等国际关系批判理论对传统观点提出挑战，引入代表性不足群体的视角，并质疑对国际体系的标准解释。')
assert save(slug, d)

# ---------------- 14-key-terms ----------------
slug = '14-key-terms'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键术语</span></h2>'
TERMS = {
 'anarchy': ('无政府状态', '国际体系中普遍缺乏秩序的状态'),
 'balance of power': ('均势', '一国或多国充当制衡另一国或多国集团的力量以保护自身的能力'),
 'bipolar system': ('两极体系', '两个实力相当的国家形成彼此都不愿发动攻击态势的国际环境'),
 'collective security': ('集体安全', '多个国家之间旨在为所有成员提供军事力量的合作协议'),
 'comparative advantage': ('比较优势', '一国比另一国能以更具成本效益的方式生产某种商品或提供服务'),
 'complex interdependence': ('复杂相互依存', '一种国际关系理论，认为国际体系各部分利益相互竞争，但这些部分为达成共同目标形成网络'),
 'constructivism': ('建构主义', '在国际关系中，认为国家间预期行为模式是把国际体系维系在一起的黏合剂的理论'),
 'core countries': ('核心国家', '拥有发达经济体系以及稳定政治与社会制度的国家'),
 'core-periphery model': ('核心—边缘模型', '把世界划分为核心国家与边缘国家两类的国际关系模型，其中核心国家依赖边缘国家维持其地位'),
 'defensive realism': ('防御性现实主义', '新现实主义的一种，主张以透明避免冲突并维持现状'),
 'dependency theory': ('依附理论', '一种国际关系理论，认为国际体系中各国的分层基于核心国家与边缘国家，核心国家依赖边缘国家维持其地位'),
 'deterrence': ('威慑', '将军事力量积聚到足以使敌对国重新考虑对主要国家使用武力的水平'),
 'factors of production': ('生产要素', '土地与物质资源、劳动力、投资于经济活动设施与流程所需资本，以及推动经济增长与多样化的创业精神与创造力'),
 'feminist theory': ('女性主义理论', '支持建立以全体人民平等为优先的制度与规范的国际关系理论，不论生理性别或社会性别'),
 'fiat currency': ('法定货币', '政府发行的实体货币，其价值不与某种其他商品（如金本位）挂钩'),
 'game theory': ('博弈论', '从政治行为体为达成其自认为最优结果所采取步骤来概念化其动机的一种方法'),
 'hegemon': ('霸权国', '在单极世界中拥有最强权力的国家'),
 'institutionalism': ('制度主义', '自由主义的一个分支，认为各国参与的国际制度对国际体系运转不可或缺'),
 'intergovernmental organizations': ('政府间组织', '由多个国家行为体组成、在特定规则框架内协作解决多国共同问题的机构'),
 'international relations': ('国际关系', '政治学的一个分支领域，聚焦不同国家彼此互动的方式'),
 'lender of last resort': ('最后贷款人', '一国在用尽其他所有融资渠道后才求助的金融机构，如国际货币基金组织'),
 'liberalism': ('自由主义', '一种国际关系理论，认为在制度及其约束内运作、开辟安全空间以投入整个体系，是一国确保自身受保护的最佳方式'),
 'Marxism': ('马克思主义', '在国际关系语境中，认为国家的角色是确保平等获取经济中的生产要素，并公平分配该经济所产商品与服务收益的观点'),
 'multipolar system': ('多极体系', '三个或更多国家拥有相对相近权力并能向其他国家投射影响力的国际环境'),
 'nation': ('民族', '源自共同文化或族群认同的群体身份'),
 'neorealism': ('新现实主义', '现实主义的一个分支，主张推动体系前进的是体系结构而非组成国家的个人'),
 'nongovernmental organizations (NGOs)': ('非政府组织（NGOs）', '聚焦解决国家无法或不愿自行处理的问题或填补政策空白的非国家行为体'),
 'offensive realism': ('进攻性现实主义', '认为国家间冲突是国家为扩张并投射自身权力而采取公开行动之产物的理论'),
 'periphery countries': ('边缘国家', '政治与社会制度较不稳定、但富含更发达国家维持权力所需资源的国家'),
 'power': ('权力', '国家在特定情境中促成其偏好结果的能力'),
 'proxy wars': ('代理人战争', '交战各方分别由对结果有既得利益的更大一方支持与资助的冲突'),
 'realism': ('现实主义', '一种国际关系理论，认为国家以独行其是的态度推行政策，目标仅为维护自身安全与保障'),
 'reciprocity': ('互惠', '所有与一国建立外交关系的国家，都以同等尺度接受该国所接受之事物的观念'),
 'security dilemma': ('安全困境', '一国为自身安全与安全所采取的政策变化，因在他国看来带有进攻性，可能促使他国先发制人，从而加剧两国或多国间紧张的局面'),
 'security pact': ('安全协定', '多个国家约定在遭受军事攻击时相互支持的协议'),
 'selectors': ('选择人', '任何类型政府中的领导人为使其权力与地位合法化所倚仗的人群'),
 'soft power': ('软实力', '以友好互动争取他国自愿顺从，而非强迫一国或多国遵从自身意愿'),
 'sovereignty': ('主权', '一国管理自身制度而不必担忧他国或实体干涉、并能在威胁出现时作出回应的能力'),
 'state': ('国家', '国际体系的基础制度之一；使社会得以运转的制度性基础设施'),
 'unipolar system': ('单极体系', '仅有一个国家具备政治、经济与军事力量，得以向世界所有其他国家施加权力与偏好的国际环境'),
 'zero-sum game': ('零和博弈', '两名参与者之间只有一轮博弈的互动，其中一方拿走全部可得之物，不给另一方留下任何东西'),
}
dts, dds = {}, {}
for b in d['blocks']:
    if b['id'].startswith('def-'):
        dt = re.search(r'<dt>([\s\S]*?)</dt>', b['en']).group(1).strip()
        dd = re.search(r'<dd>([\s\S]*?)</dd>', b['en']).group(1).strip()
        dts[dt], dds[dd] = TERMS[dt]
        b['zh'] = dl_localize(b['en'], dts, dds)
assert save(slug, d)

# ---------------- 14-review-questions ----------------
slug = '14-review-questions'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
STEMS = {
 'In international relations, power refers to ________.': '在国际关系中，权力指________。',
 'States pursue ________ policies when they build up military might in order to influence an adversary state or states to reconsider taking aggressive military action against them.': '当国家积聚军事力量，以促使一个或多个敌对国重新考虑对其采取进攻性军事行动时，推行的是________政策。',
 'A state both exercises and bestows power when it recognizes another state’s ________.': '一国承认另一国的________时，既行使也授予了权力。',
 'Which of these is not a defining characteristic of a state?': '以下哪一项不是国家的界定特征？',
 'States that have the greatest ________ can use intergovernmental organizations to expand their power.': '拥有最强________的国家可以利用政府间组织扩张自身权力。',
 'One benefit of NGOs is that they are usually able to propose solutions to problems or provide aid without ________.': '非政府组织的一项优点是，它们通常能够在不________的情况下提出解决方案或提供援助。',
 'Because all formally recognized states in the international system have ________, if other states want to influence their behavior, they employ sanctions, diplomacy, military action, or other persuasive tactics.': '由于国际体系中所有正式获承认的国家都拥有________，若其他国家想影响其行为，便采用制裁、外交、军事行动或其他说服策略。',
 'In the international system, anarchy exists because ________.': '国际体系中存在无政府状态，是因为________。',
 'Within the anarchy of the international system, states join ________ to work together to solve common problems.': '在国际体系的无政府状态中，国家加入________以合作解决共同问题。',
 'A political scientist studying how reelection campaigns affect presidential decision-making would be using what level of analysis?': '研究连任竞选如何影响总统决策的政治学者，使用的是哪一分析层次？',
 'At every level of analysis, ________ constrain(s) actors.': '在每一个分析层次上，________都约束着行为体。',
 'The anarchic nature of the international system makes which level of analysis particularly unpredictable?': '国际体系的无政府性质使哪一分析层次尤其难以预测？',
 'According to the realist worldview, ________ are the main actors in the international system.': '依现实主义世界观，________是国际体系中的主要行为体。',
 'According to the realist worldview, states act in the interest of ________.': '依现实主义世界观，国家依________的利益行事。',
 'The Russian military buildup on the Ukraine border in early 2022 and calculated responses from the United States and its NATO allies can be viewed as a ________.': '2022 年初俄罗斯在乌克兰边境的军事集结，以及美国及其北约盟友审慎的回应，可视为一场________。',
 'Adherents to which variety of realism are most likely to support the status quo?': '哪一现实主义分支的拥护者最可能支持维持现状？',
 'According to the liberal worldview, ________ is the best way for a state to ensure its secure position in the international system.': '依自由主义世界观，________是一国确保其在国际体系中安全地位的最佳方式。',
 'Which of the following is not one of the tenets of complex interdependence?': '以下哪一项不是复杂相互依存的信条？',
 '________ countries invest internally, developing their own power and industries and promoting the success of individual workers in order to benefit their own citizens.': '________国家向内投资，发展自身力量与产业，促进个体劳动者的成功，以造福本国公民。',
 'According to ________ theory, international relations has traditionally focused on “hard policy” issues, such as conflict and security, and has relegated to second-class status issues related to development and access to social programs.': '依________理论，国际关系传统上聚焦于冲突与安全等“硬性政策”议题，而把发展与社会项目获取相关议题降为二等地位。',
}
ANS = {}
for b in d['blocks']:
    if b['tag'] == 'ol':
        for li in re.findall(r'<li[^>]*>([\s\S]*?)</li>', b['en']):
            ANS[re.sub(r'\s+', ' ', li).strip()] = None
# fill by order from source
en_ans = []
for b in d['blocks']:
    if b['tag'] == 'ol':
        en_ans.append([re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<li[^>]*>([\s\S]*?)</li>', b['en'])])
zh_ans = [
 ['国家管理自身制度而不必担忧他国或实体干涉的能力', '国家在特定情境中促成其偏好结果的能力', '一国比另一国能以更具成本效益的方式生产某种商品或提供服务', '以友好互动争取他国顺从而非强迫'],
 ['主权', '集体安全', '破坏稳定', '威慑'],
 ['民族认同', '比较优势', '主权', '霸权'],
 ['有边界的土地', '政府或统治体系', '自愿效忠该政府的人口', '基于共同历史、宗教或族群背景的共同身份'],
 ['硬实力', '软实力', '比较优势', '外交触角'],
 ['产生费用', '威胁国家主权', '取得国家批准', '关切人道主义目标'],
 ['常备军', '国家主权', '软实力', '法治'],
 ['体系是多极的', '它确保遵守人权规范', '个别国家的软弱', '不存在至高无上的统治权威'],
 ['国际组织', '两极体系', '民族', '智库'],
 ['个人', '国家', '制度', '体系'],
 ['无政府状态', '冲突', '规范', '选民'],
 ['个人', '国家', '制度', '全球'],
 ['军队', '核心国家', '国家', '政府间组织'],
 ['自身安全', '维持现状', '履行国际条约承诺', '整个国际体系的福祉'],
 ['代理人战争', '安全困境', '零和博弈', '运用软实力'],
 ['结构现实主义', '新现实主义', '进攻性现实主义', '防御性现实主义'],
 ['独行其是', '提供社会福利项目', '致力于国际体系的福祉', '运用国际制度实现国家目标'],
 ['国家认为使用武力相对其可能获得的任何收益而言代价更高，因而可能倾向于选择合作路径及更稳定的制度性解决方案。', '行为体达成预期目标可走多条路径。这些路径依各行为体能力不同而有所区别。', '所有议题对国家而言相对同等重要。', '上述皆非'],
 ['新现实主义', '马克思主义', '霸权', '边缘'],
 ['女性主义', '马克思主义', '复杂相互依存', '博弈'],
]
assert len(en_ans) == len(zh_ans), (len(en_ans), len(zh_ans))
for i, en_list in enumerate(en_ans):
    assert len(en_list) == len(zh_ans[i]), (i, en_list, zh_ans[i])
    for e, z in zip(en_list, zh_ans[i]):
        ANS[e] = z
for b in d['blocks']:
    if b['tag'] == 'div' and b['id'] != 'blk-00001':
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip()
        b['zh'] = b['en'].replace('In international relations, <em>power</em> refers to ________.', '在国际关系中，<em>权力</em>指________。') if key == 'In international relations, power refers to ________.' else b['en'].replace(key, STEMS[key])
    elif b['tag'] == 'ol':
        items = [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<li[^>]*>([\s\S]*?)</li>', b['en'])]
        if b['id'] == 'blk-00005':
            for e,z in zip(
                ['the ability of a state to run its institutions without fear of interference from other states or entities','the ability of a state to prompt its preferred outcome in a given situation','when one state can create a particular good or service in a more cost-effective manner than a second state','friendly interactions that seek to win over rather than force a state or states to comply with the wishes of one or more other states'],
                ['国家管理自身制度而不必担忧他国或实体干涉的能力','国家在特定情境中促成其偏好结果的能力','一国比另一国能以更具成本效益的方式生产某种商品或提供服务','以友好互动争取他国自愿顺从而非强迫一国或多国遵从自身意愿']):
                ANS[e] = z
        zh_items = [ANS[k] for k in items]
        ol_html = re.sub(r'(<div data-type="answer-content">)([\s\S]*?)(</div>)', lambda m, it=iter(zh_items): m.group(1) + next(it) + m.group(3), b['en'])
        b['zh'] = ol_html
assert save(slug, d)

# ---------------- 14-suggested-readings ----------------
slug = '14-suggested-readings'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">延伸阅读</span></h2>'
for b in d['blocks']:
    if b['tag'] == 'p':
        b['zh'] = cite_aria({ 'zh': b['en'] })['zh'] if False else re.sub(r'aria-label="Go to ([^"]+)"', r'aria-label="转至 \1"', b['en'])
assert save(slug, d)
