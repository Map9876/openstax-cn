# -*- coding: utf-8 -*-
"""D36-166 final builder: phrase+word engine, verified glossary, manual sentences, aligned layers."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_166_titles as T
import d36_166_glossary as G
import d36_166_manual as MANUAL
import d36_166_phrase_engine as PE
import d36_166_words as W

BOOK = 'clinical-nursing-skills'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36
TERM = {k.lower(): v for k, v in G.TERMS.items()}

def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

WORD_KEYS = sorted({k for k in W.WORD if k and re.fullmatch(r"[A-Za-z0-9’'\-\.]+", k)}, key=len, reverse=True)
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in WORD_KEYS) + r')(?![A-Za-z])') if WORD_KEYS else None

def translate_plain(text):
    plain = norm(text)
    if plain in MANUAL.SENT: return MANUAL.SENT[plain]
    # Sentence-level split for exact manual matches
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    if len(parts) > 1 and any(norm(p) in MANUAL.SENT for p in parts):
        return ''.join(MANUAL.SENT[norm(p)] if norm(p) in MANUAL.SENT else PE.translate_plain(p) for p in parts)
    s = PE.translate_plain(text)
    if WORD_RE:
        def repl(m):
            k = m.group(1)
            return W.WORD.get(k) or W.WORD.get(k.lower()) or k
        # Only replace tokens that are still English words, never inside URLs/paths (already protected in PE)
        s = WORD_RE.sub(repl, s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'(?<![A-Za-z])(?:and|or|of|to|in|for|with|by)(?![A-Za-z])\s*(?=[，。；：、])', '', s, flags=re.I)
    s = re.sub(r' {2,}', ' ', s)
    for ch in '的是与在为了': s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = PE.PROTECT.sub(stash, en)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01') or not re.search(r'[A-Za-z]{2,}', seg):
            out.append(seg)
        else:
            out.append(translate_plain(seg))
    s = ''.join(out)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return s

def build_dl(en):
    dts = list(re.finditer(r'<dt>([\s\S]*?)</dt>', en))
    dds = list(re.finditer(r'<dd\b[^>]*>([\s\S]*?)</dd>', en))
    if len(dts) != len(dds): return None
    out, last = [], 0
    for dt, dd in zip(dts, dds):
        out.append(en[last:dt.start()])
        key = norm(dt.group(1)).strip().lower()
        pair = TERM.get(key)
        zh_t = pair[0] if isinstance(pair, tuple) else (pair or translate_plain(norm(dt.group(1))))
        if '<em' in dd.group(1) or '<a ' in dd.group(1) or '<math' in dd.group(1):
            zh_d = translate_html(dd.group(1))
        else:
            zh_d = pair[1] if isinstance(pair, tuple) else translate_plain(dd.group(1))
        out.append('<dt>' + zh_t + '</dt><dd>' + zh_d + '</dd>')
        last = dd.end()
    out.append(en[last:])
    zh = ''.join(out).replace('""', '”')
    return zh if re.search(r'[\u4e00-\u9fff]', zh) else None

def fix_term_spans(en, zh):
    en_spans = list(re.finditer(r'(<span[^>]*data-type="term"[^>]*>)([\s\S]*?)(</span>)', en))
    zh_spans = list(re.finditer(r'(<span[^>]*data-type="term"[^>]*>)([\s\S]*?)(</span>)', zh))
    if not en_spans or len(en_spans) != len(zh_spans): return zh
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

def translate_block(b, title_zh):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        zh = PE.translate_html(en)
        return PE.__dict__.get('apply_title', lambda x, y: re.sub(r'(<span[^>]*class="os-text"[^>]*>).*?(</span>)', lambda m: m.group(1) + y + m.group(2), x, count=1, flags=re.S))(zh, title_zh)
    if tag == 'dl' and '<dt>' in en:
        v = build_dl(en)
        if v: return v
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.HEADINGS:
            return re.sub(r'(<span[^>]*class="os-text"[^>]*>).*?(</span>)', lambda m: m.group(1) + T.HEADINGS[plain] + m.group(2), en, count=1, flags=re.S) if '<span class="os-text"' in en else re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda m: m.group(1) + T.HEADINGS[plain] + m.group(2), en, count=1, flags=re.S)
        if plain in MANUAL.SENT:
            return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda m: m.group(1) + MANUAL.SENT[plain] + m.group(2), en, count=1, flags=re.S)
        m = re.fullmatch(r'Figure\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda x: x.group(1) + '图 ' + m.group(1) + x.group(2), en, count=1, flags=re.S)
        m = re.fullmatch(r'Table\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda x: x.group(1) + '表 ' + m.group(1) + x.group(2), en, count=1, flags=re.S)
        return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda x: x.group(1) + translate_plain(plain) + x.group(2), en, count=1, flags=re.S)
    zh = translate_html(en)
    if '<span data-type="term"' in en:
        zh = fix_term_spans(en, zh)
    if 'os-figure' in en or '<figcaption' in en:
        zh = PE.localize_caption(zh)
        zh = PE.localize_attrs(zh)
    elif re.search(r'\b(?:data-alt|alt|aria-label)="[^"]*[A-Za-z]{3,}', zh):
        zh = PE.localize_attrs(zh)
    return zh

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        if not os.path.exists(pp):
            toc = json.load(open(os.path.join(os.path.dirname(PDIR), 'toc.json'), encoding='utf-8'))
            meta = toc['by_slug'][slug]
            title_zh = T.TITLES[slug]
            title_html = f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{title_zh}</span></h2>'
            page = {
                'book': BOOK, 'slug': slug, 'title': {'en': meta['title'], 'zh': title_zh},
                'chapter': meta.get('chapter', ''), 'chapter_title': meta.get('chapter_title', ''),
                'unit': meta.get('unit'),
                'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                'status': 'translated',
                'blocks': [
                    {'id': f'title-{slug}', 'tag': 'h2', 'en': title_html, 'zh': title_html,
                     'text_en': meta['title'], 'text_zh': title_zh},
                    {'id': 'sec-1', 'tag': 'h3', 'en': f'<h3 data-type="title">\n    <span class="os-text">{meta["title"]}</span></h3>',
                     'zh': f'<h3 data-type="title"><span class="os-text">{title_zh}</span></h3>',
                     'text_en': meta['title'], 'text_zh': title_zh},
                ]
            }
            json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        else:
            page = json.load(open(pp, encoding='utf-8'))
        title_zh = T.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh)
            zh = zh.replace('""', '”')
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = PE.clean_text(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(PE.clean_text(z) for z in blocks.values())
        residual = len(re.findall(r'[A-Za-z]{4,}', plain_all))
        report.append((slug, len(blocks), residual))
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = len(os.listdir(PDIR))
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
