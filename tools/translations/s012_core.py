# -*- coding: utf-8 -*-
"""S012 contemporary-mathematics chapter 6 translation helpers (preserve OpenStax markup)."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *
from s009_helpers import QS
from s010_helpers import title2, cook, hs

def fig(en, cap, alt=None):
    """Translate figure caption and optionally alt/aria-label text, preserving all markup."""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('aria-label="Click to enlarge image of ', 'aria-label="放大查看图片：')
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    if cap:
        assert m, en[:120]
        z = z[:m.start(2)] + cap + z[m.end(2):]
    if alt:
        a = alt.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda x: x.group(1) + a + x.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda x: x.group(1) + a + x.group(2), z)
    return z

def pt(en, zh):
    """Replace every prose text node in a <p> outside <math>, preserving markup and links."""
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', m.group(2))
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(zh), (len(idx), len(zh), [parts[i][:50] for i in idx])
    for i, t in zip(idx, zh): parts[i] = t
    return m.group(1) + ''.join(parts) + m.group(3)

def qt(en, zh):
    """Replace every prose text node in a question-stem outside <math>; zh is str or list."""
    if isinstance(zh, str): zh = [zh]
    m = re.match(r'^(\s*<div data-type="question-stem">)([\s\S]*)(</div>\s*)$', en)
    assert m, en[:80]
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', m.group(2))
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(zh), (len(idx), len(zh), [parts[i][:50] for i in idx])
    for i, t in zip(idx, zh): parts[i] = t
    return m.group(1) + ''.join(parts) + m.group(3)

def li(en, items):
    """Translate flat ol/ul items, preserving inline markup in each <li>."""
    return LI(en, items)

def tab(en, rows):
    """Translate table cell prose; rows is list of lists matching <td>/<th> text content."""
    parts = re.split(r'(<t[dh]\b[^>]*>)([\s\S]*?)(</t[dh]>)', en)
    out = []
    k = 0
    for j in range(0, len(parts), 3):
        if j + 2 >= len(parts): out.append(parts[j]); break
        a, inner, c = parts[j], parts[j+1], parts[j+2]
        if k < len(rows) and inner.strip():
            zh = rows[k][0] if isinstance(rows[k], list) else rows[k]
            sub = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', inner)
            idz = [i for i, x in enumerate(sub) if not x.startswith('<') and x.strip()]
            if isinstance(zh, list):
                assert len(idz) == len(zh), (k, idz, zh)
                for i, t in zip(idz, zh): sub[i] = t
            elif idz:
                sub[idz[0]] = zh
                for i in idz[1:]: sub[i] = ''
            inner = ''.join(sub)
            k += 1
        out.extend([a, inner, c])
    assert k == len(rows), (k, len(rows))
    return ''.join(out)

def trans(slug, title_zh, blocks):
    """Save translations with strict block-id validation."""
    save(slug, title_zh, blocks)

def qa(en, stem, opts=None):
    return Q(en, stem, opts)

def ptq(en, anchors):
    """Translate prose nodes in any block (outside <math>) by ordered anchor substrings.
    anchors: list of (anchor_or_None, zh). None = next node; str = assert substring in next matching node.
    Unmatched trailing prose nodes are cleared."""
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    k = 0
    for a, t in anchors:
        if a is None:
            assert k < len(idx), (en[:80], anchors)
            i = idx[k]
        else:
            cand = next((j for j in range(k, len(idx)) if a in parts[idx[j]]), None)
            assert cand is not None, (a, [parts[x][:40] for x in idx[k:]])
            i = idx[cand]
            k = cand
        parts[i] = t
        k += 1
    for i in idx[k:]: parts[i] = ''
    return strip_empty_markup(''.join(parts))

def litq(en, zh):
    """Translate a flat question-stem that consists of multiple plain text nodes
    (e.g. '40 years 35 years ...') by giving one Chinese string per node."""
    if isinstance(zh, str): zh = [zh]
    m = re.match(r'^(\s*<div data-type="question-stem">)([\s\S]*)(</div>\s*)$', en)
    assert m, en[:80]
    parts = re.split(r'(<[^>]+>)', m.group(2))
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(zh), (len(idx), len(zh), [parts[i][:50] for i in idx])
    for i, t in zip(idx, zh): parts[i] = t
    return m.group(1) + ''.join(parts) + m.group(3)

def li_pgm(en, items):
    """Translate each <li> of a flat ol/ul preserving all inline <math> markup."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2))
    assert len(lis) == len(items), (len(lis), len(items))
    out = [m.group(1)]
    for (a, inner, c), zh in zip(lis, items):
        out.append(a + text_nodes_math(inner, zh) + c)
    out.append(m.group(3))
    return ''.join(out)

def text_nodes_math(en, zh_texts):
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) == len(zh_texts), (len(idx), len(zh_texts), [parts[i][:60] for i in idx])
    for i, t in zip(idx, zh_texts): parts[i] = t
    return strip_empty_markup(''.join(parts))
