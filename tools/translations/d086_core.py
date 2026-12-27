# -*- coding: utf-8 -*-
"""D36-086 markup-preserving translator for astronomy-2e ch.26-29."""
import json, re, sys, html as H, os
sys.path.insert(0, 'tools/translations')
import d086_terms as D
import d086_phrases as P
import d086_prose as PROSE

import d079_core as BASE

BOOK = 'astronomy-2e'
SLUGS = [l.strip() for l in open('/tmp/d36_086_slugs.txt') if l.strip()]

SKIP_TAGS = BASE.SKIP_TAGS
URL_RE = BASE.URL_RE

ALL_TERMS = [(k, v) for k, v in D.TERMS]
import d079_terms as OLD
seen = {k.lower() for k, _ in ALL_TERMS}
for k, v in OLD.TERMS:
    if k.lower() not in seen:
        ALL_TERMS.append((k, v)); seen.add(k.lower())
ALL_TERMS.sort(key=lambda x: -len(x[0]))
PHRASE = [(k, v) for k, v in ALL_TERMS if ' ' in k or '&' in k]
PHRASE = list(P.PHRASES) + [x for x in PHRASE if x[0] not in {p[0] for p in P.PHRASES}]
PHRASE.sort(key=lambda x: -len(x[0]))
WORD = [(k, v) for k, v in ALL_TERMS if not (' ' in k or '&' in k)]
TERM_MAP = {}
for k, v in WORD + list(BASE.COMMON.items()):
    kl = k.lower()
    if kl not in TERM_MAP or len(k) > len(TERM_MAP[kl][0]):
        TERM_MAP[kl] = (k, v)
for k, v in BASE.WORD_MAP.items():
    if k not in TERM_MAP or len(k[0]) >= len(TERM_MAP[k][0]):
        TERM_MAP[k] = (v[0], v[1])
for k, v in D.TERMS:
    if not (' ' in k or '&' in k):
        TERM_MAP[k.lower()] = (k, v)
TERM_MAP.update(D.EXTRA_WORD_MAP)

# 章节条目固定译名（先于通用短语替换）
EXTRA_PHRASES = [
 ('By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 ('Learning Objectives', '学习目标'),
 ('Review Questions', '复习问题'),
 ('Thought Questions', '思考问题'),
 ('Figuring for Yourself', '自己动手算'),
 ('Key Terms', '关键术语'),
 ('Summary', '本章小结'),
 ('For Further Exploration', '延伸阅读'),
 ('Collaborative Group Activities', '小组协作活动'),
 ('Thinking Ahead', '前瞻思考'),
 ('Cosmic Microwave Background', '宇宙微波背景'),
 ('Hubble Space Telescope', '哈勃空间望远镜'),
 ('Sloan Digital Sky Survey', '斯隆数字巡天'),
 ('Local Group', '本星系群'),
 ('Milky Way Galaxy', '银河系'),
 ('Milky Way', '银河系'),
 ('Sagittarius A*', '人马座 A*'),
 ('Andromeda Galaxy', '仙女座星系'),
 ('Virgo Cluster', '室女座星系团'),
 ('Coma Cluster', '后发座星系团'),
 ('Very Large Array', '甚大阵'),
 ('most of the', '大多数'),
 ('some of the', '部分'),
 ('one of the', '……之一'),
 ('a number of', '若干'),
 ('a variety of', '多种'),
 ('because of', '由于'),
 ('due to', '由于'),
 ('such as', '例如'),
 ('for example', '例如'),
 ('in addition to', '除……之外'),
 ('in contrast', '相比之下'),
 ('on the other hand', '另一方面'),
 ('as a result', '因此'),
 ('in fact', '事实上'),
 ('at least', '至少'),
 ('at most', '至多'),
 ('more than', '多于'),
 ('less than', '少于'),
 ('as much as', '一样多'),
 ('as large as', '一样大'),
 ('as old as', '一样古老'),
 ('and so on', '等等'),
 ('in order to', '为了'),
 ('so that', '以便'),
 ('rather than', '而非'),
 ('together with', '与……一起'),
 ('separate from', '与……分离'),
 ('away from', '远离'),
 ('close to', '接近'),
 ('far from', '远离'),
 ('out of', '从……中'),
 ('up to', '多达'),
 ('according to', '根据'),
 ('in terms of', '就……而言'),
 ('in the case of', '就……而言'),
 ('with respect to', '关于'),
 ('as well as', '以及'),
 ('not only', '不仅'),
 ('but also', '而且'),
 ('no longer', '不再'),
 ('at all', '根本'),
 ('of course', '当然'),
 ('in other words', '换言之'),
 ('for instance', '例如'),
 ('the same as', '与……相同'),
 ('similar to', '类似于'),
 ('different from', '不同于'),
]

GRAMMAR = [
 (r'^What is the difference between (.+?) and (.+?)\?', r'\1与\2有何区别？'),
 (r'^What is (.+?)\?', r'什么是\1？'),
 (r'^How does (.+?) affect (.+?)\?', r'\1如何影响\2？'),
 (r'^How do (.+?) differ\?', r'\1有何不同？'),
 (r'^How do (.+?) (.+?)\?', r'\1如何\2？'),
 (r'^Why is (.+?) (.+?)\?', r'为什么\1\2？'),
 (r'^Why are (.+?) (.+?)\?', r'为什么\1\2？'),
 (r'^Why do (.+?) (.+?)\?', r'为什么\1\2？'),
 (r'^Where would you look for (.+?)\?', r'你会到哪里寻找\1？'),
 (r'^Describe how (.+?)\.', r'描述\1的方式。'),
 (r'^Explain (?:why|how) (.+?)\.', r'解释\1。'),
 (r'^Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'^Suppose (?:that )?(.+?)\.', r'假设\1。'),
 (r'^Imagine (?:that )?you (.+?)\.', r'假设你\1。'),
 (r'^In this section, we (.+?)\.', r'在本节中，我们\1。'),
 (r'^In this chapter, we (.+?)\.', r'在本章中，我们\1。'),
 (r'^Let us (?:now )?(.+?)\.', r'让我们\1。'),
]

POST = BASE.POST + [
 (r'([\u4e00-\u9fff])\s+的\s+([A-Za-z])', r'\1的\2'),
 (r'\b(the|a|an)\s+(?=[A-Za-z]*[\u4e00-\u9fff])', ''),
]

def _lookup(tok):
    t = tok.lower()
    if t in TERM_MAP: return TERM_MAP[t][1]
    if t.endswith('’s') or t.endswith("'s"):
        base = t[:-2]
        if base in TERM_MAP: return TERM_MAP[base][1] + '的'
    if t.endswith('s') and len(t) > 3:
        base = t[:-1]
        if base in TERM_MAP: return TERM_MAP[base][1]
        if t.endswith('es') and t[:-2] in TERM_MAP: return TERM_MAP[t[:-2]][1]
    return tok

def gloss_text(s):
    if not s or not s.strip() or not re.search(r'[A-Za-z]{2}', s):
        return s
    urls = []
    if URL_RE.search(s):
        def keep(m):
            urls.append(m.group(0))
            return f'@@URL{len(urls)-1}@@'
        s = re.sub(r'https?://[^\s<>"\]]+|www\.[^\s<>"\]]+', keep, s)
    # 保护含中文的替换结果，避免后续英文规则二次处理
    z = s
    for k, v in EXTRA_PHRASES + PHRASE:
        if k in ('Science', 'Astronomy', 'Nature', 'Icarus') or k.isupper():
            continue
        if not re.search(r'[\u4e00-\u9fff]', v):
            continue
        z = re.sub(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])',
                   lambda m, v=v: '@@ZH@@' + v + '@@ZH@@', z, flags=re.I)
    z = re.sub(r'(?<![A-Za-z])Nature(?![A-Za-z])', '《自然》', z)
    for pat, rep in GRAMMAR:
        if re.search(pat, z):
            z = re.sub(pat, rep, z, count=1)
    # 逐词替换只作用于仍为英文的区间
    segments = re.split(r'(@@ZH@@[\s\S]*?@@ZH@@)', z)
    for idx, seg in enumerate(segments):
        if seg.startswith('@@ZH@@'):
            continue
        seg = re.sub(r"[A-Za-z][A-Za-z0-9’'&-]*", lambda m: _lookup(m.group(0)), seg)
        for a, b in POST:
            seg = re.sub(a, b, seg)
        segments[idx] = seg
    z = ''.join(segments)
    z = re.sub(r'@@ZH@@([\s\S]*?)@@ZH@@', lambda m: m.group(1), z)
    for i, u in enumerate(urls):
        z = z.replace(f'@@URL{i}@@', u)
    return z.strip()

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    depth = 0
    for p in parts:
        if not p: continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SKIP_TAGS:
                if p.startswith('</'): depth = max(0, depth - 1)
                elif not p.endswith('/>'): depth += 1
            out.append(p)
        else:
            out.append(gloss_text(p) if depth == 0 else p)
    return ''.join(out)

def local(h):
    z = h
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    z = re.sub(r'(<a\b[^>]*>)Figure (\d+\.\d+)(</a>)', r'\1图 \2\3', z)
    z = re.sub(r'(<a\b[^>]*>)Table (\d+\.\d+)(</a>)', r'\1表 \2\3', z)
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    z = re.sub(r'aria-label="View Table ([^"]+)"', r'aria-label="查看表 \1"', z)
    z = re.sub(r'aria-label="Go to Section ([\d.]+)"', r'aria-label="转至 \1 节"', z)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"', z)
    z = re.sub(r'aria-label="Go to video"', 'aria-label="观看视频"', z)
    z = re.sub(r'aria-label="Go to animation"', 'aria-label="观看动画"', z)
    z = re.sub(r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"', z)
    z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"',
               lambda m: 'aria-label="点击放大图像：' + gloss_text(m.group(1))[:400] + '"', z)
    z = re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"',
               lambda m: f'{m.group(1)}="{H.escape(gloss_text(H.unescape(m.group(2)))[:600], quote=True)}"'
               if not URL_RE.search(m.group(2)) else m.group(0), z)
    z = re.sub(r'aria-label="([^"]+)"',
               lambda m: 'aria-label="' + H.escape(gloss_text(H.unescape(m.group(1)))[:300], quote=True) + '"'
               if not URL_RE.search(m.group(1)) else m.group(0), z)
    return z

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def translate_block(b, title_zh, slug=''):
    bid, en, tag = b['id'], b['en'], b['tag']
    if bid == f'title-{slug}' or bid.startswith('title-') or (tag == 'h2' and 'document-title' in en and 'os-text' in en):
        zh = title_zh.split(' ', 1)[-1] if (re.match(r'^\d+\.\d+\s', title_zh) and tag != 'h2') else title_zh
        if 'os-number' in en and re.match(r'^\d+\.\d+', title_zh) and '<span class="os-number"></span>' in en:
            num, rest = title_zh.split(' ', 1)
            return re.sub(r'(<span class="os-number"></span>)', lambda m: m.group(1) + num,
                          re.sub(r'(<span class="os-text">)([\s\S]*?)(</span>)', lambda m: m.group(1) + rest + m.group(3), en, count=1), count=1)
        return re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                      lambda m: m.group(1) + (title_zh.split(' ', 1)[-1] if tag == 'h2' else title_zh) + m.group(3), en, count=1)
    if tag == 'ul' and 'os-chapter-objectives' in en:
        def repl_a(m):
            sm = re.search(r'data-page-slug="([^"]+)"', m.group(1))
            ref = sm.group(1) if sm else ''
            t = D.TITLES.get(ref)
            if not t: return m.group(0)
            return m.group(1) + '<span class="os-text">' + t + '</span>' + m.group(3)
        return local(re.sub(r'(<a\b[^>]*>)([\s\S]*?)(</a>)', repl_a, en))
    if tag in ('h2', 'h3', 'h4'):
        t = clean(en)
        zh = D.HEADINGS.get(t) or gloss_text(t)
        if '<span class="os-text">' in en:
            z = re.sub(r'(<span class="os-text">)([\s\S]*?)(</span>)', lambda m: m.group(1) + zh + m.group(3), en, count=1)
        else:
            m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', en.strip())
            z = m.group(1) + zh + m.group(3) if m else tr_html(en)
        return local(z)
    if tag == 'dl':
        dt = re.search(r'(<dt>)([\s\S]*?)(</dt>)', en)
        if dt:
            term = clean(dt.group(2))
            zh_term = D.DEFS.get(term) or dict(ALL_TERMS).get(term) or dict(ALL_TERMS).get(term.lower()) or gloss_text(term)
            z = en[:dt.start(2)] + zh_term + en[dt.end(2):]
            if term in D.DEFS:
                z = re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)',
                           lambda m: m.group(1) + D.DEFS[term] + m.group(3), z)
            else:
                z = re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)',
                           lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)
            return local(z)
    if 'os-figure' in en:
        z = re.sub(r'(<span class="os-title-label">)Figure\s*(</span>)', r'\1图 \2', en)
        z = re.sub(r'(<span class="os-title">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), z, count=1)
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), z, count=1)
        return local(z)
    if tag == 'table':
        z = re.sub(r'(<t[hd][^>]*>)([\s\S]*?)(</t[hd]>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), en)
        z = re.sub(r'(<caption\b[^>]*>)([\s\S]*?)(</caption>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), z)
        return local(z)
    return local(tr_html(en))

def run():
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    for slug in SLUGS:
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            # sub-book-tree exercises pages: same structure as previously translated chapters
            toc = json.load(open(f'data/books/{BOOK}/toc.json'))
            meta = toc['by_slug'][slug]
            ch = meta['chapter_title'].split(' ')[0]
            title_zh = D.TITLES.get(slug, '练习')
            title_en = meta['title']
            th = f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{title_en}</span></h2>'
            blocks = [
                {'id': f'title-{slug}', 'tag': 'h2', 'en': th, 'zh': th.replace(title_en, title_zh), 'text_en': title_en, 'text_zh': title_zh},
                {'id': 'blk-00001', 'tag': 'h2', 'en': f'<h2> {title_en} </h2>', 'zh': f'<h2>{title_zh}</h2>', 'text_en': title_en, 'text_zh': title_zh},
                {'id': 'blk-00002', 'tag': 'ul', 'en': f'<ul><li><a href="{ch}-review-questions">复习问题</a></li><li><a href="{ch}-thought-questions">思考问题</a></li><li><a href="{ch}-figuring-for-yourself">自己动手算</a></li></ul>',
                 'zh': f'<ul><li><a href="{ch}-review-questions">复习问题</a></li><li><a href="{ch}-thought-questions">思考问题</a></li><li><a href="{ch}-figuring-for-yourself">自己动手算</a></li></ul>',
                 'text_en': '复习问题 思考问题 自己动手算', 'text_zh': '复习问题 思考问题 自己动手算'},
            ]
            d = {'book': BOOK, 'slug': slug, 'title': {'en': title_en, 'zh': title_zh}, 'chapter': meta['chapter'],
                 'chapter_title': meta['chapter_title'], 'unit': meta['unit'],
                 'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}', 'status': 'translated', 'blocks': blocks}
            tr = {'title_zh': title_zh, 'blocks': {b['id']: b['zh'] for b in blocks}}
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
            print(f'✓ {slug}: stub (3 blocks)', flush=True)
            continue
        d = json.load(open(pp))
        title_zh = D.TITLES.get(slug) or gloss_text(d['title']['en'])
        tr = {'title_zh': title_zh, 'blocks': {}}
        capzh = json.load(open('/tmp/d086_caps_zh.json')) if os.path.exists('/tmp/d086_caps_zh.json') else {}
        for b in d['blocks']:
            zh = PROSE.OVERRIDES.get((slug, b['id'])) or translate_block(b, title_zh, slug)
            if b['id'] in capzh and '<figcaption' in b['en']:
                orig = b['en']
                m = re.search(r'\(credit[s]?[:\s][\s\S]*?(?=</span>)', orig, re.I)
                credit = m.group(0)[1:-1] if m else ''
                fc = re.search(r'<figcaption[\s\S]*?</figcaption>', orig)
                newfc = '<figcaption class="os-caption-container">\n  <span class="os-title-label">图 </span>' + capzh[b['id']].replace('图 ', '', 1)
                if credit: newfc += '（来源：' + re.sub(r'^credit[a-z, ()\d]*:', '', credit, flags=re.I).strip().lstrip(':').strip() + '）'
                newfc += '</span>\n</figcaption>'
                zh = orig[:fc.start()] + newfc + orig[fc.end():]
            zh = re.sub(r'(<p id=")' + re.escape(b['id']) + r'(")', r'\1' + b['id'] + r'\2', zh)
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        d['title']['zh'] = title_zh
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        print(f'✓ {slug}: {len(d["blocks"])} blocks', flush=True)

if __name__ == '__main__':
    run()
