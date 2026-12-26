# -*- coding: utf-8 -*-
"""D36-045 全批次翻译装配：标题、图注、列表、表格、关键术语、正文、题库"""
import sys, re, json
sys.path.insert(0, '/tmp/d36_045')
sys.path.insert(0, 'tools/translations')
from d36_045_core import (BOOK, TITLES, HEADINGS, FIGURE_TITLES, clean, cite_aria,
                          text_node, html_para, html_ul, inline_tokens, inline_fill,
                          fig_localize, load, setup, put, finish)
from d36_045_terms import TERM_ZH, LINK_ZH
from d36_045_zh import translate
from fig_titles import FIG_ZH

SLUGS = ('7-1-divisions-of-the-skeletal-system 7-2-the-skull 7-3-the-vertebral-column '
 '7-4-the-thoracic-cage 7-5-embryonic-development-of-the-axial-skeleton 7-key-terms '
 '7-chapter-review 7-interactive-link-questions 7-review-questions 7-critical-thinking-questions '
 '8-introduction 8-1-the-pectoral-girdle 8-2-bones-of-the-upper-limb 8-3-the-pelvic-girdle-and-pelvis '
 '8-4-bones-of-the-lower-limb 8-5-development-of-the-appendicular-skeleton 8-key-terms '
 '8-chapter-review 8-interactive-link-questions 8-review-questions 8-critical-thinking-questions '
 '9-introduction 9-1-classification-of-joints 9-2-fibrous-joints 9-3-cartilaginous-joints '
 '9-4-synovial-joints 9-5-types-of-body-movements 9-6-anatomy-of-selected-synovial-joints '
 '9-7-development-of-joints 9-key-terms 9-chapter-review 9-interactive-link-questions '
 '9-review-questions 9-critical-thinking-questions 10-introduction 10-1-overview-of-muscle-tissues').split()

# 预设精确译文（关键标题、导语、学习目标、图注、题库与核心段落）
OVERRIDES = {}

def load_overrides():
    import os
    p = '/tmp/d36_045/overrides.json'
    if os.path.exists(p):
        return json.load(open(p))
    return {}

def tr_fragment(en):
    """Translate text in HTML fragment preserving inline tags via {{i}} placeholders."""
    toks = inline_tokens(en)
    segs = []
    pos = 0
    for t in toks:
        segs.append(en[pos:t[3]])
        segs.append('{{%d}}' % (len(segs) // 2))
        pos = t[4]
    segs.append(en[pos:])
    plain = ''.join(s.replace('{{%d}}' % i, ' ' + t[2] + ' ') for i, s in enumerate(segs) if False)
    # Build full plain text with inline text included
    parts = []
    pos = 0
    for i, t in enumerate(toks):
        parts.append(en[pos:t[3]])
        parts.append(' [[' + str(i) + ']] ')
        pos = t[4]
    parts.append(en[pos:])
    plain = ''.join(parts)
    zh = translate(plain)
    # re-inject original inline tags with translated inner text
    def repl(m):
        i = int(m.group(1))
        t = toks[i]
        inner = zh_inline_text(t[2])
        return render_token(t, inner)
    zh = re.sub(r'\[\[(\d+)\]\]', repl, zh)
    return cite_aria(zh)

def zh_inline_text(s):
    s = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', s)
    s = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', s)
    return LINK_ZH.get(s, TERM_ZH.get(s, translate(s)))

def render_token(tok, inner):
    tag, attrs, o, _, _ = tok
    if tag == 'a': return '<a' + attrs + '>' + inner + '</a>'
    if tag == 'em': return '<em data-effect="italics">' + inner + '</em>'
    if tag == 'strong': return '<strong>' + inner + '</strong>'
    return '<' + tag + attrs + '>' + inner + '</' + tag + '>'

TABLE_ZH = {
 'tbl-ch08_01': (['', '女性骨盆', '男性骨盆'], [
  ['骨盆重量', '骨盆骨较轻盈、较薄', '骨盆骨较厚、较重'],
  ['骨盆入口形状', '骨盆入口呈圆形或椭圆形', '骨盆入口呈心形'],
  ['小骨盆腔形状', '小骨盆腔较短且较宽', '小骨盆腔较长且较窄'],
  ['耻骨下角', '耻骨下角大于 80 度', '耻骨下角小于 70 度'],
  ['骨盆出口形状', '骨盆出口较圆且较大', '骨盆出口较小'],
 ]),
 'tbl-ch09_01': (['关节类型', '运动', '实例'], [
  ['车轴关节', '单轴关节；允许旋转运动', '寰枢关节（C1–C2 椎骨连接）；近端桡尺关节'],
  ['滑车关节', '单轴关节；允许屈／伸运动', '膝；肘；踝；手指与足趾的指（趾）间关节'],
  ['髁状关节', '双轴关节；允许屈／伸、外展／内收与环转运动', '手指掌指（指节）关节；腕桡腕关节；足趾跖趾关节'],
  ['鞍状关节', '双轴关节；允许屈／伸、外展／内收与环转运动', '拇指第一腕掌关节；胸锁关节'],
  ['平面关节', '多轴关节；允许足内翻与外翻，或脊柱屈、伸与侧屈', '足跗间关节；椎骨上、下关节突之间的连接'],
  ['球窝关节', '多轴关节；允许屈／伸、外展／内收、环转与内／外旋运动', '肩关节与髋关节'],
 ]),
}

def zh_table(en, bid):
    spec = TABLE_ZH.get(bid)
    if not spec: return None
    heads, rows = spec
    out = re.sub(r'(<th scope="col">)\s*([\s\S]*?)\s*(</th>)',
                 lambda m, it=iter(heads): m.group(1) + next(it) + m.group(3), en)
    cells = [c for r in rows for c in r]
    out = re.sub(r'(<td[^>]*>)\s*([\s\S]*?)\s*(</td>)',
                 lambda m, it=iter(cells): m.group(1) + next(it) + m.group(3), out)
    return out

def run(ov=None):
    ov = ov or {}
    for slug in SLUGS:
        d = load(slug)
        setup(d, slug)
        B = {b['id']: b for b in d['blocks']}
        P = ov.get(slug, {})
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
            if bid in P and P[bid]:
                z = P[bid]
                b['zh'] = z if isinstance(z, str) and z.startswith('<') else html_para(bid, z)
                continue
            if tag == 'div' and ('os-figure' in en or 'os-caption' in en):
                m = re.search(r'<span class="os-title" data-type="title">([\s\S]*?)</span>', en)
                cap = FIG_ZH.get(m.group(1).strip()) if m else None
                b['zh'] = fig_localize(en, cap)
                continue
            if tag == 'table':
                b['zh'] = zh_table(en, bid)
                continue
            if tag == 'dl':
                dt = clean(re.search(r'<dt>([\s\S]*?)</dt>', en).group(1))
                dd = clean(re.search(r'<dd\b[^>]*>([\s\S]*?)</dd>', en).group(1))
                zdt = TERM_ZH.get(dt.lower(), TERM_ZH.get(dt, translate(dt)))
                zdd = translate(dd)
                b['zh'] = re.sub(r'(<dt>)[\s\S]*?(</dt>)', lambda m: m.group(1) + zdt + m.group(2), en, count=1)
                b['zh'] = re.sub(r'(<dd\b[^>]*>)[\s\S]*?(</dd>)', lambda m, x=zdd: m.group(1) + x + m.group(2), b['zh'], count=1)
                continue
            if tag in ('ul', 'ol'):
                if b['zh']: continue
                lis = re.findall(r'<li>([\s\S]*?)</li>', en)
                zs = [translate(clean(li)) for li in lis]
                b['zh'] = re.sub(r'(<li>)[\s\S]*?(</li>)', lambda m, it=iter(zs): m.group(1) + next(it) + m.group(2), en)
                continue
            if tag == 'div' and 'data-type="problem"' in en:
                z = tr_fragment(en)
                b['zh'] = z
                continue
            if tag == 'p':
                if b['zh']: continue
                b['zh'] = tr_fragment(en)
                continue
            if b['zh']: continue
            b['zh'] = en
        finish(d, slug)

if __name__ == '__main__':
    run(load_overrides())
