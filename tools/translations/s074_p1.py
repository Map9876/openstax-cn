# -*- coding: utf-8 -*-
"""S074 batch part 1: 13-3, 13-summary, 13-key-terms, 13-review-questions, 13-suggested-readings."""
import sys
sys.path.insert(0, 'tools/translations')
from s074_core import *

# ---------------- 13-3 ----------------
slug = '13-3-recent-trends-illiberal-representative-regimes'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
title_zh = TITLES[slug]
setup_headings(d, slug, title_zh)
T = {
 'Explain the connection between contemporary liberalism and political regimes.': '解释当代自由主义与政治政体之间的联系。',
 'Examine the diversity of objectives and priorities set by governing regimes.': '考察治理政体所设定的目标与优先事项的多样性。',
 'Discuss political history and contemporary political and legal developments.': '讨论政治史以及当代政治与法律发展。',
 'political freedom': '政治自由',
 'Hungary': '匈牙利',
 'Fidesz': '青民盟（Fidesz）',
 'anti-Semitism': '反犹主义',
 'same-sex marriage': '同性婚姻',
 'India': '印度',
 'Pakistan': '巴基斯坦',
 'blasphemy': '亵渎',
 'Islam': '伊斯兰教',
}
G = lambda en, zh: en.replace('</span>', '（' + zh + '）</span>') if False else en

B['para-00002']['zh'] = '<p id="para-00002">在分析核心概念并概览各类治理政体之后，本章以对若干近期全球趋势的反思作结。</p>'

B['para-00003']['zh'] = (
 '<p id="para-00003">当代自由主义意识形态肯定公民享有<span data-type="term" id="term-00001" group-by="p">政治自由</span>的重要性，'
 '即能够有意义地参与能够影响政府行为的民主选举。然而，当代自由主义还肯定更为广泛的一组自由，包括经济自由，以及言论自由、新闻自由、宗教自由，'
 '和界定个人身份认同、无论个人信仰、习俗或性取向如何均受政府平等对待的自由。尽管代议政府以允许政治自由为志向、趋近自由主义意识形态，'
 '它们是否也倾向于尊重上述其他自由？答案并不一致。在当代政体中，若干与这一自由主义意识形态并不完全相符的代议政体已经出现并持续存在。</p>'
)

B['para-00004']['zh'] = (
 '<p id="para-00004">自 20 世纪 80 年代末东欧共产主义崩塌以来，<span data-type="term" class="no-emphasis" id="term-00002" group-by="H">匈牙利</span>'
 '一直实行代议制议会体制。虽然匈牙利是代议政体，但一个政党——<span data-type="term" id="term-00003" group-by="F">青民盟（Fidesz）</span>，'
 '一个在意识形态上保守、民族主义且目前享有民众支持的政党——利用其在匈牙利议会的多数地位，制定法律限制多项自由。政府设立了国家媒体与传播管理局，'
 '可对它认为“失衡或有损人类尊严或公共道德”的报道处以巨额罚款。<a href="references" data-type="cite" id="cite-00001" aria-label="Go to 77" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000169"><sup class="os-citation-number">77</sup></a>'
 '它要求宗教机构向国家登记方能获得宗教自由保障，并仅指定 14 个宗教团体享有宗教自由，从而限制了宗教自由；'
 '<a href="references" data-type="cite" id="cite-00002" aria-label="Go to 78" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000269"><sup class="os-citation-number">78</sup></a>'
 '它未谴责国内某些<span data-type="term" class="no-emphasis" id="term-00004" group-by="a">反犹主义</span>言行；'
 '<a href="references" data-type="cite" id="cite-00003" aria-label="Go to 79" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000369"><sup class="os-citation-number">79</sup></a>'
 '它还禁止<span data-type="term" class="no-emphasis" id="term-00005" group-by="s">同性婚姻</span>及 LGBTQ 人士收养、性别重置手术，'
 '禁止向 18 岁以下个体“宣扬”同性恋，以及任何面向 18 岁以下者的同性恋“描绘”。'
 '<a href="references" data-type="cite" id="cite-00004" aria-label="Go to 80" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000469"><sup class="os-citation-number">80</sup></a></p>'
)

B['para-00008']['zh'] = (
 '<p id="para-00008">在<span data-type="term" class="no-emphasis" id="term-00011" group-by="P">巴基斯坦</span>——与印度一样，'
 '在国家与地区层级均设有代议政府——宗教自由所受威胁同样日趋显著。1947 年，印度次大陆（涵盖今印度、巴基斯坦与孟加拉国）脱离英国统治获得独立，'
 '巴基斯坦自次大陆分出，以便建立按伊斯兰价值观治理穆斯林占多数人口的政府。为 1956 年巴基斯坦伊斯兰共和国宪法辩护的人，主要依据在于：'
 '该宪法为次大陆穆斯林提供了一个在穆斯林社会规范所强化的社会与社群环境中安全践行伊斯兰信仰的处所。由于绝大多数巴基斯坦人是穆斯林，'
 '其民选代表亦多为穆斯林。在议会体制内，20 世纪 80 年代巴基斯坦议会扩充了建国以来即已生效的反<span data-type="term" id="term-00012" group-by="b">亵渎</span>法，'
 '即针对侮辱宗教或其教义的言论或出版物的法律。直到 20 世纪 80 年代，这些法律均为一般性规定，未具体提及任何宗教或经典，因而平等保护所有宗教免受亵渎。'
 '然而 80 年代，巴基斯坦国家与地方议会在亵渎法中增列了针对侮辱<span data-type="term" class="no-emphasis" id="term-00013" group-by="I">伊斯兰教</span>、'
 '先知穆罕默德与《古兰经》的专门禁令。在许多观察家看来，这些法律的来源是对特定保护伊斯兰教免受亵渎言论之诉求。'
 '<a href="references" data-type="cite" id="cite-00009" aria-label="Go to 85" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000969"><sup class="os-citation-number">85</sup></a>'
 '此外，这些法律对亵渎的界定宽泛，在巴基斯坦法院定罪仅需极低程度的举证。人权组织批评这些法律范围过宽、执行不公，因而侵犯了言论自由与宗教自由。'
 '<a href="references" data-type="cite" id="cite-00010" aria-label="Go to 86" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001069"><sup class="os-citation-number">86</sup></a>'
 '不过这些法律似乎颇得民心，且巴基斯坦宪法中并无条款禁止政府禁止亵渎性言论。'
 '<a href="references" data-type="cite" id="cite-00011" aria-label="Go to 87" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001169"><sup class="os-citation-number">87</sup></a></p>'
)
B['para-00008']['zh'] = sub_attr(B['para-00008']['zh'], 'aria-label', {
    'Go to 85': '转至参考文献 85', 'Go to 86': '转至参考文献 86', 'Go to 87': '转至参考文献 87'})
assert save(slug, d)

# ---------------- 13-summary ----------------
slug = '13-summary'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
B['para-00050']['zh'] = (
 '<p id="para-00050">政府可界定为一套组织及其相应规则与程序，其有权在特定地域内行使最广泛范围的权力——即把自身意志强加于他人以取得所欲结果的能力。'
 '政府通常宣称，在其统治区域内何时可以使用武力由自己拥有最终裁量权。政府有动力将权力的行使组织为成文法或宪法（或两者）中明确授权的规则形式，'
 '多数政府也力求使其统治合法化——即让统治被视为正当。沿袭韦伯的思路，许多政治科学家区分广义合法性（即一个国家被广大人口视为合法这一事实）'
 '与个人群体对政府合法性所作的判断。政府有时为应对危机而暂停授权规则，有时则不执行授权规则；在这两种情形下，此举都可能被视为合法。'
 '韦伯指出政体发展合法性的三种主要方式：依传统统治、凭领袖个人感召力统治，或依理性法律统治。政府还可能借助露骨或隐蔽的政治宣传来制造民众支持。'
 '若政府明确授权的权力行使或界定模糊的紧急权力行使被视为不合法，政府便可能面临公民不服从或革命。</p>'
)
B['para-00037']['zh'] = (
 '<p id="para-00037">政体呈现出极为多样的制度形态。在威权政体中，政治权力集中于一个不通过选举向人民负责的群体。'
 '威权主义大体可依政府征询民意、力求维护人民真实利益与权利的程度，划分为软性与硬性两种。朝鲜民主主义人民共和国（通称朝鲜）是硬性威权主义的一例，'
 '摩洛哥王国可视为软性威权主义的一例。政体也可混合软硬威权主义要素，伊朗伊斯兰共和国可说属于此类。代议制民主政府则是另一类政体。'
 '代议政府形式多样：有些为联邦制，权力在国家政府与地区政府之间划分；另一些为单一制，政府权力几乎完全集中于国家层级。'
 '此外，代议民主政体可设议会，由立法机关遴选行政机关。某些议会制（如以色列国）按政党在普选中的得票比例分配议会席位，而非在固定数量的选区中竞选候选人。'
 '实行权力分立与国会制的体制则拥有独立选举产生的行政机关，通常从固定选区选出立法者，尽管某些代议政府（如墨西哥政府）将选区选举与按全国各大区域政党得票比例决定的比例代表制相结合。'
 '世界各地的政体以多种方式谋求统治合法化，包括诉诸传统、领导者的宗教地位与个人魅力，或宣称保护公民权利及／或推进建立社会正义的宏大目标。</p>'
)
B['para-00010']['zh'] = (
 '<p id="para-00010">政治政体中一项重要的全球趋势是非自由主义代议政府的流行。在匈牙利，民众通过民主选举将最多数政治职位授予一个宣扬民族主义、'
 '其价值观与全球人权标准相抵触的政党。在印度，民众选出印度教民族主义者，他们推动了诸多受许多人权组织批评的、偏向印度教的法律。'
 '因此，代议政体并不总是接受个人权利与人类平等的观念，而这些观念在许多代议政府中正日益居于核心地位。</p>'
)
assert save(slug, d)

# ---------------- 13-key-terms ----------------
slug = '13-key-terms'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
TERMS = {
 'Arab Spring': ('阿拉伯之春', '2010 年代初席卷阿拉伯世界、谋求扩大民主的运动'),
 'authority': ('权威', '治理政体法律所授予的行使权力的许可'),
 'blasphemy': ('亵渎', '侮辱某一宗教或其教义的言论或出版物'),
 'broad legitimacy': ('广义合法性', '政府被其权威所及的广大民众视为正当行使权力的性质'),
 'bully pulpit': ('强势讲台', '总统借以影响立法者与广大民众的潜在权力'),
 'charismatic legitimacy': ('感召型合法性', '凭借个人特质令民众信服的有力领袖所积累的合法性'),
 'civil disobedience': ('公民不服从', '以非暴力方式拒绝服从经授权的政府权力行使，以要求政治变革'),
 'coalition government': ('联合政府', '若干单独政党组成的联盟，各党单独均未获议会多数支持，但联合后可赢得多数议员支持'),
 'failed state': ('失败国家', '国家彻底崩溃，致使其曾统治的区域出现政府权威缺失或近乎缺失的状况'),
 'federalism': ('联邦制', '授权国家政府行使部分权力、由法律仅覆盖较小区域的政府行使其他权力的政体类型'),
 'Fidesz': ('青民盟（Fidesz）', '在匈牙利享有民众支持的意识形态保守型民族主义政党'),
 'fragile state': ('脆弱国家', '国家控制某区域、提供最低限度条件与公共服务的能力薄弱的状况'),
 'governing regime': ('治理政体', '一套组织及其相应规则与程序，拥有在明确地域内行使最广泛权力的权威'),
 'hard authoritarianism': ('硬性威权主义', '政体在不与广大公民作任何协商的情况下行事的状态'),
 'head of state': ('国家元首', '代表国家统一的政治领导人'),
 'Hindu nationalism': ('印度教民族主义', '认为印度本质上是印度教国家的政治运动'),
 'Juche': ('主体思想', '朝鲜政体关于民族自立的意识形态'),
 'Knesset': ('克内塞特', '以色列国单一制的全国议会'),
 'judgments about legitimacy': ('合法性判断', '个别公民或公民群体就政府是否正当行使权力所作出的判断'),
 'manufactured consent': ('制造共识', '由国家旨在灌输民众拥护政体的计划与活动所形成的对政体的支持'),
 'monopoly on the right to use violence': ('暴力使用权垄断', '政府对使用暴力或批准他人使用暴力之权利的主张'),
 'police state': ('警察国家', '动用警察或军事力量行使不受约束权力的国家（另见“安全国家”）'),
 'political freedom': ('政治自由', '有意义地参与能够影响政府行为的民主选举的自由'),
 'power': ('权力', '将自身意志强加于他人以取得所欲结果的能力'),
 'propaganda': ('宣传', '意在以非理性方式说服人的误导性陈述与描绘'),
 'rational-legal legitimacy': ('理性—法律型合法性', '因政体依清晰且一视同仁的规则运行而产生的合法性'),
 'rightfulness': ('正当性', '宪法、法律、政策或选举结果在道德上恰当且符合既定规范的性质'),
 'rule of law': ('法治', '各国在明确界定的法律规则之内运行的状况'),
 'security state': ('安全国家', '动用警察或军事力量行使不受约束权力的国家（另见“警察国家”）'),
 'shadow government': ('影子政府', '未获宣称统治某区域的政府授权或认可、却实际取代其行使治理职能的组织'),
 'soft authoritarianism': ('软性威权主义', '政体主张自己有权不经公众协商或认可而统治、但仍经常征求民意并试图推进民众所求的状态'),
 'Supreme Leader': ('最高领袖', '伊朗一项拥有最终政治权威的职位，须由十二伊玛目派什叶派宗教学者担任'),
 'theocracy': ('神权政体', '宗教领袖获授政府权力并直接控制政府或对其施加决定性影响的政体'),
 'third wave of democratization': ('第三波民主化', '始于 20 世纪 70 年代的运动，西班牙、葡萄牙、韩国及拉美部分地区由此出现对民主负责的政府结构'),
 'unicameral': ('一院制', '仅设一院或一 chambers 的立法机关'),
 'unitary system': ('单一制', '所有主要经选举产生、须对选民负责的官员均向全体公民负责并为全国制定执行法律的政府体制'),
}
# fix accidental mixed words
TERMS['traditional legitimacy'] = ('传统型合法性', '治理政体 embrace 传统文化神话与既定价值而获得的合法性')
keys = {re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).split(' ', 1)[0] for b in d['blocks'] if b['id'].startswith('def-')}
dts = {}
dds = {}
for b in d['blocks']:
    if not b['id'].startswith('def-'):
        continue
    dt = re.search(r'<dt>([\s\S]*?)</dt>', b['en']).group(1).strip()
    dd = re.search(r'<dd>([\s\S]*?)</dd>', b['en']).group(1).strip()
    dts[dt], dds[dd] = TERMS[dt]
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键术语</span></h2>'
for b in d['blocks']:
    if b['id'].startswith('def-'):
        b['zh'] = dl_localize(b['en'], dts, dds)
assert save(slug, d)

# ---------------- 13-review-questions ----------------
slug = '13-review-questions'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
STEMS = {
 'A governing regime is defined as ________.': '治理政体被界定为________。',
 'The taxing authority of government ________.': '政府的征税权________。',
 'States of emergency ________.': '紧急状态________。',
 'Which of these is not a way in which governments attempt to secure legitimacy?': '以下哪一项不是政府谋求合法性的方式？',
 'Hard authoritarian regimes often ________.': '硬性威权政体常常________。',
 'Morocco has an elected legislature, and although recent reforms have given the legislature and the judiciary expanded powers, the king still has the ultimate power to override any legislative or judicial decision. These characteristics make the Moroccan government ________.': '摩洛哥设有民选立法机关，尽管近期改革扩大了立法机关与司法机关的权力，国王仍拥有推翻任何立法或司法决定的最终权力。这些特征使摩洛哥政府成为________。',
 'Democratic representative systems with a congress, president, and independent judiciary ________.': '设有国会、总统与独立司法机关的民主代议体制________。',
 'In a parliamentary system, ________.': '在议会制中，________。',
 'In illiberal representative regimes, ________.': '在非自由主义代议政体中，________。',
 'Pakistan ________.': '巴基斯坦________。',
 'Blasphemy is ________.': '亵渎是指________。',
 'Representative democratic governments ________.': '代议制民主政府________。',
}
ANS = {
 'a set of organizations with little power but constant legitimacy': '一套权力很小但合法性恒定的组织',
 'an organization whose power is consistent over time': '一个权力长期保持不变的组织',
 'a set of organizations, with their associated rules and procedures, that has the authority to exercise the widest scope of power over a defined area': '一套组织及其相应规则与程序，有权在特定地域内行使最广泛范围的权力',
 'a set of organizations committed to revolutionary social change': '一套致力于革命性社会变革的组织',
 'is a type of governmental power that can incentivize particular kinds of behavior': '是一种能够激励特定行为类型的政府权力',
 'is used exclusively to raise revenue for the government': '仅用于为政府筹集财政收入',
 'must in all regimes be exercised by elected representatives': '在所有政体中均须由民选代表行使',
 'is the weakest government power because it is subject to the will of political elites': '是最弱的政府权力，因为其受政治精英意志左右',
 'are unknown in contemporary global politics': '在当代全球政治中并不存在',
 'are periods where the ordinary operations of the legal system are suspended': '是法律体系正常运行被暂停的时期',
 'are sometimes broadly supported and periodically and legitimately reauthorized': '有时获得广泛支持，并定期合法地重新授权',
 'have the potential to erode the legitimacy of a regime if the people see them as abusive': '若民众认为其遭滥用，则可能侵蚀政体合法性',
 'b, c, and d': 'b、c 和 d',
 'all of the above': '以上全部',
 'Advancing tradition': '诉诸传统',
 'Putting forward charismatic leadership': '推出具有感召力的领袖',
 'Taxing the people': '向人民征税',
 'Establishing authority': '确立权威',
 'have strict voter registration requirements': '设有严格的选民登记要求',
 'violate human rights': '侵犯人权',
 'advance the people’s desires despite not being democratically elected': '虽非民选却推进人民的愿望',
 'form coalition governments': '组建联合政府',
 'a form of hard authoritarianism': '硬性威权主义的一种形式',
 'a form of soft authoritarianism': '软性威权主义的一种形式',
 'a form of representative democracy': '代议制民主的一种形式',
 'a socialist state': '社会主义国家',
 'are unable to secure broad legitimacy': '无法获得广义合法性',
 'are found in a range of countries, including Mexico': '存在于包括墨西哥在内的多个国家',
 'all follow the same procedure for electing officials to every branch of government': '各分支官员的选举均遵循同一程序',
 'are more likely than other types of systems to declare states of emergency': '比其他体制更可能宣布紧急状态',
 'seek to have broad legitimacy by limiting government to a few core functions, such as maintaining domestic peace and stability': '通过将政府限于维持国内和平与稳定等少数核心职能来谋求广义合法性',
 'cannot be unitary regimes': '不可能是单一制政体',
 'cannot become corrupt': '不可能腐化',
 'elect the president independently of the legislature': '独立于立法机关选举总统',
 'the legislature selects the executive branch': '由立法机关遴选行政机关',
 'there is a strict separation of church and state': '政教严格分离',
 'the executive cannot be of the same party as the majority of members of the legislature': '行政机关不得与立法机关多数议员属同一政党',
 'none of the above': '以上皆非',
 'people lack political freedom': '人民缺乏政治自由',
 'there is broad support for individual rights and liberties': '个人权利与自由获得广泛支持',
 'people elect representatives': '人民选举代表',
 'religious freedoms are paramount': '宗教自由居于首要地位',
 'is a majority Hindu country': '是印度教占多数的国家',
 'is a majority Christian country': '是基督教占多数的国家',
 'was created to uphold Islamic values': '建立之初旨在维护伊斯兰价值观',
 'has designated 14 specific religious communities as being entitled to religious freedom': '指定了 14 个特定宗教团体享有宗教自由',
 'the act of giving praise to a religion': '赞美某一宗教的行为',
 'insulting speech or publications about a religion or its tenets': '侮辱某一宗教或其教义的言论或出版物',
 'strictly protected around the world': '在全世界受到严格保护',
 'the primary political issue in contemporary Venezuela': '当代委内瑞拉的首要政治议题',
 'inevitably become dictatorships': '必然变为独裁政体',
 'inevitably uphold individual rights and human equality as defined by Western human rights organizations': '必然维护西方人权组织所界定的个人权利与人类平等',
 'can embody values that human rights organizations criticize': '可能体现受人权组织批评的价值观',
 'are found only in the United States, Canada, and a few remote islands in the South Pacific': '仅见于美国、加拿大及南太平洋少数偏远岛屿',
}
for b in d['blocks']:
    if b['tag'] == 'div' and b['id'] != 'blk-00001':
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['en'])).strip()
        b['zh'] = b['en'].replace(key, STEMS[key])
    elif b['tag'] == 'ol':
        b['zh'] = ol_localize(b['en'], ANS)
assert save(slug, d)

# ---------------- 13-suggested-readings ----------------
slug = '13-suggested-readings'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
B['blk-00001']['zh'] = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">延伸阅读</span></h2>'
for b in d['blocks']:
    if b['tag'] == 'p':
        b['zh'] = b['en']
assert save(slug, d)
