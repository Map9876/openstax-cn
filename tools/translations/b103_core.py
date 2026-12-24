# -*- coding: utf-8 -*-
"""B103 concepts-biology translation helper: preserve OpenStax markup, write books/translations layers."""
import json, re

BOOK = 'concepts-biology'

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
    """Remove tags left empty when fewer Chinese text nodes than English nodes were supplied."""
    prev = None
    while prev != h:
        prev = h
        h = re.sub(r'<(?!br\b|img\b|hr\b)([a-zA-Z0-9-]+)\b[^>]*>\s*</\1>', '', h)
    return h

def p_keep(en, zh):
    """Translate paragraph by replacing the full inner HTML with one Chinese string, preserving only the <p> wrapper and its id/class."""
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + zh + m.group(3)

def p(en, zh):
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + text_nodes(m.group(2), [zh]) + m.group(3)

def ul(en, zh_items):
    m = re.match(r'^(\s*<ul\b[^>]*>)([\s\S]*)(</ul>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2))
    assert len(lis) == len(zh_items), (len(lis), len(zh_items))
    return m.group(1) + ''.join(a + text_nodes(b, [t]) + c for (a, b, c), t in zip(lis, zh_items)) + m.group(3)

def fig(en, caption_zh, alt_zh=None):
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    pats = [r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)',
            r'(<span class="os-caption">)([\s\S]*?)(</span>)']
    for pat in pats:
        m = re.search(pat, z)
        if m:
            z = z[:m.start(2)] + text_nodes(m.group(2), [caption_zh]) + z[m.end(2):]
            break
    else:
        raise AssertionError('no figcaption')
    if alt_zh:
        a = alt_zh.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
    return z

def dl(en, term_zh, def_zh):
    m = re.match(r'^(\s*<dl\b[^>]*>)([\s\S]*)(</dl>\s*)$', en)
    assert m, en[:80]
    segments = re.findall(r'(<dt[\s\S]*?</dt>)([\s\S]*?)(<dd[\s\S]*?</dd>)', m.group(2))
    assert len(segments) == len(term_zh) == len(def_zh), (len(segments), len(term_zh), len(def_zh))
    out = [m.group(1)]
    for (dt, mid, dd), t, df in zip(segments, term_zh, def_zh):
        m = re.match(r'^(<dt[^>]*>)([\s\S]*)(</dt>)$', dt)
        out.append(m.group(1) + text_nodes(m.group(2), [t]) + m.group(3))
        out.append(mid)
        m = re.match(r'^(<dd[^>]*>)([\s\S]*)(</dd>)$', dd)
        out.append(m.group(1) + text_nodes(m.group(2), [df]) + m.group(3))
    out.append(m.group(3))
    return ''.join(out)

def problem(en, stem, opts=None):
    z = en
    m = re.search(r'(<p\b[^>]*>)([\s\S]*?)(</p>)', z)
    assert m, en[:120]
    inner = m.group(2)
    tn = [x for x in re.split(r'(<[^>]+>)', inner) if not x.startswith('<') and x.strip()]
    texts = [stem]
    if len(tn) > 1 and ('Figure' in tn[0] or '图' in tn[0]):
        texts = [f'图 {tn[0].strip().split()[-1]}', stem]
    z = z[:m.start(2)] + text_nodes(inner, texts) + z[m.end(2):]
    if opts is not None:
        ol = re.search(r'(<ol\b[^>]*>)([\s\S]*?)(</ol>)', z)
        assert ol, en[:120]
        lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', ol.group(2))
        assert len(lis) == len(opts), (len(lis), len(opts))
        new_ol = ol.group(1) + ''.join(a + text_nodes(b, [t]) + c for (a, b, c), t in zip(lis, opts)) + ol.group(3)
        z = z[:ol.start()] + new_ol + z[ol.end():]
    return z

def table(en, rows):
    """Translate table text nodes in order (headers + cells)."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(rows), (len(idx), len(rows), [parts[i][:40] for i in idx])
    for j, t in enumerate(rows):
        parts[idx[j]] = t
    return ''.join(parts)

def toc_ul(en, items):
    z = en.replace('aria-label="Go to Section ', 'aria-label="前往第 ')
    segs = re.findall(r'(<span data-type="" itemprop="" class="os-text">)([\s\S]*?)(</span>)', z)
    assert len(segs) == len(items), (len(segs), len(items))
    for (_, _, _), t in zip(segs, items):
        z = z.replace(segs[0][1], '', 0) if False else z
    out = []
    pos = 0
    for (a, old, c), t in zip(segs, items):
        k = z.index(a + old + c, pos)
        out.append(z[pos:k] + a + t + c)
        pos = k + len(a + old + c)
    out.append(z[pos:])
    return ''.join(out)

def head(slug, num, zh):
    return {
        f'title-{slug}': f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>',
        'blk-00001': f'<h2 class="os-title">{zh}</h2>',
    }
