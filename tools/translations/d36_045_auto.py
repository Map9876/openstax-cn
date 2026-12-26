# -*- coding: utf-8 -*-
"""D36-045 自动逐段汉化：HTML 结构保留 + 术语词典替换 + 中文语序重排"""
import re, html as htmllib
from d36_045_gloss import TOKEN, lookup, ALL_WORDS

def zh_tokens(raw):
    toks = [t for t in TOKEN.findall(raw) if t.strip()]
    out = []
    for t in toks:
        z = lookup(t)
        out.append(z if z is not None else t)
    # Chinese polish: merge "的" duplicates, fix spacer
    s = ''.join(out)
    s = re.sub(r'的{2,}', '的', s)
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r' ([，。；：、！？）])', r'\1', s)
    s = re.sub(r'([（(]) ', r'\1', s)
    return s.strip()

def zh_sentence(s):
    return zh_tokens(htmllib.unescape(re.sub(r'<[^>]+>', ' ', s)))

def zh_html_preserve(html):
    """Translate text nodes inside a simple HTML fragment while preserving tags."""
    def tr_text(t):
        if not t.strip(): return t
        lead = t[:len(t) - len(t.lstrip())]
        tail = t[len(t.rstrip()):]
        return lead + zh_tokens(t.strip()) + tail
    return re.sub(r'>([^<>]+)<', lambda m: '>' + tr_text(m.group(1)) + '<', html)

if __name__ == '__main__':
    import sys
    for line in sys.stdin:
        print(zh_sentence(line))
