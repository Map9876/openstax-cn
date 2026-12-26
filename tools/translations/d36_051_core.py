# -*- coding: utf-8 -*-
"""D36-051 anatomy-and-physiology ch25-28 translation core."""
import json, re, html as htmllib

BOOK = 'anatomy-and-physiology'

TITLES = {
 '25-2-gross-anatomy-of-urine-transport': '25.2 尿液输送的大体解剖',
 '25-3-gross-anatomy-of-the-kidney': '25.3 肾的大体解剖',
 '25-4-microscopic-anatomy-of-the-kidney': '25.4 肾的微细解剖',
 '25-5-physiology-of-urine-formation': '25.5 尿液形成的生理学',
 '25-6-tubular-reabsorption': '25.6 肾小管重吸收',
 '25-7-regulation-of-renal-blood-flow': '25.7 肾血流量的调节',
 '25-8-endocrine-regulation-of-kidney-function': '25.8 肾功能的内分泌调节',
 '25-9-regulation-of-fluid-volume-and-composition': '25.9 体液容量与成分的调节',
 '25-10-the-urinary-system-and-homeostasis': '25.10 泌尿系统与稳态',
 '25-key-terms': '关键术语',
 '25-chapter-review': '本章小结',
 '25-review-questions': '复习题',
 '25-critical-thinking-questions': '批判性思考题',
 '26-introduction': '引言',
 '26-1-body-fluids-and-fluid-compartments': '26.1 体液与体液区室',
 '26-2-water-balance': '26.2 水平衡',
 '26-3-electrolyte-balance': '26.3 电解质平衡',
 '26-4-acid-base-balance': '26.4 酸碱平衡',
 '26-5-disorders-of-acid-base-balance': '26.5 酸碱平衡失调',
 '26-key-terms': '关键术语',
 '26-chapter-review': '本章小结',
 '26-interactive-link-questions': '互动链接题',
 '26-review-questions': '复习题',
 '26-critical-thinking-questions': '批判性思考题',
 '27-introduction': '引言',
 '27-1-anatomy-and-physiology-of-the-male-reproductive-system': '27.1 男性生殖系统的解剖与生理',
 '27-2-anatomy-and-physiology-of-the-female-reproductive-system': '27.2 女性生殖系统的解剖与生理',
 '27-3-development-of-the-male-and-female-reproductive-systems': '27.3 男女生殖系统的发育',
 '27-key-terms': '关键术语',
 '27-chapter-review': '本章小结',
 '27-interactive-link-questions': '互动链接题',
 '27-review-questions': '复习题',
 '27-critical-thinking-questions': '批判性思考题',
 '28-introduction': '引言',
 '28-1-fertilization': '28.1 受精',
 '28-2-embryonic-development': '28.2 胚胎发育',
}

LABELS = {
 'Chapter Objectives': '本章目标', 'Learning Objectives': '学习目标', 'Interactive Link': '互动链接',
 'Interactive Link Feature': '互动链接专栏', 'Everyday Connection': '生活联系', 'Career Connection': '职业联系',
 'Homeostatic Imbalances': '稳态失衡', 'Disorders of the...': '……的失调', 'Aging and the...': '衰老与……',
 'Key Terms': '关键术语', 'Chapter Review': '本章小结', 'Interactive Link Questions': '互动链接题',
 'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思考题', 'Introduction': '引言',
}

HEADINGS = {
 'Urethra': '尿道', 'Female Urethra': '女性尿道', 'Male Urethra': '男性尿道',
 'Bladder': '膀胱', 'Micturition Reflex': '排尿反射', 'Ureters': '输尿管',
 'External Anatomy': '外部解剖', 'Internal Anatomy': '内部解剖', 'Renal Hilum': '肾门',
 'Nephrons and Vessels': '肾单位与血管', 'Cortex': '皮质',
 'Nephrons: The Functional Unit': '肾单位：功能单位', 'Renal Corpuscle': '肾小体',
 'Proximal Convoluted Tubule (PCT)': '近曲小管（PCT）', 'Loop of Henle': '亨勒袢（髓袢）',
 'Distal Convoluted Tubule (DCT)': '远曲小管（DCT）', 'Collecting Ducts': '集合管',
 'Glomerular Filtration Rate (GFR)': '肾小球滤过率（GFR）', 'Net Filtration Pressure (NFP)': '净滤过压（NFP）',
 'Mechanisms of Recovery': '回收机制', 'Reabsorption and Secretion in the PCT': '近曲小管中的重吸收与分泌',
 'Reabsorption and Secretion in the Loop of Henle': '髓袢中的重吸收与分泌',
 'Descending Loop': '降支', 'Ascending Loop': '升支', 'Countercurrent Multiplier System': '逆流倍增系统',
 'Reabsorption and Secretion in the Distal Convoluted Tubule': '远曲小管中的重吸收与分泌',
 'Collecting Ducts and Recovery of Water': '集合管与水的回收',
 'Sympathetic Nerves': '交感神经', 'Autoregulation': '自身调节',
 'Arteriole Myogenic Mechanism': '微动脉肌源性机制', 'Tubuloglomerular Feedback': '管球反馈',
 'Renin–Angiotensin–Aldosterone': '肾素-血管紧张素-醛固酮',
 'Antidiuretic Hormone (ADH)': '抗利尿激素（ADH）', 'Endothelin': '内皮素',
 'Natriuretic Hormones': '钠尿激素', 'Parathyroid Hormone': '甲状旁腺激素',
 'Volume-sensing Mechanisms': '容量感受机制', 'Diuretics and Fluid Volume': '利尿剂与体液容量',
 'Regulation of Extracellular Na +': '细胞外 Na⁺ 的调节', 'Regulation of Extracellular K +': '细胞外 K⁺ 的调节',
 'Regulation of Cl –': 'Cl⁻ 的调节', 'Regulation of Ca ++ and Phosphate': 'Ca²⁺ 与磷酸盐的调节',
 'Regulation of H + , Bicarbonate, and pH': 'H⁺、碳酸氢盐与 pH 的调节',
 'Regulation of Nitrogen Wastes': '含氮废物的调节', 'Elimination of Drugs and Hormones': '药物与激素的清除',
 'Vitamin D Synthesis': '维生素 D 的合成', 'Erythropoiesis': '红细胞生成',
 'Blood Pressure Regulation': '血压调节', 'Regulation of Osmolarity': '渗透压调节',
 'Recovery of Electrolytes': '电解质的回收', 'pH Regulation': 'pH 调节',
 'Stem Cells and Repair of Kidney Damage': '干细胞与肾损伤的修复',
 'Body Water Content': '体内水分含量', 'Fluid Compartments': '体液区室',
 'Intracellular Fluid': '细胞内液', 'Extracellular Fluid': '细胞外液',
 'Composition of Body Fluids': '体液的组成', 'Fluid Movement between Compartments': '区室间液体的移动',
 'Solute Movement between Compartments': '区室间溶质的移动', 'Fluid Balance: Edema': '液体平衡：水肿',
 'Regulation of Water Intake': '水摄入的调节', 'Regulation of Water Output': '水排出的调节',
 'Role of ADH': '抗利尿激素的作用', 'Roles of Electrolytes': '电解质的作用',
 'Sodium': '钠', 'Potassium': '钾', 'Chloride': '氯', 'Bicarbonate': '碳酸氢盐',
 'Calcium': '钙', 'Phosphate': '磷酸盐', 'Regulation of Sodium and Potassium': '钠与钾的调节',
 'Aldosterone': '醛固酮', 'Angiotensin II': '血管紧张素 II',
 'Regulation of Calcium and Phosphate': '钙与磷酸盐的调节',
 'Buffer Systems in the Body': '体内的缓冲系统',
 'Protein Buffers in Blood Plasma and Cells': '血浆与细胞中的蛋白质缓冲',
 'Hemoglobin as a Buffer': '血红蛋白作为缓冲物质', 'Phosphate Buffer': '磷酸盐缓冲',
 'Bicarbonate-Carbonic Acid Buffer': '碳酸氢盐-碳酸缓冲',
 'Respiratory Regulation of Acid-Base Balance': '酸碱平衡的呼吸调节',
 'Renal Regulation of Acid-Base Balance': '酸碱平衡的肾调节',
 'Acid-Base Balance: Ketoacidosis': '酸碱平衡：酮症酸中毒',
 'Metabolic Acidosis: Primary Bicarbonate Deficiency': '代谢性酸中毒：原发性碳酸氢盐缺乏',
 'Metabolic Alkalosis: Primary Bicarbonate Excess': '代谢性碱中毒：原发性碳酸氢盐过多',
 'Respiratory Acidosis: Primary Carbonic Acid/CO 2 Excess': '呼吸性酸中毒：原发性碳酸/CO₂ 过多',
 'Respiratory Alkalosis: Primary Carbonic Acid/CO 2 Deficiency': '呼吸性碱中毒：原发性碳酸/CO₂ 缺乏',
 'Compensation Mechanisms': '代偿机制', 'Respiratory Compensation': '呼吸性代偿',
 'Metabolic Compensation': '代谢性代偿', 'Diagnosing Acidosis and Alkalosis': '酸中毒与碱中毒的诊断',
 'Scrotum': '阴囊', 'Testes': '睾丸', 'Sertoli Cells': '支持细胞', 'Germ Cells': '生殖细胞',
 'Spermatogenesis': '精子发生', 'Structure of Formed Sperm': '成形精子的结构',
 'Sperm Transport': '精子的运输', 'Role of the Epididymis': '附睾的作用', 'Duct System': '管道系统',
 'Seminal Vesicles': '精囊腺', 'Prostate Gland': '前列腺', 'Bulbourethral Glands': '尿道球腺',
 'The Penis': '阴茎', 'Male Reproductive System': '男性生殖系统',
 'Testosterone': '睾酮', 'Functions of Testosterone': '睾酮的功能',
 'Control of Testosterone': '睾酮的调控',
 'External Female Genitals': '女性外生殖器', 'Vagina': '阴道', 'Ovaries': '卵巢',
 'The Ovarian Cycle': '卵巢周期', 'Oogenesis': '卵子发生',
 'Mapping Human History with Mitochondrial DNA': '用线粒体 DNA 绘制人类历史',
 'Folliculogenesis': '卵泡发生', 'Hormonal Control of the Ovarian Cycle': '卵巢周期的激素调控',
 'The Uterine Tubes': '输卵管', 'The Uterus and Cervix': '子宫与子宫颈',
 'The Menstrual Cycle': '月经周期', 'Menses Phase': '月经期', 'Proliferative Phase': '增殖期',
 'Secretory Phase': '分泌期', 'Female Reproductive System': '女性生殖系统',
 'The Breasts': '乳房', 'Hormonal Birth Control': '激素避孕',
 'Development of the Sexual Organs in the Embryo and Fetus': '胚胎与胎儿性器官的发育',
 'Further Sexual Development Occurs at Puberty': '青春期进一步的性发育', 'Signs of Puberty': '青春期征象',
 'Transit of Sperm': '精子的运行', 'Contact Between Sperm and Oocyte': '精子与卵母细胞的接触',
 'The Zygote': '受精卵', 'In Vitro Fertilization': '体外受精',
 'Pre-implantation Embryonic Development': '植入前胚胎发育', 'Implantation': '植入',
 'Development of the Embryo': '胚胎的发育', 'Embryonic Membranes': '胎膜',
 'Embryogenesis': '胚胎发生', 'Development of the Placenta': '胎盘的发育', 'Organogenesis': '器官发生',
}
HEADINGS.update(LABELS)

FIG_TITLES = {
 'Urine Transport Structures': '尿液输送结构', 'Female Urethra': '女性尿道',
 'Male Urethra': '男性尿道', 'Urinary Bladder': '膀胱', 'Micturition Reflex': '排尿反射',
 'Ureters': '输尿管', 'Kidney': '肾', 'Coronal Section of the Kidney': '肾的冠状切面',
 'Nephron': '肾单位', 'Glomerular Filtration': '肾小球滤过',
 'Podocytes': '足细胞', 'Renal Blood Flow': '肾血流量', 'Renal Plasma Flow and GFR': '肾血浆流量与肾小球滤过率',
 'PCT Reabsorption': '近曲小管重吸收', 'Loop of Henle': '亨勒袢（髓袢）',
 'Countercurrent Multiplier': '逆流倍增', 'Distal Convoluted Tubule': '远曲小管',
 'Collecting Duct': '集合管', 'Autoregulation of Renal Blood Flow': '肾血流量的自身调节',
 'Tubuloglomerular Feedback': '管球反馈', 'Renin-Angiotensin-Aldosterone System': '肾素-血管紧张素-醛固酮系统',
 'Antidiuretic Hormone': '抗利尿激素', 'Fluid Compartments': '体液区室',
 'Body Fluid Composition': '体液的组成', 'Water Balance': '水平衡',
 'Electrolyte Balance': '电解质平衡', 'Acid-Base Buffer Systems': '酸碱缓冲系统',
 'pH Scale': 'pH 标度', 'Respiratory Regulation': '呼吸调节', 'Renal Regulation': '肾调节',
 'Acidosis and Alkalosis': '酸中毒与碱中毒', 'Male Reproductive System': '男性生殖系统',
 'Spermatogenesis': '精子发生', 'Sperm': '精子', 'Testosterone': '睾酮',
 'Female Reproductive System': '女性生殖系统', 'Ovarian Cycle': '卵巢周期',
 'Menstrual Cycle': '月经周期', 'Oogenesis': '卵子发生', 'The Breasts': '乳房',
 'Sexual Development': '性发育', 'Fertilization': '受精', 'Embryonic Development': '胚胎发育',
 'Implantation': '植入', 'Embryonic Membranes': '胎膜', 'Placenta': '胎盘', 'Organogenesis': '器官发生',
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

def fig_localize(en, title_zh=None, caption_zh=None, alt_zh=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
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

from d36_051_terms import TERM_ZH, LINK_ZH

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
