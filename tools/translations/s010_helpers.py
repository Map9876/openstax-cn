# -*- coding: utf-8 -*-
"""S010 helpers for chapter 4 end and chapter 5 translation."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *
from s009_helpers import QP, QS

def H(bid, en_map, zh):
    """Translate a heading block by replacing its inner text/HTML."""
    en = B[bid]
    out = en
    for a, b in en_map.items():
        out = out.replace(a, b)
    return out

HD = {
 'Learning Objectives': '学习目标',
 'Chapter Review': '章节复习',
 'Chapter Test': '章节测试',
 'Projects': '项目实践',
 'Check Your Understanding': '检验理解',
 'Introduction': '引言',
 'Chapter Outline': '本章大纲',
}
HS = {
 'Learning Objectives': '学习目标',
 'Check Your Understanding': '检验理解',
}
for k in ['5.1 Algebraic Expressions','5.2 Linear Equations in One Variable with Applications',
          '5.3 Linear Inequalities in One Variable with Applications','5.4 Ratios and Proportions',
          '5.5 Graphing Linear Equations and Inequalities','5.6 Quadratic Equations In One Variable with Applications',
          '5.7 Functions','5.8 Graphing Functions']:
    HS[k] = k

def hs(en, zh):
    """Translate a heading block, preserving tags and attributes."""
    z = re.sub(r'(<[^>]+>)', '', en).strip()
    return re.sub(r'>([^<]+)<', lambda m: '>'+zh+'<', en, count=1) if z else en.replace(z, zh)

def title2(slug, zh):
    return f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{zh}</span></h2>'

def cook(slug_orig, en, zh):
    return re.sub(r'(<span[^>]*class="os-text"[^>]*>)[^<]*(</span>)', lambda m: m.group(1)+zh+m.group(2), en)
