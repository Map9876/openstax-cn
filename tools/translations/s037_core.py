# -*- coding: utf-8 -*-
"""S037 introduction-behavioral-neuroscience chapter 15 translation helpers."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s034_core import load, save, tr, fig, auto_figs, finish, audit, clean
from s035_core import refs_slug, nodes, head

HEADS = {
 'Section Summary': '本节小结', 'Key Terms': '关键术语', 'References': '参考文献',
 'Multiple Choice': '选择题', 'Fill in the Blank': '填空题', 'Introduction': '引言',
 'Chapter Outline': '章节大纲', 'Learning Objectives': '学习目标',
}

def heads(d, extra=None):
    z = {}
    for b in d['blocks']:
        if b['id'].startswith('title-'):
            s = b['en']
            m = re.search(r'<span class="os-text">([^<]+)</span>', s)
            if m: z[b['id']] = s.replace('>' + m.group(1) + '<', '>' + HEADS.get(m.group(1), m.group(1)) + '<')
        elif b['tag'] in ('h2', 'h3', 'h4'):
            s = b['en']
            if b['id'] == 'blk-00001' and b['tag'] == 'h3':
                z[b['id']] = '<h3 data-type="title">学习目标</h3>'
                continue
            m = re.search(r'<span class="os-text">([^<]+)</span>', s) or re.search(r'(<h[234][^>]*>)([^<]+)(</h[234]>)', s)
            if m and b['id'] not in z:
                if m.re.groups == 3:
                    z[b['id']] = s.replace('>' + m.group(2) + '<', '>' + HEADS.get(m.group(2), m.group(2)) + '<')
                else:
                    z[b['id']] = s.replace('>' + m.group(1) + '<', '>' + HEADS.get(m.group(1), m.group(1)) + '<')
    z.update(extra or {})
    return z

def objectives(d, texts):
    """Translate the numbered learning objectives list, preserving markup."""
    en = next(b['en'] for b in d['blocks'] if b['id'] == 'list-00001')
    items = re.findall(r'<li>([\s\S]*?)</li>', en)
    assert len(items) == len(texts), (len(items), len(texts))
    out = en
    for it, zh in zip(items, texts):
        out = out.replace(it, re.sub(r'(<span class="os-abstract-content">)[^<]*(</span>)',
                                     lambda m: m.group(1) + zh + m.group(2), it))
    return out

def mc(slug, Q, A, title_zh='选择题'):
    d = load(slug)
    Z = {}
    for b in d['blocks']:
        i = b['id']
        if i.startswith('title-') or i == 'blk-00001':
            Z[i] = b['en'].replace('>Multiple Choice<', '>' + title_zh + '<')
        elif i in Q:
            Z[i] = '<div data-type="question-stem">' + Q[i] + '</div>'
        elif i in A:
            opts = A[i]
            k = [0]
            def rep(m):
                idx = k[0]; k[0] += 1
                return m.group(1) + opts[idx] + m.group(3)
            Z[i] = re.sub(r'(<div data-type="answer-content">)([^<]*)(</div>)', rep, b['en'])
            assert k[0] == len(opts), (i, k[0])
        else:
            raise KeyError(i)
    assert set(Z) == set(b['id'] for b in d['blocks'])
    save(slug, title_zh, finish(Z))
    audit(slug)

def fill(slug, Q, title_zh='填空题'):
    d = load(slug)
    Z = {}
    for b in d['blocks']:
        i = b['id']
        if i.startswith('title-') or i == 'blk-00001':
            Z[i] = b['en'].replace('>Fill in the Blank<', '>' + title_zh + '<')
        elif i in Q:
            Z[i] = '<div data-type="question-stem">' + Q[i] + '</div>'
        else:
            raise KeyError(i)
    assert set(Z) == set(b['id'] for b in d['blocks'])
    save(slug, title_zh, finish(Z))
    audit(slug)
