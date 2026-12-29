# -*- coding: utf-8 -*-
"""D36-169: build Chinese page + translation layers for 36 clinical-nursing-skills slugs."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_168_engine as eng
import d36_168_lex as LEX
import d36_169_words as W
import d36_169_titles as T
import d36_169_terms as G

BOOK = 'clinical-nursing-skills'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36

TERM = {}
for k, v in G.TERMS.items():
    TERM[k.lower()] = v
for k, v in LEX.TERM.items():
    kl = k.strip().lower()
    if kl and kl not in TERM:
        TERM[kl] = v
for k, v in LEX.PHRASES.items():
    kl = k.strip().lower()
    if kl and kl not in TERM and isinstance(v, str) and re.search(r'[\u4e00-\u9fff]', v):
        TERM[kl] = v
WORD_KEYS = sorted({k for k in W.WORD if k and re.fullmatch(r"[A-Za-z0-9’'\-\.]+", k)}, key=len, reverse=True)
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in WORD_KEYS) + r')(?![A-Za-z])') if WORD_KEYS else None

LABELS = dict(eng.T.LABELS)
LABELS.update(T.LABELS)

def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def translate_plain(text):
    s = eng.translate_plain(text)
    if WORD_RE:
        s = WORD_RE.sub(lambda m: W.WORD.get(m.group(1)) or W.WORD.get(m.group(1).lower()) or m.group(1), s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = re.sub(r' {2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = eng.PROTECT.sub(stash, en)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01') or not re.search(r'[A-Za-z]{2,}', seg):
            out.append(seg)
        else:
            out.append(translate_plain(seg))
    s = ''.join(out)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    for k, v in LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>',
                      '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>',
                      '<span class="os-title-label" data-type="">' + v + '</span>')
        s = s.replace('<h3 class="os-title" data-type="title"> <span class="os-title-label">' + k + '</span>',
                      '<h3 class="os-title" data-type="title"> <span class="os-title-label">' + v + '</span>')
        s = s.replace('<h4 class="os-title" data-type="title" class="os-subtitle"> <span class="os-title-label">' + k + '</span>',
                      '<h4 class="os-title" data-type="title" class="os-subtitle"> <span class="os-title-label">' + v + '</span>')
    return s

def build_dl(en):
    dts = list(re.finditer(r'<dt>([\s\S]*?)</dt>', en))
    dds = list(re.finditer(r'<dd\b[^>]*>([\s\S]*?)</dd>', en))
    if len(dts) != len(dds):
        return None
    out, last = [], 0
    for dt, dd in zip(dts, dds):
        out.append(en[last:dt.start()])
        key = norm(dt.group(1)).strip().lower()
        pair = TERM.get(key)
        zh_t = pair[0] if isinstance(pair, tuple) else (pair or translate_plain(norm(dt.group(1))))
        if '<em' in dd.group(1) or '<a ' in dd.group(1) or '<math' in dd.group(1):
            zh_d = translate_html(dd.group(1))
        else:
            zh_d = pair[1] if isinstance(pair, tuple) and len(pair) > 1 else translate_plain(dd.group(1))
        out.append('<dt>' + zh_t + '</dt><dd>' + zh_d + '</dd>')
        last = dd.end()
    out.append(en[last:])
    zh = ''.join(out).replace('""', '”')
    return zh if re.search(r'[\u4e00-\u9fff]', zh) else None

def fix_term_spans(en, zh):
    en_spans = list(re.finditer(r'(<span[^>]*data-type="term"[^>]*>)([\s\S]*?)(</span>)', en))
    zh_spans = list(re.finditer(r'(<span[^>]*data-type="term"[^>]*>)([\s\S]*?)(</span>)', zh))
    if not en_spans or len(en_spans) != len(zh_spans):
        return zh
    out, last = [], 0
    for em, zm in zip(en_spans, zh_spans):
        key = norm(em.group(2)).strip().lower()
        pair = TERM.get(key)
        if pair:
            val = pair[0] if isinstance(pair, tuple) else pair
            out.append(zh[last:zm.start(2)])
            out.append(val)
            last = zm.end(2)
        else:
            out.append(zh[last:zm.end()])
            last = zm.end()
    out.append(zh[last:])
    return ''.join(out)

def apply_title(en, title_zh):
    if not title_zh:
        return translate_html(en)
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, en, re.S):
            return re.sub(pat, lambda m: m.group(1) + html.escape(title_zh) + m.group(2), en, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234])',
                  lambda m: m.group(1) + html.escape(title_zh) + m.group(2), en, count=1, flags=re.S)

def translate_block(b, title_zh):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        if 'data-rex-keep="true"' in en and bid.startswith('title-'):
            m = re.search(r'<span class="os-number">([\d.]+)</span>', en)
            if m:
                return apply_title(en, m.group(1) + ' ' + title_zh.split(' ', 1)[-1])
        return apply_title(en, title_zh)
    if tag == 'dl' and '<dt>' in en:
        v = build_dl(en)
        if v:
            return v
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.HEADINGS:
            return apply_title(en, T.HEADINGS[plain])
        if plain.lower() in TERM:
            pair = TERM[plain.lower()]
            return apply_title(en, pair[0] if isinstance(pair, tuple) else pair)
        m = re.fullmatch(r'(Figure|Table)\s*(\d+(?:\.\d+)?)', plain.strip())
        if m:
            return apply_title(en, ('图 ' if m.group(1) == 'Figure' else '表 ') + m.group(2))
        return apply_title(en, translate_plain(plain))
    zh = translate_html(en)
    if not re.search(r'[\u4e00-\u9fff]', zh) and re.search(r'data-type="answer-content"', en):
        return en
    if '<span data-type="term"' in en:
        zh = fix_term_spans(en, zh)
    if 'os-figure' in en or '<figcaption' in en:
        zh = eng.localize_caption(zh)
        zh = eng.localize_attrs(zh)
    elif re.search(r'\b(?:data-alt|alt|aria-label)="[^"]*[A-Za-z]{3,}', zh):
        zh = eng.localize_attrs(zh)
    return zh

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        assert os.path.exists(pp), 'missing page ' + slug
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = T.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh)
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = eng.clean_text(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(eng.clean_text(z) for z in blocks.values())
        residual = len(re.findall(r'[A-Za-z]{4,}', plain_all))
        report.append((slug, len(blocks), residual))
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = len([f for f in os.listdir(PDIR) if f.endswith('.json')])
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = next(b['translated_pages'] for b in reg['books'] if b['slug'] == BOOK)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, lat in report:
        print(f'{slug:58s} {n:3d} blocks, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks')
    print('REGISTRY translated_pages', toc['translated_pages'])

if __name__ == '__main__':
    main()
