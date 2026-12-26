# -*- coding: utf-8 -*-
"""D36-032 shared helpers for american-government-3e chapters 4-7."""
import json, html as htmllib, re, sys, os

BOOK = 'american-government-3e'
SLUGS = open('/tmp/d36_032_slugs.txt').read().split() if os.path.exists('/tmp/d36_032_slugs.txt') else []

TITLES = {
 '4-4-interpreting-the-bill-of-rights': '4.4 解读《权利法案》',
 '4-key-terms': '关键术语', '4-summary': '本章小结', '4-review-questions': '复习题',
 '4-critical-thinking-questions': '批判性思考题', '4-suggestions-for-further-study': '延伸阅读建议',
 '5-introduction': '导言',
 '5-1-what-are-civil-rights-and-how-do-we-identify-them': '5.1 什么是公民权利，我们如何识别它们？',
 '5-2-the-african-american-struggle-for-equality': '5.2 非裔美国人争取平等的斗争',
 '5-3-the-fight-for-womens-rights': '5.3 争取妇女权利的斗争',
 '5-4-civil-rights-for-indigenous-groups-native-americans-alaskans-and-hawaiians': '5.4 原住民群体的公民权利：美洲原住民、阿拉斯加原住民与夏威夷原住民',
 '5-5-equal-protection-for-other-groups': '5.5 其他群体的平等保护',
 '5-key-terms': '关键术语', '5-summary': '本章小结', '5-review-questions': '复习题',
 '5-critical-thinking-questions': '批判性思考题', '5-suggestions-for-further-study': '延伸阅读建议',
 '6-introduction': '导言',
 '6-1-the-nature-of-public-opinion': '6.1 公众舆论的性质',
 '6-2-how-is-public-opinion-measured': '6.2 公众舆论如何测量？',
 '6-3-what-does-the-public-think': '6.3 公众怎么想？',
 '6-4-the-effects-of-public-opinion': '6.4 公众舆论的影响',
 '6-key-terms': '关键术语', '6-summary': '本章小结', '6-review-questions': '复习题',
 '6-critical-thinking-questions': '批判性思考题', '6-suggestions-for-further-study': '延伸阅读建议',
 '7-introduction': '导言',
 '7-1-voter-registration': '7.1 选民登记',
 '7-2-voter-turnout': '7.2 投票率',
 '7-3-elections': '7.3 选举',
 '7-4-campaigns-and-voting': '7.4 竞选与投票',
 '7-5-direct-democracy': '7.5 直接民主',
 '7-key-terms': '关键术语', '7-summary': '本章小结', '7-review-questions': '复习题',
}

HEADINGS = {
 'Learning Objectives': '学习目标', 'Chapter Outline': '本章提纲',
 'Summary': '本章小结', 'Review Questions': '复习题',
 'Critical Thinking Questions': '批判性思考题', 'Suggestions for Further Study': '延伸阅读建议',
 'Key Terms': '关键术语', 'Introduction': '导言', 'Get Connected!': '参与互动！',
 'Link to Learning': '拓展学习', 'Insider Perspective': '内部视角', 'Milestone': '里程碑',
 'Finding a Middle Ground': '寻找中间立场',
 'THE NINTH AMENDMENT': '第九条修正案', 'THE TENTH AMENDMENT': '第十条修正案',
 'Student-Led Constitutional Change': '由学生推动的宪政变革',
 'THE RIGHT TO PRIVACY': '隐私权', 'Sexual Privacy': '性隐私',
 'Privacy of Communications and Property': '通信与财产隐私',
 'DEFINING CIVIL RIGHTS': '界定公民权利', 'IDENTIFYING DISCRIMINATION': '识别歧视',
 'PUTTING CIVIL RIGHTS IN THE CONSTITUTION': '将公民权利写入宪法',
 'IDENTIFYING CIVIL RIGHTS ISSUES': '识别公民权利问题',
 'Join the Fight for Civil Rights': '加入争取公民权利的行动',
 'SLAVERY AND THE CIVIL WAR': '奴隶制与内战', 'RECONSTRUCTION': '重建时期',
 'CIVIL RIGHTS IN THE COURTS': '法院中的公民权利', 'LEGISLATING CIVIL RIGHTS': '公民权利立法',
 'CONTINUING CHALLENGES FOR AFRICAN AMERICANS': '非裔美国人面临的持续挑战',
 'Affirmative Action': '平权行动',
 'THE EARLY WOMEN’S RIGHTS MOVEMENT AND WOMEN’S SUFFRAGE': '早期妇女权利运动与妇女选举权',
 'CIVIL RIGHTS AND THE EQUAL RIGHTS AMENDMENT': '公民权利与《平等权利修正案》',
 'CONTINUING CHALLENGES FOR WOMEN': '妇女面临的持续挑战',
 'Harry Burn and the Tennessee General Assembly': '哈里·伯恩与田纳西州议会',
 'NATIVE AMERICANS LOSE THEIR LAND AND THEIR RIGHTS': '美洲原住民失去土地与权利',
 'THE FIGHT FOR NATIVE AMERICAN RIGHTS': '争取美洲原住民权利的斗争',
 'ALASKA NATIVES AND NATIVE HAWAIIANS REGAIN SOME RIGHTS': '阿拉斯加原住民与夏威夷原住民重获部分权利',
 'HISPANIC/LATINO CIVIL RIGHTS': '西班牙裔／拉美裔的公民权利',
 'East L.A. Student Walkouts': '东洛杉矶学生罢课',
 'ASIAN AMERICAN CIVIL RIGHTS': '亚裔美国人的公民权利',
 'THE FIGHT FOR CIVIL RIGHTS IN THE LGBTQ COMMUNITY': 'LGBTQ 群体争取公民权利的斗争',
 'CIVIL RIGHTS AND THE AMERICANS WITH DISABILITIES ACT': '公民权利与《美国残疾人法案》',
 'THE RIGHTS OF RELIGIOUS MINORITIES': '宗教少数群体的权利',
 'WHAT IS PUBLIC OPINION?': '什么是公众舆论？', 'POLITICAL SOCIALIZATION': '政治社会化',
 'SOCIALIZATION AGENTS': '社会化主体', 'SOCIALIZATION AND IDEOLOGY': '社会化与意识形态',
 'Express Yourself': '表达自我', 'IDEOLOGIES AND THE IDEOLOGICAL SPECTRUM': '意识形态与意识形态光谱',
 'TAKING A POLL': '开展民意调查', 'The Ins and Outs of Polls': '民意调查的来龙去脉',
 'TECHNOLOGY AND POLLING': '技术与民意调查', 'PROBLEMS IN POLLING': '民意调查的问题',
 'PUSH POLLS': '诱导式民调',
 'EXPERIENCES THAT AFFECT PUBLIC OPINION': '影响公众舆论的经历',
 'OPINIONS ABOUT POLITICS AND POLICIES': '对政治与政策的看法',
 'PUBLIC OPINION AND POLITICAL INSTITUTIONS': '公众舆论与政治制度',
 'Public Mood and Watershed Moments': '公众情绪与转折点',
 'PUBLIC OPINION AND ELECTIONS': '公众舆论与选举',
 'Should Exit Polls Be Banned?': '是否应禁止出口民调？',
 'PUBLIC OPINION AND GOVERNMENT': '公众舆论与政府',
 'VOTER REGISTRATION ACROSS THE UNITED STATES': '全美各地的选民登记',
 'HOW DOES SOMEONE REGISTER TO VOTE?': '如何登记投票？',
 'WHO IS ALLOWED TO REGISTER?': '谁有资格登记？',
 'Where to Register?': '在哪里登记？',
 'COUNTING VOTERS': '统计投票者',
 'WHAT FACTORS DRIVE VOTER TURNOUT?': '哪些因素推动投票率？',
 'Making a Difference': '带来改变',
 'WHAT FACTORS DECREASE VOTER TURNOUT?': '哪些因素拉低投票率？',
 'DECIDING TO RUN': '决定是否参选', 'CAMPAIGN FINANCE LAWS': '竞选资金法',
 'NOMINATION STAGE': '提名阶段', 'CONVENTION SEASON': '全国代表大会季',
 'GENERAL ELECTIONS AND ELECTION DAY': '大选与选举日', 'Inside the Debate': '辩论内幕',
 'THE ELECTORAL COLLEGE': '选举人团', 'MIDTERM ELECTIONS': '中期选举',
 'FUNDRAISING': '筹款', 'COMPARING PRIMARY AND GENERAL CAMPAIGNS': '初选与大选竞选之比较',
 'TECHNOLOGY': '技术', 'VOTER DECISION MAKING': '选民的决策',
 'DIRECT DEMOCRACY DEFINED': '直接民主的界定',
 'POLICYMAKING THROUGH DIRECT DEMOCRACY': '通过直接民主制定政策',
 'Too Much Democracy?': '民主太多了吗？',
}

OUTLINE = {
 '5-introduction': [
  ('5.1', '5-1-what-are-civil-rights-and-how-do-we-identify-them', '5.1 什么是公民权利，我们如何识别它们？'),
  ('5.2', '5-2-the-african-american-struggle-for-equality', '5.2 非裔美国人争取平等的斗争'),
  ('5.3', '5-3-the-fight-for-womens-rights', '5.3 争取妇女权利的斗争'),
  ('5.4', '5-4-civil-rights-for-indigenous-groups-native-americans-alaskans-and-hawaiians', '5.4 原住民群体的公民权利：美洲原住民、阿拉斯加原住民与夏威夷原住民'),
  ('5.5', '5-5-equal-protection-for-other-groups', '5.5 其他群体的平等保护'),
 ],
 '6-introduction': [
  ('6.1', '6-1-the-nature-of-public-opinion', '6.1 公众舆论的性质'),
  ('6.2', '6-2-how-is-public-opinion-measured', '6.2 公众舆论如何测量？'),
  ('6.3', '6-3-what-does-the-public-think', '6.3 公众怎么想？'),
  ('6.4', '6-4-the-effects-of-public-opinion', '6.4 公众舆论的影响'),
 ],
 '7-introduction': [
  ('7.1', '7-1-voter-registration', '7.1 选民登记'),
  ('7.2', '7-2-voter-turnout', '7.2 投票率'),
  ('7.3', '7-3-elections', '7.3 选举'),
  ('7.4', '7-4-campaigns-and-voting', '7.4 竞选与投票'),
  ('7.5', '7-5-direct-democracy', '7.5 直接民主'),
 ],
}

OUTCOMES = {
 '4-4-interpreting-the-bill-of-rights': [
  '说明第九条与第十条修正案如何体现对其他权利的理解',
  '识别宪法所蕴含的“隐私权”的两种含义',
  '解释隐私权适用于堕胎与同性关系时所引发的争议',
 ],
 '5-1-what-are-civil-rights-and-how-do-we-identify-them': [
  '界定公民权利的概念',
  '描述法院判定某项歧视性法律或法规违宪时采用的标准',
  '识别认定公民权利问题的三个核心问题',
 ],
 '5-2-the-african-american-struggle-for-equality': [
  '指出非裔美国人民权史中的关键事件',
  '解释法院、国会与行政部门如何支持民权运动',
  '描述基层力量在民权运动中的作用',
 ],
 '5-3-the-fight-for-womens-rights': [
  '描述争取妇女权利的早期努力',
  '解释《平等权利修正案》为何未能获得批准',
  '描述二十世纪妇女获得更多权利的途径',
  '分析妇女为何仍遭受不平等待遇',
 ],
 '5-4-civil-rights-for-indigenous-groups-native-americans-alaskans-and-hawaiians': [
  '概述美洲原住民遭受歧视的历史',
  '描述 1960 至 1990 年间美洲原住民公民权利的扩展',
  '讨论美洲原住民今日仍面临的问题',
 ],
 '5-5-equal-protection-for-other-groups': [
  '讨论西班牙裔／拉美裔美国人与亚裔美国人面临的歧视',
  '描述非裔美国人民权运动对拉美裔、亚裔与 LGBTQ 民权运动的影响',
  '描述联邦政府为改善残疾人机会所采取的行动',
  '描述宗教少数群体遭受的歧视',
 ],
 '6-1-the-nature-of-public-opinion': [
  '界定公众舆论与政治社会化',
  '解释政治社会化在美国政治体系中的过程与作用',
  '比较公民获取政治信息的不同方式',
  '解释信念与意识形态如何影响公众舆论的形成',
 ],
 '6-2-how-is-public-opinion-measured': [
  '解释如何收集有关公众舆论的信息',
  '识别测量与量化公众舆论的常见方法',
  '分析民意调查，判断其是否准确测量了民众意见',
 ],
 '6-3-what-does-the-public-think': [
  '解释美国人为何对政治、政策议题与政治制度持有多种看法',
  '识别改变公众舆论的因素',
  '比较公众对政府各部门的支持程度',
 ],
 '6-4-the-effects-of-public-opinion': [
  '解释公众舆论在何种情境下影响政策',
  '比较公众舆论对政府各部门与政治人物的不同影响',
  '识别引发公众舆论冲突的情形',
 ],
 '7-1-voter-registration': [
  '指出美国政府推动选民权利与登记的方式',
  '概括各州选民登记方法的异同',
  '分析各州提高登记率、减少舞弊的做法',
 ],
 '7-2-voter-turnout': [
  '识别促使已登记选民投票的因素',
  '讨论阻碍公民投票的情形',
  '分析美国投票率偏低的原因',
 ],
 '7-3-elections': [
  '描述选举过程的各个阶段',
  '比较初选与党团会议制度',
  '概括初选结果如何促成各党候选人的提名',
 ],
 '7-4-campaigns-and-voting': [
  '比较不同选举的竞选方式',
  '识别竞选团队接触选民的策略',
  '分析通常影响选民决定的因素',
 ],
 '7-5-direct-democracy': [
  '识别直接民主的不同形式及其缘由',
  '概括将公民倡议付诸选票所需的步骤',
  '解释为何有些政策由民选代表制定、另一些由选民决定',
 ],
}


def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()


def cite_aria(z):
    z = re.sub(r'aria-label="Go to Section ([^"]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"', z)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"', z)
    z = re.sub(r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"', z)
    z = re.sub(r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"', z)
    return z


def text_node(h, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + zh + m.group(3), h, count=1)


def html_para(bid, zh):
    return '<p id="' + bid + '">' + zh + '</p>'


def html_ul(bid, items):
    return '<ul id="' + bid + '">\n' + ''.join('<li>' + x + '</li>' for x in items) + '</ul>'


def html_dl(en, term_zh, def_zh):
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', lambda m: m.group(1) + term_zh + m.group(3), en, count=1)
    z = re.sub(r'(<dd[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + def_zh + m.group(3), z, count=1)
    return cite_aria(z)


def fig_localize(en, caption_zh):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    z = z.replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
    z = re.sub(r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"', z)
    return z


def setup(d, slug, title_zh=None):
    title_zh = title_zh or TITLES[slug]
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = text_node(h, title_zh)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + (title_zh.split(' ', 1)[-1] if ' ' in title_zh else title_zh) + x.group(3), h)
        elif b['tag'] in ('h2', 'h3', 'h4') and clean(h) in HEADINGS:
            b['zh'] = text_node(h, HEADINGS[clean(h)])
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif b['tag'] == 'ul' and 'os-chapter-objectives' in h and slug in OUTLINE:
            items = [f'<a class="os-chapter-objective" href="{s}" aria-label="转至 {n} {z}" data-page-slug="{s}">{z}</a>'
                     for n, s, z in OUTLINE[slug]]
            b['zh'] = '<ul class="os-chapter-objectives">' + ''.join('<li class="os-chapter-objective">' + x + '</li>' for x in items) + '</ul>'
        elif b['tag'] == 'ul' and slug in OUTCOMES:
            b['zh'] = html_ul(i, OUTCOMES[slug])
        elif b['tag'] == 'h2' and clean(h) == 'Summary':
            b['zh'] = text_node(h, '本章小结')
        elif b['tag'] == 'h2' and clean(h) == 'Key Terms':
            b['zh'] = text_node(h, '关键术语')
        elif b['tag'] == 'h2' and clean(h) == 'Review Questions':
            b['zh'] = text_node(h, '复习题')
        elif b['tag'] == 'h2' and clean(h) == 'Critical Thinking Questions':
            b['zh'] = text_node(h, '批判性思考题')
        elif b['tag'] == 'h2' and clean(h) == 'Suggestions for Further Study':
            b['zh'] = text_node(h, '延伸阅读建议')
        if b['zh']:
            b['zh'] = cite_aria(b['zh'])


def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))


def put(d, bid, zh):
    B = {b['id']: b for b in d['blocks']}
    assert bid in B, (bid, 'missing')
    B[bid]['zh'] = cite_aria(zh)


def inline_tokens(en):
    """Return ordered inline tokens in en: (tag, attrs, inner_text, replace_start, replace_end)."""
    pat = re.compile(r'<(a|em|span|strong)\b([^>]*)>([\s\S]*?)</\1>')
    out = []
    for m in pat.finditer(en):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag == 'span' and any(c in attrs for c in ('os-number', 'os-divider', 'os-title-label',
                                                      'os-caption', 'os-text', 'os-reference-link-separator', 'os-subtitle-label')):
            continue
        out.append((tag, attrs, re.sub(r'<[^>]+>', '', inner), m.start(), m.end()))
    return out


def inline_zh(en, zh, link_map=None, keep_inline_em=True):
    """Assemble Chinese HTML by interleaving translated tokens with translated text.

    zh: Chinese string with {{0}}, {{1}}... placeholders in the same order as inline_tokens(en),
        or a list of Chinese text segments (length == len(tokens)+1).
    link_map: optional dict token_index -> Chinese inner text override.
    """
    toks = inline_tokens(en)
    if isinstance(zh, str):
        segs = re.split(r'\{\{(\d+)\}\}', zh)
        assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120])
        parts = [segs[0]]
        for i, t in enumerate(toks):
            parts.append(render_token(t, i, link_map))
            parts.append(segs[2 * i + 2])
    else:
        assert len(zh) == len(toks) + 1, (len(zh), len(toks))
        parts = [zh[0]]
        for i, t in enumerate(toks):
            parts.append(render_token(t, i, link_map))
            parts.append(zh[i + 1])
    z = ''.join(parts)
    return cite_aria(z)


def render_token(tok, idx, link_map=None):
    tag, attrs, inner, _, _ = tok
    if link_map and idx in link_map:
        inner = link_map[idx]
    if tag == 'a':
        aria = re.search(r'aria-label="([^"]*)"', attrs)
        al = htmllib.unescape(aria.group(1)) if aria else ''
        nattrs = attrs
        if al.startswith('Go to Section '):
            nattrs = nattrs.replace('aria-label="' + aria.group(1) + '"',
                                    'aria-label="转至 ' + htmllib.escape(al[14:], quote=True) + '"')
        elif al.startswith('Go to '):
            nattrs = nattrs.replace('aria-label="' + aria.group(1) + '"',
                                    'aria-label="转至 ' + htmllib.escape(al[6:], quote=True) + '"')
        elif al.startswith('View Figure '):
            nattrs = nattrs.replace('aria-label="' + aria.group(1) + '"',
                                    'aria-label="查看图 ' + al[12:] + '"')
        if not re.search(r'href="references"', attrs):
            inner = translate_link_text(inner)
        return '<a' + nattrs + '>' + inner + '</a>'
    if tag == 'em':
        return '<em data-effect="italics">' + inner + '</em>'
    if tag == 'strong':
        return '<strong>' + inner + '</strong>'
    return '<' + tag + attrs + '>' + inner + '</' + tag + '>'


LINK_TEXT = {
 'The Electronic Frontier Foundation': '电子前哨基金会',
 'The Electronic Privacy Information Center': '电子隐私信息中心',
 'summaries of important civil rights cases': '重要民权案件摘要',
 'SPLC website': '南方贫困法律中心网站',
 'Birmingham Civil Rights Institute,': '伯明翰民权研究所',
 'NAACP': '全国有色人种协进会（NAACP）',
 'Eyes on the Prize': '《眼睛盯着奖杯》',
 'Women’s National History Project': '全国妇女历史项目',
 'American Indian Movement': '美洲原住民运动',
 'Japanese American Internment': '日裔美国人拘禁',
 'Digital History': '数字历史',
 'disability rights organizations': '残疾人权利组织',
 'Harris Poll Online': '哈里斯在线民调',
 'typology quiz': '意识形态类型测验',
 'new entry': '新条目',
 'Presidential Job Approval Center': '总统工作支持率中心',
 'RealClearPolitics': 'RealClearPolitics',
 'Policy Agendas Project': '政策议程项目',
 'website': '网站',
 'Rock the Vote': '投票摇滚组织',
 'The Voter Participation Center': '选民参与中心',
 'Pew Research Center report on international voting turnout': '皮尤研究中心关于国际投票率的报告',
 'Campaigns & Elections': '《竞选与选举》',
 'Electoral College': '选举人团',
 'Federal Election Commission': '联邦选举委员会',
 'Museum of the Moving Image': '动态图像博物馆',
 'American National Election Studies': '美国全国选举研究',
 'Initiative & Referendum Institute': '倡议与公投研究所',
}


def translate_link_text(t):
    return LINK_TEXT.get(t, t)


def clean_dl_zh(zh):
    return re.sub(r'\s+', ' ', zh).strip()


def finish(d, slug):
    tr = {'title_zh': TITLES[slug], 'blocks': {}}
    for b in d['blocks']:
        if not b['zh']:
            raise ValueError(f'{slug}/{b["id"]} missing zh')
        tr['blocks'][b['id']] = b['zh']
        b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = TITLES[slug]
    d['status'] = 'translated'
    json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'✓ {slug}: {len(d["blocks"])} blocks')
