# -*- coding: utf-8 -*-
"""D36-044 batch runner: apply per-slug translation maps to page data."""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from d36_044_core import (load, setup, put, finish, inline_fill, html_para, html_ul,
                          fig_localize, clean, TITLES)

def apply(T, fig=None, override_titles=None):
    fig = fig or {}
    for slug, P in T.items():
        d = load(slug)
        setup(d, slug, (override_titles or {}).get(slug))
        B = {b['id']: b for b in d['blocks']}
        F = fig.get(slug, {})
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
            if bid in F:
                spec = F[bid]
                title_zh, cap_zh = (spec[0], spec[1]) if isinstance(spec, (list, tuple)) else (None, spec)
                alt_zh = spec[2] if isinstance(spec, (list, tuple)) and len(spec) > 2 else None
                put(d, bid, fig_localize(en, title_zh, cap_zh, alt_zh))
        for bid, zh in P.items():
            assert bid in B, (slug, bid, 'missing block')
            en, tag = B[bid]['en'], B[bid]['tag']
            if bid in F: continue
            if isinstance(zh, (list, tuple)) and tag in ('ul', 'ol'):
                put(d, bid, html_ul(bid, list(zh)))
            elif isinstance(zh, str) and '{{' in zh:
                put(d, bid, inline_fill(en, zh))
            elif isinstance(zh, str) and zh.startswith('<'):
                put(d, bid, zh)
            elif tag == 'p':
                put(d, bid, html_para(bid, zh))
            elif tag in ('h2','h3','h4'):
                put(d, bid, re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1)+zh+m.group(3), en, count=1))
            elif tag == 'div':
                # problem div: translate inner <p> content, keep numbering
                put(d, bid, re.sub(r'(<p[^>]*>)([\s\S]*?)(</p>)', lambda m: m.group(1)+zh+m.group(3), en, count=1))
            elif tag == 'dl':
                put(d, bid, zh)
            else:
                put(d, bid, zh)
        finish(d, slug)
