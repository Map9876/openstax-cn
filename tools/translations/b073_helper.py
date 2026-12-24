# -*- coding: utf-8 -*-
"""B073 biology-2e shared translation helpers."""
import sys
sys.path.insert(0, 'tools/translations')
from b072_helper import by, p, ul, h_block, dl, problem, fig, section_head, title_created_by_cookbook, save, title_block
from b066_common import localize_fig, localize_refs, localize_table

def dl(en, term, defn):
    z = re.sub(r'(<dt[^>]*>)([\s\S]*?)(</dt>)', lambda m: m.group(1) + term + m.group(3), en, count=1)
    z = re.sub(r'(<dd[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + defn + m.group(3), z, count=1)
    return z

import re, html as H

BOOK = 'biology-2e'

def fig_tr(en, caption, alt_zh=None):
    return localize_refs(localize_fig(en, caption=caption, alt_zh=alt_zh))

def section_toc(en, items):
    """Translate chapter outline links: items = [(num, zh_text, aria_num), ...]"""
    z = en.replace('<h2 class="os-title">Chapter Outline</h2>', '<h2 class="os-title">章节大纲</h2>')
    spans = list(re.finditer(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)', z))
    assert len(spans) == len(items), (len(spans), len(items))
    it = iter(items)
    def repl(m):
        num, zh, _ = next(it)
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)', repl, z)
    for num, zh, aria in items:
        z = z.replace(f'aria-label="Go to Section {aria}"', f'aria-label="转到第 {num} 节 {zh}"')
    return z

def table_tr(en, heads, cells):
    """Translate table headers and cells preserving markup."""
    z = en
    hi = iter(heads)
    def hrepl(m):
        try: return m.group(1) + next(hi) + m.group(3)
        except StopIteration: return m.group(0)
    z = re.sub(r'(<th[^>]*>)([\s\S]*?)(</th>)', hrepl, z)
    ci = iter(cells)
    def crepl(m):
        try: return m.group(1) + next(ci) + m.group(3)
        except StopIteration: return m.group(0)
    z = re.sub(r'(<td[^>]*>)([\s\S]*?)(</td>)', crepl, z)
    return z

def list_block(en, items):
    """Replace immediate <li> children of first <ol> or <ul>, preserving wrapper attrs."""
    m = re.search(r'(<(ol|ul)[^>]*>)([\s\S]*?)(</\2>)', en)
    assert m, 'no list'
    it = iter(items)
    def repl(m):
        try: return '<li>' + next(it) + '</li>'
        except StopIteration: return li.group(0)
    inner = re.sub(r'<li[^>]*>[\s\S]*?</li>', repl, m.group(3))
    assert next(it, None) is None, 'too many items'
    return en[:m.start(3)] + inner + en[m.end(3):]
