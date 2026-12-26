# -*- coding: utf-8 -*-
"""D36-033 shared helpers for american-government-3e chapters 7-11."""
import json, html as htmllib, re, os

BOOK = 'american-government-3e'
SLUGS = open('/tmp/d36_033_slugs.txt').read().split()

TITLES = {
 '7-critical-thinking-questions': '批判性思考题',
 '7-suggestions-for-further-study': '延伸阅读建议',
 '8-introduction': '导言',
 '8-1-what-is-the-media': '8.1 什么是媒体？',
 '8-2-the-evolution-of-the-media': '8.2 媒体的演变',
 '8-3-regulating-the-media': '8.3 对媒体的规制',
 '8-4-the-impact-of-the-media': '8.4 媒体的影响',
 '8-key-terms': '关键术语', '8-summary': '本章小结', '8-review-questions': '复习题',
 '8-critical-thinking-questions': '批判性思考题', '8-suggestions-for-further-study': '延伸阅读建议',
 '9-introduction': '导言',
 '9-1-what-are-parties-and-how-did-they-form': '9.1 什么是政党，政党如何形成？',
 '9-2-the-two-party-system': '9.2 两党制',
 '9-3-the-shape-of-modern-political-parties': '9.3 现代政党的形态',
 '9-4-divided-government-and-partisan-polarization': '9.4 分裂政府与党派极化',
 '9-key-terms': '关键术语', '9-summary': '本章小结', '9-review-questions': '复习题',
 '9-critical-thinking-questions': '批判性思考题', '9-suggestions-for-further-study': '延伸阅读建议',
 '10-introduction': '导言',
 '10-1-interest-groups-defined': '10.1 利益集团的界定',
 '10-2-collective-action-and-interest-group-formation': '10.2 集体行动与利益集团的形成',
 '10-3-interest-groups-as-political-participation': '10.3 作为政治参与的利益集团',
 '10-4-pathways-of-interest-group-influence': '10.4 利益集团施加影响的途径',
 '10-5-free-speech-and-the-regulation-of-interest-groups': '10.5 言论自由与对利益集团的规制',
 '10-key-terms': '关键术语', '10-summary': '本章小结', '10-review-questions': '复习题',
 '10-critical-thinking-questions': '批判性思考题', '10-suggestions-for-further-study': '延伸阅读建议',
 '11-introduction': '导言',
 '11-1-the-institutional-design-of-congress': '11.1 国会的制度设计',
 '11-2-congressional-elections': '11.2 国会选举',
}

HEADINGS = {
 'Learning Objectives': '学习目标', 'Chapter Outline': '本章提纲',
 'Summary': '本章小结', 'Review Questions': '复习题',
 'Critical Thinking Questions': '批判性思考题', 'Suggestions for Further Study': '延伸阅读建议',
 'Key Terms': '关键术语', 'Introduction': '导言', 'Get Connected!': '参与互动！',
 'Link to Learning': '拓展学习', 'Insider Perspective': '内部视角', 'Milestone': '里程碑',
 'Finding a Middle Ground': '寻找中间立场',
 'MEDIA BASICS': '媒体基础', 'MEDIA TYPES': '媒体类型', 'FUNCTIONS OF THE MEDIA': '媒体的功能',
 'Christiane Amanpour on “What Should Be News?”': '克里斯蒂安·阿曼普尔谈“什么应当成为新闻？”',
 'PRINT MEDIA': '印刷媒体', 'RADIO': '广播', 'TELEVISION': '电视',
 'NEW MEDIA TRENDS': '新媒体趋势', 'The First Social Media Candidate': '首位社交媒体候选人',
 'Becoming a Citizen Journalist': '成为公民记者',
 'MEDIA AND THE FIRST AMENDMENT': '媒体与第一条修正案', 'Slander and Libel': '口头诽谤与书面诽谤',
 'Classified Material': '涉密材料', 'MEDIA AND FCC REGULATIONS': '媒体与联邦通信委员会规制',
 'Watch Dog or Paparazzi?': '看门狗还是狗仔队？', 'MEDIA AND TRANSPARENCY': '媒体与透明度',
 'MEDIA EFFECTS AND BIAS': '媒体效果与偏见', 'COVERAGE EFFECTS ON GOVERNANCE AND CAMPAIGNS': '报道对治理与竞选的影响',
 'COVERAGE EFFECTS ON SOCIETY': '报道对社会的影响',
 'POLITICAL PARTIES AS UNIQUE ORGANIZATIONS': '作为独特组织的政党',
 'HOW POLITICAL PARTIES FORMED': '政党如何形成',
 'The “Revolution of 1800”: Uniting the Executive Branch under One Party': '“1800 年革命”：由同一政党统一行政部门',
 'ELECTION RULES AND THE TWO-PARTY SYSTEM': '选举规则与两党制',
 'CRITICAL ELECTIONS AND REALIGNMENT': '关键性选举与政党重组',
 'THE PARTY-IN-THE-ELECTORATE': '选民中的政党',
 'THE PARTY ORGANIZATION': '政党组织', 'Local Organizations': '地方组织',
 'State Organizations': '州级组织', 'National Party Organization': '全国性政党组织',
 'Conventions and Trial Balloons': '全国代表大会与试探性提议',
 'THE PARTY-IN-GOVERNMENT': '政府中的政党', 'Party Organization from the Inside': '从内部看政党组织',
 'THE PROBLEM OF DIVIDED GOVERNMENT': '分裂政府的问题',
 'THE IMPLICATIONS OF POLARIZATION': '极化的影响', 'THE CAUSES OF POLARIZATION': '极化的成因',
 'The Politics of Redistricting': '选区重划的政治',
 'WHAT ARE INTEREST GROUPS AND WHAT DO THEY WANT?': '什么是利益集团，它们想要什么？',
 'INTEREST GROUP FUNCTIONS': '利益集团的功能', 'PUBLIC VS. PRIVATE INTEREST GROUPS': '公共利益集团与私人利益集团',
 'COLLECTIVE ACTION AND FREE RIDING': '集体行动与搭便车',
 'DISTURBANCE THEORY AND COLLECTIVE ACTION': '扰动理论与集体行动',
 'Student Activism and Apathy': '学生行动主义与冷漠',
 'GROUP PARTICIPATION AS CIVIC ENGAGEMENT': '作为公民参与的团体参与',
 'Interest Groups as a Response to Riots': '作为骚乱回应的利益集团',
 'TRENDS IN PUBLIC INTEREST GROUP FORMATION AND ACTIVITY': '公共利益集团形成与活动的趋势',
 'Public Interest Research Groups': '公共利益研究团体',
 'HOW REPRESENTATIVE IS THE INTEREST GROUP SYSTEM?': '利益集团制度具有多大的代表性？',
 'INFLUENCE IN ELECTIONS': '对选举的影响', 'INFLUENCING GOVERNMENTAL POLICY': '对政府政策的影响',
 'INTEREST GROUPS AND FREE SPEECH': '利益集团与言论自由', 'The Koch Brothers': '科赫兄弟',
 'REGULATING LOBBYING AND INTEREST GROUP ACTIVITY': '对游说与利益集团活动的规制',
 'THE GREAT COMPROMISE AND THE BASICS OF BICAMERALISM': '大妥协与两院制基础',
 'SENATE REPRESENTATION AND HOUSE APPORTIONMENT': '参议院代表制与众议院席位分配',
 'Racial Gerrymandering and the Paradox of Minority Representation': '种族性选区划分与少数群体代表的悖论',
 'CONGRESSIONAL POWERS': '国会的权力',
 'Understanding the Limits of Congress’s Power to Regulate': '理解国会规制权的界限',
 'UNDERSTANDING THE HOUSE AND SENATE': '理解众议院与参议院',
 'CONGRESSIONAL CAMPAIGN FUNDING': '国会竞选资金', 'INCUMBENCY EFFECTS': '现任优势',
 'The End of Incumbency Advantage?': '现任优势的终结？', 'LOCAL AND NATIONAL ELECTIONS': '地方选举与全国选举',
}

OUTLINE = {
 '8-introduction': [('8.1','8-1-what-is-the-media','8.1 什么是媒体？'),
                    ('8.2','8-2-the-evolution-of-the-media','8.2 媒体的演变'),
                    ('8.3','8-3-regulating-the-media','8.3 对媒体的规制'),
                    ('8.4','8-4-the-impact-of-the-media','8.4 媒体的影响')],
 '9-introduction': [('9.1','9-1-what-are-parties-and-how-did-they-form','9.1 什么是政党，政党如何形成？'),
                    ('9.2','9-2-the-two-party-system','9.2 两党制'),
                    ('9.3','9-3-the-shape-of-modern-political-parties','9.3 现代政党的形态'),
                    ('9.4','9-4-divided-government-and-partisan-polarization','9.4 分裂政府与党派极化')],
 '10-introduction': [('10.1','10-1-interest-groups-defined','10.1 利益集团的界定'),
                     ('10.2','10-2-collective-action-and-interest-group-formation','10.2 集体行动与利益集团的形成'),
                     ('10.3','10-3-interest-groups-as-political-participation','10.3 作为政治参与的利益集团'),
                     ('10.4','10-4-pathways-of-interest-group-influence','10.4 利益集团施加影响的途径'),
                     ('10.5','10-5-free-speech-and-the-regulation-of-interest-groups','10.5 言论自由与对利益集团的规制')],
 '11-introduction': [('11.1','11-1-the-institutional-design-of-congress','11.1 国会的制度设计'),
                     ('11.2','11-2-congressional-elections','11.2 国会选举'),
                     ('11.3','11-3-congressional-representation','11.3 国会代表制'),
                     ('11.4','11-4-house-and-senate-organizations','11.4 众议院与参议院的组织'),
                     ('11.5','11-5-the-legislative-process','11.5 立法程序')],
}

OUTCOMES = {
 '8-1-what-is-the-media': ['解释媒体是什么及其组织方式', '描述媒体在自由社会中的主要功能', '比较不同媒体形态及其各自受众'],
 '8-2-the-evolution-of-the-media': ['讨论主要媒体形态的历史', '比较媒体类型随时间的重要变化', '说明公民如何从媒体获取政治信息'],
 '8-3-regulating-the-media': ['识别新闻自由并非绝对的情形', '比较政府监督与影响媒体节目的方式'],
 '8-4-the-impact-of-the-media': ['识别新闻报道中存在的偏见形式及媒体呈现偏见的方式', '解释媒体如何报道政治与议题', '评估媒体对政治与决策的影响'],
 '9-1-what-are-parties-and-how-did-they-form': ['描述政党及其职能', '区分政党与利益集团', '说明美国政党如何形成'],
 '9-2-the-two-party-system': ['描述赢者通吃选举的影响', '比较多数制与比例代表制', '说明限制政党数量的制度、法律与社会力量', '讨论政党结盟与重组的概念'],
 '9-3-the-shape-of-modern-political-parties': ['区分选民中的政党与政党组织', '讨论投票在政党组织中的重要性', '比较县、州与全国层级的政党结构', '比较政府中的政党与选民中的政党的视角'],
 '9-4-divided-government-and-partisan-polarization': ['讨论分裂政府的问题与益处', '界定政党极化', '列举党派极化的主要解释', '说明党派极化的影响'],
 '10-1-interest-groups-defined': ['解释利益集团与政党的区别', '评估不同类型的利益及其作为', '比较公共利益集团与私人利益集团'],
 '10-2-collective-action-and-interest-group-formation': ['解释集体行动概念及其对利益集团形成的影响', '描述搭便车现象及其成因', '讨论克服集体行动问题的方法'],
 '10-3-interest-groups-as-political-participation': ['分析利益集团如何提供政治参与途径', '讨论美国利益集团及其运作方式近年的变化', '解释为何低社会经济地位公民未得到利益集团的充分代表', '识别利益集团参与的障碍'],
 '10-4-pathways-of-interest-group-influence': ['描述利益集团如何通过选举影响政府', '解释利益集团如何通过治理过程影响政府'],
 '10-5-free-speech-and-the-regulation-of-interest-groups': ['识别界定利益集团可为与不可为的法院判例、政策与法律', '评估关于政治捐款是否属于言论自由的赞成与反对论点'],
 '11-1-the-institutional-design-of-congress': ['描述国会在美国宪法体制中的作用', '界定两院制', '解释选区划分操弄与众议院席位分配', '讨论国会拥有的三类权力'],
 '11-2-congressional-elections': ['解释众议院与参议院的基本特征如何塑造其选举', '讨论竞选资金及现任优势在两院选举中的影响', '分析国会选举有时如何被全国化'],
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


def fig_localize(en, caption_zh):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    z = z.replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
    z = re.sub(r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"', z)
    return cite_aria(z)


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
        if b['zh']:
            b['zh'] = cite_aria(b['zh'])


def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))


def put(d, bid, zh):
    B = {b['id']: b for b in d['blocks']}
    assert bid in B, (bid, 'missing')
    B[bid]['zh'] = zh if B[bid]['tag'] == 'table' else cite_aria(zh)


def inline_tokens(en):
    """Return ordered inline tokens: (tag, attrs, inner_text, replace_start, replace_end)."""
    pat = re.compile(r'<(a|em|span|strong)\b([^>]*)>([\s\S]*?)</\1>')
    out = []
    for m in pat.finditer(en):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag == 'span' and any(c in attrs for c in ('os-number', 'os-divider', 'os-title-label',
                                                      'os-caption', 'os-text', 'os-reference-link-separator', 'os-subtitle-label')):
            continue
        out.append((tag, attrs, re.sub(r'<[^>]+>', '', inner), m.start(), m.end()))
    return out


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
            inner = TERM_ZH.get(inner, inner)
            inner = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', inner)
            inner = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', inner)
        return '<a' + nattrs + '>' + inner + '</a>'
    if tag == 'em':
        return '<em data-effect="italics">' + TERM_ZH.get(inner, inner) + '</em>'
    if tag == 'strong':
        return '<strong>' + inner + '</strong>'
    return '<' + tag + attrs + '>' + TERM_ZH.get(inner, inner) + '</' + tag + '>'


def inline_fill(en, zh):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120], [t[2] for t in toks])
    out = [segs[0]]
    for i, t in enumerate(toks):
        inner = re.sub(r'<[^>]+>', '', t[2])
        if inner in ('s',) or not inner.strip():
            out.append('')
        else:
            out.append(render_token(t, i))
        out.append(segs[2 * i + 2])
    return cite_aria(''.join(out))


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


def trans_page(slug, P):
    d = load(slug); setup(d, slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    for bid, zh in P.items():
        assert bid in B, (slug, bid)
        en = B[bid]
        if bid.startswith(('OSC_', 'OSX_')):
            put(d, bid, fig_localize(en, zh))
        elif '{{' in zh:
            put(d, bid, inline_fill(en, zh))
        else:
            put(d, bid, html_para(bid, zh))
    finish(d, slug)


from d36_033_terms_map import TERM_ZH
