# -*- coding: utf-8 -*-
"""D36-032 导言与延伸阅读"""
import re, sys
sys.path.insert(0, 'tools/translations')
from d36_032_core import inline_tokens, render_token, cite_aria, fig_localize, html_para, put, finish, load, setup
from d36_032_caps import CAPTIONS

SUGG = {
'4-suggestions-for-further-study': [
'Abraham, Henry J. 2003. <em data-effect="italics">Freedom and the Court</em>. New York: Oxford University Press.',
'Ackerman, Bruce. 2007. <em data-effect="italics">Before the Next Attack: Preserving Civil Liberties in an Age of Terrorism</em>. New Haven, CT: Yale University Press.',
'Bilder, Mary Sarah. 2008. <em data-effect="italics">The Transatlantic Constitution: Colonial Legal Culture and the Empire</em>. Cambridge, MA: Harvard University Press.',
'Carter, Barton T., Marc A. Franklin, and Jay B. Wright. 1993. <em data-effect="italics">The First Amendment and the Fifth Estate: Regulation of Electronic Mass Media</em>. Westbury, NY: Foundation Press.',
'Domino, John C. 2002. <em data-effect="italics">Civil Rights and Liberties in the 21st Century</em>, 2nd ed. New York: Longman.',
'Garrow, David J. 1998. <em data-effect="italics">Liberty and Sexuality: The Right to Privacy and the Making of Roe v. Wade</em>. Berkeley: University of California Press.',
'Levy, Leonard. 1968. <em data-effect="italics">Origins of the Fifth Amendment: The Right Against Self-Incrimination</em>. New York: Oxford University Press.',
'Lewis, Anthony. 2007. <em data-effect="italics">Freedom for the Thought That We Hate: A Biography of the First Amendment</em>. New York: Basic Books.',
'Lukianoff, Greg. 2002. <em data-effect="italics">Unlearning Liberty: Campus Censorship and the End of American Debate</em>. New York: Encounter Books.',
'Schwarz, John E. 2005. <em data-effect="italics">Freedom Reclaimed: Rediscovering the American Vision</em>. Baltimore: John Hopkins University Press.',
'Waldman, Michael. 2015. <em data-effect="italics">The Second Amendment: A Biography</em>. New York: Simon &amp; Schuster.',
],
'5-suggestions-for-further-study': [
'Anderson, Terry H. 2004. <em data-effect="italics">The Pursuit of Fairness: A History of Affirmative Action</em>. New York: Oxford University Press.',
'Baker, Jean H., ed. 2002. <em data-effect="italics">Votes for Women: The Struggle for Suffrage Revisited</em>. New York: Oxford University Press.',
'Blackmon, Douglas A. 2008. <em data-effect="italics">Slavery by Another Name: The Re-Enslavement of Black Americans from the Civil War to World War II</em>. New York: Doubleday.',
'Catsam, Derek Charles. 2011. <em data-effect="italics">Freedom’s Main Line: The Journey of Reconciliation and the Freedom Rides</em>. Lexington: University Press of Kentucky.',
'Chappell, David L. 2014. <em data-effect="italics">Waking from the Dream: The Struggle for Civil Rights in the Shadow of Martin Luther King, Jr.</em> New York: Random House.',
'Faderman, Lillian. 2015. <em data-effect="italics">The Gay Revolution: The Story of the Struggle</em>. New York: Simon &amp; Schuster.',
'Fairclough, Adam. 2002. <em data-effect="italics">Better Day Coming: Blacks and Equality, 1890–2000</em>. New York: Penguin Books.',
'Flexner, Eleanor, and Ellen Fitzpatrick. 1996. <em data-effect="italics">Century of Struggle: The Woman’s Rights Movement in the United States</em>, 3rd ed. Cambridge, MA: Belknap Press.',
'Magnuson, Stewart. 2013. <em data-effect="italics">Wounded Knee 1973: Still Bleeding: The American Indian Movement, the FBI, and their Fight to Bury the Sins of the Past</em>. Arlington, VA: Courtbridge Publishing.',
'Rosales, Arturo F., and Francisco A. Rosales. 1997. <em data-effect="italics">Chicano! The History of the Mexican American Civil Rights Movement</em>, 2nd ed. Houston, TX: Arte Público Press.',
'Soennichsen, John. 2011. <em data-effect="italics">The Chinese Exclusion Act of 1882</em>. Santa Barbara, CA: Greenwood.',
'Wilkins, David E., and K. Tsianina Lomawaima. 2002. <em data-effect="italics">Uneven Ground: American Indian Sovereignty and Fede</em>',
],
'6-suggestions-for-further-study': [
'Alvarez, Michael, and John Brehm. 2002. <em data-effect="italics">Hard Choices, Easy Answers: Values, Information and American Public Opinion.</em> Princeton: Princeton University Press.',
'Campbell, Angus, Philip Converse, Warren Miller, and Donald Stokes. 1980. <em data-effect="italics">The American Voter: Unabridged Edition.</em> Chicago: University of Chicago Press.',
'Canes-Wrone, Brandice. 2005. <em data-effect="italics">Who Leads Whom? Presidents, Policy and the Public.</em> Chicago: University of Chicago Press.',
'Downs, Anthony. 1957. <em data-effect="italics">An Economic Theory of Democracy.</em> New York: Harper.',
'Lewis-Beck, Michael S., Helmut Norpoth, William Jacoby, and Herbert Weisberg. 2008. <em data-effect="italics">The American Voter Revisited.</em> Ann Arbor: University of Michigan Press.',
'Lippmann, Walter. 1922. <em data-effect="italics">Public Opinion.</em> New York: Harcourt, Brace and Co.',
'Lupia, Arthur, and Mathew McCubbins. 1998. <em data-effect="italics">The Democratic Dilemma.</em> Cambridge: Cambridge University Press.',
'Pew Research Center（<a href="http://www.pewresearch.org/" aria-label="访问 http://www.pewresearch.org/" data-bare-link="true">http://www.pewresearch.org/</a>）。',
'Real Clear Politics 民调中心（<a href="http://www.realclearpolitics.com/epolls/latest_polls/" aria-label="访问 http://www.realclearpolitics.com/epolls/latest_polls/" data-bare-link="true">http://www.realclearpolitics.com/epolls/latest_polls/</a>）。',
'Zaller, John. 1992. <em data-effect="italics">The Nature and Origins of Mass Opinion.</em> Cambridge: Cambridge University Press.',
],
}

def inline_fill(en, zh):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120])
    out = [segs[0]]
    for i, t in enumerate(toks):
        out.append(render_token(t, i))
        out.append(segs[2 * i + 2])
    return cite_aria(''.join(out))

INTRO = {
'5-introduction': {
'OSC_AmGov_05_00_ZeroMosque': CAPTIONS['OSC_AmGov_05_00_ZeroMosque'],
'fs-id1164435570435': '美国宪法及其自由、平等与正义的立国原则举世闻名、为人效仿。然而，并非所有生活在美国的人都能享有法律所承诺的同等对待与自由。若考察女性、移民、有色人种、LGBTQ 群体、残障人士及其他群体的经历，便可见大多数美国人曾被剥夺基本权利与机会，有时甚至被剥夺公民身份本身。这个关于美国的理念，确是一项仍在推进中的事业。',
'fs-id1164435567110': '争取公民权利的历史，是一批勇敢的个人与社会运动唤醒同胞、促使立法者行动并激励法院兑现立国承诺的故事。尽管仍有许多改变尚待完成，过去一百年已取得显著进展。然而，正如各州议会中一层薄薄伪装下的压制选民法案所显示的（{{0}}），这些群体的成员依然遭遇偏见、歧视，甚至被排斥在公民生活之外。',
'fs-id1164435561260': '公民自由与公民权利有何区别？非裔美国人争取公民权利的斗争如何演进？妇女为赢得投票权克服了哪些障碍，她们与其他美国群体至今仍面临哪些阻碍？本章在探讨公民权利核心概念的同时，将回答这些问题及其他疑问。',
},
'6-introduction': {
'OSC_AmGov_06_00_Romney': CAPTIONS['OSC_AmGov_06_00_Romney'],
'fs-id1163757296361': '2012 年 11 月 7 日，即总统选举次日，记者找到了米特·罗姆尼的过渡网站，详尽列出这位共和党候选人关于即将举行的就职庆典以及内阁与白宫任命标准的计划，并预留了接受提名演说视频的位置。{{0}}然而，{{1}}却输掉了入主白宫的竞选。事实上，罗姆尼的竞选团队自信必胜，甚至未准备败选演说。他们怎么会判断失误？罗姆尼团队归咎于竞选团队自身的民调。因相信共和党选民投票意愿极高，罗姆尼的民调人员高估了实际投票人数（{{2}}）。{{3}}竞选民调显示罗姆尼与巴拉克·奥巴马总统选情接近，尽管非竞选民调显示奥巴马领先。{{4}}选举之夜，罗姆尼发表了仓促起草的败选演说，仍不明自己何以落败。',
'fs-id1163757247157': '在 2016 年选举中，多数民调在选前数日显示民主党提名人希拉里·克林顿在全国及摇摆州均占优势。然而，随着大批新选民——即民调未将其视作可能投票者的人群——参与投票，共和党提名人唐纳德·特朗普当选总统。正如许多失望的候选人所知，公众舆论至关重要；舆论如何形成、我们如何测量舆论，同样重要。但影响究竟有多大、又为何如此？这些是本章将探讨的问题。',
},
'7-introduction': {
'OSC_AmGov_07_00_Cruz': CAPTIONS['OSC_AmGov_07_00_Cruz'],
'fs-id1171474433332': '在 2020 年选举阵容庞大、多元的民主党总统候选人中，皮特·布蒂吉格以富有竞争力的姿态脱颖而出。他是印第安纳州南本德市年轻且相对不知名的市长，与许多对手相比从政经验有限。然而，布蒂吉格在正式经验上的不足，由他清晰阐述复杂政策的天赋以及在记者追问下保持镇定甚至积极应对的能力所弥补。他反复接受福克斯新闻采访，在民主党阵营中颇为与众不同。布蒂吉格毕业于哈佛大学，曾获罗德奖学金，2009 至 2017 年在美国海军预备役服役，包括在阿富汗部署七个月。他也是两党中首位认真角逐总统初选季的公开出柜 LGBTQ 候选人。',
'fs-id1171472079383': '布蒂吉格于 2019 年 4 月 14 日正式宣布参选总统。他努力完成对艾奥瓦州与新罕布什尔州等早期投票州的必要拜访，包括 2019 年 9 月在曼彻斯特举行的“退伍军人投票”候选人论坛。通过强调自己军旅生涯中的具体经历，布蒂吉格希望让听众把他视为一名退伍军人、视为他们中的一员。{{0}}与美国各级政府候选人大致相同，布蒂吉格明白竞选必须接触选民并促使其投票，否则便会惨败。但究竟是什么促使选民走进投票站？他们又如何作出投票决定？这些只是本章将探讨的关于投票与选举的若干问题。',
},
}

for slug, zhs in SUGG.items():
    d=load(slug); setup(d,slug)
    ps=[b for b in d['blocks'] if b['tag']=='p']
    assert len(ps)==len(zhs),(slug,len(ps),len(zhs))
    for b, zh in zip(ps,zhs):
        put(d,b['id'],'<p id="'+b['id']+'">'+cite_aria(zh)+'</p>')
    finish(d,slug)

for slug, P in INTRO.items():
    d=load(slug); setup(d,slug)
    B={b['id']:b['en'] for b in d['blocks']}
    for bid,zh in P.items():
        if bid.startswith('OSC_') or bid.startswith('OSX_'):
            put(d,bid,fig_localize(B[bid],zh))
        elif '{{' in zh:
            put(d,bid,inline_fill(B[bid],zh))
        else:
            put(d,bid,html_para(bid,zh))
    finish(d,slug)
