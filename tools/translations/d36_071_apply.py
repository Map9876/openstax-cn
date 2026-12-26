# -*- coding: utf-8 -*-
"""D36-071 装配：生成 36 页中英逐块对齐的页面与翻译层（保留 HTML/MathML/链接）。"""
import json, re, sys, os, html as H
sys.path.insert(0, 'tools/translations')
import d36_071_zh as Z
from d36_071_terms import TITLES, HEADINGS, FIGURES, TERM_ZH, PHRASES

BOOK = 'astronomy'
SLUGS = [l.strip() for l in open('/tmp/slugs.txt') if l.strip()]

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
URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)

TOC = None
def cite_aria(z):
    global TOC
    if TOC is None: TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
    def repl_label(m):
        text = m.group(1)
        for slug, item in TOC['by_slug'].items():
            t = item['title']
            if text == t or text == re.sub(r'^\d+(\.\d+)?\s*', '', t):
                zh = TITLES.get(slug)
                if zh: return 'aria-label="' + re.sub(r'^\d+(\.\d+)?\s*', '', zh) + '"'
        return 'aria-label="' + Z.translate(text)[:220] + '"'
    z = re.sub(r'aria-label="([^"]+)"', repl_label, z)
    for pat, rep in ARIA: z = re.sub(pat, rep, z)
    return z

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def tr_text(s, skip_math=False):
    if not s or not s.strip(): return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()
    if URL_RE.search(core): return s
    if core.isascii() and not re.search(r'[A-Za-z]{2}', core): return s
    if skip_math: return s
    return lead + Z.translate(core) + tail

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    math_depth = 0
    for p in parts:
        if not p: continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SKIP_TAGS:
                if p.startswith('</'): math_depth = max(0, math_depth - 1)
                elif not p.endswith('/>'): math_depth += 1
            out.append(cite_aria(p))
        else:
            out.append(tr_text(p, math_depth > 0) if re.search(r'[A-Za-z]{2}', p) and not URL_RE.search(p) else p)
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
        if name in ('alt', 'data-alt', 'data-summary') and not URL_RE.search(val):
            return f'{name}="{H.escape(Z.translate(val)[:600], quote=True)}"'
        return m.group(0)
    return cite_aria(re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"', trans_attr, z))

def tr_dl(en):
    def dt(m):
        t = clean(m.group(2))
        return m.group(1) + TERM_ZH.get(t, Z.ALL.get(t, Z.ALL.get(t.lower(), Z.translate(t)))) + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en, count=1) if '<dt>' in en else tr_html(en)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)

def text_node(h, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', h.strip())
    if not m: return tr_html(h)
    inner = m.group(2)
    if '<span class="os-number">' in inner:
        num = re.search(r'<span class="os-number">([\s\S]*?)</span>', inner)
        div = re.search(r'<span class="os-divider">([\s\S]*?)</span>', inner)
        head = m.group(1)
        if num: head += '<span class="os-number">' + num.group(1) + '</span>'
        if div: head += '<span class="os-divider">' + div.group(1) + '</span>'
        body = zh
        if ' ' in zh and re.match(r'^\d+(\.\d+)?\s', zh): body = zh.split(' ', 1)[-1]
        return head + '<span class="os-text">' + body + '</span>' + m.group(3)
    return m.group(1) + zh + m.group(3)

def run(slugs=None):
    global TOC
    TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
    for slug in (slugs or SLUGS):
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp): print('MISSING', slug); continue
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
                zh = re.sub(r'>([^<>]+)<', lambda m: '>' + tr_text(m.group(1)) + '<', en)
                zh = cite_aria(zh)
                def repl_attr(m):
                    name, val = m.group(1), m.group(2)
                    if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and not URL_RE.search(val):
                        return f'{name}="{H.escape(Z.translate(val)[:600], quote=True)}"'
                    return m.group(0)
                zh = re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', repl_attr, zh)
            elif tag == 'dl':
                zh = cite_aria(tr_dl(en))
            elif tag == 'ul' and 'os-chapter-objectives' in en:
                def repl_a(m):
                    sm = re.search(r'data-page-slug="-?([^"]+)"', m.group(1))
                    ref = sm.group(1).lstrip('-') if sm else ''
                    t = TITLES.get(ref)
                    if t: t = re.sub(r'^\d+\.\d+\s*', '', t)
                    if not t and ref in TOC['by_slug']:
                        t = re.sub(r'^\d+\.\d+\s*', '', TOC['by_slug'][ref]['title'])
                    if not t: return m.group(0)
                    return m.group(1) + '<span class="os-text">' + t + '</span>' + m.group(3)
                zh = cite_aria(re.sub(r'(<a\b[^>]*>)([\s\S]*?)(</a>)', repl_a, en))
            else:
                zh = cite_aria(tr_html(en))
            zh = re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"',
                        lambda m: f'{m.group(1)}="{H.escape(Z.translate(m.group(2))[:600], quote=True)}"' if not URL_RE.search(m.group(2)) else m.group(0), zh)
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
