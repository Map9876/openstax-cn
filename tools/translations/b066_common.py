# -*- coding: utf-8 -*-
"""B066 biology-2e shared helpers: save translations, transform figures/tables."""
import json, re, html as H

BOOK = 'biology-2e'

def save(slug, title_zh, blocks_zh):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p, encoding='utf-8'))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh)
    extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, missing, extra)
    def clean(h): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h)).strip()
    d['title']['zh'] = title_zh
    for b in d['blocks']:
        b['zh'] = blocks_zh[b['id']]
        b['text_zh'] = clean(b['zh'])
    d['status'] = 'translated'
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tr = {'title_zh': title_zh, 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def parse_attrs(tag):
    return dict(re.findall(r'([a-zA-Z0-9_-]+)="([^"]*)"', tag))

def render_tag(tag, attrs, selfclose=False):
    s = '<' + tag
    for k, v in attrs.items():
        s += f' {k}="{v}"'
    return s + ('/>' if selfclose else '>')

def translate_attrs(attrs, tr):
    out = {}
    for k, v in attrs.items():
        if k in ('alt', 'aria-label', 'data-alt') and tr.get(v):
            out[k] = H.escape(tr[v], quote=True)
        elif k == 'aria-label' and v.startswith('Go to Section '):
            out[k] = '转到 ' + tr.get(v[14:], v[14:])
        elif k == 'data-summary' and v:
            out[k] = tr.get(v, v)
        else:
            out[k] = v
    return out

def localize_fig(en, fig_tr=None, alt_zh=None, caption=None, attr_tr=None):
    if fig_tr is None: fig_tr = caption
    """Rewrite figure HTML: translate caption, alt, aria-label, preserve structure."""
    attr_tr = attr_tr or {}
    z = en
    # caption
    def cap(m):
        return m.group(1) + (fig_tr['caption'] if isinstance(fig_tr, dict) else fig_tr) + m.group(3)
    z, n = re.subn(r'(<span class="os-caption">)([\s\S]*?)(</span>)', cap, z, count=1)
    assert n == 1, 'no figcaption'
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    # attributes of all tags (data-alt, alt, aria-label)
    def tag_repl(m):
        tag = m.group(1)
        raw = m.group(2)
        tail = m.group(3)
        attrs = parse_attrs(raw)
        newattrs = translate_attrs(attrs, attr_tr)
        return '<' + tag + ''.join(f' {k}="{v}"' for k, v in newattrs.items()) + '>'
    z = re.sub(r'<(img|span|button)(\s[^>]*?)(/?)>', tag_repl, z)
    if alt_zh:
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1)+H.escape(alt_zh, quote=True)+m.group(2), z)
        z = re.sub(r'(\balt=")[^"]*(")', lambda m: m.group(1)+H.escape(alt_zh, quote=True)+m.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: 'aria-label="点击放大图：' + H.escape(alt_zh, quote=True) + m.group(2), z)
    return z

def localize_table(en, cell_tr, head_tr=None):
    """Translate table cells; preserve all original markup exactly and use inner text as keys."""
    head_tr = head_tr or {}
    def key(x):
        # strip tags, collapse whitespace, strip P0/F1 subscripts like "P 0"
        return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()
    def repl(tag, d):
        def _r(m):
            inner = m.group(2)
            return m.group(1) + d.get(key(inner), inner) + m.group(3)
        return _r
    # first replace <tr>...<th> opening sequence so row's first <th> is preserved
    z = re.sub(r'(<tr>\s*)(<th[^>]*>)([\s\S]*?)(</th>)',
               lambda m: m.group(1) + m.group(2) + head_tr.get(key(m.group(3)), m.group(3)) + m.group(4), en)
    z = re.sub(r'(<th[^>]*>)([\s\S]*?)(</th>)', repl('th', head_tr), z)
    z = re.sub(r'(<li[^>]*>)([\s\S]*?)(</li>)', repl('li', cell_tr), z)
    z = re.sub(r'(<td[^>]*>)([\s\S]*?)(</td>)', repl('td', cell_tr), z)
    return z

def problem_translate(en, stem, options=None, num=None):
    """Translate a problem div: keep number/divider/wrapper, replace stem <p> and <li> options."""
    options = options or []
    z = en
    # locate main <p ...>...</p> inside os-problem-container
    m = re.search(r'(<div class="os-problem-container">\s*)(<p[^>]*>)([\s\S]*?)(</p>)', z)
    assert m, 'no stem p'
    z = z[:m.start(3)] + stem + z[m.end(3):]
    if options:
        lis = re.findall(r'<li[^>]*>[\s\S]*?</li>', z)
        assert len(lis) == len(options), (len(lis), len(options))
        it = iter(options)
        z = re.sub(r'<li[^>]*>[\s\S]*?</li>', lambda _: '<li>' + next(it) + '</li>', z)
    return z

def section_zh(en):
    """Translate headings and common UI labels inside a section page, preserving attributes."""
    z = en
    z = z.replace('<span class="os-text">Introduction</span>', '<span class="os-text">引言</span>')
    z = z.replace('>By the end of this section, you will be able to do the following:</p>', '>学完本节后，你将能够：</p>')
    z = z.replace('<h3 data-type="footnote-refs-title">Footnotes</h3>', '<h3 data-type="footnote-refs-title">脚注</h3>')
    z = z.replace('<h3 data-type="title">Footnotes</h3>', '<h3 data-type="title">脚注</h3>')
    return z

def title_block(slug, num, text):
    return f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{text}</span></h2>'

def h_block(en, text):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + text + m.group(3), en, count=1)

def localize_refs(z):
    """Localize figure/table cross-reference links and aria-labels."""
    z = z.replace('aria-label="View Figure ', 'aria-label="查看图 ')
    z = z.replace('aria-label="View Table ', 'aria-label="查看表 ')
    z = re.sub(r'(<a\b[^>]*>)(Figure \d+\.\d+)(</a>)', lambda m: m.group(1) + '图 ' + m.group(2).replace('Figure ', '') + m.group(3), z)
    z = re.sub(r'(<a\b[^>]*>)(Table \d+\.\d+)(</a>)', lambda m: m.group(1) + '表 ' + m.group(2).replace('Table ', '') + m.group(3), z)
    def aria(m):
        return 'aria-label="转到 ' + section_zh_map.get(m.group(1), m.group(1)) + '"'
    z = re.sub(r'aria-label="Go to Section ([^"]+)"', aria, z)
    return z

section_zh_map = {}
