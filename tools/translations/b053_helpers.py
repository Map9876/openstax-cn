# -*- coding: utf-8 -*-
"""B053 翻译辅助：保留 HTML/MathML 标记，按文本节点替换，并处理图注与 alt。"""
import re, sys, json
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig

TOKEN = re.compile(r'(<[^>]+>|&\w+;|&#\d+;)')
PROTECT = re.compile(r'[A-Za-z0-9_\[\]()+\-=/.,:\s^°μ×·%>−]+')

def tr(en, pairs):
    """pairs: [(english, chinese), ...]；每个英文片段须完整出现在同一文本节点。"""
    parts = TOKEN.split(en)
    for i, p in enumerate(parts):
        if p.startswith('<') or p.startswith('&') or not p.strip():
            continue
        for a, b in pairs:
            if a in p:
                p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def tr_fig(en, caption, alt=None):
    return localize_fig(en, caption_zh=caption, alt_zh=alt)

def tr_plain_cap(en, caption):
    """替换 <span class="os-caption">...</span> 内容与 Figure 标签。"""
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', lambda m: m.group(1)+caption+m.group(3), en, count=1)
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('aria-label="View Table ', 'aria-label="查看表 ')
    return z

def tr_div(en, pairs):
    """习题 div：替换文本节点并把 aria-label 的 Go to 汉化。"""
    z = tr(en, pairs)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转到第 \1 题"', z)
    return z

def tr_table(en, pairs):
    z = tr(en, pairs)
    return z

def common_title(slug, num, title_zh):
    return {
        'title-' + slug: f'<h2 data-type="document-title"><span class="os-number">{num.split(".")[0]}</span> <span class="os-text">{num} {title_zh}</span></h2>',
    }

def common_section(slug, num, title_zh, objectives):
    d = common_title(slug, num, title_zh)
    d['abstract-1'] = '<p>学完本节后，你将能够：</p>'
    d['abstract-2'] = '<ul>' + ''.join(f'<li>{x}</li>' for x in objectives) + '</ul>'
    d['para-00001'] = '<p id="para-00001">学完本节后，你将能够：</p>'
    d['list-00001'] = '<ul id="list-00001">\n' + '\n'.join(f'<li>{x}</li>' for x in objectives) + '</ul>'
    return d

def glossary(en, pairs):
    """全块文本节点替换（用于术语表/定义列表）。"""
    return tr(en, pairs)

def finish(slug, title_zh, zh):
    d = load_page(slug)
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(zh.keys())
    extra = set(zh.keys()) - set(ids)
    assert not missing and not extra, (slug, 'missing', list(missing)[:10], 'extra', list(extra)[:10])
    save(slug, title_zh, zh)
