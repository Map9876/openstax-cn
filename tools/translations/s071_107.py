# -*- coding: utf-8 -*-
"""S071: 10.7 What Are the Purpose and Function of Bureaucracies?"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-7-what-are-the-purpose-and-function-of-bureaucracies'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + '10.7 官僚机构的宗旨与职能是什么？' + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Learning Outcomes', '学习成果')
    elif b['id'] == 'para-00001':
        b['zh'] = b['en'].replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
    elif b['id'] == 'list-00001':
        b['zh'] = ul_localize(b['en'], {
            'Explain the purpose and characteristics of bureaucracies.': '解释官僚机构的宗旨与特征。',
            'Differentiate between patronage (politically based appointments) and civil service (merit-based appointments) within bureaucracies.': '区分官僚机构中的恩赐制（基于政治关系的任命）与文官制（基于考绩的任命）。',
            'Explain how bureaucracies function within their political framework.': '解释官僚机构在其政治框架内如何运作。',
            'Describe the rulemaking process and its importance to policy formation.': '描述规则制定程序及其对政策形成的重要性。',
            'Analyze how individual actors play a role or have an impact in bureaucratic rule.': '分析个体行动者如何在官僚规则中发挥作用或产生影响。'})
    elif b['id'] == 'list-00002':
        b['zh'] = ul_localize(b['en'], {
            'Hierarchy or hierarchical authority': '等级制或层级权威',
            'Job specialization or division of labor': '职位专业化或劳动分工',
            'Formalized rules': '正式化规则',
            'Maintenance of files or records': '档案或记录保管',
            'Impersonality': '非人格化',
            'Professionalization': '专业化'})
    elif b['tag'] == 'h3':
        b['zh'] = sub_text(b['en'], {
            'The Importance of Bureaucracies': '官僚机构的重要性',
            'How Bureaucracies Function within the Political Framework': '官僚机构在政治框架内的运作',
            'Bureaucracies and the Rulemaking Process': '官僚机构与规则制定程序'})
    elif b['tag'] == 'h4':
        b['zh'] = sub_text(b['en'], {
            'The Characteristics of Bureaucracies': '官僚机构的特征',
            'Political and Merit-Based Approaches to Filling the Bureaucracy': '填补官僚职位的政治途径与考绩途径',
            'The Relationship between the Bureaucracy and the Public': '官僚机构与公众的关系',
            'Arkansas Department of Transportation Inspector Who Failed to Report I-40 Bridge Damage Fired': '阿肯色州交通部一名未上报 I-40 大桥损情的检查员被解雇'})


alt1 = 'A group of officials sit around a conference table, surrounded by other seated observers who look on.'
alt1z = '一群官员围坐在会议桌旁，周围还有就座的旁观者注视着会议。'
cap1 = '2014 年，美国核管理委员会（NRC）召开会议，讨论核电站退役事宜。（图片来源：“NRC Discusses Nuclear Power Plant Decommissioning - July 15, 2014”，美国核管理委员会／Flickr，CC BY 2.0）'
B['fig-00001']['zh'] = fig_localize(B['fig-00001']['en'], cap1, {alt1: alt1z, 'Click to enlarge image of ' + alt1: '点击放大图片：' + alt1z})

B['para-00002']['zh'] = (

'<p id="para-00002"><span data-type="term" id="term-00001" group-by="b">官僚机构</span>对“个体行动者至关重要”这一主张构成挑战。'
'“官僚机构”（bureaucracy）一词字面意思是“由办公桌统治”。它是一种层级分明的制度，旨在以高效且公平的方式制定、实施并执行公共政策。'
'在所有政府结构中，官僚机构的公众形象或许最为负面：人们常用“繁文缛节”“机械刻板的规则”“冷漠非人格”“行动迟缓”等词来形容其职能与运作。'
'的确，在电影《疯狂动物城》里，车管所职员被描绘成树懒。然而，官僚机构承担着重要任务，使政府得以有效而高效地运转。</p>'
)

B['para-00003']['zh'] = (
'<p id="para-00003">在 1900 年以前，尤其在欧洲与美洲，政府雇员数量不多，影响也有限。'
'而在中国，官僚制度历史悠久，可追溯至秦朝（公元前 221—207 年），现代官僚制的许多特征当时便已具备。<a href="references" data-type="cite" id="cite-00001" aria-label="Go to 62" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000164"><sup class="os-citation-number">62</sup></a> '
'如今，世界各地政府雇员数量可观，官僚机构影响着人们的日常生活。例如，巴西的官僚人员超过九百万，甚至有被称为 <em data-effect="italics">despachantes</em>（“代办人”）的人专门帮助民众穿行巴西官僚体系的迷宫。'
'事实上，在巴西，政府就是最大的雇主。</p>'
)

alt2 = 'A bar graph shows public sector employment as a percent of all employment for select countries. At the low end of the graph is Brazil, where 12.1% of total employment is in the public sector. At the high end of the graph is Finland, where 30.6% of all employment is in the public sector. In the United States, 20.9% of all employment is in the public sector.'
alt2z = '一幅柱状图显示若干国家公共部门就业占总就业的比例：最低为巴西（12.1%），最高为芬兰（30.6%），美国为 20.9%。'
cap2 = '公共部门往往是一国最大的雇主，其雇佣人数可超过全部劳动者的 25%。（数据来源：世界银行《全球官僚指标》；图片来源：莱斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可使用）'
B['fig-00002']['zh'] = fig_localize(B['fig-00002']['en'], cap2, {alt2: alt2z, 'Click to enlarge image of ' + alt2: '点击放大图片：' + alt2z})

B['para-00004']['zh'] = (
'<p id="para-00004">在美国，最大的私营雇主是沃尔玛，约有 220 万名员工。相比之下，若把各级（地方、州与联邦）政府雇员合计，'
'美国政府雇员（不含军人）数量是沃尔玛员工数的十倍以上。如图 10.15 所示，美国并非唯一拥有庞大官僚机构的国家。</p>'
)

B['para-00005']['zh'] = '<p id="para-00005">德国社会学家兼政治经济学家马克斯·韦伯归纳了官僚机构的六项特征：<a href="references" data-type="cite" id="cite-00002" aria-label="Go to 63" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000264"><sup class="os-citation-number">63</sup></a></p>'

B['para-00006']['zh'] = (
'<p id="para-00006">除上述特征外，随文官制兴起还出现了一个关键理念：“<span data-type="term" id="term-00007" group-by="n">中立能力</span>”。'
'秉持这些特征，官僚机构既参与政策形成，也负责政策执行；这些特征还确保官僚机构高效运转并提供民众所需的服务。</p>'
)

B['para-00007']['zh'] = sub_text(B['para-00007']['en'], {
 '<span data-type="term" id="term-00004" group-by="h">hierarchical authority</span>': '<span data-type="term" id="term-00004" group-by="h">层级权威</span>',
 'Hierarchy, or ': '等级制，即', ' refers to a chain of command whereby officials and units at the top of a bureaucracy have authority over those in the middle, who in turn control those at the bottom.': '，指一条指挥链：官僚机构顶层的官员与单位对中层拥有权威，中层又统辖底层。',
 'The primary benefit of a hierarchy is that it speeds action by reducing conflict over the power to make decisions.': '等级制的主要好处在于减少决策权之争，从而加快行动。',
})

B['para-00008']['zh'] = sub_text(B['para-00008']['en'], {
 '<span data-type="term" id="term-00009" group-by="j">job specialization</span>': '<span data-type="term" id="term-00009" group-by="j">职位专业化</span>',
 'Division of labor, or ': '劳动分工，即', ' refers to how responsibilities for all positions are explicitly defined.': '，指所有职位的职责都有明确界定。',
 'Within an organization, each position is clearly delineated and distinguished from other positions.': '在组织内部，每个职位都有清晰边界，并与其他职位区分开来。',
 'Division of labor fosters efficiency because each individual is required to concentrate on a particular job.': '劳动分工提升效率，因为每个人都须专注于特定工作。',
})

B['para-00009']['zh'] = (
'<p id="para-00009">通常称为<span data-type="term" class="no-emphasis" id="term-00004" group-by="s">标准作业程序</span>（SOP）的'
'<span data-type="term" id="term-00005" group-by="f">正式化规则</span>，是官僚机构内部确立的规章。'
'这些规则明确说明组织如何开展运作。正式化规则的优势在于使工作人员能迅速且一致地作出决定，因为决策依据的是预先设定的准则，而非个人思量或偏好。</p>'
)

B['para-00011']['zh'] = (
'<p id="para-00011">不仅官僚机构的规模多年来变化显著，进入政府任职的方式也发生了转变。在美国，填补官僚职位的过程已从高度政治化转向更偏重<span data-type="term" id="term-00010" group-by="m">考绩制</span>。'
'19 世纪时，这一做法被称为“<span data-type="term" id="term-00005" group-by="s">分赃制</span>”。'
'“胜者得利”一语出自纽约州参议员威廉·马西，描述了分赃制下的<span data-type="term" id="term-00012" group-by="p">恩赐任用</span>。</p>'
)

alt3 = 'A political cartoon shows Andrew Jackson riding a pig.'
alt3z = '一幅政治漫画描绘安德鲁·杰克逊骑在一头猪背上。'
cap3 = '托马斯·纳斯特 1877 年的这幅政治漫画讽刺了与安德鲁·杰克逊总统相关的分赃制。（图片来源：“In memoriam—our civil service as it was / Th. Nast.”，Nast, Thomas／美国国会图书馆，公有领域）'
B['fig-00003']['zh'] = fig_localize(B['fig-00003']['en'], cap3, {alt3: alt3z, 'Click to enlarge image of ' + alt3: '点击放大图片：' + alt3z})

B['para-00012']['zh'] = (
'<p id="para-00012">在<span data-type="term" id="term-00012" group-by="p">恩赐制</span>下，政府职位依据政治忠诚授予。'
'人们愿意为候选人助选，原因之一便是希望谋得公职，因为总统可随意任用或解雇人员。'
'安德鲁·杰克逊总统认为，这种做法能造就一个既更少腐败、又更民主的政府；它还暗示政府职位不需要专门知识，几乎人人都能胜任。'
'当然，这一做法问题不少，其中绝不轻忽的一点是：杰克逊在“需要专长”与“建设更廉洁政府”这两方面都判断错了。</p>'
)

B['para-00013']['zh'] = (
'<p id="para-00013">1881 年，一名因未获得自认已被承诺的政府职位而心怀不满的人刺杀了詹姆斯·加菲尔德总统。'
'刺杀事件后，国会于 1883 年通过《彭德尔顿法》，建立了<span data-type="term" id="term-00011" group-by="c">文官制度</span>，'
'如今大部分政府职位即通过该制度填补。该制度以能力而非党派归属作为录用与晋升依据：录用决定由正式竞争性考试确定，看的是“你知道什么”，而非“你认识谁”。</p>'
)

B['para-00015']['zh'] = (
'<p id="para-00015">基本上，政策分为三个阶段：政策形成、政策执行与政策实施。人们很自然会认为政策形成阶段专属于立法机关，'
'而官僚机构只负责执行与落实政策；官僚机构确实承担这些职责，但若认为官僚机构不参与政策形成，那就错了。</p>'
)

B['para-00016']['zh'] = (
'<p id="para-00016">行政机关与官僚机构之间的关系颇为复杂。从层级与指挥意义上看，官僚机构通常隶属行政部门。'
'一方面，可以把总统想象成一家大型公司的首席执行官，旗下许多部门在纸面上都向其汇报；'
'另一方面，官僚机构本身又是国会通过立法设立的。因此官僚机构不止一个“家长”：立法机关是创设者，行政机关是管理者。'
'尽管如此，官僚机构往往自行其是、发展出自己的生命，并很可能自行决定如何推进工作。'
'就此而言，它们被视为“浪子”，因为人们觉得它们背弃了双亲、自行决断何为最佳。<a href="references" data-type="cite" id="cite-00004" aria-label="Go to 66" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000464"><sup class="os-citation-number">66</sup></a> '
'正如杜鲁门所言：“我原以为自己是总统，可一碰到这些官僚，我简直什么也做不了。”<a href="references" data-type="cite" id="cite-00005" aria-label="Go to 67" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000564"><sup class="os-citation-number">67</sup></a></p>'
)

B['para-00017']['zh'] = (
'<p id="para-00017">官僚机构虽在既定程序与准则内运作，却也与其他政治行动者有联系；特别是与利益集团和立法机关互动，以形成并执行政策。'
'描述这种关系的一个传统说法是<span data-type="term" id="term-00002" group-by="i">铁三角</span>。</p>'
)

alt4 = 'A figure of a triangle shows the interdependent relationship between Congress, the bureaucracy, and interest groups. Congress provides funding and political support for the bureaucracy, which in turn helps Congress make and execute policies. Interest groups lobby Congress to support the bureaucracy, and in return the breaucracy provides low regulation and special favors to interest groups. Interest groups provide electoral support to Congress, which in turn produces legislation and oversight friendly to those interest groups.'
alt4z = '一幅三角形图示显示国会、官僚机构与利益集团之间互相依存的关系：国会为官僚机构提供资金与政治支持，官僚机构反过来协助国会制定并执行政策；利益集团游说国会支持官僚机构，官僚机构则以宽松监管和特殊优待回报利益集团；利益集团为国会议员提供选举支持，国会则出台有利于这些集团的立法并实施友好监督。'
cap4 = '铁三角代表国会议员、利益集团与官僚之间彼此依存、相互合作的关系。（图片来源：莱斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可使用）'
B['fig-00004']['zh'] = fig_localize(B['fig-00004']['en'], cap4, {alt4: alt4z, 'Click to enlarge image of ' + alt4: '点击放大图片：' + alt4z})

B['para-00018']['zh'] = (
'<p id="para-00018">铁三角具有以下特征：（1）行动者拥有专门知识；（2）行动者彼此合作而非相互对立；（3）长期高度稳定。'
'如图所示，每一方都从其他方获得利益，因而倾向于维持现状。铁三角因对局外人与新信息相当封闭、在相对不透明的环境下运作且不民主而受到正当批评。'
'此外，铁三角围绕共同利益及其保护而形成，而非围绕解决某项议题；换言之，其成员身份取决于是否拥有该利益。'
'经典例子围绕农业展开：农业铁三角的成员包括美国农业部（官僚机构）、众议院农业委员会（国会）与美国农场局联合会（利益集团）。'
'制定政策时，讨论聚焦于如何 best 保护共同利益。当然，这并非看待这些关系的唯一方式。</p>'
).replace('如何 best 保护', '如何最好地保护')

B['para-00020']['zh'] = (
'<p id="para-00020">立法机关通过法律时，往往只作原则性规定，把填充细节的任务交由行政机构。有时法律措辞较为模糊。'
'行政机构凭借规则制定权，按照既定程序（包括向公众征求意见的机会）发布规章。在美国，这一程序相当直接且系统化。'
'总统签署法案成为法律后，该法便交由某个行政机构执行；机构随后提出具体规则以细化 legislation。'
'拟议规则刊登于《联邦公报》（<em data-effect="italics">Federal Register</em>），即“美国政府的官方日报”，每个联邦工作日出版。<a href="references" data-type="cite" id="cite-00006" aria-label="Go to 68" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000664"><sup class="os-citation-number">68</sup></a> '
'参见图 10.18。</p>'
).replace('以细化 legislation', '以细化法律内容')

alt5 = 'A text-filled page fromThe Federal Register shows the complicated process for announcing proposed rules.'
alt5z = '《联邦公报》一页密密麻麻的文字，展示公布拟议规则的复杂程序。'
cap5 = '《联邦公报》的这一页展示了公布拟议规则的程序。（图片来源：“The Federal Register”，美国国家档案馆与记录管理局，公有领域）'
B['fig-00005']['zh'] = fig_localize(B['fig-00005']['en'], cap5, {alt5: alt5z, 'Click to enlarge image of ' + alt5: '点击放大图片：' + alt5z})

B['para-00022']['zh'] = (
'<p id="para-00022">要说明官僚机构如何填补细节，可看《联邦酒精管理法》（FAA Act）。该法部分条款旨在保护消费者免受欺骗，'
'并确保“标签向消费者提供有关产品身份与质量的充分信息”。<a href="references" data-type="cite" id="cite-00007" aria-label="Go to 69" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000764"><sup class="os-citation-number">69</sup></a> '
'2011 年，酒精与烟草税收及贸易局提出新规，拟“在获准用于标示美国葡萄酒的葡萄品种名称清单中增设若干新名称”。'
'<a href="references" data-type="cite" id="cite-00008" aria-label="Go to 70" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000864"><sup class="os-citation-number">70</sup></a> '
'公告列明了提交意见的地点（在线、邮寄或当面）与期限。意见期结束后，最终规则正式颁布。'
'申请采纳新名称者须证明：（1）该葡萄品种已获认可；（2）该品种名称有效；（3）该品种用于酿造葡萄酒；（4）该品种在美国种植并使用。'
'<a href="references" data-type="cite" id="cite-00009" aria-label="Go to 71" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000964"><sup class="os-citation-number">71</sup></a> '
'为说明并非所有修改都具有实质意义，新规还更正了旧规中的拼写错误：Agawam 此前被误拼为 Agwam。'
'拟议规则公布后，公众有 30 至 60 天发表意见；机构须考虑这些意见并对重要意见作出回应。<a href="references" data-type="cite" id="cite-00010" aria-label="Go to 72" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001064"><sup class="os-citation-number">72</sup></a> '
'所谓重要意见，是指由不止一个人或团体提出的意见；即便如此，机构并无义务采纳意见期内提出的任何建议。</p>'
)

B['para-00023']['zh'] = (
'<p id="para-00023">这为参与式民主提供了绝佳机会，公民有可能借此直接左右公共政策。必须强调的是，这一过程并非走过场：'
'政策虽通常不会被全盘推翻，却确会经过微调或修改。关键问题在于谁参与、谁施加影响。一般而言，商业团体发表意见的频率远高于个人，也是最具影响力的群体。'
'<a href="references" data-type="cite" id="cite-00011" aria-label="Go to 73" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001164"><sup class="os-citation-number">73</sup></a> '
'这一过程表明，个体行动者确能发挥作用，哪怕这种作用需通过团体活动来传导。</p>'
)

B['para-00024']['zh'] = (
'<p id="para-00024">除参与意见征集外，公众还以多种方式与官僚机构互动。一个常被忽视的例子是“街头层面”的官僚。'
'执行是政策过程的重要环节：规章即便条文具体，仍需在实地适用与落实。想想人们常走的道路限速：'
'若是远离城市的州际公路，限速可能是 70 英里；但在任何一天，实际执行的限速却取决于当天巡逻的州警。'
'有的日子，警察可能决定时速 80 英里以下都不用开罚单；第二天情况或许就不同。正是由警察这位街头官僚，逐日决定了政策的实际样子。</p>'
)

save(slug, d)
