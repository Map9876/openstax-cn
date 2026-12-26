# -*- coding: utf-8 -*-
"""D36-028 shared helpers for american-government-2e chapters 11-14."""
import json, html as htmllib, re, sys

BOOK = 'american-government-2e'

TITLES = {
 '11-3-congressional-representation': '11.3 国会代表制',
 '11-4-house-and-senate-organizations': '11.4 众议院与参议院的组织机构',
 '11-5-the-legislative-process': '11.5 立法程序',
 '11-key-terms': '关键术语',
 '11-summary': '本章小结',
 '11-review-questions': '复习题',
 '11-critical-thinking-questions': '批判性思考题',
 '11-suggestions-for-further-study': '延伸阅读建议',
 '12-introduction': '导言',
 '12-1-the-design-and-evolution-of-the-presidency': '12.1 总统制的设计与演变',
 '12-2-the-presidential-election-process': '12.2 总统选举程序',
 '12-3-organizing-to-govern': '12.3 组建治理班子',
 '12-4-the-public-presidency': '12.4 面向公众的总统制',
 '12-5-presidential-governance-direct-presidential-action': '12.5 总统治理：总统的直接行动',
 '12-key-terms': '关键术语',
 '12-summary': '本章小结',
 '12-review-questions': '复习题',
 '12-critical-thinking-questions': '批判性思考题',
 '12-suggestions-for-further-study': '延伸阅读建议',
 '13-introduction': '导言',
 '13-1-guardians-of-the-constitution-and-individual-rights': '13.1 宪法与个人权利的守护者',
 '13-2-the-dual-court-system': '13.2 双层法院体系',
 '13-3-the-federal-court-system': '13.3 联邦法院体系',
 '13-4-the-supreme-court': '13.4 最高法院',
 '13-5-judicial-decision-making-and-implementation-by-the-supreme-court': '13.5 最高法院的司法决策与执行',
 '13-key-terms': '关键术语',
 '13-summary': '本章小结',
 '13-review-questions': '复习题',
 '13-critical-thinking-questions': '批判性思考题',
 '13-suggestions-for-further-study': '延伸阅读建议',
 '14-introduction': '导言',
 '14-1-state-power-and-delegation': '14.1 州权与权力委托',
 '14-2-state-political-culture': '14.2 州政治文化',
 '14-3-governors-and-state-legislatures': '14.3 州长与州议会',
 '14-4-state-legislative-term-limits': '14.4 州议员任期限制',
 '14-5-county-and-city-government': '14.5 县与市政府',
}

HEADINGS = {
 'Learning Objectives': '学习目标',
 'Chapter Outline': '本章提纲',
 'Summary': '本章小结',
 'Review Questions': '复习题',
 'Critical Thinking Questions': '批判性思考题',
 'Suggestions for Further Study': '延伸阅读建议',
 'Link to Learning': '拓展学习',
 'Get Connected!': '参与互动！',
 'Language and Metaphor': '语言与隐喻',
 'Key Terms': '关键术语',
 'Introduction': '导言',
 'TYPES OF REPRESENTATION: LOOKING OUT FOR CONSTITUENTS': '代表制的类型：为选民谋利益',
 'DESCRIPTIVE REPRESENTATION IN CONGRESS': '国会中的描述性代表制',
 'REPRESENTING CONSTITUENTS': '代表选民',
 'COLLECTIVE REPRESENTATION AND CONGRESSIONAL APPROVAL': '集体代表制与国会支持率',
 'PARTY LEADERSHIP': '政党领导层',
 'THE COMMITTEE SYSTEM': '委员会制度',
 'THE CLASSIC LEGISLATIVE PROCESS': '传统立法程序',
 'COUNTY GOVERNMENT': '县政府',
 'Milestone': '里程碑',
 'The Noble History of the Filibuster?': '阻挠议事的高尚历史？',
 'MODERN LEGISLATION IS DIFFERENT': '现代立法有所不同',
 'INVENTING THE PRESIDENCY': '创设总统职位',
 'THE EVOLVING EXECUTIVE BRANCH': '不断演变的行政部门',
 'The Budget and Accounting Act of 1921': '1921 年《预算与会计法》',
 'SELECTING THE CANDIDATE: THE PARTY PROCESS': '遴选候选人：政党程序',
 'ELECTING THE PRESIDENT: THE GENERAL ELECTION': '选举总统：大选',
 'Electoral College Reform': '选举人团改革',
 'TRANSITION AND APPOINTMENTS': '权力交接与任命',
 'No Fun at Recess: Dueling Loopholes and the Limits of Presidential Appointments': '休会无趣：相互角力的漏洞与总统任命权的边界',
 'Finding a Middle Ground': '寻找中间立场',
 'THE SHAPING OF THE MODERN PRESIDENCY': '现代总统制的形成',
 'GOING PUBLIC: PROMISE AND PITFALLS': '诉诸公众：前景与陷阱',
 'THE FIRST LADY: A SECRET WEAPON?': '第一夫人：秘密武器？',
 'Insider Perspective': '内部视角',
 'A New Role for the First Lady?': '第一夫人的新角色？',
 'DOMESTIC POLICY': '国内政策',
 'Executive Order 9066': '第 9066 号行政命令',
 'NATIONAL SECURITY, FOREIGN POLICY, AND WAR': '国家安全、外交政策与战争',
 'THE POWER OF PERSUASION': '说服的力量',
 'HUMBLE BEGINNINGS': '卑微起步',
 'Marbury v. Madison (1803)': '马伯里诉麦迪逊案（1803）',
 'THE COURTS AND PUBLIC POLICY': '法院与公共政策',
 'COURTS AS A LAST RESORT': '法院作为最后救济途径',
 'COURTS AND FEDERALISM': '法院与联邦制',
 'THE IMPLICATIONS OF A DUAL COURT SYSTEM': '双层法院体系的影响',
 'Finding a Middle Ground': '寻找中间立场',
 'Marijuana Laws and the Courts': '大麻法律与法院',
 'THE THREE TIERS OF FEDERAL COURTS': '联邦法院的三个层级',
 'THE SELECTION OF JUDGES': '法官的遴选',
 'THE STRUCTURE OF THE SUPREME COURT': '最高法院的结构',
 'Profile of a United States Supreme Court Clerk': '美国最高法院法官助理素描',
 'HOW THE SUPREME COURT SELECTS CASES': '最高法院如何遴选案件',
 'SUPREME COURT PROCEDURES': '最高法院的审理程序',
 'JUDICIAL OPINIONS': '司法意见书',
 'INFLUENCES ON THE COURT': '影响最高法院的因素',
 'The Importance of Jury Duty': '陪审团义务的重要性',
 'Get Connected!': '参与互动！',
 'THE COURTS AND THE OTHER BRANCHES OF GOVERNMENT': '法院与政府其他部门',
 'STATE POWER AT THE FOUNDING': '建国时期的州权',
 'Debating the Need for a National Convention': '辩论召开全国制宪会议的必要性',
 'Finding a Middle Ground': '寻找中间立场',
 'THE EVOLUTION OF STATE POWER': '州权的演变',
 'POWER AT THE SUBSTATE LEVEL': '州以下层级的权力',
 'MORALISTIC POLITICAL CULTURE': '道德主义政治文化',
 "Oregon’s Efforts to Expand the Voting Franchise": '俄勒冈州扩大选举权的努力',
 'INDIVIDUALISTIC POLITICAL CULTURE': '个人主义政治文化',
 'TRADITIONALISTIC POLITICAL CULTURE': '传统主义政治文化',
 'CRITIQUES OF ELAZAR’S THEORY': '对埃拉扎尔理论的批评',
 'GOVERNORS IN CHARGE': '主政的州长',
 'THE FUNCTIONS OF STATE LEGISLATURES': '州议会的职能',
 'THE COMPOSITION OF STATE LEGISLATURES': '州议会的构成',
 'The Vanna White and Frankenstein Vetoes in Wisconsin': '威斯康星州的“凡娜·怀特”与“弗兰肯斯坦”否决权',
 'THE BASICS OF TERM LIMITS': '任期限制的基本内容',
 'ADVANTAGES OF TERM LIMITS': '任期限制的优点',
 'Working to Expand Term Limits': '推动扩大任期限制',
 'DISADVANTAGES OF TERM LIMITS': '任期限制的缺点',
 'FORGING AN AGENDA': '确立议程',
 'COMMITTEE': '委员会',
 'OPPORTUNITY AND LEGACY': '机遇与遗产',
 'CITY GOVERNMENT': '市政府',
}

OUTLINE = {
 '12-introduction': [
   ('12.1', 'The Design and Evolution of the Presidency', '总统制的设计与演变'),
   ('12.2', 'The Presidential Election Process', '总统选举程序'),
   ('12.3', 'Organizing to Govern', '组建治理班子'),
   ('12.4', 'The Public Presidency', '面向公众的总统制'),
   ('12.5', 'Presidential Governance: Direct Presidential Action', '总统治理：总统的直接行动'),
 ],
 '13-introduction': [
   ('13.1', 'Guardians of the Constitution and Individual Rights', '宪法与个人权利的守护者'),
   ('13.2', 'The Dual Court System', '双层法院体系'),
   ('13.3', 'The Federal Court System', '联邦法院体系'),
   ('13.4', 'The Supreme Court', '最高法院'),
   ('13.5', 'Judicial Decision-Making and Implementation by the Supreme Court', '最高法院的司法决策与执行'),
 ],
 '14-introduction': [
   ('14.1', 'State Power and Delegation', '州权与权力委托'),
   ('14.2', 'State Political Culture', '州政治文化'),
   ('14.3', 'Governors and State Legislatures', '州长与州议会'),
   ('14.4', 'State Legislative Term Limits', '州议员任期限制'),
   ('14.5', 'County and City Government', '县与市政府'),
 ],
}

OUTCOMES = {
 '11-3-congressional-representation': [
   '解释代表制的基本概念。',
   '说明国会作为整体在多大程度上代表美国人口。',
   '阐释集体代表制的概念。',
   '描述影响国会支持率的各种因素。',
 ],
 '11-4-house-and-senate-organizations': [
   '说明众议院与参议院的分工。',
   '描述国会委员会如何起草并推进立法。',
 ],
 '11-5-the-legislative-process': [
   '解释经典“法案成为法律”流程图中的各个步骤。',
   '描述以不同方式改变经典程序的现代立法程序。',
 ],
 '12-1-the-design-and-evolution-of-the-presidency': [
   '解释行政机关如此设计的原因及其可能的替代方案。',
   '分析总统如何扩大总统权力及其原因。',
   '指出总统权力所受的限制。',
 ],
 '12-2-the-presidential-election-process': [
   '描述总统与副总统产生方式随时间的演变。',
   '指出现代总统遴选程序的各个阶段。',
   '评估选举人团制度的优点与缺点。',
 ],
 '12-3-organizing-to-govern': [
   '解释新任与离任总统如何和平移交权力。',
   '描述新总统如何填补行政机关的职位。',
   '讨论新任总统如何利用上任初期的高支持率推动更宏大的政策方案。',
 ],
 '12-4-the-public-presidency': [
   '解释技术创新如何增强总统的权力。',
   '指出总统向公众寻求认可的各种方式。',
   '说明第一夫人的角色在 20 世纪如何发生变化。',
 ],
 '12-5-presidential-governance-direct-presidential-action': [
   '指出总统无需国会配合即可推动变革的权力。',
   '分析不同情境如何影响总统行使单方面权力的方式。',
   '解释总统如何说服政治体系中的其他各方支持其倡议。',
   '描述历史学家与政治学者如何评价一届总统执政的成效。',
 ],
 '13-1-guardians-of-the-constitution-and-individual-rights': [
   '描述宪法批准以来法院角色的演变。',
   '解释为何法院在保护个人权利方面具有独特地位。',
   '认识法院如何制定公共政策。',
 ],
 '13-2-the-dual-court-system': [
   '描述双层法院体系及其三个层级。',
   '解释你如何受到不同美国法院体系的保护与管辖。',
   '比较双层法院体系的积极面与消极面。',
 ],
 '13-3-the-federal-court-system': [
   '描述美国地区法院、巡回法院与最高法院之间的区别。',
   '解释先例在法院运作中的意义。',
   '描述法官如何获选任职。',
 ],
 '13-4-the-supreme-court': [
   '分析最高法院的结构与重要特征。',
   '解释最高法院如何挑选受理的案件。',
   '讨论最高法院的审理流程与程序。',
 ],
 '13-5-judicial-decision-making-and-implementation-by-the-supreme-court': [
   '描述最高法院如何裁决案件并发布意见书。',
   '指出影响最高法院的各类因素。',
   '解释司法部门如何受到政府其他部门的制衡。',
 ],
 '14-1-state-power-and-delegation': [
   '解释随着宪法的起草与批准，国家政府与州政府之间的权力平衡如何发生变化。',
   '指出宪法中授予国家政府权力的条款以及支持州权的条款。',
   '指出联邦政府借以控制州政策决定的两项财政政策。',
 ],
 '14-2-state-political-culture': [
   '比较丹尼尔·埃拉扎尔提出的三种政治文化形态。',
   '描述各州之间的文化差异如何塑造对政府角色与公民参与的态度。',
   '讨论对丹尼尔·埃拉扎尔理论的主要批评。',
 ],
 '14-3-governors-and-state-legislatures': [
   '指出当代州长的正式权力与职责。',
   '列举州议会履行的基本职能。',
   '描述州议会在规模、多样性、政党构成与专业化程度上的差异。',
 ],
 '14-4-state-legislative-term-limits': [
   '描述州议员任期限制的历史。',
   '比较任期限制的成本与收益。',
 ],
 '14-5-county-and-city-government': [
   '指出县政府与市政政府在职责与资金来源上的区别。',
   '描述市政政府的两种主要类型与县政府的三种基本类型。',
 ],
}

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def sub_all_tags(h, tag, mapping):
    pat = re.compile(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)')
    return pat.sub(lambda m: m.group(1) + mapping.get(clean(m.group(2)), m.group(2)) + m.group(3), h)

def sub_text(h, mapping):
    return h.replace('Figure ', '图 ') if False else h

def text_node(h, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                  lambda m: m.group(1) + zh + m.group(3), h, count=1)

def html_para(bid, zh):
    return '<p id="' + bid + '">' + zh + '</p>'

def html_ul(bid, items):
    return '<ul id="' + bid + '">\n' + ''.join('<li>' + x + '</li>' for x in items) + '</ul>'

def html_dl(bid, dt, dd_id, dd):
    return f'<dl id="{bid}">\n<dt>{dt}</dt>\n<dd id="{dd_id}">{dd}</dd></dl>'

def html_div_problem(bid, en, num, body):
    """Replace stem and choices inside a problem/solution div."""
    z = en
    z = re.sub(r'(<a class="os-number"[^>]*>)([^<]*)(</a>)', lambda m: m.group(1) + str(num) + m.group(3), z, count=1)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"', z)
    z = re.sub(r'(<div class="os-problem-container">)([\s\S]*)(</div>\s*</div>)', lambda m: m.group(1) + body + m.group(3), z, count=1)
    return z

def fig_localize(en, caption_zh, alt_map=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
    for attr in ('data-alt', 'alt', 'aria-label'):
        pat = re.compile(r'(\b' + attr + r'=")([^"]*)(")')
        def repl(m, attr=attr):
            v = htmllib.unescape(m.group(2))
            if alt_map and v in alt_map:
                return m.group(1) + alt_map[v].replace('"', '&quot;') + m.group(3)
            if attr == 'aria-label' and v.startswith('Go to '):
                return m.group(1) + '转至 ' + v[6:].replace('"', '&quot;') + m.group(3)
            return m.group(0)
        z = pat.sub(repl, z)
    return z

def cite_aria(z):
    z = re.sub(r'aria-label="Go to Section ([^"]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"', z)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"', z)
    return z

def setup(d, slug, title_zh=None):
    title_zh = title_zh or TITLES[slug]
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = text_node(h, title_zh)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + title_zh.split(' ', 1)[-1] + x.group(3), h)
        elif i == 'blk-00001' and clean(h) in HEADINGS:
            b['zh'] = text_node(h, HEADINGS[clean(h)])
        elif i == 'blk-00001' and 'By the end of this section' in h:
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif i in ('fs-id1172503546662', 'fs-id1172504438675', 'fs-id1172504420294', 'fs-id1172502249872', 'fs-id1172503494190'):
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif i in ('fs-id1171470971234', 'fs-id1171471130301', 'fs-id1171474143328', 'fs-id1172503693170', 'fs-id1172501239644', 'fs-id1172504441509', 'fs-id1172503262111', 'fs-id1172503322797', 'fs-id1163757446363', 'fs-id1163758502652', 'fs-id1163756172455', 'fs-id1163757482398', 'fs-id1163758543285', 'fs-id1163757368373', 'fs-id1163756224431', 'fs-id1163755383757', 'fs-id1163757623301', 'fs-id1163755451372'):
            b['zh'] = html_ul(i, OUTCOMES[slug])
        elif i in OUTCOMES and b['tag'] == 'ul':
            b['zh'] = html_ul(i, OUTCOMES[i])
        elif i == 'blk-00003' and slug in OUTLINE and b['tag'] == 'ul':
            items = [f'<a class="os-chapter-objective" href="{s}" data-page-slug="{s}">{n} {z}</a>'
                     for n, s, z in OUTLINE[slug]]
            b['zh'] = '<ul class="os-chapter-objectives">' + ''.join('<li class="os-chapter-objective">' + x + '</li>' for x in items) + '</ul>'
        elif clean(h) in HEADINGS and b['tag'] in ('h2', 'h3', 'h4'):
            b['zh'] = text_node(h, HEADINGS[clean(h)])
        elif b['tag'] in ('h2', 'h3', 'h4') and clean(h) == 'Finding a Middle Ground':
            b['zh'] = text_node(h, '寻找中间立场')
        if b['zh']:
            b['zh'] = cite_aria(b['zh'])

def put(d, bid, zh):
    B = {b['id']: b for b in d['blocks']}
    assert bid in B, (bid, 'missing')
    B[bid]['zh'] = cite_aria(zh)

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
