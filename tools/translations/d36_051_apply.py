# -*- coding: utf-8 -*-
"""D36-051 全批次翻译装配：标题、图注、表格、术语、正文与题库"""
import sys, re, json, html as htmllib
sys.path.insert(0, 'tools/translations')
from d36_051_core import (BOOK, TITLES, HEADINGS, FIG_TITLES, clean, cite_aria,
                          text_node, html_para, html_ul, fig_localize, inline_tokens,
                          inline_fill, load, setup, put, finish)
from d36_051_terms import TERM_ZH
from d36_051_zh import translate
from d36_051_patch import polish

PATTERNS = [
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'After studying this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'Which of the following is not (.+?)\?', r'以下哪项不是\1？'),
 (r'Which of the following is (.+?)\?', r'以下哪项\1？'),
 (r'Which of the following (.+?)\?', r'以下哪项\1？'),
 (r'What is the (.+?)\?', r'\1是什么？'),
 (r'What are the (.+?)\?', r'\1有哪些？'),
 (r'Why is (.+?)\?', r'为什么\1？'),
 (r'How does (.+?)\?', r'\1如何？'),
 (r'Where is (.+?)\?', r'\1位于何处？'),
 (r'True or false: (.+?)\.', r'判断正误：\1。'),
]

def tr_text(s):
    if not s or not s.strip():
        return s
    lead = s[:len(s) - len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    return lead + translate(s.strip()) + tail

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    for p in parts:
        if p.startswith('<'):
            out.append(cite_aria(p))
        else:
            out.append(tr_text(p))
    return ''.join(out)

def tr_fig(en, title_zh=None):
    m = re.search(r'<span class="os-title" data-type="title">([\s\S]*?)</span>', en)
    if m and title_zh is None:
        t = clean(m.group(1))
        title_zh = FIG_TITLES.get(t, HEADINGS.get(t, translate(t)))
    cm = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    cap = tr_html(cm.group(2)) if cm else None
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

SLUGS = list(TITLES.keys())

def run(slugs=None):
    for slug in (slugs or SLUGS):
        d = load(slug)
        setup(d, slug)
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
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
            elif tag == 'div':
                b['zh'] = tr_html(en)
            else:
                b['zh'] = tr_html(en)
        for b in d['blocks']:
            if b['zh']:
                b['zh'] = polish(b['zh'])
        finish(d, slug)

if __name__ == '__main__':
    run(sys.argv[1:] or None)
