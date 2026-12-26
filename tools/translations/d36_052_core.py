# -*- coding: utf-8 -*-
"""D36-052 core: titles, headings, figure captions, HTML helpers, assembly."""
import json, re, html as htmllib

BOOK = 'anatomy-and-physiology'

# 精校句段与章节：整句/逐段人工译文，按 (slug, block id) 覆盖自动词法结果
OVERRIDES = {
 '1-introduction': {
  'title-1-introduction': '引言',
  'blk-00001': '<h2 class="os-title" data-type="title">本章目标</h2>',
 },
}

TITLES = {
 '28-3-fetal-development': '28.3 胎儿发育',
 '28-4-maternal-changes-during-pregnancy-labor-and-birth': '28.4 妊娠、分娩与出生时母体的变化',
 '28-5-adjustments-of-the-infant-at-birth-and-postnatal-stages': '28.5 婴儿出生时及出生后各阶段的适应',
 '28-6-lactation': '28.6 泌乳',
 '28-7-patterns-of-inheritance': '28.7 遗传方式',
 '28-key-terms': '关键术语',
 '28-chapter-review': '本章小结',
 '28-interactive-link-questions': '互动链接题',
 '28-review-questions': '复习题',
 '28-critical-thinking-questions': '批判性思考题',
 'references': '参考文献',
 'index': '索引',
 '1-introduction': '引言',
}

LABELS = {
 'Chapter Objectives': '本章目标', 'Learning Objectives': '学习目标', 'Interactive Link': '互动链接',
 'Interactive Link Feature': '互动链接专栏', 'Everyday Connection': '生活联系', 'Career Connection': '职业联系',
 'Homeostatic Imbalances': '稳态失衡', 'Disorders of the...': '……的失调',
 'Key Terms': '关键术语', 'Chapter Review': '本章小结', 'Interactive Link Questions': '互动链接题',
 'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思考题', 'Introduction': '引言',
 'References': '参考文献', 'Index': '索引',
}

HEADINGS = {
 'Learning Objectives': '学习目标', 'Sexual Differentiation': '性分化',
 'The Fetal Circulatory System': '胎儿循环系统', 'Other Organ Systems': '其他器官系统',
 'Interactive Link': '互动链接', 'Disorders of the...': '……的失调', 'Developing Fetus': '发育中的胎儿',
 'Effects of Hormones': '激素的作用', 'Weight Gain': '体重增加',
 'Changes in Organ Systems During Pregnancy': '妊娠期间器官系统的变化',
 'Digestive and Urinary System Changes': '消化系统与泌尿系统的变化',
 'Circulatory System Changes': '循环系统的变化', 'Respiratory System Changes': '呼吸系统的变化',
 'Integumentary System Changes': '皮肤系统的变化', 'Physiology of Labor': '分娩的生理学',
 'Stages of Childbirth': '分娩的阶段', 'Cervical Dilation': '宫颈扩张',
 'Expulsion Stage': '胎儿娩出期', 'Afterbirth': '胎盘娩出',
 'Respiratory Adjustments': '呼吸系统的适应', 'Circulatory Adjustments': '循环系统的适应',
 'Thermoregulatory Adjustments': '体温调节的适应',
 'Gastrointestinal and Urinary Adjustments': '胃肠与泌尿系统的适应',
 'Homeostatic Imbalances': '稳态失衡', 'Homeostasis in the Newborn: Apgar Score': '新生儿的稳态：阿普加评分',
 'Structure of the Lactating Breast': '泌乳期乳房的结构', 'The Process of Lactation': '泌乳过程',
 'Changes in the Composition of Breast Milk': '乳汁成分的变化',
 'From Genotype to Phenotype': '从基因型到表型', 'Mendel’s Theory of Inheritance': '孟德尔遗传理论',
 'Autosomal Dominant Inheritance': '常染色体显性遗传', 'Autosomal Recessive Inheritance': '常染色体隐性遗传',
 'X-linked Dominant or Recessive Inheritance': 'X 连锁显性或隐性遗传',
 'Other Inheritance Patterns: Incomplete Dominance, Codominance, and Lethal Alleles':
     '其他遗传方式：不完全显性、共显性与致死等位基因',
 'Mutations': '突变', 'Chromosomal Disorders': '染色体异常',
 'Career Connection': '职业联系', 'Genetic Counselor': '遗传咨询师',
 'Key Terms': '关键术语', 'Chapter Review': '本章小结', 'Interactive Link Questions': '互动链接题',
 'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思考题',
 'References': '参考文献', 'Index': '索引',
}

FIG_TITLES = {
 'Sexual Differentiation': '性分化',
 'Fetal Circulatory System': '胎儿循环系统',
 'Size of Uterus throughout Pregnancy': '妊娠期子宫大小的变化',
 'Linea Nigra': '妊娠黑线',
 'Hormones Initiating Labor': '启动分娩的激素',
 'Stages of Childbirth': '分娩的阶段',
 'Neonatal Circulatory System': '新生儿循环系统',
 'Let-Down Reflex': '射乳反射',
 'Chromosomal Complement of a Male': '男性染色体核型',
 'Random Segregation': '随机分离',
 'Autosomal Dominant Inheritance': '常染色体显性遗传',
 'Autosomal Recessive Inheritance': '常染色体隐性遗传',
 'X-Linked Patterns of Inheritance': 'X 连锁遗传方式',
 'X-Linked Recessive Inheritance': 'X 连锁隐性遗传',
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to the animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
]

def cite_aria(z):
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def text_node(h, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + zh + m.group(3), h, count=1)

def html_para(bid, zh):
    return '<p id="' + bid + '">' + cite_aria(zh) + '</p>'

def html_ul(bid, items):
    return '<ul id="' + bid + '">\n' + ''.join('<li>' + cite_aria(x) + '</li>' for x in items) + '</ul>'

def fig_localize(en, title_zh=None, caption_zh=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    if title_zh:
        z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + title_zh + m.group(3), z, count=1)
    if caption_zh is not None:
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
                   lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    return cite_aria(z)

from d36_052_terms import TERM_ZH, LINK_ZH

def inline_tokens(en):
    pat = re.compile(r'<(a|em|strong|span)\b([^>]*)>([\s\S]*?)</\1>')
    out = []
    for m in pat.finditer(en):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag == 'span' and any(k in attrs for k in ('os-number','os-divider','os-title-label','os-caption','os-text',
                                                      'os-reference-link-separator','os-subtitle-label')):
            continue
        out.append((tag, attrs, re.sub(r'<[^>]+>', '', inner), m.start(), m.end()))
    return out

def zh_inline(s):
    s = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', s)
    s = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', s)
    return LINK_ZH.get(s, TERM_ZH.get(s, s))

def render_token(tok):
    tag, attrs, inner, _, _ = tok
    if tag == 'a':
        return '<a' + attrs + '>' + zh_inline(inner) + '</a>'
    if tag == 'em':
        return '<em data-effect="italics">' + zh_inline(inner) + '</em>'
    if tag == 'strong':
        return '<strong>' + zh_inline(inner) + '</strong>'
    return '<' + tag + attrs + '>' + zh_inline(inner) + '</' + tag + '>'

def inline_fill(en, zh):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120], [t[2] for t in toks])
    out = [segs[0]]
    for i, t in enumerate(toks):
        inner = t[2]
        out.append('' if inner == 's' or not inner.strip() else render_token(t))
        out.append(segs[2 * i + 2])
    return cite_aria(''.join(out))

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def setup(d, slug, title_zh=None):
    title_zh = title_zh or TITLES[slug]
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = text_node(h, title_zh)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + (title_zh.split(' ', 1)[-1] if ' ' in title_zh else title_zh) + x.group(3), h)
            b['zh'] = cite_aria(b['zh'])
        elif b['tag'] in ('h2','h3','h4'):
            txt = clean(h)
            if txt in HEADINGS:
                b['zh'] = text_node(h, HEADINGS[txt])
            else:
                lab = re.search(r'<span class="os-(?:title-label|subtitle-label)">([\s\S]*?)</span>', h)
                if lab and lab.group(1) in LABELS:
                    b['zh'] = h.replace(lab.group(0), lab.group(0).replace(lab.group(1), LABELS[lab.group(1)]))
            if b['zh']: b['zh'] = cite_aria(b['zh'])
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif b['tag'] == 'p' and clean(h) == 'After studying this chapter, you will be able to:':
            b['zh'] = html_para(i, '学完本章后，你将能够：')
    return d

def put(d, bid, zh):
    B = {b['id']: b for b in d['blocks']}
    assert bid in B, (bid, 'missing')
    B[bid]['zh'] = zh if B[bid]['tag'] == 'table' else cite_aria(zh)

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
