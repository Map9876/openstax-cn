# -*- coding: utf-8 -*-
"""D36-068 装配：生成 36 页中英逐块对齐的页面与翻译层（保留 HTML/MathML/链接）。"""
import json, re, sys, os, html as H
sys.path.insert(0, 'tools/translations')
import d36_068_zh as Z
from d36_068_terms import TITLES, HEADINGS

BOOK = 'astronomy'
SLUGS = [l.strip() for l in open('/tmp/d36_068_slugs.txt') if l.strip()]

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ([^"]+)"', lambda m: 'aria-label="点击放大图片：' + Z.translate(m.group(1)) + '"'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + Z.translate(m.group(1)) + '"'),
]

SKIP_TAGS = {'math', 'semantics', 'mrow', 'mi', 'mn', 'mo', 'msup', 'msub', 'mfrac',
             'msqrt', 'mroot', 'mtable', 'mtr', 'mtd', 'mfenced', 'mtext', 'annotation',
             'svg', 'path', 'script', 'style'}

TOC = None
def cite_aria(z):
    global TOC
    if TOC is None:
        TOC = json.load(open(f'data/books/{BOOK}/toc.json'))
    def repl_label(m):
        text = m.group(1)
        # 匹配标题（含或不含编号）
        for slug, item in TOC['by_slug'].items():
            t = item['title']
            if text == t or text == re.sub(r'^\d+(\.\d+)?\s*', '', t):
                zh = TITLES.get(slug)
                if zh:
                    zh = re.sub(r'^\d+(\.\d+)?\s*', '', zh)
                    return 'aria-label="' + zh + '"'
        return 'aria-label="' + Z.translate(text) + '"'
    z = re.sub(r'aria-label="([^"]+)"', repl_label, z)
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def tr_text(s, skip_math=False):
    if not s or not s.strip():
        return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()
    # 保留 URL 与域名/文件标识不译
    if re.match(r'^(https?://|www\.|[a-z0-9.-]+\.(org|edu|com|gov|net)(/|$))', core, re.I):
        return s
    if core.isascii() and not re.search(r'[A-Za-z]{2}', core):
        return s
    if skip_math:
        # 数字、单位、化学/数学符号保持原样
        return s
    return lead + Z.translate(core) + tail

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
            out.append(cite_aria(p) if p.startswith('<') else p)
        else:
            out.append(tr_text(p, math_depth > 0))
    return ''.join(out)

def fig_localize(en):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    def title(m):
        t = clean(m.group(2))
        zh = HEADINGS.get(t, TITLES.get(t, Z.translate(t)))
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)', title, z, count=1)
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z, count=1)
    def trans_attr(m):
        name, val = m.group(1), m.group(2)
        if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and not re.search(r'https?://|\.(org|com|edu)', val):
            return f'{name}="{H.escape(Z.translate(val), quote=True)}"'
        return m.group(0)
    return cite_aria(re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', trans_attr, z))

def tr_dl(en):
    def dt(m):
        t = clean(m.group(2))
        return m.group(1) + Z.translate(t) + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en, count=1) if '<dt>' in en else tr_html(en)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)

def text_node(h, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', h.strip())
    return m.group(1) + zh + m.group(3) if m else tr_html(h)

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
            elif tag == 'div' and 'os-figure' in en:
                zh = fig_localize(en)
            elif tag == 'dl':
                zh = cite_aria(tr_dl(en))
            elif tag == 'ul' and 'os-chapter-objectives' in en:
                toc = json.load(open(f'data/books/{BOOK}/toc.json'))
                zh = en
                # 用目录中文标题整体替换每个 <a>...</a> 中的可见文字
                def repl_a(m):
                    inner = m.group(2)
                    sm = re.search(r'data-page-slug="-?([^"]+)"', m.group(1))
                    ref = sm.group(1) if sm else ''
                    t = TITLES.get(ref)
                    if t:
                        t = re.sub(r'^\d+\.\d+\s*', '', t)
                    if not t and ref in toc['by_slug']:
                        t = re.sub(r'^\d+\.\d+\s*', '', toc['by_slug'][ref]['title'])
                    if not t:
                        return m.group(0)
                    return m.group(1) + '<span class="os-text">' + t + '</span>' + m.group(3)
                zh = re.sub(r'(<a\b[^>]*>)([\s\S]*?)(</a>)', repl_a, zh)
                def repl_aria(m):
                    num, en_t = m.group(1), m.group(2)
                    ref = re.sub(r'\.', '-', num)
                    t = TITLES.get(f'{ref}-' + re.sub(r'[^a-z0-9]+', '-', en_t.lower()).strip('-'))
                    if t: t = re.sub(r'^\d+\.\d+\s*', '', t)
                    if not t: t = Z.translate(en_t)
                    return f'aria-label="转至 {num} {t}"'
                zh = re.sub(r'aria-label="Go to Section (\d+\.\d+) ([^"]+)"', repl_aria, zh)
                zh = cite_aria(zh)
            else:
                zh = cite_aria(tr_html(en))
            zh = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], zh)
            zh = re.sub(r'>([^<]*[\u4e00-\u9fff][^<]*)<', lambda m: '>' + m.group(1).strip() + '<', zh)
            b['zh'] = zh
            b['text_zh'] = clean(zh)
            tr['blocks'][bid] = zh
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        print(f'✓ {slug}: {len(d["blocks"])} blocks')

if __name__ == '__main__':
    run(sys.argv[1:] or None)

# 英文语序 → 中文语序的句式改写（在逐词映射后应用）
POST_SENT = [
 (r'^解释什么([\u4e00-\u9fff]+)是', r'解释\1是什么'),
 (r'为何其 可见在中', '为何在……中可见'),
 (r'^描述([\u4e00-\u9fff]+)的([\u4e00-\u9fff]+)', r'描述\1\2'),
 (r'^解释([\u4e00-\u9fff]+)为什么([\u4e00-\u9fff]+)', r'解释为什么\1\2'),
 (r'为何其 在……中可见夜间天空', '为何能在夜空中看见'),
 (r'是可见于中', '在中可见'),
 (r'是可见于', '可见于'),
 (r'是创造作为', '形成于'),
 (r'进入地球大气自行星际空间', '自行星际空间进入地球大气'),
 (r'进入地球大气自', '自行星际空间进入地球大气'),
 (r'自行星际空间自行星际空间', '自行星际空间'),
 (r'具有的温度约', '的温度约为'),
 (r'我们得出结论关于太阳系的考察，并', '我们以对太阳系的考察作结，并'),
 (r'为何其 是在夜空中可见', '为何能在夜空中看见'),
 (r'是可见在中', '在……中可见'),
 (r'流星是 创造作为', '流星形成于'),
 (r'微小固体颗粒自行星际空间进入地球大气', '微小固体颗粒自行星际空间进入地球大气'),
 (r'可见在中夜间天空', '在夜空中可见'),
 (r'为何其 可见在中夜间天空', '为何在夜空中可见'),
 (r' 行星际的空间', ''),
 (r'我们的巡天太阳系的与', '关于太阳系的考察，并'),
 (r'讨论的其起源与', '讨论其起源与'),
 (r'是可见', '可见'),
 (r'是位于', '位于'),
 (r'是由', '由'),
 (r'的是', '的是'),
 (r'……的与', '与'),
 (r'的与', '与'),
 (r'于在', '在'),
 (r'于与', '与'),
 (r'中为', '中为'),
]
