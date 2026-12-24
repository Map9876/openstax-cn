# -*- coding: utf-8 -*-
"""S015 contemporary-mathematics chapters 7-end & 8 translation helpers."""
import json, re, os, sys
sys.path.insert(0, 'tools/translations')
from s007_core import (BOOK, clean, load, save, text_nodes, strip_empty_markup,
                       head, h2, h3, a_link, P, LI, O, N, PGM, PM, T, F, Q)
from s009_helpers import QS
from s010_helpers import title2, cook, hs
from s012_core import pt, qt, li, tab, fig, trans, qa, ptq, litq

def prose_nodes(en):
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', en)
    return parts, [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]

def nodes(en):
    return [x.strip() for x in prose_nodes(en)[1] and [prose_nodes(en)[0][i] for i in prose_nodes(en)[1]]]

def nodes_flat(en):
    return [x for x in re.split(r'(<[^>]+>)', en) if not x.startswith('<') and x.strip()]

def dump(slug, limit=None):
    d = load(slug)
    for b in d['blocks']:
        parts, idx = prose_nodes(b['en'])
        print(f"--- {b['id']} [{b['tag']}] ({len(idx)} nodes)")
        for j, i in enumerate(idx):
            print(f"  {j}: {parts[i].strip()[:220]!r}")

def apply(slug, title_zh, mapping, strict=True):
    d = load(slug)
    ids = {b['id']: b for b in d['blocks']}
    for bid, zh in mapping.items():
        assert bid in ids, (slug, bid)
        ids[bid]['zh_out'] = zh
    out = {}
    for b in d['blocks']:
        assert 'zh_out' in b, (slug, 'missing', b['id'])
        out[b['id']] = b['zh_out']
    save(slug, title_zh, out)

def N_all(en, zh_list):
    """Replace every prose node outside <math> in order (exact count)."""
    parts, idx = prose_nodes(en)
    assert len(idx) == len(zh_list), (len(idx), len(zh_list), [parts[i][:60] for i in idx])
    for i, t in zip(idx, zh_list): parts[i] = t
    return ''.join(parts)

def P_all(en, zh_list):
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + N_all(m.group(2), zh_list) + m.group(3)

def Q_all(en, zh_list):
    m = re.match(r'^(\s*<div data-type="question-stem">)([\s\S]*)(</div>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + N_all(m.group(2), zh_list) + m.group(3)

def LI_flat(en, zh_list):
    """Translate flat ol/ul where each <li> has one plain (or math-containing) prose segment."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2), re.S)
    assert len(lis) == len(zh_list), (len(lis), len(zh_list))
    res = [m.group(1)]
    for (a, inner, c), zh in zip(lis, zh_list):
        parts, idx = prose_nodes(inner)
        assert len(idx) <= 1, (inner[:100], [parts[i][:40] for i in idx])
        if idx: parts[idx[0]] = zh
        else: parts.append(zh)
        res.append(a + ''.join(parts) + c)
    res.append(m.group(3))
    return ''.join(res)

def LI_nodes(en, zh_list):
    """Translate flat ol/ul where each <li> is given a list of prose node translations."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2), re.S)
    assert len(lis) == len(zh_list), (len(lis), len(zh_list))
    res = [m.group(1)]
    for (a, inner, c), zh in zip(lis, zh_list):
        parts, idx = prose_nodes(inner)
        assert len(idx) == len(zh), (inner[:100], [parts[i][:40] for i in idx], zh)
        for i, t in zip(idx, zh): parts[i] = t
        res.append(a + ''.join(parts) + c)
    res.append(m.group(3))
    return ''.join(res)

def LI_anchors(en, zh_list):
    """Translate flat ol/ul where each <li> is given list of (anchor, zh) pairs."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2), re.S)
    assert len(lis) == len(zh_list), (len(lis), len(zh_list))
    res = [m.group(1)]
    for (a, inner, c), anchors in zip(lis, zh_list):
        parts, idx = prose_nodes(inner)
        k = 0
        for anchor, t in anchors:
            if anchor is None:
                i = idx[k]
            else:
                cand = next((j for j in range(k, len(idx)) if anchor in parts[idx[j]]), None)
                assert cand is not None, (anchor, [parts[x][:40] for x in idx[k:]])
                i = idx[cand]; k = cand
            parts[i] = t; k += 1
        for i in idx[k:]: parts[i] = ''
        res.append(a + strip_empty_markup(''.join(parts)) + c)
    res.append(m.group(3))
    return ''.join(res)

def H(en, zh):
    return re.sub(r'(<span class="os-text">)[\s\S]*?(</span>)', lambda m: m.group(1) + zh + m.group(2), en)

def TAB(en, flat):
    """Translate table cells (prose nodes outside math) in document order."""
    parts = re.split(r'(<t[dh]\b[^>]*>)([\s\S]*?)(</t[dh]>)', en, flags=re.S)
    k = 0; out = []
    for j in range(0, len(parts), 3):
        if j + 2 >= len(parts): out.append(parts[j]); break
        a, inner, c = parts[j], parts[j+1], parts[j+2]
        p2, idx = prose_nodes(inner)
        if idx:
            zh = flat[k] if k < len(flat) else None
            assert zh is not None, (k, inner[:80])
            if isinstance(zh, list):
                assert len(zh) == len(idx), (k, zh, [p2[i][:40] for i in idx])
                for i, t in zip(idx, zh): p2[i] = t
            else:
                p2[idx[0]] = zh
                for i in idx[1:]: p2[i] = ''
            inner = ''.join(p2)
            k += 1
        out.extend([a, inner, c])
    return ''.join(out)
