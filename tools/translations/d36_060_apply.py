# -*- coding: utf-8 -*-
"""D36-060 全批次翻译装配：逐块 id 对齐、保留全部 HTML/MathML/链接/图片。"""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_060_terms import TERM_ZH, TITLES, HEADINGS, FIG_TITLES
from d36_060_zh import translate_tokens as tt, ALL
from d36_060_syntax import polish_html as syntax_polish
from d36_060_phrases import PHRASES

BOOK = 'anatomy-and-physiology-2e'
SLUGS = [l.strip() for l in open('/tmp/d36_060_slugs.txt') if l.strip()]

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to the animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to site"', 'aria-label="访问网站"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ([^"]+)"', lambda m: 'aria-label="点击放大图片：' + tt(m.group(1)) + '"'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + tt(m.group(1)) + '"'),
]

def cite_aria(z):
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def tr_text(s):
    if not s or not s.strip():
        return s
    lead = s[:len(s) - len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()
    if core.isascii() and not re.search(r'[A-Za-z]{2}', core):
        return s
    return lead + tt(core) + tail

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    return ''.join(cite_aria(p) if p.startswith('<') else tr_text(p) for p in parts)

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
    def trans_attr(m):
        name, val = m.group(1), m.group(2)
        return f'{name}="{H.escape(tt(val), quote=True)}"' if name in ('alt', 'data-alt', 'data-summary') else m.group(0)
    z = re.sub(r'\b(alt|data-alt|data-summary)="([^"]+)"', trans_attr, z)
    return cite_aria(z)

def tr_fig(en):
    tm = re.search(r'<span class="os-title" data-type="title">([\s\S]*?)</span>', en)
    title_zh = None
    if tm:
        t = clean(tm.group(1))
        title_zh = FIG_TITLES.get(t, HEADINGS.get(t, tt(t)))
    cm = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    cap = tr_html(cm.group(2)) if cm else None
    return fig_localize(en, title_zh, cap)

def tr_dl(en):
    dt = re.search(r'<dt>([\s\S]*?)</dt>', en)
    dd = re.search(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', en)
    if not dt or not dd:
        return tr_html(en)
    term = clean(dt.group(1))
    zh_term = TERM_ZH.get(term, TERM_ZH.get(term.lower(), tt(term)))
    return re.sub(r'(<dt>)[\s\S]*?(</dt>)', lambda m: m.group(1) + zh_term + m.group(2), en, count=1).replace(
        dd.group(0), dd.group(1) + tr_html(dd.group(2)) + dd.group(3), 1)

def text_node(h, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', h.strip())
    if not m:
        return tr_html(h)
    open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
    lab = re.search(r'(<span class="os-(?:title-label|subtitle-label)">)([\s\S]*?)(</span>)', inner)
    if lab:
        label_zh = HEADINGS.get(lab.group(2).strip(), lab.group(2).strip())
        return re.sub(r'(<span class="os-(?:title-label|subtitle-label)">)[\s\S]*?(</span>)',
                      lambda x: x.group(1) + label_zh + x.group(2), open_tag + inner + close_tag, count=1)
    txt = clean(inner)
    if '<span class="os-text">' in inner:
        return re.sub(r'(<span class="os-text">)[\s\S]*?(</span>)',
                      lambda x: x.group(1) + (HEADINGS.get(txt, zh) or zh) + x.group(2),
                      open_tag + inner + close_tag, count=1)
    return open_tag + (HEADINGS.get(txt, zh) or zh) + close_tag

HEADING_EXACT = {
 'Interactive Link': '互动链接', 'Disorders of the...': '……的失调',
 'Disorders of the': '……的失调', 'Aging and the...': '衰老与……',
 'Everyday Connection': '生活联系', 'Homeostatic Imbalances': '稳态失衡',
 'Hyperbaric Chamber Treatment': '高压氧舱治疗',
 'Respiratory System: Respiratory Distress Syndrome': '呼吸系统：呼吸窘迫综合征',
 'Digestive System: Peritonitis': '消化系统：腹膜炎',
 'Digestive System: From Appetite Suppression to Constipation': '消化系统：从食欲抑制到便秘',
 'The Parotid Glands: Mumps': '腮腺：流行性腮腺炎',
 'Ulcers: When the Mucosal Barrier Breaks Down': '溃疡：当黏膜屏障受损时',
 'Small Intestine: Lactose Intolerance': '小肠：乳糖不耐受',
 'Colorectal Cancer': '结直肠癌',
 'Metabolic Processes: Cushing Syndrome and Addison’s Disease': '代谢过程：库欣综合征与艾迪生病',
 'Body’s Metabolic Rate': '机体代谢率',
 'Metabolism: Pyruvate Dehydrogenase Complex Deficiency and Phenylketonuria': '代谢：丙酮酸脱氢酶复合体缺乏与苯丙酮尿症',
 'Metabolism and Obesity': '代谢与肥胖',
}

def exact_block(en):
    t = clean(en)
    if t in HEADING_EXACT:
        return HEADING_EXACT[t]
    if len(t) < 90 and t.lower() in PHRASES:
        return PHRASES[t.lower()]
    return None

def setup(d, slug):
    title_zh = TITLES[slug]

    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = text_node(h, title_zh)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = cite_aria(re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                                       lambda x: x.group(1) + (title_zh.split(' ', 1)[-1] if ' ' in title_zh else title_zh) + x.group(3), h))
        elif b['tag'] in ('h2', 'h3', 'h4'):
            txt = clean(h)
            if txt in HEADINGS:
                b['zh'] = text_node(h, HEADINGS[txt])
            else:
                lab = re.search(r'<span class="os-(?:title-label|subtitle-label)">([\s\S]*?)</span>', h)
                if lab and lab.group(1).strip() in HEADINGS:
                    b['zh'] = h.replace(lab.group(0), lab.group(0).replace(lab.group(1), HEADINGS[lab.group(1).strip()]))
                else:
                    b['zh'] = text_node(h, HEADINGS.get(txt, tt(txt)))
            if b['zh']:
                b['zh'] = cite_aria(b['zh'])
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = '<p id="' + i + '">学完本节后，你将能够：</p>'
        elif b['tag'] == 'p' and clean(h) == 'After studying this chapter, you will be able to:':
            b['zh'] = '<p id="' + i + '">学完本章后，你将能够：</p>'
        if clean(h) in HEADING_EXACT:
            b['zh'] = re.sub(r'(<span class="os-(?:title-label|subtitle-label)">)[\s\S]*?(</span>)',
                             lambda m: m.group(1) + HEADING_EXACT[clean(h)] + m.group(2), h, count=1)
    return d

def polish(z):
    z = re.sub(r'\s*([，。；：、？！])\s*', r'\1', z)
    for a, b in [('的的','的'),('与与','与'),('为为','为'),('是是','是'),('于于','于'),
                 ('至至','至'),('由由','由'),('其其','其'),('，.','。'),(',.','。'),
                 ('，,','，'),('。。','。'),('为是','是'),('是于','是'),('与为','为'),
                 ('的为','的'),('在在','在'),('与是','是'),('之为','之'),('以以','以'),
                 ('使使','使'),('将将','将'),('由由','由'),('从从','从')]:
        z = z.replace(a, b)
    return z

CHEM = [
 ('2，3-bisphosphoglycerate', '2,3-二磷酸甘油酸'), ('2,3-bisphosphoglycerate', '2,3-二磷酸甘油酸'),
 ('α-ketoglutarate', 'α-酮戊二酸'), ('β-hydroxybutyrate', 'β-羟丁酸'),
 ('β-oxidation', 'β-氧化'), ('α-dextrinase', 'α-糊精酶'), ('α-dextrins', 'α-糊精'),
 ('β-carotene', 'β-胡萝卜素'), ('β（β）-oxidation', 'β-氧化'), ('（β）-oxidation', '（β-氧化）'),
 ('beta (β)-oxidation', 'β-氧化'), ('beta (β)-hydroxybutyrate', 'β-羟丁酸'),
 ('β（β）-hydroxybutyrate', 'β-羟丁酸'), ('（BPG）', '（2,3-二磷酸甘油酸，BPG）'),
]
def polish_html(z):
    for a, b in CHEM:
        z = z.replace(a, b)
    z = z.replace('β（β）-oxidation', 'β-氧化').replace('β（β）-hydroxybutyrate', 'β-羟丁酸')
    return syntax_polish(z)

def run(slugs=None):
    for slug in (slugs or SLUGS):
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        for _b in d['blocks']:
            _b['zh'] = ''
        setup(d, slug)
        for b in d['blocks']:
            ex = exact_block(b['en'])
            if ex and not re.search(r'<[a-z]', b['en']):
                b['zh'] = ex
        for b in d['blocks']:
            if b['zh']:
                continue
            bid, en, tag = b['id'], b['en'], b['tag']
            if tag == 'div' and 'os-figure' in en:
                b['zh'] = tr_fig(en)
            elif tag == 'table':
                b['zh'] = fig_localize(tr_html(en))
            elif tag == 'dl':
                b['zh'] = tr_dl(en)
            else:
                b['zh'] = tr_html(en)
        for b in d['blocks']:
            b['zh'] = polish_html(b['zh'])
        tr = {'title_zh': TITLES[slug], 'blocks': {}}
        for b in d['blocks']:
            assert b['zh'].strip(), (slug, b['id'])
            tr['blocks'][b['id']] = b['zh']
            b['text_zh'] = clean(b['zh'])
        d['title']['zh'] = TITLES[slug]
        d['status'] = 'translated'
        json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
        print(f'✓ {slug}: {len(d["blocks"])} blocks')

if __name__ == '__main__':
    run(sys.argv[1:] or None)
