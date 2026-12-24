# -*- coding: utf-8 -*-
"""B088 biology-2e 第37-38章翻译辅助：保留 OpenStax 标记，逐块写入 books/translations。"""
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
    """按文本节点顺序替换整段 HTML 中的英文文本，完整保留标签、属性与链接。"""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) == len(zh_texts), (len(idx), len(zh_texts), [parts[i] for i in idx])
    for i, t in zip(idx, zh_texts):
        parts[i] = t
    return ''.join(parts)

def fig(en, caption_zh, alt_zh=None):
    """翻译图注与 alt/aria-label，保留全部标记。"""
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
    """替换图注内的文本节点（保留 <em>/<sub> 等标签）并本地化 alt/aria-label。"""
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

def dl(en, term_zh, def_zh):
    parts = re.split(r'(<[^>]+>)', en)
    out, in_dt = [], False
    for p in parts:
        if p.startswith('<'):
            if p.startswith('<dt'): in_dt = True
            elif p.startswith('<dd'): in_dt = False
            out.append(p)
        elif p.strip():
            out.append(term_zh if in_dt else def_zh)
        else:
            out.append(p)
    return ''.join(out)

def tbl(en, texts):
    return nodes(en, texts)

def p(en, zh):
    """替换 <p ...>...</p> 的正文文本节点，保留属性。"""
    m = re.match(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + nodes(m.group(2), [zh]) + m.group(3)
