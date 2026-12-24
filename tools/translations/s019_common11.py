# -*- coding: utf-8 -*-
"""S019 chapter 11 shared translations: headings, table cells, captions, boilerplate."""
import sys, re
sys.path.insert(0, 'tools/translations')
from s018_common import *

SECTIONS = {
 '11-1-voting-methods': ('11.1 投票方法', '投票方法'),
 '11-2-fairness-in-voting-methods': ('11.2 投票方法的公平性', '投票方法的公平性'),
 '11-3-standard-divisors-standard-quotas-and-the-apportionment-problem':
     ('11.3 标准除数、标准配额与名额分配问题', '标准除数、标准配额与名额分配问题'),
 '11-4-apportionment-methods': ('11.4 名额分配方法', '名额分配方法'),
 '11-5-fairness-in-apportionment-methods': ('11.5 名额分配方法的公平性', '名额分配方法的公平性'),
}

# translated inner text of every <td>/<th> in document order, keyed by (slug, block id)
CELLS = {
 ('11-1-voting-methods', 'blk-00005'): ['候选人（党派）', '普选票总数', '阿尔·戈尔（民主党）', '50,999,897',
   '乔治·W·布什（共和党）', '50,456,002', '拉尔夫·纳德尔（绿党）', '2,882,955',
   '帕特里克·J·布坎南（改革党/独立）', '448,895', '哈里·布朗（自由意志党）', '384,431',
   '霍华德·菲利普斯（宪法党）', '98,020', '其他', '134,900', '合计：', '105,405,100'],
 ('11-1-voting-methods', 'blk-00013'): ['共和党前四名候选人', '票数', '占党内票数比例',
   '坎贝尔，托尼', '51,426', '29.22%', '查菲，克里斯', '42,328', '24.05%',
   '格里戈里安，克里斯蒂娜·J.', '30,756', '17.48%', '格拉齐亚尼，约翰·R.', '15,435', '8.77%',
   '总票数', '175,981', '100%'],
 ('11-1-voting-methods', 'blk-00095'): ['候选人', '党派', '票数', '百分比',
   '(G) 乔治·W·布什', '共和党', '2,912,790', '48.85%', '(A) 阿尔·戈尔', '民主党',
   '2,912,253', '48.84%', '(R) 拉尔夫·纳德尔', '绿党', '97,488', '1.63%',
   '(P) 帕特·布坎南', '改革党', '17,484', '0.29%', '(H) 哈里·布朗', '自由意志党',
   '16,415', '0.28%', '(O) 其他 7 位候选人', '其他', '6,680', '0.11%', '', '合计', '5,963,110', ''],
 ('11-1-voting-methods', 'blk-00045'): ['假设调查了 58 位《星球大战》影迷，请他们投票选出最喜欢的《星球大战》角色。他们使用排序选票，结果见下表。请用排序选择投票确定胜者。',
   '选票份数', '7', '6', '10', '8', '4', '5', '6', '7', '2', '3',
   '汉·索罗', '3', '5', '1', '3', '2', '4', '2', '2', '1', '4',
   '莱娅公主', '2', '1', '3', '6', '4', '3', '3', '1', '3', '2',
   '卢克·天行者', '6', '6', '6', '1', '5', '5', '5', '4', '6', '1',
   '楚巴卡', '4', '4', '5', '4', '6', '1', '6', '5', '4', '5',
   '尤达', '1', '2', '4', '2', '3', '2', '1', '3', '2', '3',
   'R2-D2', '5', '3', '2', '5', '1', '6', '4', '6', '5', '6'],
 ('11-1-voting-methods', 'blk-00087'): ['奇奥尼利斯一家又要决定去哪家餐厅，但他们不想再经历多轮决胜甚至排序。他们将采用下表所示的认可投票法，每位家庭成员认可自己最中意的两项。此前多轮决胜时彩虹中国获胜。请找出今晚晚餐的胜出餐厅。',
   '选项', 'A', 'R', 'S', 'T', 'G', 'E', 'M', 'D',
   '彩虹中国', '赞成', '反对', '反对', '赞成', '反对', '反对', '赞成', '赞成',
   '面团男孩披萨', '赞成', '赞成', '赞成', '赞成', '反对', '赞成', '反对', '赞成',
   '塔可城', '反对', '反对', '赞成', '反对', '赞成', '赞成', '反对', '反对',
   '加勒比风味', '反对', '赞成', '反对', '反对', '赞成', '反对', '赞成', '反对'],
 ('11-1-voting-methods', 'blk-00091'): ['如果奇奥尼利斯家每位成员都认可下表中自己最中意的三项，选举结果会如何？',
   '选项', 'A', 'R', 'S', 'T', 'G',
   '彩虹中国', '1', '3', '3', '1', '3',
   '面团男孩披萨', '2', '2', '1', '2', '1',
   '塔可城', '3', '4', '2', '4', '2',
   '加勒比风味', '4', '1', '4', '3', '4'],
 ('11-3-standard-divisors-standard-quotas-and-the-apportionment-problem', 'blk-00019'):
   ['州', '众议员席位', '州人口', '(CA) 加利福尼亚', '53', '39,613,000',
    '(TX) 得克萨斯', '36', '29,730,300', '(NY) 纽约', '27', '19,300,000',
    '(FL) 佛罗里达', '27', '21,944,600', '(PA) 宾夕法尼亚', '18', '12,804,100'],
 ('11-4-apportionment-methods', 'blk-00031'):
   ['在幻想国（Imaginaria）这个国家里，将由四个州组成：虚构镇（Fictionville）、假装城（Pretendstead）、幻象郡（Illusionham）与神话堡（Mythbury）。下表给出了各州人口，共分配 35 个席位。',
    '虚构镇', '假装城', '幻象郡', '神话堡', '合计', '人口', '71,000', '117,000', '211,000', '1,194,000', '1,593,000'],
 ('11-4-apportionment-methods', 'blk-00039'):
   ['方法 V 已被用于将 125 个席位分配给十个州，如下表所示。判断该方法是否满足配额规则。', '',
    '州 A', '州 B', '州 C', '州 D', '州 E', '州 F', '州 G',
    '标准配额', '41.26', '10.70', '16.00', '13.11', '17.00', '5.77', '2.64',
    '下配额', '41', '10', '16', '13', '17', '5', '2',
    '上配额', '42', '11', '17', '14', '18', '6', '3',
    '方法 V', '42', '11', '17', '13', '18', '4', '2'],
 ('11-4-apportionment-methods', 'blk-00059'):
   ['回到幻想国的四个州——虚构镇、假装城、幻象郡与神话堡。假设要用杰斐逊法分配 35 个立法席位。',
    '虚构镇', '假装城', '幻象郡', '神话堡', '合计', '人口', '71,000', '117,000', '211,000', '1,194,000', '1,593,000'],
 ('11-4-apportionment-methods', 'blk-00073'):
   ['若用韦伯斯特法将 35 个立法席位分配给幻想国的四个州——虚构镇、假装城、幻象郡与神话堡，请填写下表。',
    '虚构镇', '假装城', '幻象郡', '神话堡', '合计', '人口', '71,000', '117,000', '211,000', '1,194,000', '1,593,000'],
 ('11-5-fairness-in-apportionment-methods', 'blk-00029'):
   ['假设根据三家医院的容量分配 18 台呼吸机。2020 年按汉密尔顿法分配，2021 年按新容量重新分配，结果见下表。这如何体现人口悖论？',
    '医院', '2020 年容量', '2020 年呼吸机数', '容量变化', '增长率（容量变化 ÷ 2020 年容量）', '2021 年容量', '2021 年呼吸机数',
    'A', '237', '5', '6', '6 ÷ 237 = 0.0253 = 2.53%', '243', '6',
    'B', '889', '21', '69', '69 ÷ 889 ≈ 0.0776 = 7.76%', '958', '21',
    'C', '674', '16', '18', '18 ÷ 674 ≈ 0.0267 = 2.67%', '692', '15'],
}

# Figure captions (inside <span class="os-caption">...), keyed by (slug, block id)
CAPTIONS = {
 ('11-1-voting-methods', 'fig-00001'): '贝拉克·奥巴马总统在 2012 年选举中投票。（来源：Pete Souza/白宫，公有领域）',
 ('11-1-voting-methods', 'fig-00019'): '三位候选人的两两比较矩阵',
 ('11-1-voting-methods', 'fig-00026'): '“石头剪刀布”的循环结果',
 ('11-1-voting-methods', 'fig-00027'): '“石头剪刀布蜥蜴史波克”的优势关系',
 ('11-2-fairness-in-voting-methods', 'fig-00001'): '公民们努力确保投票制度公平。（来源：“Governor Votes Early”，作者 Maryland GovPics/Flickr，CC BY 2.0）',
 ('11-2-fairness-in-voting-methods', 'fig-00005'): '退税支出两两比较矩阵',
 ('11-2-fairness-in-voting-methods', 'fig-00013'): '排序选票示例汇总的分析后两两比较矩阵',
 ('11-3-standard-divisors-standard-quotas-and-the-apportionment-problem', 'fig-00002'): '聚会的每个人都分到公平的一块蛋糕。（来源：“apple spice cake”，作者 Mark Bonica/Flickr，CC BY 2.0）',
 ('11-4-apportionment-methods', 'fig-00001'): '学童依赖笔记本电脑等资源在学校与班级之间的合理分配。（来源：“Richmond Public Schools”，弗吉尼亚州教育部/Flickr，CC BY 2.0）',
 ('11-4-apportionment-methods', 'fig-00027'): '这幅漫画地图传达了选区划分可能影响选举结果的观点。（来源：“The Gerrymander”，公有领域）',
 ('11-5-fairness-in-apportionment-methods', 'fig-00001'): '在这张众议院席位图中，每种颜色代表来自某一特定州的议员。',
}

CAP_GLOSS = [
 ('Click to enlarge image of ', '放大查看图片：'),
 ('Pairwise Comparison Matrix for Three Candidates', '三位候选人的两两比较矩阵'),
 ('Rock, Paper, Scissors Cyclic Outcome', '“石头剪刀布”的循环结果'),
 ('Rock, Paper, Scissors, Lizard, Spock Dominance', '“石头剪刀布蜥蜴史波克”的优势关系'),
 ('Pairwise Comparison Matrix for Tax Refund Spending', '退税支出两两比较矩阵'),
 ('Analyzed Pairwise Comparison Matrix for Sample Summary of Ranked Ballots', '排序选票示例汇总的分析后两两比较矩阵'),
 ('President Barack Obama votes in the 2012 election.', '贝拉克·奥巴马总统在 2012 年选举中投票。'),
 ('Citizens strive to ensure their voting system is fair.', '公民们努力确保投票制度公平。'),
 ('Every person at a party gets their fair slice of the cake.', '聚会的每个人都分到公平的一块蛋糕。'),
 ('Schoolchildren depend on apportionment of resources like laptops among schools and classroom.', '学童依赖笔记本电脑等资源在学校与班级之间的合理分配。'),
 ('This cartoon map conveys the idea that the drawing of the map may impact election outcomes.', '这幅漫画地图传达了选区划分可能影响选举结果的观点。'),
 ('In this seating chart for the House of Representatives, each color indicates representatives from a particular state.', '在这张众议院席位图中，每种颜色代表来自某一特定州的议员。'),
 ('credit: ', '来源：'),
 ('Flickr, CC BY 2.0', 'Flickr，CC BY 2.0'),
 ('Public Domain', '公有领域'),
 ('Pete Souza/White House', 'Pete Souza/白宫'),
]

def fig11(en, slug, bid):
    ov = CAPTIONS.get((slug, bid))
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('aria-label="Click to enlarge image of ', 'aria-label="放大查看图片：')
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    if m:
        cap = ov if ov else m.group(2)
        if not ov:
            for a, b in CAP_GLOSS: cap = cap.replace(a, b)
        z = z[:m.start(2)] + cap + z[m.end(2):]
    def tr_attr(mm):
        v = mm.group(2)
        for a, b in CAP_GLOSS: v = v.replace(a, b)
        return mm.group(1) + v.replace('"', '&quot;') + mm.group(3)
    return re.sub(r'((?:data-alt|alt|aria-label)=")([^"]*)(")', tr_attr, z)

def table11(en, slug, bid):
    flat = CELLS[(slug, bid)]
    cells = list(re.finditer(r'<t[dh]\b[^>]*>[\s\S]*?</t[dh]>', en, flags=re.S))
    out = []; pos = 0
    for k, cm in enumerate(cells):
        out.append(en[pos:cm.start()])
        cell = cm.group(0)
        if k < len(flat):
            cm2 = re.match(r'^(<t[dh]\b[^>]*>)([\s\S]*)(</t[dh]>)\s*$', cell, flags=re.S)
            p2, idx = prose_nodes(cm2.group(2))
            if idx:
                p2[idx[0]] = flat[k]
                for i in idx[1:]: p2[i] = ''
                inner = ''.join(p2)
            else:
                inner = flat[k]
            out.append(cm2.group(1) + inner + cm2.group(3))
        else:
            out.append(cell)
        pos = cm.end()
    out.append(en[pos:])
    assert len(cells) <= len(flat), (slug, bid, len(cells), len(flat))
    return ''.join(out)

def cellmap11(en, slug, bid):
    """Translate a composite question-stem block: stem prose, then <table> cells in order."""
    flat = CELLS[(slug, bid)]
    tab_m = re.search(r'(<table\b[\s\S]*?</table>)', en, flags=re.S)
    assert tab_m, (slug, bid)
    head = en[:tab_m.start()]
    tail = en[tab_m.end():]
    p1, i1 = prose_nodes(head)
    assert i1, (slug, bid)
    p1[i1[0]] = flat[0]
    for i in i1[1:]: p1[i] = ''
    saved = CELLS[(slug, bid)]
    CELLS[(slug, bid)] = saved[1:]
    table_zh = table11(tab_m.group(1), slug, bid)
    CELLS[(slug, bid)] = saved
    p2, i2 = prose_nodes(tail)
    for i in i2: p2[i] = ''
    return ''.join(p1) + table_zh + ''.join(p2)

def stemmap11(en, slug, bid, zh_nodes):
    """Translate a composite question-stem block whose table is numeric-only:
    translate prose nodes outside <table> and keep table intact."""
    tab_m = re.search(r'(<table\b[\s\S]*?</table>)', en, flags=re.S)
    assert tab_m, (slug, bid)
    head = en[:tab_m.start()]
    tail = en[tab_m.end():]
    p1, i1 = prose_nodes(head)
    assert len(i1) == len(zh_nodes), (slug, bid, [p1[i][:60] for i in i1], zh_nodes)
    for i, z in zip(i1, zh_nodes): p1[i] = z
    p2, i2 = prose_nodes(tail)
    for i in i2: p2[i] = ''
    return ''.join(p1) + tab_m.group(1) + ''.join(p2)

def heads11(slug, d):
    """Title, cookbook header, learning objectives, section headings."""
    zh_title, zh_h = SECTIONS[slug]
    m = {f'title-{slug}': title3(slug, zh_title)}
    for b in d['blocks']:
        if b['id'].startswith('page_') and 'titlecreatedbycookbook' in b['id']:
            m[b['id']] = H2(b['en'], zh_h)
    return m

def auto_extra(slug, d, mapping):
    """Fill figures, tables and simple prose-free items automatically."""
    for b in d['blocks']:
        bid = b['id']
        if bid in mapping or bid.startswith('title-'): continue
        if bid.startswith('fig-'):
            mapping[bid] = fig11(b['en'], slug, bid)
        elif (slug, bid) in CELLS:
            if b['tag'] == 'table':
                mapping[bid] = table11(b['en'], slug, bid)
            else:
                mapping[bid] = cellmap11(b['en'], slug, bid)
        elif b['tag'] == 'div' and re.search(r'<(?:table|ol)\b', b['en']) and not prose_nodes(b['en'])[1]:
            # numeric-only exercise tables / lists: keep as-is
            mapping[bid] = b['en']

def finish(slug, title_zh, mapping):
    d = load(slug)
    auto_extra(slug, d, mapping)
    ids = [b['id'] for b in d['blocks']]
    missing = [i for i in ids if i not in mapping]
    assert not missing, (slug, 'missing', missing)
    save(slug, title_zh, mapping)
