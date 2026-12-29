# -*- coding: utf-8 -*-
"""Restore MathML variables and localize <mtext> annotations from the Spanish source."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_137_core import BOOK, ROOT, PDIR, TDIR, SLUGS, CLEAN, MTEXT
from d36_137_run import clean_spanish

MATH_RE = re.compile(r'<math[^>]*>[\s\S]*?</math>')

def restore_math(h, en):
    em = MATH_RE.findall(en)
    zm = MATH_RE.findall(h)
    if len(em) != len(zm):
        return h
    out = []
    last = 0
    for src, m in zip(em, MATH_RE.finditer(h)):
        out.append(h[last:m.start()])
        cur = m.group(0)
        emi = re.findall(r'<mi[^>]*>(.*?)</mi>', src, re.S)
        zmi = re.findall(r'<mi[^>]*>(.*?)</mi>', cur, re.S)
        if len(emi) == len(zmi):
            emi = list(emi)
            it = iter(emi)
            cur = re.sub(r'(<mi[^>]*>)(.*?)(</mi>)',
                         lambda x: x.group(1) + next(it, x.group(2)) + x.group(3),
                         cur, flags=re.S)
        emt = re.findall(r'<mtext[^>]*>(.*?)</mtext>', src, re.S)
        zmt = re.findall(r'<mtext[^>]*>(.*?)</mtext>', cur, re.S)
        if len(emt) == len(zmt) and emt:
            it2 = iter(emt)
            cur = re.sub(r'(<mtext[^>]*>)(.*?)(</mtext>)',
                         lambda x: x.group(1) + MTEXT.get(next(it2, x.group(2)), x.group(2)) + x.group(3),
                         cur, flags=re.S)
        out.append(clean_spanish(cur))
        last = m.end()
    out.append(h[last:])
    return ''.join(out)

def apply():
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        tp = os.path.join(TDIR, slug + '.json')
        if not os.path.exists(pp): continue
        d = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in d['blocks']:
            b['zh'] = restore_math(b['zh'], b['en'])
            b['text_zh'] = CLEAN(b['zh'])
            tr['blocks'][b['id']] = b['zh']
        with open(pp, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, indent=2)
        with open(tp, 'w', encoding='utf-8') as f: json.dump(tr, f, ensure_ascii=False, indent=2)
    print('math restored')

if __name__ == '__main__': apply()
