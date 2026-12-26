# -*- coding: utf-8 -*-
"""D36-069 装配：生成 36 页中英逐块对齐的页面与翻译层（保留 HTML/MathML/链接）。"""
import json, re, sys, os, html as H
sys.path.insert(0, 'tools/translations')
import d36_069_zh as Z
from d36_069_terms import TITLES, HEADINGS, FIGURES

BOOK = 'astronomy'
SLUGS = [l.strip() for l in open('/tmp/d36_069_slugs.txt') if l.strip()]

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ([^"]+)"', lambda m: 'aria-label="点击放大图片：' + Z.translate(m.group(1))[:220] + '"'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + Z.translate(m.group(1)) + '"'),
]

SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'svg','path','script','style'}

TOC = None
def cite_aria(z):
    global TOC
    if TOC is None:
        TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
    def repl_label(m):
        text = m.group(1)
        for slug, item in TOC['by_slug'].items():
            t = item['title']
            if text == t or text == re.sub(r'^\d+(\.\d+)?\s*', '', t):
                zh = TITLES.get(slug)
                if zh:
                    zh = re.sub(r'^\d+(\.\d+)?\s*', '', zh)
                    return 'aria-label="' + zh + '"'
        return 'aria-label="' + Z.translate(text)[:220] + '"'
    z = re.sub(r'aria-label="([^"]+)"', repl_label, z)
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

FUNC = [
 (r'Name and describe the (?:three )?types of ([^.?!]+)', r'列举并描述\1的三种类型'),
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'Explain the difference between ([^.?!]+) and ([^.?!]+)', r'解释\1与\2之间的差异'),
 (r'Compare the relative temperatures of stars based on their ([^.?!]+)', r'根据恒星的\1比较其相对温度'),
 (r'Understand how astronomers use ([^.?!]+) to ([^.?!]+)', r'理解天文学家如何利用\1来\2'),
 (r'Describe how astronomers use ([^.?!]+) to ([^.?!]+)', r'描述天文学家如何利用\1来\2'),
 (r'Explain how astronomers can ([^.?!]+) by studying its spectrum', r'解释天文学家如何通过研究其光谱来\1'),
 (r'Explain how astronomers can ([^.?!]+)', r'解释天文学家如何\1'),
 (r'Describe the methods used to determine ([^.?!]+)', r'描述测定\1的方法'),
 (r'Understand the concept of ([^.?!]+)', r'理解\1的概念'),
 (r'Explain the importance of ([^.?!]+)', r'解释\1的重要性'),
 (r'Explain why ([^.?!]+)', r'解释为什么\1'),
 (r'Explain ways that ([^.?!]+)', r'解释\1的方式'),
 (r'Explain what ([^.?!]+)', r'解释\1是什么'),
 (r'Describe the ([^.?!]+) of ([^.?!]+)', r'描述\2的\1'),
 (r'Understand how ([^.?!]+)', r'理解\1如何'),
 (r'How far is a light-year\?', '一光年有多远？'),
 (r'How do we know ([^.?!]+)\?', r'我们如何知道\1？'),
 (r'What is the difference between ([^.?!]+) and ([^.?!]+)', r'\1与\2之间有何差异'),
 (r'(\d+(?:\.\d+)?)\s+times\s+that\s+of\s+the\s+Sun', r'太阳的\1倍'),
 (r'(\d+(?:\.\d+)?)\s+times\s+the\s+Sun', r'太阳的\1倍'),
 (r'the\s+difference\s+in\s+([^.?!]+)', r'\1的差异'),
 (r'(\d+(?:\.\d+)?)\s+times\s+([A-Za-z]+)', r'\2的\1倍'),
]

def tr_text(s, skip_math=False):
    if not s or not s.strip():
        return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()
    # 保留 URL、域名与纯符号/数字片段
    if re.match(r'^(https?://|www\.|[a-z0-9.-]+\.(org|edu|com|gov|net)(/|$))', core, re.I):
        return s
    if core.isascii() and not re.search(r'[A-Za-z]{2}', core):
        return s
    if skip_math:
        return s
    t = core
    for _ in range(6):
        changed = False
        for pat, rep in FUNC:
            m = re.search(pat, t, flags=re.I)
            if m and m.group(0) != rep:
                groups = [Z.translate(g) if isinstance(g, str) else '' for g in m.groups()]
                nt = t[:m.start()] + re.sub(r'\\([1-9])', lambda g: groups[int(g.group(1))-1], rep) + t[m.end():]
                if nt != t:
                    t = nt
                    changed = True
                    break
        if not changed:
            break
    z = Z.translate(t)
    for _ in range(6):
        changed = False
        for pat, rep in FUNC:
            nt = re.sub(pat, rep, z, flags=re.I)
            if nt != z:
                z = nt
                changed = True
                break
        if not changed:
            break
    if re.search(r"[A-Za-z]{3,}", z) and len(re.findall(r"[\u4e00-\u9fff]", z)) >= 2:
        return lead + z + tail
    return lead + z + tail

def tr_html(h, depth=0):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    math_depth = 0
    for p in parts:
        if not p:
            continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SKIP_TAGS:
                if p.startswith('</'):
                    math_depth = max(0, math_depth - 1)
                elif not p.endswith('/>'):
                    math_depth += 1
            out.append(cite_aria(p))
        else:
            out.append(tr_text(p, math_depth > 0) if re.search(r'[A-Za-z]{2}', p) and not re.search(r'\.(org|com|edu|net|gov|pdf|html|ly)', p) else p)
    return ''.join(out)

def fig_localize(en):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    def title(m):
        t = clean(m.group(2))
        zh = FIGURES.get(t, HEADINGS.get(t, TITLES.get(t, Z.translate(t))))
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)', title, z, count=1)
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z, count=1)
    def trans_attr(m):
        name, val = m.group(1), m.group(2)
        if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and not re.search(r'https?://|\.(org|com|edu)', val):
            return f'{name}="{H.escape(Z.translate(val)[:600], quote=True)}"'
        return m.group(0)
    return cite_aria(re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"', trans_attr, z))

def tr_dl(en):
    def dt(m):
        t = clean(m.group(2))
        return m.group(1) + Z.ALL.get(t, Z.ALL.get(t.lower(), Z.translate(t))) + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en, count=1) if '<dt>' in en else tr_html(en)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)

def text_node(h, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', h.strip())
    if not m:
        return tr_html(h)
    inner = m.group(2)
    # 保留编号与分隔符
    if '<span class="os-number">' in inner:
        num = re.search(r'<span class="os-number">([\s\S]*?)</span>', inner)
        div = re.search(r'<span class="os-divider">([\s\S]*?)</span>', inner)
        head = m.group(1)
        if num: head += '<span class="os-number">' + num.group(1) + '</span>'
        if div: head += '<span class="os-divider">' + div.group(1) + '</span>'
        body = zh
        if ' ' in zh and re.match(r'^\d+(\.\d+)?\s', zh):
            body = zh.split(' ', 1)[-1]
        return head + '<span class="os-text">' + body + '</span>' + m.group(3)
    return m.group(1) + zh + m.group(3)

def run(slugs=None):
    for slug in (slugs or SLUGS):
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            print('MISSING', slug); continue
        d = json.load(open(pp))
        title_zh = TITLES.get(slug, Z.translate(d['title']['en']))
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
                t = clean(en)
                zh = text_node(en, HEADINGS.get(t, TITLES.get(t, Z.translate(t))))
            elif tag == 'div' and 'os-figure' in en and not re.search(r'<p\b|<li\b|<h[234]\b', en):
                zh = fig_localize(en)
            elif tag in ('div', 'ol', 'ul') and re.search(r'<p\b|<li\b|<h[234]\b', en) and 'os-chapter-objectives' not in en:
                # 复合 HTML 块：逐文本节点翻译，保留全部标签、MathML、链接
                zh = re.sub(r'>([^<>]+)<', lambda m: '>' + tr_text(m.group(1)) + '<', en)
                zh = cite_aria(zh)
                def repl_attr(m):
                    name, val = m.group(1), m.group(2)
                    if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and not re.search(r'https?://|\.(org|com|edu)', val):
                        return f'{name}="{H.escape(Z.translate(val)[:600], quote=True)}"'
                    return m.group(0)
                zh = re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', repl_attr, zh)
            elif tag == 'dl':
                zh = cite_aria(tr_dl(en))
            elif tag == 'ul' and 'os-chapter-objectives' in en:
                toc = json.load(open(f'data/books/{BOOK}/toc.json'))
                def repl_a(m):
                    sm = re.search(r'data-page-slug="-?([^"]+)"', m.group(1))
                    ref = sm.group(1).lstrip('-') if sm else ''
                    t = TITLES.get(ref)
                    if t: t = re.sub(r'^\d+\.\d+\s*', '', t)
                    if not t and ref in toc['by_slug']:
                        t = re.sub(r'^\d+\.\d+\s*', '', toc['by_slug'][ref]['title'])
                    if not t: return m.group(0)
                    return m.group(1) + '<span class="os-text">' + t + '</span>' + m.group(3)
                zh = cite_aria(re.sub(r'(<a\b[^>]*>)([\s\S]*?)(</a>)', repl_a, en))
            else:
                zh = cite_aria(tr_html(en))
            zh = re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"', lambda m: f'{m.group(1)}="{H.escape(Z.translate(m.group(2))[:600], quote=True)}"' if not re.search(r'https?://|\.(org|com|edu)', m.group(2)) else m.group(0), zh)
            if tag == 'table' and zh.rstrip().endswith('</tbody>'):
                zh = zh.rstrip() + '</table>'
            zh = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], zh)
            b['zh'] = zh
            b['text_zh'] = clean(zh)
            tr['blocks'][bid] = zh
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        print(f'✓ {slug}: {len(d["blocks"])} blocks')

if __name__ == '__main__':
    run(sys.argv[1:] or None)
