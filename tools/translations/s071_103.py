# -*- coding: utf-8 -*-
"""S071: 10.3 The Executive in Parliamentary Regimes"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-3-the-executive-in-parliamentary-regimes'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + '10.3 议会制下的行政机关' + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Learning Outcomes', '学习成果')
    elif b['id'] == 'para-00001':
        b['zh'] = b['en'].replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
    elif b['id'] == 'list-00001':
        b['zh'] = ul_localize(b['en'], {
            'Describe how a government is formed in a parliamentary regime.': '描述议会制下政府如何组建。',
            'Summarize the role of the prime minister in the government.': '概述首相在政府中的角色。',
            'Demonstrate why political parties matter more in a parliamentary regime.': '说明政党为何在议会制中更为重要。',
            'Explain what a confidence vote is and discuss its implications.': '解释什么是信任投票并讨论其影响。'})
    elif b['tag'] == 'h3':
        b['zh'] = sub_text(b['en'], {
            'Parliamentary Regimes and the Electoral Connection': '议会制与选举关联',
            'Executive Power in Parliamentary Regimes': '议会制下的行政权'})

B['para-00002']['zh'] = (
'<p id="para-00002">在议会制下，选民选出议院代表，并依据选举结果组建政府。某一政党有可能赢得立法机关多数席位；'
'若出现这种情况，同为议员的首相将受邀组阁，且来自多数党。若没有政党取得多数，各方就开始谈判以组建联盟。'
'与总统制相比，议会制更看重政党及其政策立场。行政首脑的个人性格虽不像在总统制中那样重要，但并非毫无影响。'
'政党领袖广为人知，首相拥有可观的行政权力：他们掌控内阁及内阁成员构成，并有权解散政府、宣布新的选举。</p>'
)

B['para-00003']['zh'] = sub_text(B['para-00003']['en'], {
 'While parties matter in a presidential regime, they matter more in a parliamentary regime.': '政党在总统制中固然重要，但在议会制中更为关键。',
 'In a presidential regime, where votes for president do not affect the partisan composition of the legislature, candidates appeal to a broad spectrum of voters in an attempt to get voters to cross party lines.': '在总统制下，投给总统的选票不影响立法机关的党派构成，因此候选人会面向广泛选民呼吁，争取跨党派支持。',
 'Within a parliamentary regime, the calculus is much different because the chief executive emerges from the party that wins the majority.': '而在议会制下，政治算计截然不同，因为行政首脑出自赢得多数的政党。',
 'Even if a coalition government is required, it is likely that the prime minister will be a member of the party that won the most seats.': '即便需要组建联合政府，首相也很可能来自议席最多的政党。',
 'When voters choose whom to vote for, they understand that calculus and vote accordingly.': '选民在投票时深谙这一逻辑，并据此作出选择。',
})

B['para-00005']['zh'] = (
'<p id="para-00005">由于首相本人是立法机关成员，其权力基础与总统制不同。议会制虽定期举行选举，但未必如总统制那样有固定任期（例如每四年一次）。'
'事实上，过去 20 年间意大利举行了 10 次选举，首相平均任期约 845 天（作者自行计算）。在议会制下，任何政策失误都可能触发信任投票或新的选举，从而导致首相下台。'
'有些议会制国家实行固定任期选举，另一些则规定最长任期，以防任何政府无限期执政。</p>'
)

B['para-00006']['zh'] = (
'<p id="para-00006"><span data-type="term" id="term-00002" group-by="c">信任投票</span>（有时也称不信任投票）发生在部分议员不再支持政府之时，具体程序与措辞各国不一。'
'通过不信任投票须获多数支持。若政府败北，则会出现两种结果之一：组建新政府，或举行选举。'
'即使组建新政府，其党派分布也会反映原政府格局，但现任首相通常难以继续留任。不信任投票也可能发生在执政多数党或执政联盟内部，此时针对的是首相而非整个政府。'
'虽然不信任投票较为罕见，2021 年 6 月瑞典首相斯特凡·<span data-type="term" class="no-emphasis" id="term-00004" group-by="L">勒文</span>（瑞典）仍在不信任投票中落败，被迫辞职。<a href="references" data-type="cite" id="cite-00001" aria-label="Go to 36" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000150"><sup class="os-citation-number">36</sup></a> '
'不过，各方并未举行新选举，而是展开联盟谈判；勒文得以组建联盟，并在新政府成立投票中重新掌权。<a href="references" data-type="cite" id="cite-00002" aria-label="Go to 37" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000250"><sup class="os-citation-number">37</sup></a> '
'但联盟并非轻易就能建成：2010 年伊拉克总理努里·<span data-type="term" class="no-emphasis" id="term-00005" group-by="a">马利基</span>为组建联合政府，花了近六个月才搭起可运转的联盟。</p>'
)

alt1 = 'Former British Prime Minister Theresa May walks with the then-President of the European Parliament Antonio Tajani.'
alt1z = '英国前首相特雷莎·梅与欧洲议会时任主席安东尼奥·塔亚尼并肩行走。'
alt1z = '英国时任首相特雷莎·梅与欧洲议会时任主席安东尼奥·塔亚尼在一起；此前不到一个月，梅在脱欧谈判困局中挺过了英国议会的不信任投票。'
cap1 = '在英国议会就脱欧谈判陷入僵局之际，时任首相特雷莎·梅挺过不信任投票后不到一个月，与欧洲议会时任主席安东尼奥·塔亚尼会面。（图片来源：“May at the EP”，欧洲议会／Flickr，CC BY 4.0；© 欧盟 2019－来源：欧洲议会）'
B['fig-00001']['zh'] = fig_localize(B['fig-00001']['en'], cap1, {alt1: alt1z, 'Click to enlarge image of ' + alt1: '点击放大图片：' + alt1z})

B['para-00007']['zh'] = sub_text(B['para-00007']['en'], {
 'One of the advantages of a parliamentary regime is greater party discipline.': '议会制的一大优势是更强的党纪。',
 'Prime ministers can count on the loyalty of party members.': '首相可以依靠本党议员的忠诚。',
 'Members who choose to go against the party do so at their own political risk.': '选择违背党意的议员须自行承担政治风险。',
 'This has a direct impact on public policy and informs how the relationship between the executive and the legislature differs between the two systems.': '这直接影响公共政策，也决定了两种制度中行政机关与立法机关关系的不同。',
 'A president is outside the legislature; the prime minister is in the legislature.': '总统位于立法机关之外，首相则在立法机关之内。',
 'This means there is consistency between the chief executive’s policy agenda and the legislature’s.': '这意味着行政首脑的政策议程与立法机关之间具有一致性。',
})

save(slug, d)
