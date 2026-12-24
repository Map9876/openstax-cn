# -*- coding: utf-8 -*-
"""B054 翻译核心：精确文本节点替换，保留全部 HTML/MathML 与图片资源。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig

def tr(en, pairs):
    """仅替换标签间文本节点；pairs 为 (英文片段, 中文片段) 有序列表。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            if a in p:
                p = p.replace(a, b, 1)
        parts[i] = p
    return ''.join(parts)

def tr_all(en, pairs):
    """在文本节点中替换所有匹配（对重复出现的相同片段）。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def fig(en, caption_zh, alt_zh=None):
    return localize_fig(en, caption_zh=caption_zh, alt_zh=alt_zh)

def title_block(slug, num, title_zh):
    return f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{title_zh}</span></h2>'

def kicker(title_zh):
    return f'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">{title_zh}</span></h2>'

def common(slug, num, title_zh, objectives, uuid=None):
    z = {
        'title-' + slug: title_block(slug, num.split('-')[0], f'{num} {title_zh}'),
        'abstract-1': '<p>学完本节后，你将能够：</p>',
        'abstract-2': '<ul>' + ''.join(f'<li>{o}</li>' for o in objectives) + '</ul>',
        'para-00001': '<p id="para-00001">学完本节后，你将能够：</p>',
        'list-00001': '<ul id="list-00001">\n' + ''.join(f'<li>{o}</li>' for o in objectives) + '</ul>',
    }
    if uuid:
        z[f'page_{uuid}_titlecreatedbycookbook'] = (
            f'<h2 data-type="document-title" id="page_{uuid}_titlecreatedbycookbook" data-rex-keep="true">'
            f'<span class="os-number">{num}</span>\n<span class="os-divider"> </span>\n'
            f'<span data-type="" itemprop="" class="os-text">{title_zh}</span></h2>'
        )
    return z

def finish(slug, title_zh, zh):
    d = load_page(slug)
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(zh)
    extra = set(zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    save(slug, title_zh, zh)

def tr_seg(en, start, end, pairs):
    """在 start..end 片段（含标记）内做精确文本节点替换。"""
    i = en.find(start)
    assert i >= 0, ('start not found', start[:80])
    j = en.find(end, i + len(start)) if end else i
    if end:
        assert j >= 0, ('end not found', end[:80])
        j += len(end)
    else:
        j = i
    return en[:i] + tr(en[i:j], pairs) + en[j:]

def tr_cross(en, pairs):
    """跨标签文本节点替换：把全部文本节点拼成连续串做替换，再把译文放回首个文本节点，
    保留所有 HTML/MathML 标记与属性。pairs 为 (英文连续文本片段, 中文) 列表。"""
    import re
    spans = []
    for m in re.finditer(r'[^<]+', en):
        spans.append([m.start(), m.end()])
    S = ''.join(en[a:b] for a, b in spans)
    repl = [None] * len(S)
    # 用列表记录替换区间 (start, end, zh)
    changes = []
    for a, b in pairs:
        i = S.find(a)
        if i < 0:
            continue
        changes.append((i, i + len(a), b))
    if not changes:
        return en
    changes.sort()
    # 输出：遍历 spans，对每个 span 计算其字符区间 [cs, ce)，处理覆盖它的 changes
    out = []
    last = 0
    for si, (sa, sb) in enumerate(spans):
        cs, ce = last, last + (sb - sa)
        last = ce
        # 该 span 内的原始文本
        orig = en[sa:sb]
        # 计算该 span 内哪些字符被 change 覆盖
        pieces = []
        pos = cs
        for c0, c1, z in changes:
            if c1 <= cs or c0 >= ce:
                continue
            if c0 > pos:
                pieces.append(orig[pos - cs:c0 - cs])
            if c0 >= cs:
                pieces.append(z)
            pos = max(pos, c1)
        if pos < ce:
            pieces.append(orig[pos - cs:ce - cs])
        out.append(en[last - (sb - sa) - (cs - cs):sa] if False else '')
        # 前置标签：从上一个 span 末尾到本 span 开头
        prev_end = spans[si - 1][1] if si > 0 else 0
        out.append(en[prev_end:sa])
        out.append(''.join(pieces))
    prev_end = spans[-1][1]
    out.append(en[prev_end:])
    return ''.join(out)

def tr_cross(en, pairs):
    """跨标签文本节点替换：按连续文本串匹配，译文写入首个文本节点，其余文本节点清空，
    保留全部 HTML/MathML 标记与属性。"""
    import re
    spans = [(m.start(), m.end()) for m in re.finditer(r'(?<=<)[^<>]+|[^<>]+', en)]
    # 只保留不在标签内的文本节点
    spans = [(m.start(), m.end()) for m in re.finditer(r'[^<>]+', en)
             if not (m.start() > 0 and en[m.start()-1] == '<')]
    S = ''.join(en[a:b] for a, b in spans)
    changes = []
    for a, b in pairs:
        i = S.find(a)
        if i >= 0:
            changes.append((i, i + len(a), b))
    if not changes:
        return en
    changes.sort()
    res = []
    pos = 0
    for c0, c1, z in changes:
        res.append(S[pos:c0]); res.append(z); pos = c1
    res.append(S[pos:])
    newS = ''.join(res)
    out = []
    prev = 0
    idx = 0
    for sa, sb in spans:
        out.append(en[prev:sa])
        ln = sb - sa
        out.append(newS[idx:idx + ln])
        idx += ln
        prev = sb
    out.append(en[prev:])
    return ''.join(out)
