# -*- coding: utf-8 -*-
"""D36-044 anatomy-and-physiology ch4-7 translation core."""
import json, re, html as htmllib, sys

BOOK = 'anatomy-and-physiology'

TITLES = {
 '3-critical-thinking-questions': '批判性思考题',
 '4-introduction': '引言', '4-1-types-of-tissues': '4.1 组织的类型',
 '4-2-epithelial-tissue': '4.2 上皮组织', '4-3-connective-tissue-supports-and-protects': '4.3 结缔组织：支持与保护',
 '4-4-muscle-tissue-and-motion': '4.4 肌肉组织与运动', '4-5-nervous-tissue-mediates-perception-and-response': '4.5 神经组织：感知与反应的中介',
 '4-6-tissue-injury-and-aging': '4.6 组织损伤与衰老', '4-key-terms': '关键术语', '4-chapter-review': '本章小结',
 '4-interactive-link-questions': '互动链接题', '4-review-questions': '复习题', '4-critical-thinking-questions': '批判性思考题',
 '5-introduction': '引言', '5-1-layers-of-the-skin': '5.1 皮肤的层次', '5-2-accessory-structures-of-the-skin': '5.2 皮肤的附属结构',
 '5-3-functions-of-the-integumentary-system': '5.3 皮肤系统的功能',
 '5-4-diseases-disorders-and-injuries-of-the-integumentary-system': '5.4 皮肤系统的疾病、失调与损伤',
 '5-key-terms': '关键术语', '5-chapter-review': '本章小结', '5-interactive-link-questions': '互动链接题',
 '5-review-questions': '复习题', '5-critical-thinking-questions': '批判性思考题',
 '6-introduction': '引言', '6-1-the-functions-of-the-skeletal-system': '6.1 骨骼系统的功能',
 '6-2-bone-classification': '6.2 骨的分类', '6-3-bone-structure': '6.3 骨的结构',
 '6-4-bone-formation-and-development': '6.4 骨的形成与发育', '6-5-fractures-bone-repair': '6.5 骨折：骨的修复',
 '6-6-exercise-nutrition-hormones-and-bone-tissue': '6.6 运动、营养、激素与骨组织',
 '6-7-calcium-homeostasis-interactions-of-the-skeletal-system-and-other-organ-systems': '6.7 钙稳态：骨骼系统与其他器官系统的相互作用',
 '6-key-terms': '关键术语', '6-chapter-review': '本章小结', '6-review-questions': '复习题',
 '6-critical-thinking-questions': '批判性思考题', '7-introduction': '引言',
}

LABELS = {
 'Chapter Objectives': '本章目标', 'Learning Objectives': '学习目标', 'Interactive Link': '互动链接',
 'Everyday Connection': '生活联系', 'Career Connection': '职业联系', 'Homeostatic Imbalances': '稳态失衡',
 'Aging and the...': '衰老与……', 'Disorders of the...': '……的失调', 'Diseases of the...': '……的疾病',
 'Diseases of the…': '……的疾病', 'Tissues and Cancer': '组织与癌症', 'Connective Tissue: Tendinitis': '结缔组织：肌腱炎',
 'Integumentary System': '皮肤系统', 'Lipid Storage': '脂质储存', 'Tattoos and Piercings': '纹身与穿孔',
 'Dermatologist': '皮肤科医生', 'Orthopedist': '骨科医生', 'Skeletal System: Paget’s Disease': '骨骼系统：佩吉特病',
 'Skeletal System': '骨骼系统',
}

HEADINGS = {
 'The Four Types of Tissues': '四种基本组织', 'Embryonic Origin of Tissues': '组织的胚胎起源',
 'Tissue Membranes': '组织膜', 'Connective Tissue Membranes': '结缔组织膜', 'Epithelial Membranes': '上皮膜',
 'Generalized Functions of Epithelial Tissue': '上皮组织的一般功能', 'The Epithelial Cell': '上皮细胞',
 'Cell to Cell Junctions': '细胞连接', 'Classification of Epithelial Tissues': '上皮组织的分类',
 'Simple Epithelium': '单层上皮', 'Stratified Epithelium': '复层上皮', 'Glandular Epithelium': '腺上皮',
 'Endocrine Glands': '内分泌腺', 'Exocrine Glands': '外分泌腺', 'Glandular Structure': '腺的结构',
 'Methods and Types of Secretion': '分泌的方式与类型',
 'Functions of Connective Tissues': '结缔组织的功能', 'Embryonic Connective Tissue': '胚胎性结缔组织',
 'Classification of Connective Tissues': '结缔组织的分类', 'Connective Tissue Proper': '固有结缔组织',
 'Cell Types': '细胞类型', 'Connective Tissue Fibers and Ground Substance': '结缔组织纤维与基质',
 'Loose Connective Tissue': '疏松结缔组织', 'Dense Connective Tissue': '致密结缔组织',
 'Supportive Connective Tissues': '支持性结缔组织', 'Cartilage': '软骨', 'Bone': '骨', 'Fluid Connective Tissue': '液态结缔组织',
 'View': '视野',
 'The Epidermis': '表皮', 'Stratum Basale': '基底层', 'Stratum Spinosum': '棘层',
 'Stratum Granulosum': '颗粒层', 'Stratum Lucidum': '透明层', 'Stratum Corneum': '角质层',
 'Dermis': '真皮', 'Papillary Layer': '乳头层', 'Reticular Layer': '网状层', 'Hypodermis': '皮下组织',
 'Pigmentation': '色素沉着', 'Hair': '毛发', 'Hair Growth': '毛发生长', 'Hair Color': '毛发颜色',
 'Nails': '指（趾）甲', 'Sweat Glands': '汗腺', 'Sebaceous Glands': '皮脂腺',
 'Protection': '保护', 'Sensory Function': '感觉功能', 'Thermoregulation': '体温调节',
 'Vitamin D Synthesis': '维生素 D 的合成', 'Diseases': '疾病', 'Basal Cell Carcinoma': '基底细胞癌',
 'Squamous Cell Carcinoma': '鳞状细胞癌', 'Melanoma': '黑色素瘤', 'Skin Disorders': '皮肤失调',
 'Eczema': '湿疹', 'Acne': '痤疮', 'Injuries': '损伤', 'Burns': '烧伤',
 'Scars and Keloids': '瘢痕与瘢痕疙瘩', 'Bedsores and Stretch Marks': '压疮与妊娠纹', 'Calluses': '胼胝',
 'Support, Movement, and Protection': '支持、运动与保护',
 'Mineral Storage, Energy Storage, and Hematopoiesis': '矿物质储存、能量储存与造血',
 'Long Bones': '长骨', 'Short Bones': '短骨', 'Flat Bones': '扁骨', 'Irregular Bones': '不规则骨', 'Sesamoid Bones': '籽骨',
 'Gross Anatomy of Bone': '骨的大体解剖', 'Bone Markings': '骨性标志', 'Bone Cells and Tissue': '骨细胞与骨组织',
 'Compact and Spongy Bone': '骨密质与骨松质', 'Compact Bone': '骨密质', 'Spongy (Cancellous) Bone': '骨松质（海绵骨）',
 'Blood and Nerve Supply': '血液与神经供应', 'Cartilage Templates': '软骨模板',
 'Intramembranous Ossification': '膜内成骨', 'Endochondral Ossification': '软骨内成骨',
 'How Bones Grow in Length': '骨如何纵向生长', 'How Bones Grow in Diameter': '骨如何增粗',
 'Bone Remodeling': '骨重建', 'Types of Fractures': '骨折的类型', 'Bone Repair': '骨的修复',
 'Exercise and Bone Tissue': '运动与骨组织', 'Nutrition and Bone Tissue': '营养与骨组织',
 'Calcium and Vitamin D': '钙与维生素 D', 'Other Nutrients': '其他营养素', 'Hormones and Bone Tissue': '激素与骨组织',
 'Hormones That Influence Osteoblasts and/or Maintain the Matrix': '影响成骨细胞和／或维持基质的激素',
 'Hormones That Influence Osteoclasts': '影响破骨细胞的激素',
 'Tissue Injury and Repair': '组织损伤与修复', 'Tissue and Aging': '组织与衰老',
 'Critical Thinking Questions': '批判性思考题', 'Review Questions': '复习题',
 'Interactive Link Questions': '互动链接题', 'Key Terms': '关键术语', 'Chapter Review': '本章小结',
 'Introduction': '引言', 'Diseases of the…': '……的疾病', 'Diseases of the...': '……的疾病',
}

HEADINGS.update(LABELS)

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def unescape(s):
    return htmllib.unescape(s)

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
    return '<p id="' + bid + '">' + zh + '</p>'

def html_ul(bid, items):
    return '<ul id="' + bid + '">\n' + ''.join('<li>' + x + '</li>' for x in items) + '</ul>'

def fig_localize(en, title_zh=None, caption_zh=None, alt_zh=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    if title_zh:
        z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + title_zh + m.group(3), z, count=1)
    if caption_zh is not None:
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
                   lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    if alt_zh:
        for key in ('data-alt', 'alt', 'aria-label'):
            z = re.sub(r'\b' + key + r'="([^"]*)"',
                       lambda m: key + '="' + alt_zh.replace('"', '&quot;') + '"', z)
    return cite_aria(z)

from d36_044_terms import TERM_ZH, LINK_ZH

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

def render_token(tok, idx, link_map=None):
    tag, attrs, inner, _, _ = tok
    if link_map and idx in link_map:
        inner = link_map[idx]
    if tag == 'a':
        inner = LINK_ZH.get(inner, TERM_ZH.get(inner, inner))
        inner = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', inner)
        inner = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', inner)
        return '<a' + attrs + '>' + inner + '</a>'
    if tag == 'em':
        return '<em data-effect="italics">' + TERM_ZH.get(inner, inner) + '</em>'
    if tag == 'strong':
        return '<strong>' + inner + '</strong>'
    return '<' + tag + attrs + '>' + TERM_ZH.get(inner, inner) + '</' + tag + '>'

def inline_fill(en, zh, link_map=None):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120], [t[2] for t in toks])
    out = [segs[0]]
    for i, t in enumerate(toks):
        inner = re.sub(r'<[^>]+>', '', t[2])
        out.append('' if inner == 's' or not inner.strip() else render_token(t, i, link_map))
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
            elif txt.startswith('The ') and txt[4:] in HEADINGS:
                b['zh'] = text_node(h, 'The ' + HEADINGS[txt[4:]])
            else:
                lab = re.search(r'<span class="os-(?:title-label|subtitle-label)">([\s\S]*?)</span>', h)
                if lab and lab.group(1) in LABELS:
                    b['zh'] = h.replace(lab.group(0), lab.group(0).replace(lab.group(1), LABELS[lab.group(1)]))
            if b['zh']: b['zh'] = cite_aria(b['zh'])
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif b['tag'] == 'p' and clean(h) == 'After studying this chapter, you will be able to:':
            b['zh'] = html_para(i, '学完本章后，你将能够：')
        elif b['tag'] == 'ul' and clean(h).startswith('Identify the four main tissue types'):
            b['zh'] = html_ul(i, ['识别四种主要组织类型', '讨论各组织类型的功能', '说明各组织类型的结构与其功能的关系',
                                  '讨论组织的胚胎起源', '识别三个主要胚层', '识别组织膜的主要类型'])
        elif b['tag'] == 'ul' and clean(h).startswith('Explain the structure and function of epithelial tissue'):
            b['zh'] = html_ul(i, ['解释上皮组织的结构与功能', '区分紧密连接、锚定连接与缝隙连接',
                                  '区分单层上皮与复层上皮，以及鳞状、立方与柱状上皮', '描述内分泌腺与外分泌腺的结构与功能及其各自的分泌物'])
        elif b['tag'] == 'ul' and clean(h).startswith('Identify the main tissue types and discuss'):
            b['zh'] = html_ul(i, ['识别主要组织类型并讨论其在人体中的作用',
                                  '识别四种组织膜类型及其发挥功能的特点',
                                  '解释各种上皮组织的功能及其形态如何支持其功能',
                                  '解释各种结缔组织的功能及其形态如何支持其功能',
                                  '描述肌肉组织的特征及其如何支持功能',
                                  '讨论神经组织的特征及其如何支持信息处理与对肌肉和腺体活动的控制'])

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

def render_questions(d):
    """Translate numbered problem divs using a dict keyed by inner <p> id -> (stem, [options]) or str."""
    pass
