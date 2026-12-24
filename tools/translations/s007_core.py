# -*- coding: utf-8 -*-
"""S007 contemporary-mathematics translation helpers (preserve OpenStax markup)."""
import json, re, os

BOOK = 'contemporary-mathematics'

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def save(slug, title_zh, blocks_zh):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh)
    extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    if title_zh:
        d['title']['zh'] = title_zh
    for b in d['blocks']:
        z = blocks_zh[b['id']]
        assert isinstance(z, str) and z.strip(), (slug, b['id'])
        b['zh'] = z
        b['text_zh'] = clean(z)
    d['status'] = 'translated'
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def text_nodes(en, zh_texts):
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) >= len(zh_texts), (len(idx), len(zh_texts), [parts[i][:60] for i in idx])
    for j, t in enumerate(zh_texts):
        parts[idx[j]] = t
    for i in idx[len(zh_texts):]:
        parts[i] = ''
    return strip_empty_markup(''.join(parts))

def strip_empty_markup(h):
    prev = None
    while prev != h:
        prev = h
        h = re.sub(r'<(?!br\b|img\b|hr\b)([a-zA-Z0-9-]+)\b[^>]*>\s*</\1>', '', h)
    return h

def head(slug, num, zh):
    return {f'title-{slug}': f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>'}

def h2(en, zh):
    return re.sub(r'(<span class="os-text">)[\s\S]*?(</span>)', lambda m: m.group(1) + zh + m.group(2), en)

def h3(en, zh):
    return re.sub(r'(>)([\s\S]*?)(</h[34]>)', lambda m: m.group(1) + zh + m.group(3), en, count=1) if '<a ' not in en else a_link(en, zh)

def a_link(en, zh):
    return re.sub(r'(>)([^<]+)(</a>)', lambda m: m.group(1) + zh + m.group(3), en)

def P(en, zh):
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + zh + m.group(3)

def LI(en, items):
    """Translate each <li> of a flat ol/ul with one Chinese string, preserving all inline markup."""
    m = re.match(r'^(\s*<(?:ol|ul)\b[^>]*>)([\s\S]*)(</(?:ol|ul)>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2))
    assert len(lis) == len(items), (len(lis), len(items))
    out = [m.group(1)]
    for (a, inner, c), zh in zip(lis, items):
        out.append(a + zh + c)
    out.append(m.group(3))
    return ''.join(out)

def O(en, items, drop=None):
    """Replace all text nodes in order; drop (zero-based node indices) to remove markup-only text."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    drop = set(drop or [])
    kept = [i for j, i in enumerate(idx) if j not in drop]
    assert len(kept) == len(items), (len(kept), len(items), [parts[i][:40] for i in kept])
    for j, t in enumerate(items):
        parts[kept[j]] = t
    for j, i in enumerate(idx):
        if j in drop: parts[i] = ''
    return strip_empty_markup(''.join(parts))

def N(en, anchors):
    """Translate by exact text-node anchor: anchors is list of (english_substring_or_None, zh).
    None means next text node; string asserts that the node contains (or equals) the substring."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    out = []
    k = 0
    for a, zh in anchors:
        if a is None:
            i = idx[k]
        else:
            cand = next((j for j in range(k, len(idx)) if a in parts[idx[j]]), None)
            assert cand is not None, (a, [parts[x][:40] for x in idx[k:]])
            i = idx[cand]
            k = cand
        parts[i] = zh
        k += 1
    return strip_empty_markup(''.join(parts))

def PGM(en, zh):
    """Translate prose outside <math> in any block using anchor substrings.
    anchors: list of (anchor_or_None, zh); None = next prose node; string = assert anchor in node."""
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    k = 0
    for a, t in zh:
        if a is None:
            i = idx[k]
        else:
            cand = next((j for j in range(k, len(idx)) if a in parts[idx[j]]), None)
            assert cand is not None, (a, [parts[x][:40] for x in idx[k:]])
            i = idx[cand]
            k = cand
        parts[i] = t
        k += 1
    return ''.join(parts)

def PM(en, zh):
    """Translate a <p> that contains inline math by replacing prose text nodes
    outside <math> in order, preserving all MathML markup."""
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    parts = [x for x in re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', m.group(2))]
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(zh), (len(idx), len(zh), [parts[i][:50] for i in idx])
    for i, t in zip(idx, zh):
        parts[i] = t
    return m.group(1) + ''.join(parts) + m.group(3)

def T(en, texts):
    """Replace all text nodes in order."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(texts), (len(idx), len(texts), [parts[i][:60] for i in idx])
    for j, t in enumerate(texts):
        parts[idx[j]] = t
    return ''.join(parts)

def F(en, cap, alt=None):
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="Click to enlarge image of ', 'aria-label="放大查看图片：', z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    if cap:
        assert m, en[:120]
        z = z[:m.start(2)] + cap + z[m.end(2):]
    if alt:
        a = alt.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
    return z

def Q(en, stem, opts=None):
    z = en
    if '<p' not in z:
        # prose outside math, with math markup preserved
        parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', z)
        idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
        assert idx, en[:120]
        for j, i in enumerate(idx): parts[i] = stem if j == 0 else ''
        return ''.join(parts)
    m = re.search(r'(<p\b[^>]*>)([\s\S]*?)(</p>)', z)
    if m:
        inner = m.group(2)
        tn = [x for x in re.split(r'(<[^>]+>)', inner) if not x.startswith('<') and x.strip()]
        texts = [stem.replace('@@FIG@@', tn[0].strip().replace('Figure ', '图 '))] if len(tn) > 1 and re.match(r'^Figure\s+\d', tn[0].strip()) else [stem]
        z = z[:m.start(2)] + text_nodes(inner, texts) + z[m.end(2):]
    else:
        # direct text nodes in div (e.g. <div data-type="question-stem">...)
        # replace all prose nodes outside <math> with stem (first) and '' (rest)
        parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', z)
        idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
        assert idx, en[:120]
        for j, i in enumerate(idx): parts[i] = stem if j == 0 else ''
        z = ''.join(parts)
    if opts is not None:
        ol = re.search(r'(<ol\b[^>]*>)([\s\S]*?)(</ol>)', z)
        assert ol, en[:120]
        lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', ol.group(2))
        assert len(lis) == len(opts), (len(lis), len(opts))
        new_ol = ol.group(1) + ''.join(a + text_nodes(b, [t]) + c for (a, b, c), t in zip(lis, opts)) + ol.group(3)
        z = z[:ol.start()] + new_ol + z[ol.end():]
    return z
