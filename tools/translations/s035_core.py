# -*- coding: utf-8 -*-
"""S035 introduction-behavioral-neuroscience batch translation helpers."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s034_core import load, save, tr, fig, auto_figs, finish, audit, clean

def refs_slug(slug, title_zh):
    """Translate reference-list headers and localize link aria-labels while keeping citations intact."""
    d = load(slug)
    Z = {}
    for b in d['blocks']:
        z = b['en']
        z = z.replace('>References<', '>' + title_zh + '<')
        z = z.replace('aria-label="Go to ', 'aria-label="前往 ')
        z = re.sub(r'(?<=[A-Za-z0-9\)])\s*,\s*(?=<em data-effect="italics">)', '，', z)
        Z[b['id']] = z
    save(slug, title_zh, Z)
    audit(slug)

def nodes(en, zh_list):
    """Replace each non-empty HTML text node in order with the corresponding Chinese string."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [0]
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        assert idx[0] < len(zh_list), 'too few zh nodes'
        parts[i] = zh_list[idx[0]]
        idx[0] += 1
    assert idx[0] == len(zh_list), ('node count mismatch', idx[0], len(zh_list))
    return ''.join(parts)

def head(en, zh):
    """Translate the visible heading text while preserving all markup."""
    return re.sub(r'(>)([^<]+)(<)', lambda m: m.group(1) + zh + m.group(3), en, count=1)
