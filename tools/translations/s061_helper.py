# -*- coding: utf-8 -*-
"""S061 helper: robust HTML node translation preserving tags/attributes/code."""
import re, html as H

BOOK = 'introduction-computer-science'
ATTR = '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'

def nodes(en, zh_list):
    """Replace each non-empty HTML text node in order with corresponding Chinese string."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [0]
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip(): continue
        assert idx[0] < len(zh_list), ('too few zh nodes', idx[0], en[:300])
        parts[i] = zh_list[idx[0]]; idx[0] += 1
    assert idx[0] == len(zh_list), ('node count mismatch', idx[0], len(zh_list), en[:300])
    return ''.join(parts)

def sub(en, mapping):
    """Replace specific text nodes by (index_or_substring) -> zh."""
    parts = re.split(r'(<[^>]+>)', en); idx = [0]
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip(): continue
        s = p.strip()
        if idx[0] in mapping: parts[i] = mapping[idx[0]]
        elif s in mapping: parts[i] = p.replace(s, mapping[s])
        idx[0] += 1
    return ''.join(parts)

def nl2br(s):
    return s.replace('\n', '<span data-type="newline"><br></span>')

def caption_block(en, caps, alt=None):
    """Translate figure caption and alt text, preserving all markup (including nested code)."""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="Click to enlarge image of [^"]+"', 'aria-label="点击放大图片"', z)
    z = re.sub(r'aria-label="View Figure [^"]+"', 'aria-label="查看图"', z)
    m = re.search(r'id="(fig-\d+)"', en)
    fid = m.group(1) if m else None
    cap = caps.get(fid, '')
    if cap:
        m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        if m2:
            z = z[:m2.start(2)] + cap + z[m2.end(2):]
    a = (alt or {}).get(fid) or re.sub(r'<[^>]+>', '', cap.split('（来源')[0]).strip().replace('"', '')
    if a:
        ea = H.escape(a, quote=True)
        for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")']:
            z = re.sub(pat, lambda m: m.group(1) + ea + m.group(2), z, count=1)
        z = z.replace('aria-label="点击放大图片"', 'aria-label="点击放大图片：' + ea + '"')
    return z

def footnote_block(en, zh):
    """Translate footnote text nodes within <span data-type="footnote-ref-content">."""
    out = []
    vals = iter(zh)
    parts = re.split(r'(<span data-type="footnote-ref-content">|</span>)', en)
    in_span = False
    for i, p in enumerate(parts):
        if p == '<span data-type="footnote-ref-content">':
            in_span = True; out.append(p); continue
        if p == '</span>' and in_span:
            in_span = False; out.append(p); continue
        if in_span and p.strip():
            out.append(next(vals))
        else:
            out.append(p)
    assert next(vals, None) is None, ('extra footnotes', len(zh))
    return ''.join(out)
