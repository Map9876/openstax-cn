# -*- coding: utf-8 -*-
"""D36-130: Index localization (terms + section titles, preserving HTML structure & links)."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, BOOK

TERM = json.load(open('/tmp/term_zh.json'))
SEC = json.load(open('/tmp/secmap.json'))

def tr_index(en):
    z = en
    def term_repl(m):
        attrs, body = m.group(1), m.group(2)
        plain = H.unescape(re.sub('<[^>]+>', '', body)).strip()
        zh = TERM.get(plain.lower(), plain)
        # preserve <em> inside legal case names by translating whole term
        return f'<span class="os-term"{attrs}>{H.escape(zh)}</span>'
    z = re.sub(r'<span class="os-term"([^>]*)>([\s\S]*?)</span>', term_repl, z)
    def sec_repl(m):
        plain = H.unescape(re.sub('<[^>]+>', '', m.group(1))).strip()
        zh = SEC.get(plain, plain)
        return f'<span class="os-term-section">{H.escape(zh)}</span>'
    z = re.sub(r'<span class="os-term-section">([\s\S]*?)</span>', sec_repl, z)
    z = re.sub(r'aria-label="Go to ([^"]*)"', lambda m: 'aria-label="前往 ' + H.escape(m.group(1), quote=True) + '"', z)
    return z

if __name__ == '__main__':
    slug = 'index'
    d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
    zhmap = {
        'title-index': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">索引</span></h2>',
    }
    for b in d['blocks'][1:]:
        zhmap[b['id']] = tr_index(b['en'])
    apply({'index': zhmap}, {'index': '索引'})
