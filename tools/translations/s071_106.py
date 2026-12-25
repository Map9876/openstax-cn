# -*- coding: utf-8 -*-
"""S071: 10.6 How Do Cabinets Function in Presidential and Parliamentary Regimes?"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-6-how-do-cabinets-function-in-presidential-and-parliamentary-regimes'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + '10.6 内阁在总统制与议会制中如何运作？' + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Learning Outcomes', '学习成果')
    elif b['id'] == 'para-00001':
        b['zh'] = b['en'].replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
    elif b['id'] == 'list-00001':
        b['zh'] = ul_localize(b['en'], {
            'Describe the scope and selection of cabinet members.': '描述内阁成员的范围与遴选方式。',
            'Explain how cabinets function within their political environment.': '解释内阁在其政治环境中如何运作。',
            'Discuss the relationships between cabinets, the public, and legislatures in presidential and parliamentary regimes.': '讨论总统制与议会制中内阁、公众与立法机关之间的关系。',
            'Analyze the personalization of chief executives and how that impacts cabinet governance.': '分析行政首脑的个人化倾向及其对内阁治理的影响。'})
    elif b['tag'] == 'h3':
        b['zh'] = sub_text(b['en'], {
            'The Scope of Executive Cabinets': '行政内阁的范围',
            'How Cabinets Function in Their Political Environments': '内阁在政治环境中的运作'})
    elif b['tag'] == 'h4':
        b['zh'] = sub_text(b['en'], {
            'The Selection of Cabinet Members': '内阁成员的遴选',
            'The Independence of Cabinet Members': '内阁成员的独立性',
            'The Relationship among Cabinets, Legislatures, and the Public': '内阁、立法机关与公众之间的关系',
            'Cabinets and the Personalization of Chief Executives': '内阁与行政首脑的个人化'})

B['para-00002']['zh'] = (
'<p id="para-00002">总统与首相身边总有人为其提供信息与建议，以辅助决策；其中最为醒目的群体便是<span data-type="term" id="term-00001" group-by="c">内阁</span>。'
'内阁在总统制中的职能可能与在议会制中大不相同。尤其在总统制下，内阁的质量及其对总统决策的影响因总统而异；'
'而在议会制下，各届政府在内阁成员的专业素养以及内阁成员应对行政决策提供实质性意见的预期上，则更为一致。</p>'
)

B['para-00003']['zh'] = (
'<p id="para-00003">在美国，总统内阁由副总统及 15 个行政部门的负责人组成。除司法部外，各部门首长称“部长”（secretary）。'
'不过，他们的权力范围更多与其在官僚体系中的角色相关，而非与总统顾问的身份相关。事实上，贝拉克·奥巴马总统上任三个月后才举行首次完整内阁会议，'
'特朗普总统则在任满六个月时才首次与内阁会面。举行内阁会议更多是出于形象展示，而非制定政策。'
'这并非说内阁成员无法影响总统：就个人而言，他们可能拥有极大的接触机会与影响力，但这种机会与影响力源于与总统的私人关系，未必来自内阁职位本身固有的权力。'
'正如本章前文所述，个体行动者至关重要。</p>'
)

B['para-00004']['zh'] = (
'<p id="para-00004">在议会制下，内阁成员同时是部长或议员，通常（但并非总是）与首相同属一党。'
'在这些制度中，内阁成员在政府运作与公共政策形成中发挥重要作用；首相就任何拟议的行动方针都必须征询内阁意见。'
'在这一框架下，首相是“平等者中的首席”。</p>'
)

B['para-00005']['zh'] = (
'<p id="para-00005">无论何种制度，政治事件总会影响内阁成员的遴选。总统与首相都必须留意当下的政治局势。'
'首相从执政阵营中挑选内阁大臣，阁员应具备所主管部门的必要专长。在总统制下，任命带有政治色彩且高度引人注目，'
'获任命者往往既来自政界内部，也来自政界之外。图 10.12 对比了最近三任美国总统的情况。<a href="references" data-type="cite" id="cite-00004" aria-label="Go to 53" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000553"><sup class="os-citation-number">53</sup></a> '
'虽然多数获任命者具有政府背景，其他领域亦有代表；特朗普的内阁因政府背景者比例较低、商界人士比例较高而格外引人注意。'
'凡在获任命时身为国会议员者，必须辞去民选职位方能出任内阁职务。在美国，宪法（第一条第六款）禁止国会议员兼任其他公职。</p>'
)

alt1 = 'A bar graph shows the distribution of cabinet secretaries based on their previous employment background. In the Obama administration, 80% of cabinet secretaries had a government background, 13% had a military background, none had a business background, and 7% had “other” background. In the Trump administration, 53% of cabinet secretaries had a government background, 13% had a military background, 20% had a business background, and 13% had “other” background. In the Biden  administration, 87% of cabinet secretaries had a government background, 7% had a military background, none had a business background, and 7% had “other” background.'
alt1z = '一幅柱状图按既往职业背景显示内阁部长的分布：奥巴马政府中 80% 有政府背景、13% 有军方背景、无商界背景、7% 为其他背景；特朗普政府中 53% 有政府背景、13% 有军方背景、20% 有商界背景、13% 为其他背景；拜登政府中 87% 有政府背景、7% 有军方背景、无商界背景、7% 为其他背景。'
cap1 = '贝拉克·奥巴马与乔·拜登内阁的多数成员均具政府工作经验；而民粹主义者唐纳德·特朗普近半数内阁成员来自政府之外。（数据来源：Danielle Kurtzleben，《How the Donald Trump Cabinet Stacks Up, in 3 Charts》，<em data-effect="italics">NPR</em>，2016 年 12 月 28 日，<a href="https://www.npr.org/2016/12/28/506299885/how-the-donald-trump-cabinet-stacks-up-in-3-charts" aria-label="转至 https://www.npr.org/2016/12/28/506299885/how-the-donald-trump-cabinet-stacks-up-in-3-charts" data-bare-link="true">https://www.npr.org/2016/12/28/506299885/how-the-donald-trump-cabinet-stacks-up-in-3-charts</a>；图片来源：莱斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可使用）'
B['fig-00001']['zh'] = fig_localize(B['fig-00001']['en'], cap1, {alt1: alt1z, 'Click to enlarge image of ' + alt1: '点击放大图片：' + alt1z})

B['para-00007']['zh'] = (
'<p id="para-00007">若论内阁成员的独立性，总统制与议会制的差异再鲜明不过。两种制度中内阁都发挥重要作用，但内阁的组建方式及其与行政首脑的关系存在显著差异。'
'在总统制（尤其是美国）下，内阁虽有各自主管的实务领域，却不参与总统决策；内阁会议罕见，且多为礼仪性质。'
'正如一位学者所言，在总统制下，“与整个内阁开会已经繁琐而低效，更不必说依赖其集体判断”。'
'尽管内阁部长在总统决策中作用有限，但他们在政策制定与政策执行过程中十分重要。以唐纳德·特朗普的教育部长贝齐·德沃斯为例：'
'任职期间，她对教育政策产生重大影响，最引人注目的是在其主导下，教育部改写了第九条（Title IX）规章，为被指控者提供了更多保护。</p>'
)

alt2 = 'Members of the Japanese cabinet stand for a formal portrait with Prime Minister Yoshihide Suga.'
alt2z = '日本内阁成员与首相菅义伟合影留念。'
cap2 = '在日本的议会制下，首相是内阁首脑，内阁须服从首相权威。图中为 2020 年首相菅义伟（前排正中）与内阁成员合影。（图片来源：“Commemorative Photo 2”，日本首相官邸 <a href="https://www.kantei.go.jp/jp/99_suga/actions/202009/16suganaikaku.html" aria-label="转至 https://www.kantei.go.jp/jp/99_suga/actions/202009/16suganaikaku.html" data-bare-link="true">https://www.kantei.go.jp/jp/99_suga/actions/202009/16suganaikaku.html</a>，日本政府标准使用条款 2.0 版）'
B['fig-00002']['zh'] = fig_localize(B['fig-00002']['en'], cap2, {alt2: alt2z, 'Click to enlarge image of ' + alt2: '点击放大图片：' + alt2z})

B['para-00009']['zh'] = (
'<p id="para-00009">总统制下的内阁运作带有高度个人色彩。由于内阁成员由总统任命且通常须获参议院批准，'
'<a href="references" data-type="cite" id="cite-00005" aria-label="Go to 57" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000553"><sup class="os-citation-number">57</sup></a> '
'内阁反映的是每一位总统本人，而非制度本身。换言之，总统大体可以自行挑选阁员并界定其职责。'
'任何关于美国内阁运作的概括，都容易因某位总统不循常例的具体事例而被推翻；本质上，每届内阁都是独一无二的。'
'此外，历任总统与首相中不乏拥有两个内阁者：一个正式内阁，一个非正式内阁（即所谓“<span data-type="term" id="term-00011" group-by="k">厨房内阁</span>”）。'
'这一说法可追溯至安德鲁·杰克逊总统，他倚重一小圈亲信，其中既有正式阁员，也有私人朋友。首相也曾使用厨房内阁：'
'例如澳大利亚总理凯文·<span data-type="term" class="no-emphasis" id="term-00012" group-by="R">陆克文</span>（2007—2010、2013）的厨房内阁便被称为“四人帮”。批评者通常视这类小圈子为绕开传统制度与程序的尝试。</p>'
)

B['para-00010']['zh'] = (
'<p id="para-00010">在议会制下，内阁是立法过程中不可或缺的一环，内阁大臣与首相关系密切，内阁成员本身也是议员。'
'议会制内阁看似远不如总统制内阁那样因人而异，但认为各任首相的内阁千篇一律则是错误的：首相与内阁的关系可能差别很大。'
'例如，玛格丽特·<span data-type="term" class="no-emphasis" id="term-00013" group-by="T">撒切尔</span>以内阁关系较为强势著称，制定政策时倚重少数大臣；'
'1981 年，她因货币政策分歧解雇了三名内阁大臣，并将另一名降级。<a href="references" data-type="cite" id="cite-00006" aria-label="Go to 58" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000653"><sup class="os-citation-number">58</sup></a> '
'相比之下，其继任者约翰·<span data-type="term" class="no-emphasis" id="term-00014" group-by="M">梅杰</span>则以较为传统的内阁治理方式闻名。</p>'
)

B['para-00011']['zh'] = (
'<p id="para-00011">在总统制下，内阁与立法机关之间几乎没有联系；而在议会制下，两者被认为关系紧密。'
'伍德罗·威尔逊为仿效议会制，曾主张通过宪法修正案要求总统将多数党领袖纳入内阁任部长，但未获成功。'
'<a href="references" data-type="cite" id="cite-00007" aria-label="Go to 59" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000753"><sup class="os-citation-number">59</sup></a> '
'这是他出任总统之前的著述主张，意在增强国会（尤其是众议院）的权力。</p>'
)

B['para-00013']['zh'] = (
'<p id="para-00013">有人认为，就实际运作而言，议会制正开始 resemble 总统制。<a href="references" data-type="cite" id="cite-00008" aria-label="Go to 60" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000853"><sup class="os-citation-number">60</sup></a> '
'毫无疑问，如今的首相显得更具总统气质，内阁的重要性有所下降。从玛格丽特·撒切尔到被称为“世界上最有权力女性”的安格拉·默克尔，'
'首相们日益凸显个人权威，其所属政党的政治命运也系于个人魅力。</p>'
).replace('resemble', '趋近于')

save(slug, d)
