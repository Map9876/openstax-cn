# -*- coding: utf-8 -*-
"""D36-062 装配：生成 36 页中英逐块对齐的页面与翻译层。"""
import json, re, sys, os
sys.path.insert(0, 'tools/translations')
import d36_062_zh as Z

BOOK = 'anatomy-and-physiology-2e'
SLUGS = """28-3-fetal-development 28-4-changes-during-pregnancy-labor-and-birth 28-5-adjustments-of-the-infant-at-birth-and-postnatal-stages 28-6-lactation 28-7-patterns-of-inheritance 28-key-terms 28-chapter-review 28-interactive-link-questions 28-review-questions 28-critical-thinking-questions references index preface 1-introduction 1-1-overview-of-anatomy-and-physiology 1-2-structural-organization-of-the-human-body 1-3-functions-of-human-life 1-4-requirements-for-human-life 1-5-homeostasis 1-6-anatomical-terminology 1-7-medical-imaging 1-key-terms 1-chapter-review 1-interactive-link-questions 1-review-questions 1-critical-thinking-questions 2-introduction 2-1-elements-and-atoms-the-building-blocks-of-matter 2-2-chemical-bonds 2-3-chemical-reactions 2-4-inorganic-compounds-essential-to-human-functioning 2-5-organic-compounds-essential-to-human-functioning 2-key-terms 2-chapter-review 2-interactive-link-questions 2-review-questions""".split()

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to the animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ([^"]+)"', lambda m: 'aria-label="点击放大图片：' + Z.translate(m.group(1)) + '"'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + Z.translate(m.group(1)) + '"'),
]

def cite_aria(z):
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def tr_text(s):
    if not s or not s.strip():
        return s
    lead = s[:len(s) - len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    return lead + Z.translate(s.strip()) + tail

def tr_html(h):
    return ''.join(cite_aria(p) if p.startswith('<') else tr_text(p) for p in re.split(r'(<[^>]+>)', h))

def tr_fig(en):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    def title(m):
        t = Z.clean(m.group(2))
        return m.group(1) + Z.HEADINGS.get(t, Z.TITLES.get(t, Z.translate(t))) + m.group(3)
    z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)', title, z, count=1)
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + tr_text(m.group(2)) + m.group(3), z, count=1)
    def trans_attr(m):
        name, val = m.group(1), m.group(2)
        return f'{name}="{Z.translate(val).replace(chr(34), "&quot;")}"' if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and 'http' not in val else m.group(0)
    return re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', trans_attr, z)

def tr_dl(en):
    def dt(m):
        t = Z.clean(m.group(2))
        return m.group(1) + Z.ALL.get(t.lower(), Z.translate(t)) + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en, count=1)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + tr_text(m.group(2)) + m.group(3), z, count=1)

def text_node(h, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', h.strip())
    return m.group(1) + zh + m.group(3) if m else h

def run(slugs=None):
    for slug in (slugs or SLUGS):
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            print('MISSING', slug)
            continue
        d = json.load(open(pp))
        title_zh = Z.TITLES.get(slug, Z.translate(d['title']['en']))
        d['title']['zh'] = title_zh
        tr = {'title_zh': title_zh, 'blocks': {}}
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
            if bid.startswith('title-'):
                zh = text_node(en, title_zh)
            elif bid.startswith('page_') and bid.endswith('_titlecreatedbycookbook'):
                zh = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                            lambda x: x.group(1) + (title_zh.split(' ', 1)[-1] if ' ' in title_zh else title_zh) + x.group(3), en)
                zh = cite_aria(zh)
            elif tag in ('h2', 'h3', 'h4'):
                t = Z.clean(en)
                zh = cite_aria(text_node(en, Z.HEADINGS.get(t, Z.TITLES.get(t, Z.translate(t)))))
            elif tag == 'div' and 'os-figure' in en:
                zh = tr_fig(en)
            elif tag == 'dl':
                zh = cite_aria(tr_dl(en))
            elif tag == 'table':
                zh = cite_aria(tr_html(en))
            else:
                zh = cite_aria(tr_html(en))
            zh = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], zh)
            b['zh'] = zh
            b['text_zh'] = Z.clean(zh)
            tr['blocks'][bid] = zh
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        print(f'✓ {slug}: {len(d["blocks"])} blocks')

if __name__ == '__main__':
    run(sys.argv[1:] or None)
