# -*- coding: utf-8 -*-
"""B077 biology-2e shared translation helpers."""
import sys, re, html as H
sys.path.insert(0, 'tools/translations')
from b072_helper import by, p, ul, h_block, dl, problem, fig, section_head, title_created_by_cookbook, save, title_block
from b066_common import localize_fig, localize_refs, localize_table

BOOK = 'biology-2e'

def repl(en, pairs):
    """Apply ordered exact-string replacements on HTML, asserting each is present."""
    z = en
    for a, b in pairs:
        assert a in z, (a[:100], z[:160])
        z = z.replace(a, b, 1)
    return z

def text_nodes(en, pairs):
    """Replace only text nodes outside markup, in order."""
    parts = re.split(r'(<[^>]+>)', en)
    it = iter(pairs)
    for i, s in enumerate(parts):
        if s.startswith('<') or not s.strip(): continue
        for a, b in pairs:
            if a in s:
                s = s.replace(a, b, 1)
                break
        parts[i] = s
    return ''.join(parts)

def full_replace(en, pairs):
    """Replace across whole HTML string (including attribute values) preserving markup."""
    z = en
    for a, b in pairs:
        if a not in z:
            raise AssertionError(f'missing {a[:120]!r} in remaining {z[:400]!r}')
        z = z.replace(a, b, 1)
    return z

def sub_head(en, text):
    return re.sub(r'(<span class="os-subtitle-label">)([\s\S]*?)(</span>)',
                  lambda m: m.group(1) + text + m.group(3), en, count=1)

def ol_block(en, items):
    m = re.search(r'(<ol[^>]*>)([\s\S]*?)(</ol>)', en)
    assert m, 'no ol'
    it = iter(items)
    def repl_li(mm):
        try: return '<li>' + next(it) + '</li>'
        except StopIteration: return mm.group(0)
    inner = re.sub(r'<li[^>]*>[\s\S]*?</li>', repl_li, m.group(2))
    assert next(it, None) is None, 'too many items'
    return en[:m.start(2)] + inner + en[m.end(2):]

def fig_tr(en, caption, alt_zh=None):
    return localize_refs(localize_fig(en, caption=caption, alt_zh=alt_zh))

def qa(slug, num, title, stems, options_map=None):
    b = by(slug)
    options_map = options_map or {}
    z = {
        'title-' + slug: title_block(num, num, title),
        'blk-00001': h_block(b['blk-00001'], title),
    }
    for bid, stem in stems.items():
        z[bid] = problem(b[bid], stem, options_map.get(bid, []))
    save(slug, title, z)

def glossary(en, pairs):
    """Ordered exact replacements on text nodes only, no assertions on presence of each."""
    parts = re.split(r'(<[^>]+>)', en)
    for i, s in enumerate(parts):
        if s.startswith('<') or not s.strip(): continue
        for a, b in pairs:
            s = s.replace(a, b)
        parts[i] = s
    return ''.join(parts)
