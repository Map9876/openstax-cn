# -*- coding: utf-8 -*-
"""B052 翻译辅助：逐块替换文本节点并保留全部 HTML/MathML 标记。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig

def tr(en, pairs):
    """pairs: [(english, chinese), ...] 仅作用于标签之间的文本节点。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            if a in p:
                p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def tr_span(en, pairs, start, end):
    """先把 start..end 之间的 HTML（含标签）整体取出，在片段内做文本节点替换，再放回。"""
    i = en.find(start)
    j = en.find(end, i) + len(end)
    assert i >= 0 and j > len(end), (start, end)
    seg = en[i:j]
    return en[:i] + tr(seg, pairs) + en[j:]

def tr_fig(en, caption, alt):
    return localize_fig(en, caption_zh=caption, alt_zh=alt)

def common(slug, num, title_zh, objective_zh, page_uuid):
    """标题、学习目标、章节标题三个通用块。"""
    return {
        'title-' + slug: f'<h2 data-type="document-title"><span class="os-number">{num.split("-")[0]}</span> <span class="os-text">{num} {title_zh}</span></h2>',
        'abstract-1': '<p>学完本节后，你将能够：</p>',
        'abstract-2': f'<ul><li>{objective_zh}</li></ul>',
        f'page_{page_uuid}_titlecreatedbycookbook': (
            f'<h2 data-type="document-title" id="page_{page_uuid}_titlecreatedbycookbook" data-rex-keep="true">'
            f'<span class="os-number">{num}</span>\n<span class="os-divider"> </span>\n'
            f'<span data-type="" itemprop="" class="os-text">{title_zh}</span></h2>'
        ),
        'para-00001': '<p id="para-00001">学完本节后，你将能够：</p>',
        'list-00001': f'<ul id="list-00001">\n<li>{objective_zh}</li></ul>',
    }
