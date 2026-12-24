# -*- coding: utf-8 -*-
"""B081 biology-2e 第29章翻译辅助：保留 OpenStax 标记，逐块写入 books/translations。"""
import json, re, sys

BOOK = 'biology-2e'
sys.path.insert(0, 'tools/translations')
from fig_helpers import localize_fig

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

def tr(en, pairs):
    """仅替换标签之间的文本节点，保留全部 HTML/MathML 标记。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            if a in p:
                p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def fig(en, caption_zh, alt_zh=None):
    return localize_fig(en, caption_zh=caption_zh, alt_zh=alt_zh)

def fig_caps(en, caps, alts=None):
    """按 os-caption 逐段替换（保留 <span>/<em> 等标签结构）。"""
    z = en
    # 替换 Figure 标签
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    assert m, 'no figcaption'
    cap = m.group(2)
    for a, b in caps:
        assert a in cap, (a, cap)
        cap = cap.replace(a, b)
    z = z[:m.start(2)] + cap + z[m.end(2):]
    if alts:
        z = re.sub(r'(data-alt=")[^"]*(")', lambda mm: mm.group(1) + alts.replace('"', '&quot;') + mm.group(2), z, count=1)
        z = re.sub(r'(alt=")[^"]*(")', lambda mm: mm.group(1) + alts.replace('"', '&quot;') + mm.group(2), z, count=1)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda mm: mm.group(1) + alts.replace('"', '&quot;') + mm.group(2), z, count=1)
    return z

def dl(en, term_zh, def_zh):
    """翻译 <dl> 的 <dt> 与 <dd> 文本，保留属性。"""
    parts = re.split(r'(<[^>]+>)', en)
    out = []
    in_dt = False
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

def nodes(en, zh_texts):
    """按文本节点顺序替换整段 HTML 中的英文文本，完整保留标签、属性与链接。"""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    assert len(idx) == len(zh_texts), (len(idx), len(zh_texts), [parts[i] for i in idx])
    for i, t in zip(idx, zh_texts):
        parts[i] = t
    return ''.join(parts)

def fig_nodes(en, cap_texts, alt_zh=None, strip_term=False):
    """替换图片块中的图注文本节点（可选同时替换 alt/aria-label）。"""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    if not re.search(r'<span class="os-caption">', z):
        z = z.replace('<figcaption>', '<figcaption><span class="os-caption">').replace('</figcaption>', '</span></figcaption>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    assert m, 'no figcaption'
    cap = m.group(2)
    if strip_term:
        cap = re.sub(r'</?span[^>]*>', '', cap)
    cap_zh = nodes(cap, cap_texts) if cap_texts else cap
    z = z[:m.start(2)] + cap_zh + z[m.end(2):]
    if alt_zh:
        a = alt_zh.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda mm: mm.group(1) + a + mm.group(2), z, count=1)
        z = re.sub(r'(alt=")[^"]*(")', lambda mm: mm.group(1) + a + mm.group(2), z, count=1)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda mm: mm.group(1) + a + mm.group(2), z, count=1)
    return z
