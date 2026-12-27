# -*- coding: utf-8 -*-
"""D36-079 逐页精修：以直接中文译文覆盖关键正文与题目，保留 HTML 结构与标记。"""
import sys, re, json, os, html as H
sys.path.insert(0, 'tools/translations')
import d079_core as C
import d079_terms as D

BOOK = C.BOOK
PATCH = {}

def P(slug, mapping):
    PATCH.setdefault(slug, {}).update(mapping)

def p(bid, zh):
    return f'<p id="{bid}">{zh}</p>'

def h3(zh):
    return f'<h3 data-type="title">\n    <span class="os-text">{zh}</span></h3>'

def h4(zh):
    return f'<h4 data-type="title"><em data-effect="italics">{zh}</em></h4>'

def ul(bid, zh_items, ol=False, typ=None):
    tag = 'ol' if ol else 'ul'
    attrs = f' id="{bid}"' + (f' type="{typ}"' if typ else '')
    return f'<{tag}{attrs}>\n' + '\n'.join(f'<li>{x}</li>' for x in zh_items) + f'</{tag}>'

def prob(en, zh):
    """Localize numbered problem div; en may be '' for simple stem replacement."""
    if isinstance(zh, (list, tuple)):
        stem, opts = zh[0], zh[1]
        if not en:
            return '<div class="os-problem-container">\n<p>' + stem + '</p>\n' + ('<ul>\n' + '\n'.join('<li>' + x + '</li>' for x in opts) + '\n</ul>' if opts else '') + '</div>'
        m = re.search(r'(<div class="os-problem-container">\s*<p[^>]*>)([\s\S]*?)(</p>)', en)
        assert m, en[:300]
        z = en[:m.start(2)] + stem + en[m.end(2):]
        lis = re.findall(r'<li[^>]*>[\s\S]*?</li>', z)
        assert len(lis) == len(opts), (len(lis), len(opts), en[:300])
        it = iter(opts)
        z = re.sub(r'(<li[^>]*>)[\s\S]*?(</li>)',
                   lambda mm: mm.group(1) + next(it) + mm.group(2), z)
        return C.local(z)
    if not en:
        return zh
    m = re.search(r'(<div class="os-problem-container">\s*<p[^>]*>)([\s\S]*?)(</p>)', en)
    assert m, en[:300]
    z = en[:m.start(2)] + zh + en[m.end(2):]
    return C.local(z)

TITLE_OVERRIDE = {
 '9-for-further-exploration': '延伸阅读',
 '10-for-further-exploration': '延伸阅读',
 '10-1-the-nearest-planets-an-overview': '10.1 最近的行星：概览',
 '10-3-the-massive-atmosphere-of-venus': '10.3 金星厚重的大气',
 '10-6-divergent-planetary-evolution': '10.6 分道扬镳的行星演化',
 '11-1-exploring-the-outer-planets': '11.1 探索外行星',
}

FIG_LABELS = [
 ('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>'),
 ('aria-label="View Figure ', 'aria-label="查看图 '),
 ('aria-label="Click to enlarge image of ', 'aria-label="点击放大图像：'),
 ('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>'),
 ('aria-label="View Table ', 'aria-label="查看表 '),
]
FIG_XREF = [
 (r'(<a\b[^>]*>)Figure (\d+\.\d+)(</a>)', r'\1图 \2\3'),
 (r'(<a\b[^>]*>)Table (\d+\.\d+)(</a>)', r'\1表 \2\3'),
 (r'aria-label="Go to Section ([\d.]+)"', r'aria-label="转至 \1"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
]
def local(h):
    z = h
    for a, b in FIG_LABELS: z = z.replace(a, b)
    for pat, rep in FIG_XREF: z = re.sub(pat, rep, z)
    z = re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"',
               lambda m: f'{m.group(1)}="{H.escape(C.gloss_text(H.unescape(m.group(2)))[:600], quote=True)}"'
               if not C.URL_RE.search(m.group(2)) else m.group(0), z)
    z = re.sub(r'aria-label="([^"]+)"',
               lambda m: 'aria-label="' + H.escape(C.gloss_text(H.unescape(m.group(1)))[:300], quote=True) + '"'
               if not C.URL_RE.search(m.group(1)) else m.group(0), z)
    return z

def fig(en, title, caption=None, alt=None):
    z = en
    z = re.sub(r'(<span class="os-title-label">)Figure\s*(</span>)', r'\1图 \2', z)
    z = re.sub(r'(<span class="os-title"[^>]*>)([\s\S]*?)(</span>)',
               lambda m: m.group(1) + title + m.group(3), z, count=1)
    if caption:
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</figcaption>)',
                   lambda m: m.group(1) + caption + m.group(3), z, count=1)
    else:
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + C.gloss_text(m.group(2)) + m.group(3), z, count=1)
    if alt:
        e = H.escape(alt, quote=True)
        z = re.sub(r'(data-alt="|alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z)
        z = re.sub(r'(aria-label=")Click to enlarge image of [^"]*(")',
                   lambda m: m.group(1) + '点击放大图像：' + e + m.group(2), z)
    return local(z)

def dl(en, term, defn):
    m = re.search(r'(<dt>)([\s\S]*?)(</dt>)', en)
    assert m
    z = en[:m.start(2)] + term + en[m.end(2):]
    return local(re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', lambda x: x.group(1) + defn + x.group(3), z))

def apply_patch():
    n = 0
    for slug, mapping in PATCH.items():
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            print('MISSING', slug); continue
        d = json.load(open(pp))
        tr = json.load(open(tp))
        ids = {b['id'] for b in d['blocks']}
        for bid, zh in mapping.items():
            assert bid in ids, (slug, bid)
            tr['blocks'][bid] = zh
        tr['title_zh'] = D.TITLES.get(slug, tr['title_zh'])
        d['title']['zh'] = tr['title_zh']
        # 统一页面标题块为已审定中文标题
        title_zh = tr['title_zh']
        for b in d['blocks']:
            if b['id'] == f'title-{slug}' or 'titlecreatedbycookbook' in b['id'] or b['id'] == 'blk-00001' and b['tag'] == 'h2':
                zh = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                            lambda m: m.group(1) + (title_zh) + m.group(3), b['en'])
                if zh != b['en']:
                    tr['blocks'][b['id']] = zh
        for b in d['blocks']:
            b['zh'] = tr['blocks'][b['id']]
            b['text_zh'] = C.clean(b['zh'])
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        n += len(mapping)
    print(f'patched {n} blocks across {len(PATCH)} pages')
