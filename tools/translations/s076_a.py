# -*- coding: utf-8 -*-
"""S076 part A: 15-summary, 15-key-terms, 15-review-questions, 15-suggested-readings."""
import sys
sys.path.insert(0, 'tools/translations')
from s076_core import *

# ---------------- 15-summary ----------------
slug = '15-summary'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">本章小结</span></h2>'
P = {
 'para-00008': '气候变化、恐怖主义、国际犯罪、宗教运动、贸易与人类迁移等议题影响着每一个国家。为应对共同问题、获取集体物品而开展合作的需要，促成了虽不完美却颇为强健的全球治理体系。全球治理通过为国家行为设定规则与边界、提供集体行动论坛，帮助管控国际体系的无政府状态。',
 'para-00023': '由多边条约创立的国际法为国家行为划定了边界。在缺乏至高无上统治机构的主权国家体系中，国际法有助于界定国家间交往的规范，并在各国之间营造义务感与预期。',
 'para-00033': '联合国这一全球性政府间组织，在国际安全与经济发展领域协调各国活动。像联合国这样的政府间组织有助于培育一定程度的秩序与安全，帮助各国在国际体系中朝着共同目标携手努力。',
 'para-00044': '欧洲联盟、北大西洋公约组织与非洲联盟等区域政府间组织，致力于处理成员国共同关切的问题，帮助维护特定区域的和平与繁荣。由于单个国家同时是全球性与区域性政府间组织的成员，这些组织往往受制于更强国家的意愿。',
 'para-00018': '与政府间组织不同，非政府组织（NGOs）能够在特定议题领域发挥影响，改善世界各地民众的生活，而不局限于某一区域或某组国家。由于非政府组织不隶属于特定国家，它们高度依赖慈善资金，且只能在允许其存在的国家直接开展工作。',
 'para-00039': '此外还有其他非国家行为体，其中既有合法的，也有非法的。企业、宗教团体、民族主义与族群团体、恐怖分子及有组织犯罪集团，都会影响国际关系。',
}
for k, v in P.items(): para(B[k], v)
assert save(slug, d)

# ---------------- 15-key-terms ----------------
slug = '15-key-terms'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键术语</span></h2>'
TERMS = {
 'burden sharing': ('成本分担', '群体成员之间对群体所产生成本的分配'),
 'civil society': ('公民社会', '在政府或商业利益控制之外、为公共利益而工作的组织'),
 'collective goods': ('集体物品', '无论个人是否作出贡献都可供所有人享有的物品'),
 'collective security': ('集体安全', '为共同抵御外部侵略而结成广泛国家联盟'),
 'Economic and Social Council (ECOSOC)': ('经济及社会理事会（经社理事会）', '联合国负责制定并协调各国经济与社会事务政策的机构'),
 'European Union (EU)': ('欧洲联盟（欧盟）', '以条约为依据的欧洲国家组织，促进政策协调、贸易与和平关系'),
 'functionalism': ('功能主义', '一种政治一体化理论，认为国家间在技术议题上的合作能为更宏大、更复杂议题的合作与统一奠定基础'),
 'General Assembly': ('联合国大会', '联合国主要审议机构；每个成员国拥有一票'),
 'genocide': ('种族灭绝', '蓄意且系统地全部或局部毁灭某一民族、族群、种族或宗教群体的行为'),
 'global governance': ('全球治理', '将国家与非国家行为体汇聚起来协调集体行动，以提供和平与安全、经济繁荣、冲突调解、人权与环境保护等全球公共物品'),
 'intergovernmental organizations (IGOs)': ('政府间组织（IGOs）', '成员为各国政府的组织'),
 'International Court of Justice (ICJ)': ('国际法院（ICJ）', '联合国审理国家间案件的司法机构；亦称世界法院'),
 'International Criminal Court (ICC)': ('国际刑事法院（ICC）', '为审判被控犯有战争罪与危害人类罪的个人而设立的常设法院'),
 'international law': ('国际法', '源自条约与习惯、规范国家彼此交往方式的规则'),
 'League of Nations': ('国际联盟', '第一次世界大战后成立的全球性政府间组织；联合国的前身'),
 'multinational corporations (MNCs)': ('跨国公司（MNCs）', '总部设在一国但在其他国家开展业务的公司'),
 'national identity groups': ('民族认同群体', '共享共同语言、祖先与文化并寻求政治独立的群体'),
 'nongovernmental organization (NGO)': ('非政府组织（NGO）', '成员为私人公民、围绕共同利益协同工作的跨国团体或实体'),
 'North Atlantic Treaty Organization (NATO)': ('北大西洋公约组织（北约）', '由美国主导、与西欧国家组成的军事同盟，最初于 1949 年成立以威慑苏联军事侵略'),
 'Permanent 5 (P5)': ('安理会常任理事国（P5）', '联合国安理会五个常任理事国：美国、英国、俄罗斯、中国与法国'),
 'regional economic organization (REO)': ('区域经济组织（REO）', '以改善某一区域经济协调、贸易与发展为使命的政府间组织'),
 'religious non-state actors (RNAs)': ('宗教性非国家行为体（RNAs）', '倡导特定宗教并代表该宗教或依其主张参与国际政治的跨国组织或实体'),
 'responsibility to protect (R2P)': ('保护的责任（R2P）', '认为各国有责任保护所有人——无论其为本国还是他国公民——免遭种族灭绝与危害人类罪的原则'),
 'Secretariat': ('秘书处', '由秘书长领导的联合国行政与官僚机构'),
 'Secretary-General': ('秘书长', '联合国首席行政官兼秘书处负责人'),
 'Security Council': ('安全理事会（安理会）', '联合国负责和平与安全的机构，由 5 个常任理事国与 10 个轮任理事国组成'),
 'sustainable development': ('可持续发展', '既满足当代人需要、又不损害后代满足其自身需要能力的发展'),
 'terrorism': ('恐怖主义', '非国家行为体为达成政治目标而对平民使用暴力'),
 'terrorist organizations': ('恐怖组织', '以恐怖主义实现政治目标的非国家组织'),
 'tragedy of the commons': ('公地悲剧', '当国家自私行事的激励大于合作获取集体物品的激励时，公共资源遭到耗竭'),
 'transnational': ('跨国的', '跨越国家边界的互动'),
 'transnational organized crime (TOC)': ('跨国有组织犯罪（TOC）', '以暴力与腐败从事跨越国界、以营利为目的犯罪活动的集团'),
 'UN peacekeepers': ('联合国维和人员', '在联合国主持下行动、可部署至冲突地区以帮助创造持久和平条件的国际部队'),
 'United Nations (UN)': ('联合国（UN）', '第二次世界大战后成立的全球性政府间组织，几乎涵盖世界上所有国家'),
 'weak states': ('虚弱国家', '难以履行管理经济、执行法律等基本职能的国家'),
}
dts, dds = {}, {}
for b in d['blocks']:
    if b['id'].startswith('def-'):
        dt = re.search(r'<dt>([\s\S]*?)</dt>', b['en']).group(1).strip()
        dd = re.search(r'<dd>([\s\S]*?)</dd>', b['en']).group(1).strip()
        dts[dt], dds[dd] = TERMS[dt]
        b['zh'] = dl_localize(b['en'], dts, dds)
assert save(slug, d)

# ---------------- 15-review-questions ----------------
slug = '15-review-questions'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">复习题</span></h2>'
STEMS = {
 'What is global governance?': '什么是全球治理？',
 'How does the tragedy of the commons impede the attainment of collective goods?': '公地悲剧如何妨碍集体物品的获取？',
 'Which of these international issues is not an example of the tragedy of the commons?': '以下哪一项国际议题不是公地悲剧的实例？',
 'What feature of the international system best explains the need for global governance?': '国际体系的哪一特征最能解释全球治理的必要性？',
 'Which non-state actors play a role in the formation of rules and norms of behavior in the international system?': '哪些非国家行为体参与国际体系行为规则与规范的形成？',
 'What is international law?': '什么是国际法？',
 'Which of the following is not a source of international law?': '以下哪一项不是国际法的渊源？',
 'International law rests on the principle of ________.': '国际法建立在________原则之上。',
 'What types of cases come before the International Court of Justice?': '国际法院受理哪些类型的案件？',
 'The Geneva Conventions are concerned with ________.': '《日内瓦公约》涉及________。',
 'What is an IGO?': '什么是政府间组织（IGO）？',
 'When and why was the United Nations created?': '联合国于何时、为何成立？',
 'Which of the following is not one of the primary organs of the United Nations?': '以下哪一项不是联合国的主要机构？',
 'United Nations peacekeepers ________.': '联合国维和人员________。',
 'Which of the following is a source of power for the United Nations?': '以下哪一项是联合国的权力来源？',
 'Which of the following is not a regional IGO?': '以下哪一项不是区域政府间组织？',
 'The original purpose of NATO was to ____________.': '北约最初的目的是____________。',
 'How does the mission of the European Union today differ from its original purpose?': '欧盟今天的使命与最初宗旨有何不同？',
 'Which of the following accurately describes regional IGOs?': '以下哪一项准确描述了区域政府间组织？',
 'Regional IGOs ________.': '区域政府间组织________。',
 'NGOs ________.': '非政府组织________。',
 'Which of the following are NGOs?': '以下哪几项属于非政府组织？',
 'How do NGOs influence global governance?': '非政府组织如何影响全球治理？',
 'Which of the following is an example of a non-state actor in international politics?': '以下哪一项是国际政治中非国家行为体的实例？',
 '__________ has contributed to the increased presence and visibility of non-state actors.': '__________促成了非国家行为体数量增加、能见度提升。',
 'Which of these is not a source of power for non-state actors?': '以下哪一项不是非国家行为体的权力来源？',
}
ANS = {}
for b in d['blocks']:
    if b['tag'] == 'ol':
        for li in re.findall(r'<li[^>]*>([\s\S]*?)</li>', b['en']):
            ANS[re.sub(r'\s+', ' ', li).strip()] = None
en_ans = [[re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<li[^>]*>([\s\S]*?)</li>', b['en'])] for b in d['blocks'] if b['tag'] == 'ol']
zh_ans = [
 ['由联合国运作的世界政府', '主权国家在国际社会中获得权利与义务的过程', '更强国控制较弱国家行动的过程', '美国说服他国依其政策行事的能力'],
 ['单个国家有激励优先追求自身短期利益，而非共同体的长期利益', '当公共物品集中于某一地区时，无法便捷进入该地区的国家可能在物品变质前无法获取', '利益相近的国家结成联盟，阻止他国获取集体物品', '公地悲剧意味着共同市场注定失败'],
 ['过度捕捞', '中国崛起为全球大国', '空气污染', '需要农田养活不断增长的世界人口'],
 ['大国体系', '制衡体系', '国际体系的无政府性质', '资本主义与国际贸易的作用'],
 ['政府间组织', '国际法', '非政府组织', '以上皆是'],
 ['由世界政府确立的法律', '决定对主权国家惩罚的法律', '松散规范国际体系的一套正式与非正式规则', '与国际关系有关的国内法'],
 ['条约', '国际协定', '习惯法', '跨国公司'],
 ['国家主权', '保护的责任', '公地悲剧', '美国例外论'],
 ['涉及国家间争端的案件', '涉及人权侵害实施者的案件', '涉及私人公民的案件', '以上皆非'],
 ['气候变化议定书', '在军事冲突中保护平民与战俘', '建立欧盟与世界其他地区之间的跨国关系', '核扩散'],
 ['主权国家组成的非正式团体', '同意为最强国家之利益牺牲自身利益的国家联盟', '国家作为成员加入的正式组织', '激进的宗教组织'],
 ['第一次世界大战后，为惩罚德国', '第二次世界大战后，为促进国际和平', '冷战期间，为威慑苏联', '20 世纪 80 年代，为防止核战争'],
 ['安全理事会', '联合国大会', '秘书处', '世界 congress'],
 ['必须获得国际刑事法院授权', '须由交战方邀请进入', '可部署至冲突地区，最长两年', '支持世界各地的独立运动'],
 ['联合国行动的费用', '其常备军', '其活动范围', '对富裕国家的依赖'],
 ['欧洲联盟（欧盟）', '北大西洋公约组织（北约）', '国际法院（ICJ）', '非洲联盟（AU）'],
 ['保护欧洲免受苏联威胁', '反恐威胁', '促进成员国间贸易', '在第二次世界大战中对德作战'],
 ['已演变为聚焦贸易政策', '已演变为聚焦东欧', '已演变为在广泛领域协调国家政策', '已演变为聚焦军事安全'],
 ['成本平均分摊', '收益平均分配', '成员国可能有不同的政策优先事项', '区域政府间组织很少以经济为重心'],
 ['阻碍区域贸易', '为国家提供处理共同问题的论坛', '防止武装冲突', '孤立行事'],
 ['由政府行为体组成', '通常以议题为导向', '拥有庞大预算与全球覆盖范围', '在国际体系之外活动'],
 ['红十字会与大赦国际', '世界卫生组织与世界银行', '国际刑事法院与非洲联盟', '以上皆是'],
 ['它们吸引国际社会关注紧迫议题', '它们参与条约制定', '它们协助提供援助', '以上皆正确'],
 ['跨国公司', '世界银行', '欧洲联盟', '世界卫生组织'],
 ['政府间组织的衰退', '国家主权程度提高', '全球化', 'COVID-19 大流行'],
 ['它们能够吸引来自许多不同国家的成员', '它们往往能获得巨额资金', '它们可在缺乏严格监管或警力的地区运作', '它们获得强大政府间组织的正式承认'],
]
assert len(en_ans) == len(zh_ans)
for i, en_list in enumerate(en_ans):
    assert len(en_list) == len(zh_ans[i])
    for e, z in zip(en_list, zh_ans[i]): ANS[e] = z
ANS['World Congress'] = '世界代表大会'
for b in d['blocks']:
    if b['tag'] == 'div' and b['id'] != 'blk-00001':
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip()
        b['zh'] = b['en'].replace(key, STEMS[key])
    elif b['tag'] == 'ol':
        items = [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<li[^>]*>([\s\S]*?)</li>', b['en'])]
        zh_items = [ANS[k] for k in items]
        b['zh'] = re.sub(r'(<div data-type="answer-content">)([\s\S]*?)(</div>)', lambda m, it=iter(zh_items): m.group(1) + next(it) + m.group(3), b['en'])
assert save(slug, d)

# ---------------- 15-suggested-readings ----------------
slug = '15-suggested-readings'
d = load(slug); B = {b['id']: b for b in d['blocks']}
setup(d, slug)
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">延伸阅读</span></h2>'
for b in d['blocks']:
    if b['tag'] == 'p':
        b['zh'] = cite_aria(b['en'])
assert save(slug, d)
