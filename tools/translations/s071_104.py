# -*- coding: utf-8 -*-
"""S071: 10.4 Advantages, Disadvantages, and Challenges of Presidential and Parliamentary Regimes"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-4-advantages-disadvantages-and-challenges-of-presidential-and-parliamentary-regimes'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + '10.4 总统制与议会制的优势、劣势及挑战' + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Learning Outcomes', '学习成果')
    elif b['id'] == 'para-00001':
        b['zh'] = b['en'].replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
    elif b['id'] == 'list-00001':
        b['zh'] = ul_localize(b['en'], {
            'Compare and contrast the advantages and disadvantages of parliamentary and presidential regimes.': '比较议会制与总统制的优势与劣势。',
            'Distinguish between government stability and policy stability.': '区分政府稳定与政策稳定。',
            'Explain what a coalition government is and how these governments potentially work within each regime.': '解释什么是联合政府，以及这类政府在各政体中可能如何运作。',
            'Define political gridlock and political polarization and explain how they may impact public policy.': '界定政治僵局与政治极化，并解释它们如何影响公共政策。',
            'Summarize how minor parties are more viable in a parliamentary regime than they are in a presidential regime.': '概述小党为何在议会制中比在总统制中更具生存空间。'})
    elif b['tag'] == 'h3':
        b['zh'] = sub_text(b['en'], {
            'Governmental Stability versus Policy Stability': '政府稳定与政策稳定',
            'Coalition Governments': '联合政府',
            'Gridlock': '政治僵局',
            'Viable Third Parties': '有生存空间的第三党'})
    elif b['tag'] == 'h4':
        b['zh'] = b['en'].replace('Israeli Opposition Parties Strike Deal to Form New Government', '以色列反对党达成协议组建新政府')

B['para-00002']['zh'] = '<p id="para-00002">每种制度各有优劣。本节主要聚焦于两种制度对政策的影响：稳定性、联合政府、分裂政府以及小党代表权。</p>'

cells = {
 'Presidentialism': '总统制', 'Parliamentarianism': '议会制', 'Advantages': '优势', 'Disadvantages': '劣势',
 'Presidents can claim a mandate and take the lead in setting the legislative agenda.': '总统可以宣称获得授权，并主导立法议程的设定。',
 'If there is divided government, it can lead to gridlock.': '若出现分裂政府，可能导致政治僵局。',
 'A unified政府': '统一政府',
 'A unified government enables the quick enactment of policies.': '统一政府能够迅速制定并实施政策。',
 'Drastic policy change is possible from one government to the next.': '政府更替之间可能出现剧烈的政策变化。',
 'During a time of crisis, a president may be able to act quickly.': '危机时期，总统或许能迅速采取行动。',
 'A president may blame the legislature for policy failures.': '总统可能将政策失败归咎于立法机关。',
 'A clear line of policy-making responsibility helps define accountability.': '清晰的政策制定责任边界有助于明确问责。',
 'Coalition governments may be short-lived, with frequent elections.': '联合政府可能寿命较短，选举频繁。',
 'Separation of powers may better protect rights of minority groups when an independent judiciary has the power of judicial review.': '当独立司法机关拥有司法审查权时，分权制衡或能更好地保护少数群体权利。',
 'One individual must play the roles of both head of state and head of government.': '必须由同一人兼任国家元首与政府首脑。',
 'Minority parties are frequently represented in parliamentary legislatures.': '少数党在议会中经常获得席位。',
 'Minority groups have relatively fewer protections.': '少数群体所获保护相对较少。',
 'Party discipline tends to be weak. Strong presidents or populist leaders can emerge, presenting challenges to democracy.': '党纪往往较弱；强势总统或民粹领袖可能崛起，给民主带来挑战。',
 'Political parties and party discipline tend to be strong.': '政党与党纪往往较强。',
}
B['blk-00003']['zh'] = sub_all_tags(table_localize(B['blk-00003']['en'], cells), 'th', cells)

B['para-00003']['zh'] = (
'<p id="para-00003">任何关于总统制与议会制优劣的讨论，都始于耶鲁大学教授胡安·<span data-type="term" class="no-emphasis" id="term-00004" group-by="L">林茨</span>率先提出的假说：议会制比总统制更稳定，且“唯一拥有长期宪政连续性历史的总统制民主国家是美国”。'
'<a href="references" data-type="cite" id="cite-00001" aria-label="Go to 38" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000151"><sup class="os-citation-number">38</sup></a> '
'对美国人而言，议会制更稳定的说法也许显得奇怪。如前所述，议会制虽有定期选举，却未必是固定任期选举，这意味着短时间内可能举行多次选举。'
'2018 年至 2021 年间，以色列举行了四次选举。<a href="references" data-type="cite" id="cite-00002" aria-label="Go to 39" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000251"><sup class="os-citation-number">39</sup></a> '
'2020 年 4 月，本雅明·内塔尼亚胡再次获邀组建联合政府，<a href="references" data-type="cite" id="cite-00003" aria-label="Go to 40" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000351"><sup class="os-citation-number">40</sup></a> '
'但最终未能成功，并被免去总理职务。<a href="references" data-type="cite" id="cite-00004" aria-label="Go to 41" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000451"><sup class="os-citation-number">41</sup></a></p>'
)

B['para-00004']['zh'] = sub_text(B['para-00004']['en'], {
 'To Americans, this may seem like the very definition of instability.': '对美国人来说，这似乎正是“不稳定”的典型定义。',
 'Within this context, stability refers to the stability of the political system itself and not the stability of any particular government within that system.': '但在这一语境下，稳定指的是政治体制本身的稳定，而非该体制内某一届政府的稳定。',
 'Parliamentary regimes may experience multiple elections in a short space of time, but that does not mean the system itself is unstable.': '议会制可能在短时间内经历多次选举，但这并不意味着制度本身不稳定。',
 'It could simply reflect current electoral politics.': '这可能只是反映了当下的选举政治。',
 'In that respect, the current demographics of a particular country could work against a majority emerging and encourage coalition governments.': '就此而言，某国当前的人口与选民结构可能不利于形成多数，从而促成联合政府。',
 'Deep divisions within the Israeli electorate have made the formation and maintenance of a coalition government difficult.': '以色列选民内部的深刻分裂使联合政府的组建与维系困难重重。',
 'Nevertheless, the political system remains stable and in place, even if the ramifications of Israel’s crisis in determining its leadership do raise some concerns for aspects of the system.': '尽管如此，政治体制依然稳固运转，尽管以色列在产生领导层方面的危机所引发的后果，确实令该体制的某些方面令人担忧。',
 'Any instability provides the opportunity for political change.': '任何不稳定也为政治变革提供了机会。',
})

B['para-00006']['zh'] = (
'<p id="para-00006">一般而言，联合政府比多数党政府寿命更短。<a href="references" data-type="cite" id="cite-00005" aria-label="Go to 42" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000551"><sup class="os-citation-number">42</sup></a> '
'政府存续时间的长短本身并不能说明其效率或推行公共政策的有效性。制度稳定也可理解为政策变革：选民可能认为该制度具有回应能力与适应性。'
'乔治城大学访问研究员何塞普·科洛默发现，由更多政党组成的政府在政策变动方面反而表现出更高稳定性。<a href="references" data-type="cite" id="cite-00006" aria-label="Go to 43" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000651"><sup class="os-citation-number">43</sup></a></p>'
)

B['para-00007']['zh'] = (
'<p id="para-00007">在既有议会结构内组建新政府，并不需要对该结构或其制度作根本改变。'
'试想美国新总统当选时会发生什么：这位总统组建一届新政府。同样，国会选举之后，若党派力量发生显著转移、一党失去多数地位而另一党取得多数，则参众两院或其中一院可能出现新领导层。'
'2020 年总统大选很好地说明了这一点：乔·<span data-type="term" class="no-emphasis" id="term-00002" group-by="B">拜登</span>赢得总统职位并选定内阁；同样，民主党在参议院取得微弱多数，并推举查尔斯（查克）·<span data-type="term" class="no-emphasis" id="term-00003" group-by="S">舒默</span>参议员担任新的多数党领袖。'
'政府是新的，但政府各分支的结构及其制度并未改变。</p>'
)

B['para-00009']['zh'] = sub_text(B['para-00009']['en'], {
 '<span data-type="term" id="term-00007" group-by="p">Political gridlock</span>': '<span data-type="term" id="term-00007" group-by="p">政治僵局</span>',
 'One of the primary disadvantages of presidentialism is the possibility of gridlock.': '总统制的主要弊端之一是可能出现政治僵局。',
 ' is when governments are unable to pass major legislation and stalemates between competing parties take place.': '指政府无法通过重要立法、竞争政党之间陷入僵持的局面。',
 'Certainly, gridlock can occur within parliamentary regimes, but because presidential regimes have separate institutions, they often result in divided government and are biased against coalition building.': '诚然，议会制中也可能出现僵局，但由于总统制的机构彼此分立，往往导致分裂政府，并且不利于联盟构建。',
 'Generally speaking, neither of those conditions is typical of a parliamentary regime.': '一般说来，这两种情形都不是议会制的典型特征。',
 'These conditions in presidential regimes appear to make them more conducive to gridlock.': '总统制中的这些条件似乎使其更易陷入僵局。',
})

B['para-00010']['zh'] = (
'<p id="para-00010">多年来，关于分裂政府是否导致政治僵局一直存在大量争论。'
'耶鲁大学荣休教授大卫·<span data-type="term" class="no-emphasis" id="term-00008" group-by="M">梅休</span>认为，分裂政府并不必然产生僵局，重要的立法成果在分裂政府与统一政府下都会出现。'
'<a href="references" data-type="cite" id="cite-00007" aria-label="Go to 44" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000751"><sup class="os-citation-number">44</sup></a> '
'不过，这并非说僵局从未发生。布鲁金斯学会研究员萨拉·<span data-type="term" class="no-emphasis" id="term-00010" group-by="B">宾德</span>指出，2011—2012 年国会“位列战后最为僵持的国会”。'
'<a href="references" data-type="cite" id="cite-00008" aria-label="Go to 45" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000851"><sup class="os-citation-number">45</sup></a> '
'僵局一旦出现，往往十分显眼：双方公开摆姿态、互相指责造成僵持，而僵局最终也会结束。僵局会结束，说明其中存在自我纠偏的机制；两大政党之间的分歧既不算极大，也不会持续过久。'
'<a href="references" data-type="cite" id="cite-00009" aria-label="Go to 46" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000951"><sup class="os-citation-number">46</sup></a> '
'与此同时，总统制还面临<span data-type="term" class="no-emphasis" id="term-00011" group-by="p">政治极化</span>的风险。尽管政治极化并非总统制独有，但总统制更易助长其发展。</p>'
)

B['para-00011']['zh'] = (
'<p id="para-00011">尤其是过去 30 年间，政治极化不断加剧。<a href="references" data-type="cite" id="cite-00010" aria-label="Go to 47" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001051"><sup class="os-citation-number">47</sup></a> '
'它在政党内部与选民当中究竟达到何种程度，一直存在激烈争论。<a href="references" data-type="cite" id="cite-00011" aria-label="Go to 48" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001151"><sup class="os-citation-number">48</sup></a> '
'政治极化是总统制的一项劣势，令公共政策的制定令人担忧。但极化是否会导致立法程序的系统性崩溃？简言之，或许会。'
'<span data-type="term" class="no-emphasis" id="term-00012" group-by="D">多德</span>与<span data-type="term" class="no-emphasis" id="term-00013" group-by="S">施劳夫纳格尔</span>证明了极化与立法产出之间存在曲线关系。'
'<a href="references" data-type="cite" id="cite-00012" aria-label="Go to 49" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001251"><sup class="os-citation-number">49</sup></a> '
'极化程度较高时，往往更可能干扰政策制定过程；但有意思的是，极化程度过低也会导致产出低下。唯有极化处于中等水平时，立法进展最有可能出现。'
'的确，多德与施劳夫纳格尔指出，应当重视“分裂政府的益处”。因此，尽管总统制不利于联盟构建，佛罗里达大学曼宁·J·道尔政治学杰出学者劳伦斯·C·多德与北伊利诺伊大学教授斯科特·施劳夫纳格尔仍得出结论：分裂政府可能为两党提供“某种动机，促使其真诚谈判、及时妥协，并让政府产出合理且回应民意的政策，因为两党各负责政府的一个分支，若其分支采取阻挠行为，便可能被公众问责”。</p>'
)

alt1 = 'A graph shows the noticeable growth in ideological consistency within the parties. In 2014, the median democrat was more consistently liberal than they were in 1994. In 2014, the median Republican was more consistently conservative than they were in 1994.'
alt1z = '一幅图表显示两党内部意识形态一致性显著上升：2014 年民主党中位选民的自由主义立场比 1994 年更一致，2014 年共和党中位选民的保守主义立场也比 1994 年更一致。'
cap1 = '1994 年至 2014 年间，美国的意识形态分歧扩大。（数据来源：皮尤研究中心《2014 年美国公众的政治极化》；图片来源：莱斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可使用）'
B['fig-00001']['zh'] = fig_localize(B['fig-00001']['en'], cap1, {alt1: alt1z, 'Click to enlarge image of ' + alt1: '点击放大图片：' + alt1z})

B['para-00012']['zh'] = (
'<p id="para-00012">在任何民主国家，<span data-type="term" class="no-emphasis" id="term-00014" group-by="t">第三党</span>或少数党都扮演重要角色。'
'总统制往往促成两党制，使第三党的作用弱于多数实行比例代表制的议会制国家。总统制更易形成两党制的原因有二：'
'其一是投票程序。各国选举方式差异很大，但常见做法是<span data-type="term" id="term-00015" group-by="p">相对多数投票</span>（亦称“简单多数当选制”）。'
'在相对多数投票与<span data-type="term" id="term-00016" group-by="s">单议员选区</span>（每个选区选出一人）之下，两党制很可能形成（此即<span data-type="term" class="no-emphasis" id="term-00017" group-by="D">杜瓦杰定律</span>，已在<a href="9-introduction" aria-label="转至第 9 章：立法机关" data-page-slug="9-introduction" data-page-uuid="f7b7710a-4e8e-400d-a0cb-fc1e6b21ca40" data-page-fragment="">第 9 章：立法机关</a>中讨论）。'
'总统职位可说是“最显眼的单议员选区”。<a href="references" data-type="cite" id="cite-00013" aria-label="Go to 50" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001351"><sup class="os-citation-number">50</sup></a> '
'杜瓦杰定律并非决定性规律，因为它并不保证必然出现两党制，但会推动两党制发展。'
'除投票程序外，总统还必须面向各群体选民争取支持并组建联盟。政党本身便是各类群体的联盟；为了吸引尽可能多的选民，政党更倾向于扩大诉求范围，而非收窄自身定位。</p>'
)

B['para-00013']['zh'] = sub_text(B['para-00013']['en'], {
 'Third parties are much more viable in a parliamentary regime—that is, they have actual representation and voice within the national government.': '第三党在议会制中更具生存空间——也就是说，它们能在国家政府中拥有实际席位与发言权。',
 'The 2018 elections in Italy resulted in over a dozen parties being represented in its parliament.': '2018 年意大利选举后，有十多个政党进入议会。',
 'Generally, this is a positive because voters are much more likely to vote for their first choice.': '总体看这是好事，因为选民更可能投给自己的第一选择。',
 'Within a two-party system, however, voters may vote for their second choice because they do not wish to waste their vote.': '而在两党制下，选民因不愿浪费选票，可能转而投给次优选择。',
 'In a parliamentary regime with proportional representation, the threshold for representation within the parliament can be quite low at less than 5 percent.': '在实行比例代表制的议会制下，进入议会的门槛可以很低，甚至低于 5%。',
 'Once elected, the minority party could potentially find itself holding some power.': '少数党一旦当选，便可能掌握一定权力。',
 'In a parliamentary regime, a minority party may find itself with a disproportionate amount of power as it aligns itself with one of the larger parties.': '在议会制中，少数党若与某个大党结盟，可能获得与其席位不成比例的权力。',
 'While it is possible to exaggerate the power the minority party holds in the partnership, it cannot be dismissed out of hand.': '虽然可能夸大少数党在联盟中的权力，但也不能完全忽视其分量。',
})

B['para-00014']['zh'] = sub_text(B['para-00014']['en'], {
 'In a presidential regime, however, large numbers of voters face the unenviable task of voting for a candidate who is less than their first choice, and voters often frame that choice as voting for the “lesser of two evils.”': '然而在总统制下，大量选民不得不面对投票给并非首选候选人的尴尬处境，并常把这种选择形容为“两害相权取其轻”。',
 'In the 2016 US presidential election, 46 percent of Republicans indicated that neither of the major-party candidates would make a good president.': '在 2016 年美国总统选举中，46% 的共和党人认为两大政党候选人都无法胜任总统。',
 'For Democrat respondents, that percentage, while lower, was also substantial at 33 percent.': '民主党受访者中持此看法的比例虽较低，也高达 33%。',
 'In recent presidential elections, the percent of voters indicating satisfaction with the candidates has never been higher than 72 percent and has been as low as 33 percent.': '在近年的总统选举中，对候选人表示满意的选民比例从未超过 72%，最低曾降至 33%。',
 'See Figure 10.8 .': '参见图 10.8。',
})

alt2 = "A bar graph shows voters’ satisfaction with presidential candidates from 1992 through 2020. Voters who identified as Democrats showed the least satisfaction (33%) in 1992 when Bill Clinton was the Democratic nominee and showed the most satisfaction (72%) in 2008 when Barack Obama was the Democratic nominee. Voters who identified as Republicans showed the least satisfaction (40%) in 1992 and 2016 when George H.W. Bush and Donald Trump (respectively) were the Republican nominee. Republican voters showed the most satisfaction (72%) in 2004 when George W. Bush was the Republican nominee."
alt2z = '一幅柱状图显示 1992 年至 2020 年选民对总统候选人的满意度：民主党选民在 1992 年比尔·克林顿获提名时满意度最低（33%），在 2008 年巴拉克·奥巴马获提名时最高（72%）；共和党选民在 1992 年（老布什）与 2016 年（特朗普）满意度最低（40%），在 2004 年小布什获提名时最高（72%）。'
cap2 = '1992 年至 2020 年的这些数据显示，对本党总统候选人表示满意的登记选民比例较高的政党，往往——但并非总是——赢得选举。（数据来源：皮尤研究中心；图片来源：莱斯大学 OpenStax 版权所有，依 CC BY NC-SA 4.0 许可使用）'
B['fig-00002']['zh'] = fig_localize(B['fig-00002']['en'], cap2, {alt2: alt2z, 'Click to enlarge image of ' + alt2: '点击放大图片：' + alt2z})

save(slug, d)
