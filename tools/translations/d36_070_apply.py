# -*- coding: utf-8 -*-
"""D36-070 装配：生成 36 页中英逐块对齐的页面与翻译层（保留 HTML/MathML/链接）。"""
import json, re, sys, os, html as H
sys.path.insert(0, 'tools/translations')
import d36_070_zh as Z
from d36_070_terms import TITLES, HEADINGS, FIGURES, TERM_ZH

BOOK = 'astronomy'
SLUGS = [l.strip() for l in open('/tmp/d36_070_slugs.txt') if l.strip()]

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ([^"]+)"', lambda m: 'aria-label="点击放大图片：' + Z.translate(m.group(1))[:260] + '"'),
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
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'Name and describe the (?:three )?types of ([^.?!]+)', r'列举并描述\1的三种类型'),
 (r'Explain the difference between ([^.?!]+) and ([^.?!]+)', r'解释\1与\2之间的差异'),
 (r'Describe the (?:temperature and )?(?:other )?(?:major )?properties of ([^.?!]+)', r'描述\1的性质'),
 (r'Explain the importance of ([^.?!]+)', r'解释\1的重要性'),
 (r'Understand the concept of ([^.?!]+)', r'理解\1的概念'),
 (r'Describe the methods used to determine ([^.?!]+)', r'描述测定\1的方法'),
 (r'Explain why ([^.?!]+)', r'解释为什么\1'),
 (r'Explain how astronomers can ([^.?!]+)', r'解释天文学家如何\1'),
 (r'Describe how ([^.?!]+)', r'描述\1如何'),
 (r'Compare the ([^.?!]+) of ([^.?!]+)', r'比较\2的\1'),
 (r'Describe the ([^.?!]+) of ([^.?!]+)', r'描述\2的\1'),
 (r'Understand how ([^.?!]+)', r'理解\1如何'),
 (r'How do we know ([^.?!]+)\?', r'我们如何知道\1？'),
 (r'What is the difference between ([^.?!]+) and ([^.?!]+)', r'\1与\2之间有何差异'),
 (r'(\d+(?:\.\d+)?)\s+times\s+that\s+of\s+the\s+Sun', r'太阳的\1倍'),
 (r'(\d+(?:\.\d+)?)\s+times\s+the\s+Sun', r'太阳的\1倍'),
 (r'(\d+(?:\.\d+)?)\s+times\s+([A-Za-z]+)', r'\2的\1倍'),
]

def tr_text(s, skip_math=False):
    if not s or not s.strip(): return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()
    if re.match(r'^(https?://|www\.|[a-z0-9.-]+\.(org|edu|com|gov|net)(/|$))', core, re.I): return s
    if core.isascii() and not re.search(r'[A-Za-z]{2}', core): return s
    if skip_math: return s
    t = core
    for _ in range(6):
        changed = False
        for pat, rep in FUNC:
            m = re.search(pat, t, flags=re.I)
            if m:
                groups = [Z.translate(g) if isinstance(g, str) else '' for g in m.groups()]
                nt = t[:m.start()] + re.sub(r'\\([1-9])', lambda g: groups[int(g.group(1))-1], rep) + t[m.end():]
                if nt != t:
                    t = nt; changed = True; break
        if not changed: break
    z = Z.translate(t)
    for _ in range(6):
        changed = False
        for pat, rep in FUNC:
            nt = re.sub(pat, rep, z, flags=re.I)
            if nt != z: z = nt; changed = True; break
        if not changed: break
    z = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], z)
    return lead + z + tail

def tr_html(h, depth=0):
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
        if name in ('alt', 'data-alt', 'data-summary') and not re.search(r'https?://|\.(org|com|edu)', val):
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

def make_exercises(chapter):
    t = '练习'
    title_en = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Exercises</span></h2>'
    title_zh = '<h2 data-type="document-title"><span class="os-number"></span><span class="os-text">练习</span></h2>'
    blk1_en = '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">Exercises</span></h2>'
    blk1_zh = '<h2 data-type="document-title" data-rex-keep="true">练习</h2>'
    blk2_en = (f'<ul class="os-chapter-objectives"><li class="os-chapter-objective"><a class="os-chapter-objective" '
               f'href="--{chapter}-review-questions" data-page-slug="--{chapter}-review-questions"><span class="os-text">Review Questions</span></a></li>'
               f'<li class="os-chapter-objective"><a class="os-chapter-objective" href="--{chapter}-thought-questions" '
               f'data-page-slug="--{chapter}-thought-questions"><span class="os-text">Thought Questions</span></a></li></ul>')
    blk2_zh = blk2_en.replace('>Review Questions<', '>复习题<').replace('>Thought Questions<', '>思考题<')
    blocks = [
        {'id': f'title-{chapter}-exercises', 'tag': 'h2', 'en': title_en, 'zh': title_zh,
         'text_en': ' Exercises', 'text_zh': t},
        {'id': 'blk-00001', 'tag': 'h2', 'en': blk1_en, 'zh': blk1_zh, 'text_en': 'Exercises', 'text_zh': t},
        {'id': 'blk-00002', 'tag': 'ul', 'en': blk2_en, 'zh': blk2_zh,
         'text_en': 'Review Questions Thought Questions', 'text_zh': '复习题 思考题'},
    ]
    return blocks

TOC = None
def run(slugs=None):
    global TOC
    TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
    for slug in (slugs or SLUGS):
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            if not slug.endswith('-exercises'):
                print('MISSING', slug); continue
            meta = TOC['by_slug'][slug]
            chapter = meta['chapter_title'].split()[0]
            d = {'book': BOOK, 'slug': slug, 'title': {'en': 'Exercises', 'zh': '练习'},
                 'chapter': '', 'chapter_title': meta['chapter_title'], 'unit': None,
                 'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                 'status': 'translated', 'blocks': make_exercises(chapter)}
            tr = {'title_zh': '练习', 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
            print(f'✓ {slug}: {len(d["blocks"])} blocks (exercises stub)')
            continue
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
                    if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and not re.search(r'https?://|\.(org|com|edu)', val):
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
