# -*- coding: utf-8 -*-
"""D36-034 shared helpers for american-government-3e chapters 11-14."""
import json, html as htmllib, re

BOOK = 'american-government-3e'
SLUGS = open('/tmp/d36_034_slugs.txt').read().split()

TITLES = {
 '11-3-congressional-representation': '11.3 国会代表制',
 '11-4-house-and-senate-organizations': '11.4 众议院与参议院的组织',
 '11-5-the-legislative-process': '11.5 立法程序',
 '11-key-terms': '关键术语', '11-summary': '本章小结', '11-review-questions': '复习题',
 '11-critical-thinking-questions': '批判性思考题', '11-suggestions-for-further-study': '延伸阅读建议',
 '12-introduction': '导言',
 '12-1-the-design-and-evolution-of-the-presidency': '12.1 总统职位的设计与演变',
 '12-2-the-presidential-election-process': '12.2 总统选举程序',
 '12-3-organizing-to-govern': '12.3 组织治理',
 '12-4-the-public-presidency': '12.4 面向公众的总统职位',
 '12-5-presidential-governance-direct-presidential-action': '12.5 总统治理：直接总统行动',
 '12-key-terms': '关键术语', '12-summary': '本章小结', '12-review-questions': '复习题',
 '12-critical-thinking-questions': '批判性思考题', '12-suggestions-for-further-study': '延伸阅读建议',
 '13-introduction': '导言',
 '13-1-guardians-of-the-constitution-and-individual-rights': '13.1 宪法与个人权利的守护者',
 '13-2-the-dual-court-system': '13.2 双轨法院体系',
 '13-3-the-federal-court-system': '13.3 联邦法院体系',
 '13-4-the-supreme-court': '13.4 最高法院',
 '13-5-judicial-decision-making-and-implementation-by-the-supreme-court': '13.5 最高法院的司法决策与执行',
 '13-key-terms': '关键术语', '13-summary': '本章小结', '13-review-questions': '复习题',
 '13-critical-thinking-questions': '批判性思考题', '13-suggestions-for-further-study': '延伸阅读建议',
 '14-introduction': '导言',
 '14-1-state-power-and-delegation': '14.1 州权与权力下放',
 '14-2-state-political-culture': '14.2 州政治文化',
 '14-3-governors-and-state-legislatures': '14.3 州长与州议会',
 '14-4-state-legislative-term-limits': '14.4 州议员任期限制',
 '14-5-county-and-city-government': '14.5 县与市政府',
}

HEADINGS = {
 'Learning Objectives': '学习目标', 'Chapter Outline': '本章提纲',
 'Summary': '本章小结', 'Review Questions': '复习题',
 'Critical Thinking Questions': '批判性思考题', 'Suggestions for Further Study': '延伸阅读建议',
 'Key Terms': '关键术语', 'Introduction': '导言', 'Get Connected!': '参与互动！',
 'Link to Learning': '拓展学习', 'Insider Perspective': '内部视角', 'Milestone': '里程碑',
 'Finding a Middle Ground': '寻找中间立场',
 'TYPES OF REPRESENTATION: LOOKING OUT FOR CONSTITUENTS': '代表制的类型：为选民谋利益',
 'DESCRIPTIVE REPRESENTATION IN CONGRESS': '国会中的描述性代表制',
 'REPRESENTING CONSTITUENTS': '代表选民', 'Language and Metaphor': '语言与隐喻',
 'COLLECTIVE REPRESENTATION AND CONGRESSIONAL APPROVAL': '集体代表制与国会支持率',
 'PARTY LEADERSHIP': '政党领导层', 'THE COMMITTEE SYSTEM': '委员会制度',
 'THE CLASSIC LEGISLATIVE PROCESS': '经典立法程序', 'The Noble History of the Filibuster?': '阻挠议事的高尚历史？',
 'MODERN LEGISLATION IS DIFFERENT': '现代立法有所不同',
 'INVENTING THE PRESIDENCY': '总统职位的创设', 'THE EVOLVING EXECUTIVE BRANCH': '行政部门的演变',
 'The Budget and Accounting Act of 1921': '1921 年《预算与会计法》',
 'SELECTING THE CANDIDATE: THE PARTY PROCESS': '候选人提名：政党程序',
 'ELECTING THE PRESIDENT: THE GENERAL ELECTION': '选举总统：大选', 'Electoral College Reform': '选举人团改革',
 'TRANSITION AND APPOINTMENTS': '权力交接与任命',
 'No Fun at Recess: Dueling Loopholes and the Limits of Presidential Appointments': '休会无趣：漏洞之争与总统任命权的界限',
 'FORGING AN AGENDA': '塑造议程', 'THE SHAPING OF THE MODERN PRESIDENCY': '现代总统职位的塑造',
 'GOING PUBLIC: PROMISE AND PITFALLS': '诉诸公众：前景与陷阱',
 'THE FIRST LADY: A SECRET WEAPON?': '第一夫人：秘密武器？', 'A New Role for the First Lady?': '第一夫人的新角色？',
 'DOMESTIC POLICY': '国内政策', 'Executive Order 9066': '第 9066 号行政命令',
 'NATIONAL SECURITY, FOREIGN POLICY, AND WAR': '国家安全、外交政策与战争',
 'THE POWER OF PERSUASION': '说服的力量', 'OPPORTUNITY AND LEGACY': '机遇与遗产',
 'HUMBLE BEGINNINGS': '卑微的开端', 'Marbury v. Madison (1803)': '马伯里诉麦迪逊案（1803）',
 'THE COURTS AND PUBLIC POLICY': '法院与公共政策', 'COURTS AS A LAST RESORT': '法院作为最后手段',
 'COURTS AND FEDERALISM': '法院与联邦制', 'THE IMPLICATIONS OF A DUAL COURT SYSTEM': '双轨法院体系的影响',
 'Marijuana Laws and the Courts': '大麻法律与法院',
 'THE THREE TIERS OF FEDERAL COURTS': '联邦法院的三个层级', 'THE SELECTION OF JUDGES': '法官的遴选',
 'THE STRUCTURE OF THE SUPREME COURT': '最高法院的结构', 'Profile of a United States Supreme Court Clerk': '美国最高法院法官助理素描',
 'HOW THE SUPREME COURT SELECTS CASES': '最高法院如何遴选案件', 'SUPREME COURT PROCEDURES': '最高法院的程序',
 'JUDICIAL OPINIONS': '司法意见', 'INFLUENCES ON THE COURT': '对法院的影响', 'The Importance of Jury Duty': '陪审团义务的重要性',
 'THE COURTS AND THE OTHER BRANCHES OF GOVERNMENT': '法院与政府其他部门',
 'STATE POWER AT THE FOUNDING': '建国时的州权', 'Debating the Need for a National Convention': '关于召开全国制宪会议的争论',
 'THE EVOLUTION OF STATE POWER': '州权的演变', 'POWER AT THE SUBSTATE LEVEL': '州以下层级的权力',
 'MORALISTIC POLITICAL CULTURE': '道德主义政治文化', "Oregon’s Efforts to Expand the Voting Franchise": '俄勒冈州扩大选举权的努力',
 'INDIVIDUALISTIC POLITICAL CULTURE': '个人主义政治文化', 'TRADITIONALISTIC POLITICAL CULTURE': '传统主义政治文化',
 'CRITIQUES OF ELAZAR’S THEORY': '对埃拉扎理论的批评',
 'GOVERNORS IN CHARGE': '主政的州长', 'The Vanna White and Frankenstein Vetoes in Wisconsin': '威斯康星州的“范娜·怀特否决”与“弗兰肯斯坦否决”',
 'THE FUNCTIONS OF STATE LEGISLATURES': '州议会的职能', 'THE COMPOSITION OF STATE LEGISLATURES': '州议会的构成',
 'THE BASICS OF TERM LIMITS': '任期限制基础', 'ADVANTAGES OF TERM LIMITS': '任期限制的优点',
 'Working to Expand Term Limits': '推动扩大任期限制', 'DISADVANTAGES OF TERM LIMITS': '任期限制的缺点',
 'COUNTY GOVERNMENT': '县政府', 'CITY GOVERNMENT': '市政府',
}

OUTLINE = {
 '12-introduction': [('12.1','12-1-the-design-and-evolution-of-the-presidency','12.1 总统职位的设计与演变'),
                     ('12.2','12-2-the-presidential-election-process','12.2 总统选举程序'),
                     ('12.3','12-3-organizing-to-govern','12.3 组织治理'),
                     ('12.4','12-4-the-public-presidency','12.4 面向公众的总统职位'),
                     ('12.5','12-5-presidential-governance-direct-presidential-action','12.5 总统治理：直接总统行动')],
 '13-introduction': [('13.1','13-1-guardians-of-the-constitution-and-individual-rights','13.1 宪法与个人权利的守护者'),
                     ('13.2','13-2-the-dual-court-system','13.2 双轨法院体系'),
                     ('13.3','13-3-the-federal-court-system','13.3 联邦法院体系'),
                     ('13.4','13-4-the-supreme-court','13.4 最高法院'),
                     ('13.5','13-5-judicial-decision-making-and-implementation-by-the-supreme-court','13.5 最高法院的司法决策与执行')],
 '14-introduction': [('14.1','14-1-state-power-and-delegation','14.1 州权与权力下放'),
                     ('14.2','14-2-state-political-culture','14.2 州政治文化'),
                     ('14.3','14-3-governors-and-state-legislatures','14.3 州长与州议会'),
                     ('14.4','14-4-state-legislative-term-limits','14.4 州议员任期限制'),
                     ('14.5','14-5-county-and-city-government','14.5 县与市政府')],
}

OUTCOMES = {
 '11-3-congressional-representation': ['解释代表制的基础', '描述国会作为整体在多大程度上代表美国民众', '分析选民对国会的看法与其对本选区议员看法之间的差异'],
 '11-4-house-and-senate-organizations': ['解释众议院与参议院的分工', '描述国会委员会如何制定并推进立法'],
 '11-5-the-legislative-process': ['解释经典法案成为法律流程图中的步骤', '描述以某种方式改变经典程序的现代立法流程'],
 '12-1-the-design-and-evolution-of-the-presidency': ['描述总统职位的宪法设计及其历史演变', '解释总统权力如何随时间扩张', '评估总统与国会之间权力平衡的变化'],
 '12-2-the-presidential-election-process': ['描述总统候选人提名与选举的程序', '解释选举人团制度及其改革争论', '分析总统选举中各阶段的特点'],
 '12-3-organizing-to-govern': ['描述总统权力交接与内阁任命过程', '解释总统如何组织白宫与行政分支以推行议程', '说明副总统角色的演变'],
 '12-4-the-public-presidency': ['描述总统如何直接向公众诉求以争取支持', '评估“诉诸公众”策略的利弊', '说明第一夫人角色的演变'],
 '12-5-presidential-governance-direct-presidential-action': ['识别总统可直接采取的行动类型', '评估行政命令、特赦与签署声明等单边工具的争议', '解释总统说服与领导国会的方式'],
 '13-1-guardians-of-the-constitution-and-individual-rights': ['描述联邦法院尤其是最高法院的起源', '解释司法审查及其依据', '说明法院判决对公共政策与个人权利的影响'],
 '13-2-the-dual-court-system': ['描述双轨法院体系', '比较州法院与联邦法院的管辖范围', '评估双轨体系对联邦制与美国法律的影响'],
 '13-3-the-federal-court-system': ['描述联邦法院的三个层级', '解释先例与遵循先例原则', '描述联邦法官的遴选程序'],
 '13-4-the-supreme-court': ['描述最高法院的组织结构', '解释最高法院如何遴选案件', '说明最高法院的审理程序与法官助理的作用'],
 '13-5-judicial-decision-making-and-implementation-by-the-supreme-court': ['区分多数意见、协同意见与异议意见', '说明影响大法官决策的因素', '解释法院判决如何被执行及其与其他政府部门的关系'],
 '14-1-state-power-and-delegation': ['描述建国时州权与联邦权的关系', '解释州权随时间的演变', '说明州以下地方政府权力来源'],
 '14-2-state-political-culture': ['界定埃拉扎提出的三种州政治文化', '比较不同政治文化对政策的影响', '评估埃拉扎理论的局限'],
 '14-3-governors-and-state-legislatures': ['描述州长的正式权力与非正式影响力', '说明州议会的职能与构成', '比较各州议会专业化程度'],
 '14-4-state-legislative-term-limits': ['描述州议员任期限制的基本形式', '评估任期限制的优点与缺点'],
 '14-5-county-and-city-government': ['描述县政府的组织形式', '比较市长—议会制与议会—经理制等市政体制'],
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def cite_aria(z):
    z = re.sub(r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"', z)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"', z)
    z = re.sub(r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"', z)
    z = re.sub(r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"', z)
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
        elif al.startswith('View Table '):
            nattrs = nattrs.replace('aria-label="' + aria.group(1) + '"',
                                    'aria-label="查看表 ' + al[11:] + '"')
        if not re.search(r'href="references"', attrs):
            inner = LINK_ZH.get(inner, TERM_ZH.get(inner, inner))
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

from d36_034_terms_map import TERM_ZH, LINK_ZH
