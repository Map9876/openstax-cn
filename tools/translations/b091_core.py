# -*- coding: utf-8 -*-
"""B091 biology-2e 第40-41章翻译辅助：保留 OpenStax 标记，逐块写入 books/translations。"""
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

def nodes(en, zh_texts):
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) == len(zh_texts), (len(idx), len(zh_texts), [parts[i] for i in idx])
    for i, t in zip(idx, zh_texts):
        parts[i] = t
    return ''.join(parts)

def title(slug, num, zh):
    return f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>'

def head(slug, num, zh):
    return {
        f'title-{slug}': title(slug, num, zh),
        'blk-00001': f'<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">{zh}</span></h2>',
    }

def p(en, zh):
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + nodes(m.group(2), [zh]) + m.group(3)

def dl(en, term_zh, def_zh):
    parts = re.split(r'(<[^>]+>)', en)
    out, in_dt = [], False
    for x in parts:
        if x.startswith('<'):
            if x.startswith('<dt'): in_dt = True
            elif x.startswith('<dd'): in_dt = False
            out.append(x)
        elif x.strip():
            out.append(term_zh if in_dt else def_zh)
        else:
            out.append(x)
    return ''.join(out)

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

def fig_nodes(en, cap_texts, alt_zh=None):
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    assert m, 'no figcaption'
    z = z[:m.start(2)] + nodes(m.group(2), cap_texts) + z[m.end(2):]
    if alt_zh:
        a = alt_zh.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda mm: mm.group(1) + a + mm.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda mm: mm.group(1) + a + mm.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda mm: mm.group(1) + a + mm.group(2), z)
    return z

def qa(en, num, stem, opts, fig_label=None):
    """Translate problem div preserving structure. num is inside span.os-number."""
    z = en
    if fig_label:
        z = z.replace(f'aria-label="View Figure {fig_label}"', f'aria-label="查看图 {fig_label}"')
        z = z.replace(f'>Figure {fig_label}</a>', f'>图 {fig_label}</a>')
    if num:
        z = re.sub(r'(<span class="os-number">)[^<]*(</span>)', lambda m: m.group(1) + num + m.group(2), z, count=1)
    m = re.search(r'(<p\b[^>]*>)([\s\S]*?)(</p>)', z)
    assert m, en[:120]
    inner = m.group(2)
    tn = [x for x in re.split(r'(<[^>]+>)', inner) if not x.startswith('<') and x.strip()]
    texts = [f'图 {fig_label}', ' ' + stem] if len(tn) > 1 and tn[0].strip().startswith(('Figure', '图')) else [stem]
    z = z[:m.start(2)] + nodes(inner, texts) + z[m.end(2):]
    if opts:
        ol = re.search(r'(<ol\b[^>]*>)([\s\S]*?)(</ol>)', z)
        assert ol, en[:120]
        lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', ol.group(2))
        assert len(lis) == len(opts), (len(lis), len(opts))
        new_ol = ol.group(1) + ''.join(a + o + c for (a, _, c), o in zip(lis, opts)) + ol.group(3)
        z = z[:ol.start()] + new_ol + z[ol.end():]
    return z
