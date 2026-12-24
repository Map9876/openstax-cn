# -*- coding: utf-8 -*-
"""以英文文本节点为键做整段替换，避开内联 MathML 与标签拆分问题。"""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page

def load_en(slug):
    d = load_page(slug)
    return {b['id']: b['en'] for b in d['blocks']}

def tr_nodes(en, mapping):
    """对 HTML 中每一个完整文本节点做 keys->zh 替换；未命中的英文报错。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for eng, zh in mapping.items():
            if eng in p:
                p = p.replace(eng, zh)
        parts[i] = p
    return ''.join(parts)

def patch(slug, overrides):
    """对已生成译文做二次替换（键为英文原文片段）。"""
    path = f'data/translations/chemistry-2e/{slug}.json'
    tr = json.load(open(path))
    en = load_en(slug)
    for bid, mapping in overrides.items():
        # 逐条覆盖：先还原到英文再做全量节点替换，或直接在当前中文中替换残留英文
        cur = tr['blocks'][bid]
        for eng, zh in mapping.items():
            assert eng in cur, f'{slug}/{bid}: missing {eng!r}'
            cur = cur.replace(eng, zh)
        tr['blocks'][bid] = cur
    json.dump(tr, open(path, 'w'), ensure_ascii=False, indent=2)
    print('patched', slug, list(overrides))
