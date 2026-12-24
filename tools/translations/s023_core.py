# -*- coding: utf-8 -*-
"""S023 shared helpers: translate prose nodes outside <math> by exact node dictionary."""
import sys, re, json, os

# prose tokens that carry mathematical / notational meaning and stay verbatim
KEEP = {
    '&nbsp;', '.', ',', ':', ';', '(', ')', '[', ']', '=', '+', '−', '-', '×', '÷', '≤', '≥', '≠', '≈', '–',
    '/', '\\', '*', '∙', '≥', '<', '>', '?', '!', '%', '$', '&gt;', '↔', '→',
    'th', 'st', 'nd', 'rd', 'pmt', 'FV', 'PV', 'ADB', 'AGI', 'FICA', 'SSI', 'LCM', 'GCD', 'ROI', 'NORM.DIST',
    'NORM.INV', 'PERCENTILE', 'PERCENTRANK', 'AVERAGE', 'MEDIAN', 'MODE.MULT', 'STDEV', 'PEMDAS', 'TRUE', 'FALSE',
    'P(', 'x.', 'xy', 'y-', '-plane.', '-axis', '-intercept.', '-score,', '-coordinates', '1st term:', '2nd term:',
    '3rd term:', '4th term:', '5th term:', '6th term:', '80th', '9th',
}

def is_verbatim(t):
    return t in KEEP or bool(re.fullmatch(r'[\d.,+$%–−\-×÷=/<>():\[\]*∙!\s]*', t)) or bool(re.fullmatch(r'[A-Za-z]', t))
sys.path.insert(0, 'tools/translations')
from s015_core import prose_nodes, N_all
from s007_core import clean, load, save

BOOK = 'contemporary-mathematics'
SLUGS = '13-chapter-review 13-chapter-test a-co-req-appendix-integer-powers-of-10 answer-key chapter-1 chapter-2 chapter-3 chapter-4 chapter-5 chapter-6 chapter-7 chapter-8'.split()

DICT = {}

def T(*pairs):
    for en, zh in pairs:
        if en in DICT and DICT[en] != zh:
            raise ValueError(f'conflict for {en!r}: {DICT[en]!r} vs {zh!r}')
        DICT[en] = zh

def render(en, bid=''):
    parts, idx = prose_nodes(en)
    out = []
    for i in idx:
        t = parts[i].strip()
        if is_verbatim(t):
            out.append((t, t))
        elif t in DICT:
            out.append((t, DICT[t]))
        else:
            out.append((t, None))
    return out

def report():
    missing = {}
    for s in SLUGS:
        p = f'data/books/{BOOK}/pages/{s}.json'
        if not os.path.exists(p): continue
        for b in load(s)['blocks']:
            for en, zh in render(b['en'], b['id']):
                if zh is None:
                    missing[en] = missing.get(en, 0) + 1
    items = sorted(missing.items(), key=lambda x: (-x[1], x[0]))
    with open('/tmp/s023_missing.tsv', 'w') as f:
        for en, n in items:
            f.write(f'{n}\t{en}\n')
    print('MISSING unique', len(items), 'occurrences', sum(n for _, n in items), 'dict', len(DICT))
    return items

def finish(titles, extra_titles=None):
    """Apply dictionary to all blocks; raise on any missing prose node."""
    for s in SLUGS:
        d = load(s)
        out = {}
        for b in d['blocks']:
            parts, idx = prose_nodes(b['en'])
            zh_list = []
            for i in idx:
                t = parts[i].strip()
                if is_verbatim(t):
                    zh_list.append(t)
                elif t in DICT:
                    zh_list.append(DICT[t])
                else:
                    raise ValueError(f'MISSING {s}/{b["id"]}: {t!r}')
            for j, k in zip(idx, zh_list):
                parts[j] = k
            out[b['id']] = ''.join(parts)
        save(s, titles[s], out)
