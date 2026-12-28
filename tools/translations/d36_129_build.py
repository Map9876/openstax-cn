# -*- coding: utf-8 -*-
"""D36-129 generic builder from /tmp/be129/zh/<slug>.json translation specs."""
import html as H, json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, SLUGS, BOOK, CLEAN
from d36_129_helper import fill, wrap, fig_zh, inline_tags
from d36_129_short import TITLES

def head(en, zh):
    m = re.match(r'^\s*(<[a-zA-Z0-9-]+[^>]*>)', en)
    name = re.match(r'<([a-zA-Z0-9-]+)', m.group(1)).group(1)
    return m.group(1) + zh + f'</{name}>'

def list_zh(en, zhs):
    """Translate each <li> in order, preserving inner tags."""
    it = iter(zhs)
    def repl(m):
        z = next(it)
        inner = m.group(2)
        tags = inline_tags('<p>' + inner + '</p>')
        if '⟦' in z:
            z = fill('<p>' + inner + '</p>', z)
        return m.group(1) + z + m.group(3)
    res = re.sub(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', repl, en)
    assert next(it, None) is None, 'extra list items'
    return res

def table_zh(en, zhs):
    it = iter(zhs)
    def repl(m):
        return m.group(1) + next(it) + m.group(3)
    res = re.sub(r'(<td\b[^>]*>)([\s\S]*?)(</td>)', repl, en)
    assert next(it, None) is None, 'extra table cells'
    return res

def build_one(slug, spec):
    d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
    m = {}
    paras = spec.get('p', {})
    heads = spec.get('head', {})
    lists = spec.get('ul', {})
    figs = spec.get('fig', {})
    tables = spec.get('table', {})
    for b in d['blocks']:
        bid, tag, en = b['id'], b['tag'], b['en']
        if tag == 'p':
            z = paras[bid]
            m[bid] = wrap(en, fill(en, z)) if '⟦' in z else wrap(en, z)
        elif tag in ('h2','h3','h4'):
            z = heads[bid]
            m[bid] = head(en, z)
        elif tag in ('ul','ol'):
            m[bid] = list_zh(en, lists[bid])
        elif tag == 'div' and 'os-figure' in en:
            f = figs[bid]
            m[bid] = fig_zh(en, f['caption'], f.get('alt', ''))
        elif tag == 'table':
            m[bid] = table_zh(en, tables[bid])
        else:
            raise RuntimeError(f'unhandled {slug}/{bid}/{tag}')
    return m

if __name__ == '__main__':
    slugs = sys.argv[1:] or [s for s in SLUGS if os.path.exists(f'/tmp/be129/zh/{s}.json')]
    out = {s: build_one(s, json.load(open(f'/tmp/be129/zh/{s}.json'))) for s in slugs}
    apply(out, TITLES)
