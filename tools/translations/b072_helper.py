# -*- coding: utf-8 -*-
"""B072 biology-2e shared translation helpers."""
import json, re, html as H
from b066_common import save, localize_fig, localize_refs, title_block, parse_attrs

BOOK = 'biology-2e'

def by(slug):
    d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json', encoding='utf-8'))
    return {b['id']: b['en'] for b in d['blocks']}

def p(bid, text): return f'<p id="{bid}">{text}</p>'

def ul(en, items):
    """Replace only the immediate <li> children of the first <ul>, preserving nested markup."""
    m = re.search(r'(<ul[^>]*>)([\s\S]*?)(</ul>)', en)
    assert m, 'no ul'
    # replace only the <li>...</li> contents in order, keeping the rest verbatim
    it = iter(items)
    def repl_li(mm):
        try: return '<li>' + next(it) + '</li>'
        except StopIteration: return mm.group(0)
    inner = re.sub(r'<li[^>]*>[\s\S]*?</li>', repl_li, m.group(2))
    assert next(it, None) is None, 'too many items'
    return en[:m.start(2)] + inner + en[m.end(2):]

def h_block(en, text):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + text + m.group(3), en, count=1)

def dl(en, term, defn):
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', lambda m: m.group(1) + term + m.group(3), en, count=1)
    z = re.sub(r'(<dd[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + defn + m.group(3), z, count=1)
    return z

def problem(en, stem, options=None):
    """Replace problem stem <p> and optional <ol><li> choices, preserving all markup."""
    options = options or []
    z = re.sub(r'(<div class="os-problem-container">\s*<p[^>]*>)([\s\S]*?)(</p>)',
               lambda m: m.group(1) + stem + m.group(3), en, count=1)
    if options:
        lis = re.findall(r'<li[^>]*>[\s\S]*?</li>', z)
        assert len(lis) == len(options), (len(lis), len(options))
        it = iter(options)
        z = re.sub(r'<li[^>]*>[\s\S]*?</li>', lambda _: '<li>' + next(it) + '</li>', z)
    return localize_refs(z)

def fig(en, caption, alt_zh=None, attr_tr=None):
    return localize_refs(localize_fig(en, caption=caption, alt_zh=alt_zh, attr_tr=attr_tr))

def section_head(en, text):
    """Translate the <span class="os-text"> inside a section heading."""
    return re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                  lambda m: m.group(1) + text + m.group(3), en, count=1)

def title_created_by_cookbook(en, text):
    return re.sub(r'(>)([^<>]+)(</span></h2>)', lambda m: m.group(1) + text + m.group(3), en, count=1)
