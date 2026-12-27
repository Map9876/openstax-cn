# -*- coding: utf-8 -*-
"""D078 astronomy-2e translation helpers: markup-preserving replacements + save."""
import json, re, html as H

BOOK = 'astronomy-2e'

def by(slug):
    d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json', encoding='utf-8'))
    return {b['id']: b for b in d['blocks']}

def en(slug, bid):
    return by(slug)[bid]['en']

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def save(slug, title_zh, blocks):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p, encoding='utf-8'))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks)
    extra = set(blocks) - set(ids)
    assert not missing and not extra, (slug, missing, extra)
    d['title']['zh'] = title_zh
    for b in d['blocks']:
        zh = blocks[b['id']]
        assert zh and zh.strip(), (slug, b['id'])
        b['zh'] = zh
        b['text_zh'] = clean(zh)
    d['status'] = 'translated'
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tr = {'title_zh': title_zh, 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks', flush=True)

def R(h, pairs):
    """Ordered exact replacements across whole HTML string, asserting each match."""
    z = h
    for a, b in pairs:
        assert a in z, (a[:120], z[:400])
        z = z.replace(a, b, 1)
    return z

def RN(h, pairs):
    """Ordered replacements with no assertion (for repeated boilerplate)."""
    z = h
    for a, b in pairs:
        z = z.replace(a, b)
    return z

def T(h, pairs):
    """Ordered exact replacements on text nodes only (outside tags), asserting each match."""
    parts = re.split(r'(<[^>]+>)', h)
    it = iter(pairs)
    for i, s in enumerate(parts):
        if s.startswith('<') or not s.strip():
            continue
        for a, b in pairs:
            if a in s:
                parts[i] = s.replace(a, b, 1)
                break
    z = ''.join(parts)
    for a, b in pairs:
        assert b in z, (a[:100], z[:300])
    return z

def TN(h, pairs):
    """Ordered replacements on text nodes only, no assertions."""
    parts = re.split(r'(<[^>]+>)', h)
    for i, s in enumerate(parts):
        if s.startswith('<') or not s.strip():
            continue
        for a, b in pairs:
            s = s.replace(a, b)
        parts[i] = s
    return ''.join(parts)

def tag_text(h, tag, index=0):
    ms = list(re.finditer(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)', h))
    return ms[index].group(2)

def sub_tag(h, tag, zh, index=0):
    ms = list(re.finditer(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)', h))
    assert len(ms) > index, (tag, index, h[:200])
    m = ms[index]
    return h[:m.start(2)] + zh + h[m.end(2):]

def span_text(h, cls, index=0):
    ms = list(re.finditer(r'(<span[^>]*class="' + cls + r'"[^>]*>)([\s\S]*?)(</span>)', h))
    return ms[index].group(2)

def sub_span(h, cls, zh, index=0):
    ms = list(re.finditer(r'(<span[^>]*class="' + cls + r'"[^>]*>)([\s\S]*?)(</span>)', h))
    assert len(ms) > index, (cls, index, h[:200])
    m = ms[index]
    return h[:m.start(2)] + zh + h[m.end(2):]

def items(h, tag='li'):
    return re.findall(r'<' + tag + r'[^>]*>[\s\S]*?</' + tag + r'>', h)

def sub_items(h, zh_items, tag='li'):
    lis = items(h, tag)
    assert len(lis) == len(zh_items), (len(lis), len(zh_items))
    it = iter(zh_items)
    return re.sub(r'<' + tag + r'[^>]*>[\s\S]*?</' + tag + r'>',
                  lambda _: f'<{tag}>' + next(it) + f'</{tag}>', h)

def dl_zh(h, term, defn):
    z = sub_tag(h, 'dt', term)
    z = sub_tag(z, 'dd', defn)
    return z

LOCAL = [
    ('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>'),
    ('aria-label="View Figure ', 'aria-label="查看图 '),
    ('aria-label="View Table ', 'aria-label="查看表 '),
    ('aria-label="Click to enlarge image of ', 'aria-label="点击放大图像：'),
    ('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>'),
    ('By the end of this section, you will be able to:', '学完本节后，你将能够：'),
    ('<h3 data-type="title">Learning Objectives</h3>', '<h3 data-type="title">学习目标</h3>'),
    ('<h2 class="os-title">Chapter Outline</h2>', '<h2 class="os-title">章节大纲</h2>'),
    ('<h3 data-type="footnote-refs-title">Footnotes</h3>', '<h3 data-type="footnote-refs-title">脚注</h3>'),
    ('<h3 data-type="title">Footnotes</h3>', '<h3 data-type="title">脚注</h3>'),
]

def local(h, extra=()):
    z = RN(h, list(LOCAL) + list(extra))
    # Cross-reference link labels: Figure X.Y / Table X.Y
    z = re.sub(r'(<a\b[^>]*>)Figure (\d+\.\d+)(</a>)', r'\1图 \2\3', z)
    z = re.sub(r'(<a\b[^>]*>)Table (\d+\.\d+)(</a>)', r'\1表 \2\3', z)
    return z

TITLES = {
    'Key Terms': '关键术语', 'Summary': '本章小结', 'For Further Exploration': '延伸阅读',
    'Collaborative Group Activities': '小组协作活动', 'Exercises': '练习',
    'Review Questions': '复习问题', 'Thought Questions': '思考问题',
    'Figuring for Yourself': '为自己计算', 'Thinking Ahead': '超前思考',
}
def title_block(slug, zh):
    return f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{zh}</span></h2>'

def h2_cookbook(zh):
    return f'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">{zh}</span></h2>'

def h3_title(zh):
    return f'<h3 data-type="title">\n    <span class="os-text">{zh}</span></h3>'

def p(bid, zh):
    return f'<p id="{bid}">{zh}</p>'

def ul(h, zh_items):
    return local(sub_items(h, zh_items))

import html as _H

def fig_zh(en, title, caption, alt=None):
    """Localize figure HTML: Chinese title/caption/alt, preserve all markup."""
    z = en
    z = re.sub(r'(<span class="os-title-label">)Figure\s*(</span>)', r'\1图 \2', z)
    z = sub_span(z, 'os-title', title)
    z = sub_span(z, 'os-caption', caption)
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    if alt:
        e = _H.escape(alt, quote=True)
        z = re.sub(r'(data-alt="|alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z)
        z = re.sub(r'(aria-label=")Click to enlarge image of [^"]*(")',
                   lambda m: m.group(1) + '点击放大图像：' + e + m.group(2), z)
    return local(z)

def prob_zh(en, stem, options=None):
    """Localize problem div stem and optional <li> options, preserving markup."""
    m = re.search(r'(<div class="os-problem-container">\s*<p[^>]*>)([\s\S]*?)(</p>)', en)
    assert m, 'no problem stem'
    z = en[:m.start(2)] + stem + en[m.end(2):]
    if options:
        z = sub_items(z, options)
    return local(z)

def tb_zh(en, mapping, summary=None):
    """Translate table cell text via exact inner-text mapping; preserve markup."""
    def key(x):
        return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()
    def repl(m):
        inner = m.group(2)
        return m.group(1) + mapping.get(key(inner), inner) + m.group(3)
    z = re.sub(r'(<t[hd][^>]*>)([\s\S]*?)(</t[hd]>)', repl, en)
    if summary:
        z = re.sub(r'(data-summary=")[^"]*(")', lambda m: m.group(1) + _H.escape(summary, quote=True) + m.group(2), z, count=1)
    return local(z)

def section_span(en, zh, index=0):
    """Translate <span class="os-text"> inside section heading."""
    return local(sub_span(en, 'os-text', zh, index))

def sub_head(en, zh):
    return local(sub_span(en, 'os-subtitle-label', zh))

def label_head(en, zh):
    return local(sub_span(en, 'os-title-label', zh))

def cookbook_h2(en, zh):
    return local(sub_span(en, 'os-text', zh))

def section_h3(en, zh):
    return local(sub_tag(en, 'h3', zh))

def section_h4(en, zh):
    return local(sub_tag(en, 'h4', zh))

def h2_cookbook_zh(zh):
    return f'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">{zh}</span></h2>'

def h3_title_zh(zh):
    return f'<h3 data-type="title">\n    <span class="os-text">{zh}</span></h3>'
