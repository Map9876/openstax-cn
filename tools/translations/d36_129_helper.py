# -*- coding: utf-8 -*-
"""D36-129 HTML-preserving Chinese writer: ⟦N⟧ markers map to inline tags in order."""
import html as H, json, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, SLUGS, BOOK

BLOCK_RE = re.compile(r'<(/?)([a-zA-Z0-9-]+)([^>]*?)(/?)>')
INLINE_KEEP = {'a','em','i','strong','b','sup','sub','span','br','img','math'}

def inline_tags(en):
    """Return list of inline opening/closing tags within a block's content (excluding outer tag)."""
    m = re.match(r'^\s*(<[a-zA-Z0-9-]+[^>]*>)', en)
    assert m, en[:100]
    body = en[m.end():]
    body = re.sub(r'</[a-zA-Z0-9-]+\s*>\s*$', '', body)
    out = []
    for mm in BLOCK_RE.finditer(body):
        tag = mm.group(2).lower()
        if tag in INLINE_KEEP:
            out.append(mm.group(0))
    return out

def inline_list(en):
    return inline_tags(en)

def fill(en, zh):
    """Replace ⟦N⟧ markers in zh with the Nth inline tag of en; defaults to appending leftovers."""
    tags = inline_tags(en)
    used = [False]*len(tags)
    def repl(m):
        i = int(m.group(1))
        assert 0 <= i < len(tags), (i, len(tags), zh[:100])
        used[i] = True
        return tags[i]
    res = re.sub(r'⟦(\d+)⟧', repl, zh)
    # append remaining closing tags (e.g. </a> after a placeholder) before outer closing
    tail = ''.join(t for t,u in zip(tags, used) if not u and t.startswith('</'))
    res = res + tail
    # auto-wrap any remaining unclosed inline open tags around the inserted Chinese text
    opens = [t for t,u in zip(tags, used) if not u and not t.startswith('</') and t.startswith('<')]
    return ''.join(opens) + res

def wrap(en, zh_inner):
    """Wrap zh_inner with the outer opening tag of en and its matching closing tag."""
    m = re.match(r'^\s*(<[a-zA-Z0-9-]+[^>]*>)', en)
    tag = m.group(1)
    name = re.match(r'<([a-zA-Z0-9-]+)', tag).group(1)
    return tag + zh_inner + f'</{name}>'

def p_zh(en, zh):
    return wrap(en, fill(en, zh))

def head_zh(en, zh):
    # replace visible text nodes of a heading while preserving class/attrs
    m = re.match(r'^\s*(<[a-zA-Z0-9-]+[^>]*>)', en)
    tag = m.group(1)
    name = re.match(r'<([a-zA-Z0-9-]+)', tag).group(1)
    return tag + zh + f'</{name}>'

def li_zh(en, zh):
    return wrap(en, fill(en, zh))

def fig_zh(en, caption, alt=None, fig_label='图 '):
    """Localize figure caption and alt text."""
    z = en
    z = re.sub(r'(<span class="os-title-label">)(Figure|Table)(</span>)',
               lambda m: m.group(1) + ('图 ' if m.group(2) == 'Figure' else '表 ') + m.group(3), z)
    capm = re.search(r'<span class="os-caption">([\s\S]*?)</span>', z)
    assert capm, en[:150]
    z = z[:capm.start(1)] + caption + z[capm.end(1):]
    for attr in ('data-alt', 'alt', 'aria-label'):
        def repl(m):
            v = H.unescape(m.group(2))
            if attr == 'aria-label' and v.startswith('Click to enlarge image of '):
                return m.group(1) + H.escape('点击放大图片：' + (alt or ''), quote=True) + m.group(3)
            return m.group(1) + H.escape(alt or v, quote=True) + m.group(3)
        z = re.sub(r'(\b' + attr + r'=")([^"]*)(")', repl, z)
    return z

def get_inline_report(slugs):
    for slug in slugs:
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        print('===', slug)
        for b in d['blocks']:
            if b['tag'] in ('p','ul','h2','h3','h4','div','table'):
                t = inline_tags(b['en'])
                if t: print(' ', b['id'], b['tag'], len(t), ' '.join(x[:60] for x in t))
