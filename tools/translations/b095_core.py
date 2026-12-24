# -*- coding: utf-8 -*-
"""B095 biology-2e 第44-45章翻译辅助：保留 OpenStax 标记，逐块写入 books/translations。"""
import json, re

BOOK = 'biology-2e'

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
    """Replace text nodes (non-tag split parts) in order, keeping all markup."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) >= len(zh_texts), (len(idx), len(zh_texts), [parts[i][:60] for i in idx])
    for j, t in enumerate(zh_texts):
        parts[idx[j]] = t
    for i in idx[len(zh_texts):]:
        parts[i] = ''
    return ''.join(parts)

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

def ol(en, zh_items):
    m = re.match(r'^(\s*<ol\b[^>]*>)([\s\S]*)(</ol>\s*)$', en)
    assert m, en[:80]
    lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', m.group(2))
    assert len(lis) == len(zh_items), (len(lis), len(zh_items))
    return m.group(1) + ''.join(a + text_nodes(b, [t]) + c for (a, b, c), t in zip(lis, zh_items)) + m.group(3)

def fig(en, caption_zh, alt_zh=None):
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    z, n = re.subn(r'(<span class="os-caption">)([\s\S]*?)(</span>)', lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    assert n == 1, 'no figcaption'
    if alt_zh:
        a = alt_zh.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
    return z

def tab(en, headers, rows):
    """Translate table cell by cell. For each cell give a list of text-node replacements."""
    out, hi, ri = [], 0, 0
    # tokenize into cell segments
    cell_re = re.compile(r'(<(th|td)\b[^>]*>)([\s\S]*?)(</\2>)')
    pos = 0
    for m in cell_re.finditer(en):
        out.append(en[pos:m.start()])
        spec = headers[hi] if m.group(2) == 'th' else rows[ri]
        if m.group(2) == 'th': hi += 1
        else: ri += 1
        assert isinstance(spec, list), spec
        out.append(m.group(1) + text_nodes(m.group(3), spec) + m.group(4))
        pos = m.end()
    out.append(en[pos:])
    assert hi == len(headers) and ri == len(rows), (hi, ri)
    return ''.join(out)

def qa(en, stem, opts=None):
    z = en
    m = re.search(r'(<p\b[^>]*>)([\s\S]*?)(</p>)', z)
    assert m, en[:120]
    inner = m.group(2)
    tn = [x for x in re.split(r'(<[^>]+>)', inner) if not x.startswith('<') and x.strip()]
    texts = [stem]
    if len(tn) > 1 and tn[0].strip().startswith(('Figure', '图')):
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

def dl(en, term_zh, def_zh):
    parts = re.split(r'(<[^>]+>)', en)
    out, in_dt = [], False
    ts = ds = 0
    for x in parts:
        if x.startswith('<'):
            if x.startswith('<dt'): in_dt = True
            elif x.startswith('<dd'): in_dt = False
            out.append(x)
        elif x.strip():
            if in_dt:
                out.append(term_zh[ts]); ts += 1
            else:
                out.append(def_zh[ds]); ds += 1
        else:
            out.append(x)
    assert ts == len(term_zh) and ds == len(def_zh), (ts, ds)
    return ''.join(out)

def head(slug, num, zh):
    return {
        f'title-{slug}': f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>',
        'blk-00001': f'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">{zh}</span></h2>',
    }

def abstract(zh_p, zh_items):
    return {'abstract-1': f'<p>{zh_p}</p>', 'abstract-2': '<ul>' + ''.join(f'<li>{x}</li>' for x in zh_items) + '</ul>'}

def sec_title(en, zh):
    return text_nodes(en, [zh])
