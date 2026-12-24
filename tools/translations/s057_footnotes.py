# -*- coding: utf-8 -*-
import re

def footnotes_html(slug, notes):
    """Build translated footnote <ul> from list of (n, inner_html) while preserving li attributes."""
    import json
    p = 'data/books/introduction-computer-science/pages/%s.json' % slug
    d = json.load(open(p, encoding='utf-8'))
    en = next(b['en'] for b in d['blocks'] if 'data-type="footnote-ref"' in b['en'] and b['tag'] == 'ul')
    out = []
    for n, inner in notes:
        out.append('<a role="doc-backlink" href="#footnote-ref%d">%d</a><span data-type="footnote-ref-content">%s</span>' % (n, n, inner))
    vals = iter(out)
    return re.sub(r'(<li[^>]*>)([\s\S]*?)(</li>)', lambda m: m.group(1) + next(vals) + m.group(3), en)
