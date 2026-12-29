# -*- coding: utf-8 -*-
"""D36-176: build Chinese page/translation layers for 36 college-algebra quota slugs."""
import json, os, re, sys, glob, collections, html
sys.path.insert(0, 'tools/translations')
import d36_176_engine as eng
import d36_176_lex as LEX
import d36_176_titles as T
import d36_176_glossary as G
import d36_176_sentences as SENT

BOOK = 'college-algebra'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36
CLEAN = eng.clean_text

# 1. Mine corpus: exact stable block id / English plaintext -> Chinese HTML
def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

def latin4(s):
    return len(re.findall(r'[A-Za-z]{4,}', norm(s)))

TEXT_ZH = {}
ID_ZH = {}
ORDER = [
 ('algebra-and-trigonometry-2e', 0),
 ('algebra-and-trigonometry', 0),
 ('calculus-volume-1', 0),
 ('contemporary-mathematics', 0),
 ('college-algebra', 0),
 ('algebra-and-trigonometry-2e', 8),
 ('algebra-and-trigonometry', 8),
 ('calculus-volume-1', 8),
 ('contemporary-mathematics', 8),
 ('college-algebra', 25),
]
for bk, maxlat in ORDER:
    for f in glob.glob(f'data/translations/{bk}/*.json'):
        slug = os.path.basename(f)[:-5]
        pp = f'data/books/{bk}/pages/{slug}.json'
        if not os.path.exists(pp): continue
        try:
            p = json.load(open(pp, encoding='utf-8'))
            t = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        blocks = t.get('blocks')
        if not isinstance(blocks, dict): continue
        by = {b['id']: b for b in p['blocks']}
        for bid, v in blocks.items():
            if not isinstance(v, str) or not re.search(r'[\u4e00-\u9fff]', v) or not (0 < len(v)): continue
            if latin4(v) > maxlat: continue
            if bid not in by: continue
            e = by[bid]['en']
            pe = norm(e)
            if pe and len(pe) >= 12 and pe not in TEXT_ZH: TEXT_ZH[pe] = v
            if e not in TEXT_ZH: TEXT_ZH[e] = v
            if (maxlat <= 8 and not re.match(r'^blk-\d+$', bid)
                    and 'titlecreatedbycookbook' not in bid and bid not in ID_ZH):
                ID_ZH[bid] = v

# 2. Phrase dictionary from clean sentence pairs across math corpus
PHRASE_ZH = collections.defaultdict(collections.Counter)
def split_e(s): return [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])', s) if x.strip()]
def split_z(s): return [x.strip() for x in re.split(r'(?<=[。！？])\s*', s) if x.strip()]
for bk, _ in ORDER[1:]:
    for f in glob.glob(f'data/translations/{bk}/*.json'):
        slug = os.path.basename(f)[:-5]
        pp = f'data/books/{bk}/pages/{slug}.json'
        if not os.path.exists(pp): continue
        try:
            p = json.load(open(pp, encoding='utf-8'))
            t = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        bd = t.get('blocks')
        if not isinstance(bd, dict): continue
        by = {b['id']: b for b in p['blocks']}
        for bid, v in bd.items():
            if not isinstance(v, str) or bid not in by or '<math' in by[bid]['en']: continue
            if len(re.findall(r'[A-Za-z]{4,}', norm(v))) > 8: continue
            pe, pz = split_e(norm(by[bid]['en'])), split_z(norm(v))
            if 1 <= len(pe) <= 10 and len(pe) == len(pz):
                for a, b in zip(pe, pz):
                    if 12 <= len(a) <= 240 and 5 <= len(b) <= 300:
                        PHRASE_ZH[a.lower()][b] += 1
PHRASE_ZH = {k: c.most_common(1)[0][0] for k, c in PHRASE_ZH.items()}

SENT_RE = re.compile(r'(?<=[.!?])\s+(?=[A-Z(])')

def reuse_sentences(en):
    """Replace English sentences that match verified corpus translations."""
    s = html.unescape(re.sub(r'<[^>]+>', ' ', en))
    s = re.sub(r'\s+', ' ', s).strip()
    parts = SENT_RE.split(s)
    out, changed = [], False
    for p in parts:
        key = p.strip()
        hit = PHRASE_ZH.get(key.lower())
        if hit:
            out.append(hit); changed = True
        else:
            out.append(eng.translate_plain(key))
    return ' '.join(out) if changed else ''

def translate_text_segment(seg):
    if not re.search(r'[A-Za-z]', seg): return seg
    e = seg.strip()
    if e in TEXT_ZH: return TEXT_ZH[e]
    n = norm(e)
    if n in TEXT_ZH: return TEXT_ZH[n]
    if n.lower() in PHRASE_ZH: return PHRASE_ZH[n.lower()]
    rs = reuse_sentences(e)
    if rs and len(re.findall(r'[A-Za-z]{4,}', norm(rs))) <= 10:
        return rs
    g = G.GLOSSARY.get(n.lower()) or G.GLOSSARY.get(e.strip().lower())
    if g: return g
    return eng.translate_plain(e)

def replace_text(html_s, fn):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x03{len(protected)-1}\x04'
    s = eng.PROTECT.sub(stash, html_s)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03') or not re.search(r'[A-Za-z]', seg):
            out.append(seg)
        else:
            out.append(fn(seg))
    s = ''.join(out)
    return re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))], s)

def translate_block(b, title_zh, slug):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return eng.apply_title(en, title_zh)
    if bid in ID_ZH and plain.lower() == norm(ID_ZH[bid]).lower():
        return ID_ZH[bid]
    if en in TEXT_ZH: return TEXT_ZH[en]
    if plain in TEXT_ZH: return TEXT_ZH[plain]
    sv = SENT.SENTENCES.get(plain.strip().lower())
    if sv and (not re.search(r'[A-Za-z]{4,}', sv) or 'titlecreatedbycookbook' in bid):
        return eng.apply_title(en, sv)
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.HEADING_ZH: return eng.apply_title(en, T.HEADING_ZH[plain])
        if plain.lower() in LEX.PHRASES: return eng.apply_title(en, LEX.PHRASES[plain.lower()])
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain.strip())
        if m: return eng.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return eng.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Try It\s*#?(\d+)?', plain.strip(), re.I)
        if m: return eng.apply_title(en, '试一试' + (' #' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return eng.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        g = G.GLOSSARY.get(plain.lower())
        return eng.apply_title(en, g or eng.translate_plain(plain))
    sv = SENT.SENTENCES.get(plain.strip().lower())
    if sv and len(re.findall(r'[A-Za-z]{4,}', sv)) <= 12:
        zh = sv
    else:
        zh = replace_text(en, translate_text_segment)
    zh = eng.localize_attrs(zh)
    # Translate figure captions and bullet/ordered-list item text
    if tag == 'div' and 'os-figure' in en:
        def cap(m):
            return m.group(1) + translate_text_segment(html.unescape(m.group(2))) + m.group(3)
        zh = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', cap, zh)
    return eng.polish(zh)

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = T.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        reused = 0
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh, slug)
            if blk['id'] in ID_ZH or blk['en'] in TEXT_ZH or norm(blk['en']) in TEXT_ZH:
                reused += 1
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(CLEAN(z) for z in blocks.values())
        residual = len(re.findall(r'[A-Za-z]{4,}', plain_all))
        report.append((slug, len(blocks), reused, residual))
    # update registry & toc
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = len(os.listdir(PDIR))
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = next(b['translated_pages'] for b in reg['books'] if b['slug'] == BOOK)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, r, lat in report:
        print(f'{slug:58s} {n:3d} blocks, {r:3d} reused, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused')

if __name__ == '__main__':
    main()
