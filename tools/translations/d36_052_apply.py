# -*- coding: utf-8 -*-
"""D36-052 通用装配：标题、图注、表格、术语、正文与题库"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d36_052_core import (BOOK, TITLES, HEADINGS, FIG_TITLES, clean, cite_aria,
                          text_node, html_para, fig_localize, inline_tokens, inline_fill,
                          load, setup, put, finish)
from d36_052_terms import TERM_ZH
from d36_052_zh import translate
from d36_052_patch import polish

def tr_text(s):
    if not s or not s.strip():
        return s
    lead = s[:len(s) - len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    return lead + translate(s.strip()) + tail

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    return ''.join(cite_aria(p) if p.startswith('<') else tr_text(p) for p in parts)

def tr_fig(en, title_zh=None):
    m = re.search(r'<span class="os-title" data-type="title">([\s\S]*?)</span>', en)
    if m and title_zh is None:
        t = clean(m.group(1))
        title_zh = FIG_TITLES.get(t, HEADINGS.get(t, translate(t)))
    capm = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    cap = tr_html(capm.group(2)) if capm else None
    return fig_localize(en, title_zh, cap)

def tr_table(en):
    return tr_html(en)

def tr_dl(en, bid):
    dt = re.search(r'<dt>([\s\S]*?)</dt>', en)
    dd = re.search(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', en)
    if not dt or not dd:
        return tr_html(en)
    term = clean(dt.group(1))
    zh_term = TERM_ZH.get(term, TERM_ZH.get(term.lower(), translate(term)))
    return re.sub(r'(<dt>)[\s\S]*?(</dt>)', lambda m: m.group(1) + zh_term + m.group(2), en, count=1).replace(
        dd.group(0), dd.group(1) + tr_html(dd.group(2)) + dd.group(3), 1)

def tr_list(en, bid):
    return re.sub(r'(<li>)([\s\S]*?)(</li>)', lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), en)

def run(slugs=None):
    for slug in (slugs or list(TITLES.keys())):
        if slug == 'index':
            continue
        d = load(slug)
        for b in d['blocks']:
            b['zh'] = ''
        setup(d, slug)
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
            if b['zh']:
                continue
            if tag == 'div' and 'os-figure' in en:
                b['zh'] = tr_fig(en)
            elif tag == 'table':
                b['zh'] = tr_table(en)
            elif tag == 'dl':
                b['zh'] = tr_dl(en, bid)
            elif tag in ('ul', 'ol'):
                b['zh'] = tr_list(en, bid)
            elif tag == 'p':
                b['zh'] = tr_html(en)
            elif tag in ('h2', 'h3', 'h4'):
                txt = clean(en)
                b['zh'] = text_node(en, HEADINGS.get(txt, translate(txt)))
            else:
                b['zh'] = tr_html(en)
        for b in d['blocks']:
            if b['zh']:
                b['zh'] = polish(b['zh'])
        finish(d, slug)

if __name__ == '__main__':
    run(sys.argv[1:] or None)
