# -*- coding: utf-8 -*-
"""S046 introduction-computer-science batch translation helpers."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from s034_core import load, save, tr, fig, auto_figs, finish, audit, clean

BOOK = 'introduction-computer-science'

def zhfile(slug):
    return 'data/books/%s/pages/%s.json' % (BOOK, slug)

def save2(slug, title_zh, blocks_zh):
    """Save translation into both layers using full block-id mapping (for re-extracted pages)."""
    p = zhfile(slug)
    d = json.load(open(p, encoding='utf-8'))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh); extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    if title_zh: d['title']['zh'] = title_zh
    for b in d['blocks']:
        z = blocks_zh[b['id']]
        assert isinstance(z, str) and z.strip(), (slug, b['id'])
        b['zh'] = finish_one(z)
        b['text_zh'] = clean(b['zh'])
    d['status'] = 'translated'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    trd = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open('data/translations/%s/%s.json' % (BOOK, slug), 'w', encoding='utf-8') as f:
        json.dump(trd, f, ensure_ascii=False, indent=2)
    print('OK %s: %d blocks' % (slug, len(ids)))
    audit2(slug)

def finish_one(v):
    v = re.sub(r'(>)(Figure |Table |Chapter )([0-9.]+)([^<]*)(<)',
               lambda m: '>' + {'Figure ': '图 ', 'Table ': '表 ', 'Chapter ': '第 '}[m.group(2)]
               + m.group(3) + (' 章' if m.group(2) == 'Chapter ' else '') + m.group(4) + '<', v)
    v = re.sub(r'aria-label="Go to Section ([0-9.]+) [^"]+"', r'aria-label="前往第 \1 节"', v)
    v = re.sub(r'aria-label="前往第 ([0-9.]+) .*?"', r'aria-label="前往第 \1 节"', v)
    v = v.replace('aria-label="Go to ', 'aria-label="前往 ')
    v = v.replace('aria-label="View Figure ', 'aria-label="查看图 ')
    v = v.replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
    v = v.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    v = v.replace('<span class="os-title-label">Concepts In Practice</span>', '<span class="os-title-label">实践中的概念</span>')
    v = v.replace('<span class="os-title-label">Technology in Everyday Life</span>', '<span class="os-title-label">日常生活中的技术</span>')
    v = v.replace('<span class="os-subtitle-label">Performance Profiling</span>', '<span class="os-subtitle-label">性能剖析</span>')
    v = v.replace('<span class="os-subtitle-label">Arranging Invisible Icons in Quadratic Time</span>', '<span class="os-subtitle-label">以平方时间排列隐藏图标</span>')
    v = v.replace('>Chapter Outline<', '>章节大纲<')
    v = v.replace('>Learning Objectives<', '>学习目标<')
    v = v.replace('>Footnotes<', '>脚注<')
    v = v.replace('>Practice Exercises<', '>练习题<')
    v = v.replace('>Problem Set A<', '>习题集 A<')
    v = v.replace('>Problem Set B<', '>习题集 B<')
    v = v.replace('>Thought Provokers<', '>思考题<')
    v = v.replace('>Labs<', '>实验<')
    v = v.replace('>Introduction<', '>导言<')
    v = v.replace('>Data Structure Problems<', '>数据结构问题<')
    v = v.replace('>Graph Problems<', '>图问题<')
    v = v.replace('>Think It Through<', '>深入思考<')
    v = v.replace('>Searching<', '>查找<')
    v = v.replace('>Sorting<', '>排序<')
    v = v.replace('>Hashing<', '>散列<')
    v = v.replace('>Traversal<', '>遍历<')
    v = v.replace('>Minimum Spanning Trees<', '>最小生成树<')
    v = v.replace('>Shortest Paths<', '>最短路径<')
    v = v.replace('>Weighted Shortest Paths for Navigation Directions<', '>用于导航路线规划的带权最短路径<')
    for t in ['(attribution: Copyright Rice University, OpenStax, under CC BY NC-SA 4.0 license)',
              '(attribution: Copyright Rice University, OpenStax, under CC BY-NC-SA 4.0 license)']:
        v = v.replace(t, '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）')
    v = v.replace('</a>).', '</a>）。').replace('</a>),', '</a>），').replace('</a>);', '</a>）；')
    v = v.replace('</span>.', '</span>。').replace('</span>,', '</span>，')
    v = v.replace('</em>,', '</em>，').replace('</em>.', '</em>。')
    v = v.replace('</strong>,', '</strong>，').replace('</strong>.', '</strong>。')
    v = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*(?=[\u4e00-\u9fff（<])', '，', v)
    v = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=[\u4e00-\u9fff<（])', '。', v)
    v = re.sub(r' +', ' ', v).strip()
    return v

def nodes(en, zh_list):
    """Replace each non-empty HTML text node in order with the corresponding Chinese string."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [0]
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip(): continue
        assert idx[0] < len(zh_list), ('too few zh nodes', en[:200])
        parts[i] = zh_list[idx[0]]; idx[0] += 1
    assert idx[0] == len(zh_list), ('node count mismatch', idx[0], len(zh_list))
    return ''.join(parts)

def set_nodes(en, mapping):
    """Replace specific HTML text nodes by (occurrence index) -> zh."""
    parts = re.split(r'(<[^>]+>)', en); idx = [0]
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip(): continue
        if idx[0] in mapping: parts[i] = mapping[idx[0]]
        idx[0] += 1
    return ''.join(parts)

def figmap(slug, captions, title_zh=None, cap_zh=None, alt_zh=None):
    """Translate figure caption/alt nodes while preserving all markup."""
    d = json.load(open(zhfile(slug), encoding='utf-8'))
    out = {}
    for b in d['blocks']:
        if b['tag'] != 'div' or 'os-figure' not in b['en']: continue
        en = b['en']
        m = re.search(r'id="(fig-\d+)"', en)
        fid = m.group(1) if m else None
        # caption map keyed by figure number or block id
        cap = (cap_zh or {}).get(fid) or (cap_zh or {}).get(b['id'])
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
        z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
        z = re.sub(r'aria-label="Go to ([^"]+)"', r'aria-label="前往 \1"', z)
        if cap:
            m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
            assert m2, ('no caption', slug, b['id'])
            z = z[:m2.start(2)] + cap + z[m2.end(2):]
        else:
            m2 = re.search(r'<span class="os-caption">([\s\S]*?)</span>', z)
            if m2 and len(re.findall(r'[A-Za-z]{4,}', m2.group(1))) >= 4:
                print('CAP-REMAIN', slug, b['id'], m2.group(1)[:120])
        if alt_zh and isinstance(alt_zh, dict) and (fid in alt_zh or b['id'] in alt_zh):
            alt = alt_zh.get(fid) or alt_zh[b['id']]
            e = H.escape(alt, quote=True)
            z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
            z = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
            z = re.sub(r'(aria-label="点击放大图片：)[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
        if cap and re.search(r'(data-alt=")[^"]+', z) and len(re.findall(r'[A-Za-z]{4,}', re.search(r'data-alt="([^"]+)"', z).group(1))) >= 4:
            a = re.search(r'data-alt="([^"]+)"', z).group(1)
            z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + '示意图：' + re.sub(r'<[^>]+>', '', cap.split('（来源')[0]).strip().replace('"', '') + m.group(2), z, count=1)
            z = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', lambda m: m.group(1) + '示意图：' + re.sub(r'<[^>]+>', '', cap.split('（来源')[0]).strip().replace('"', '') + m.group(2), z, count=1)
            z = re.sub(r'(aria-label="点击放大图片：)[^"]*(")', lambda m: m.group(1) + '示意图：' + re.sub(r'<[^>]+>', '', cap.split('（来源')[0]).strip().replace('"', '') + m.group(2), z, count=1)
        out[b['id']] = z
    return out

def audit2(slug, min_words=4):
    d = json.load(open('data/translations/%s/%s.json' % (BOOK, slug), encoding='utf-8'))
    bad = []
    for k, v in d['blocks'].items():
        txt = re.sub(r'<[^>]+>', ' ', v)
        words = re.findall(r'[A-Za-z]{4,}', txt)
        if len(words) >= min_words:
            bad.append((k, words[:12]))
    print('AUDIT %s: %d block(s) with English' % (slug, len(bad)))
    for k, w in bad: print('  ', k, w)
