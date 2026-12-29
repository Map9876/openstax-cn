# -*- coding: utf-8 -*-
"""D36-160: build Chinese page/translation layers for 36 quota slugs of chemistry-atoms-first-2e.

Reuses verified Chinese translations from the chemistry-2e / atoms-first corpus by exact
English-text or stable id match, plus chapter/figure-number-aware fuzzy matching for the
renumbered chapters 18-21, and a chemistry glossary engine for
the remaining novel blocks.
"""
import json, os, re, sys, glob, collections, difflib, html
sys.path.insert(0, 'tools/translations')
import d36_160_engine as eng
import d36_160_lex as LEX
import d36_160_manual as MANUAL

BOOK = 'chemistry-atoms-first-2e'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
CLEAN = eng.clean_text
SLUGS = list(LEX.TITLES.keys())
assert len(SLUGS) == 36

def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s))).strip()

# 1. Mine corpus
text_zh = collections.defaultdict(collections.Counter)
id_zh = collections.defaultdict(collections.Counter)
for bk in ['chemistry-2e', BOOK]:
    for f in glob.glob(f'data/translations/{bk}/*.json'):
        slug = os.path.basename(f)[:-5]
        pp = f'data/books/{bk}/pages/{slug}.json'
        if not os.path.exists(pp): continue
        p = json.load(open(pp, encoding='utf-8'))
        t = json.load(open(f, encoding='utf-8'))
        for b in p['blocks']:
            v = t['blocks'].get(b['id'], '')
            if not v or not re.search(r'[\u4e00-\u9fff]', v): continue
            if len(re.findall(r'[A-Za-z]{5,}', re.sub(r'<[^>]+>',' ',v))) > 8: continue
            pe = norm(b['en'])
            if pe: text_zh[pe][v] += 1
            for s in re.split(r'(?<=[.!?])\s+', pe):
                s = s.strip()
                if len(s) > 35: text_zh[s][v] += 1
            if not re.match(r'^blk-\d+$', b['id']) and 'titlecreatedbycookbook' not in b['id']:
                id_zh[b['id']][v] += 1
TEXT = {k: c.most_common(1)[0][0] for k, c in text_zh.items()}
ID = {k: c.most_common(1)[0][0] for k, c in id_zh.items()}
KEYS = list(TEXT.keys())

# Sentence-level corpus (for translating novel blocks with well-established phrasing)
for bk in ['chemistry-2e', BOOK]:
    for f in glob.glob(f'data/translations/{bk}/*.json'):
        slug = os.path.basename(f)[:-5]
        pp = f'data/books/{bk}/pages/{slug}.json'
        if not os.path.exists(pp): continue
        p0 = json.load(open(pp, encoding='utf-8'))
        t0 = json.load(open(f, encoding='utf-8'))
        for b in p0['blocks']:
            v = t0['blocks'].get(b['id'], '')
            if not v or not re.search(r'[\u4e00-\u9fff]', v): continue
            if len(re.findall(r'[A-Za-z]{5,}', re.sub(r'<[^>]+>',' ',v))) > 8: continue
            pe = norm(b['en']); pz = norm(v)
            parts_e = [x.strip() for x in re.split(r'(?<=[.!?])\s+', pe) if x.strip()]
            parts_z = [x.strip() for x in re.split(r'(?<=[。！？])\s*', pz) if x.strip()]
            if len(parts_e) == len(parts_z) and len(parts_e) > 1:
                eng.load_sentences(zip(parts_e, parts_z))
eng.freeze_sentences()

CLAUSES = [
 (r'\bBy the end of this section,?\s*', '学完本节后，'),
 (r'\bFor the following exercises,?\s*', '对于下列习题，'),
 (r'\bIn the following exercises,?\s*', '在下列习题中，'),
 (r'\bFor example,?\s*', '例如，'),
 (r'\bFor instance,?\s*', '例如，'),
 (r'\bIn general,?\s*', '一般地，'),
 (r'\bIn particular,?\s*', '特别地，'),
 (r'\bIn fact,?\s*', '事实上，'),
 (r'\bIn other words,?\s*', '换言之，'),
 (r'\bIn this section,?\s*', '在本节中，'),
 (r'\bIn this chapter,?\s*', '在本章中，'),
 (r'\bNote that\s*', '注意，'),
 (r'\bRecall that\s*', '回顾，'),
 (r'\bTherefore,?\s*', '因此，'),
 (r'\bThus,?\s*', '因此，'),
 (r'\bHence,?\s*', '故，'),
 (r'\bHowever,?\s*', '然而，'),
 (r'\bMoreover,?\s*', '此外，'),
 (r'\bFurthermore,?\s*', '此外，'),
 (r'\bSimilarly,?\s*', '类似地，'),
 (r'\bConversely,?\s*', '反之，'),
 (r'\bFinally,?\s*', '最后，'),
 (r'\bAccording to\s*', '根据'),
 (r'\bwith respect to\s*', '关于'),
 (r'\bround your answer to (\d+) decimal places', r'将答案四舍五入到 \1 位小数'),
 (r'\bUse the information in\s*', '利用……中的信息'),
 (r'\bWatch this video\s*', '观看本视频'),
 (r'\bVisit this website\s*', '访问本网站'),
 (r'\bVisit this site\s*', '访问本网站'),
 (r'\bView this site\s*', '查看本网站'),
 (r'\bView this simulation\s*', '查看本模拟'),
 (r'\bExplain why\s*', '解释为什么'),
 (r'\bDetermine whether\s*', '判断'),
 (r'\bShow that\s*', '证明'),
 (r'\bVerify that\s*', '验证'),
 (r'\bis defined as\s*', '定义为'),
 (r'\bare defined as\s*', '定义为'),
 (r'\bis given by\s*', '由下式给出'),
 (r'\bare given by\s*', '由下式给出'),
 (r'\bas shown in\s*', '如……所示'),
 (r'\bsuch that\s*', '使得'),
 (r'\bif and only if\s*', '当且仅当'),
]
FIXES = [
 (r'的{2,}', '的'), (r'是{2,}', '是'), (r'与{2,}', '与'),
 (r'在{2,}', '在'), (r'了{2,}', '了'), (r'为{2,}', '为'),
 (r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2'),
 (r'([，。；：、])\s+', r'\1'),
 (r' {2,}', ' '),
]

def polish(text):
    for pat, repl in CLAUSES:
        text = re.sub(pat, repl, text, flags=re.I)
    for pat, repl in FIXES:
        text = re.sub(pat, repl, text)
    return text.strip()

def renumber(zh, src_ch, dst_ch, src_ch2=None, dst_ch2=None):
    """Renumber chapter/figure/table/example numbers in a reused corpus translation."""
    if not src_ch or not dst_ch or src_ch == dst_ch: return zh
    # replace figure/table numbers like 图 17.2 -> 图 16.2 inside visible text spans
    def sub_fig(m):
        prefix, old_ch, rest = m.group(1), m.group(2), m.group(3)
        return prefix + dst_ch + rest
    zh = re.sub(r'(>|<span[^>]*>\s*)(图|表|例)\s*' + re.escape(src_ch) + r'(\.\d+)',
                lambda m: m.group(1) + m.group(2) + ' ' + dst_ch + m.group(3), zh)
    zh = re.sub(r'(>' + re.escape(src_ch) + r')(\.\d+<)', '>' + dst_ch + r'\2', zh)
    zh = re.sub(r'(<span class="os-number">' + re.escape(src_ch) + r')(\.\d+</span>)',
                lambda m: '<span class="os-number">' + dst_ch + m.group(2), zh)
    # href / id references
    zh = re.sub(r'(<a [^>]*href="[^"]*?)\b' + re.escape(src_ch) + r'([-.])', lambda m: m.group(1) + dst_ch + m.group(2), zh)
    zh = re.sub(r'\b(CNX_Chem_)' + re.escape(src_ch) + r'(_)', r'\g<1>' + src_ch + r'\2', zh)
    return zh

def translate_block(b, title_zh, manual=None):
    manual = manual or {}
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if manual.get(bid): return manual[bid]
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return eng.apply_title(en, title_zh)
    # 1. exact English text reuse
    if plain in TEXT:
        zh = TEXT[plain]
        # ensure figure captions/alt are localized even if corpus source had English leftovers
        if tag == 'div' and 'os-figure' in en:
            if re.search(r'<span class="os-caption">[^<]*[A-Za-z]{4,}', zh):
                zh = eng.localize_caption(zh, title_zh.split('.')[0].strip() if '.' in title_zh else '')
            zh = eng.localize_attrs(zh)
        return zh
    # 2. stable id reuse (non-generic)
    if bid in ID and not re.match(r'^blk-\d+$', bid) and 'titlecreatedbycookbook' not in bid:
        return eng.apply_title(ID[bid], title_zh) if tag in ('h2', 'h3', 'h4') else ID[bid]
    # 3. fuzzy corpus reuse with chapter renumbering
    dst_ch = title_zh.split('.')[0].strip() if '.' in title_zh else ''
    if len(plain) >= 25 and dst_ch:
        cand = difflib.get_close_matches(plain, KEYS, n=1, cutoff=0.8)
        if cand:
            key = cand[0]
            ratio = difflib.SequenceMatcher(None, plain, key).ratio()
            src_ch = re.search(r'(?:Figure|Table|Example)\s+(\d+)\.', key)
            src_ch = src_ch.group(1) if src_ch else ''
            if ratio >= 0.92 or (src_ch and src_ch != dst_ch):
                v = TEXT[key]
                if src_ch and src_ch != dst_ch:
                    v = renumber(v, src_ch, dst_ch)
                    v = re.sub(r'(图|表|例)\s*' + re.escape(src_ch) + r'(\.\d+)',
                               lambda m: m.group(1) + ' ' + dst_ch + m.group(2), v)
                    v = re.sub(r'(示例)\s*' + re.escape(src_ch) + r'(\.\d+)',
                               lambda m: '例 ' + dst_ch + m.group(2), v)
                if tag == 'div' and 'os-figure' in en:
                    if re.search(r'<span class="os-caption">[^<]*[A-Za-z]{4,}', v):
                        v = eng.localize_caption(v, dst_ch)
                    v = eng.localize_attrs(v)
                return v
    # 4. heading handling
    if tag in ('h2', 'h3', 'h4'):
        if plain in LEX.HEADING_ZH: return eng.apply_title(en, LEX.HEADING_ZH[plain])
        m = re.fullmatch(r'Example\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return eng.apply_title(en, '例 ' + m.group(1))
        m = re.fullmatch(r'Figure\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return eng.apply_title(en, '图 ' + m.group(1))
        m = re.fullmatch(r'Table\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return eng.apply_title(en, '表 ' + m.group(1))
        return polish(eng.translate_text_with_sentences(plain))
    # 5. full-block sentence translation preserving HTML tags
    if tag in ('p', 'li', 'div', 'td', 'dt', 'dd'):
        protected = []
        def stash(m):
            protected.append(m.group(0))
            return f'\x01{len(protected)-1}\x02'
        s0 = re.sub(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>)', stash, en)
        # split into text segments outside tags
        segs = re.split(r'(<[^>]+>)', s0)
        out = []
        for seg in segs:
            if seg.startswith('<') or seg.startswith('\x01'):
                out.append(seg)
            elif seg.strip() and re.search(r'[A-Za-z]{3,}', seg):
                out.append(eng.translate_text_with_sentences(seg))
            else:
                out.append(seg)
        zh = ''.join(out)
        zh = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], zh)
        if tag == 'div' and 'os-figure' in en:
            zh = eng.localize_caption(zh, dst_ch)
            zh = eng.localize_attrs(zh)
        return polish(zh)
    return polish(eng.translate_html(en))

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = LEX.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        ch_num = slug.split('-')[0]
        for blk in page['blocks']:
            zh = (getattr(LEX, 'OUTLINES', {}).get(slug, {}).get(blk['id'])
                  or translate_block(blk, title_zh, MANUAL.MANUAL.get(slug, {})))
            # neutralize stale chapter numbers in reused hrefs/aria-labels
            if re.search(r'[\u4e00-\u9fff]', zh):
                zh = re.sub(r'(href=")\d+-([a-z0-9-]+)', lambda m: m.group(1) + ch_num + '-' + m.group(2), zh)
                zh = re.sub(r'(aria-label="(?:View\s+Figure|查看图|前往第\s*[图表例])\s*)\d+\.(\d+)',
                            lambda m: m.group(1) + ch_num + '.' + m.group(2), zh)
            # align visible figure/table/example numbers with the target chapter
            en_nums = re.findall(r'(?:Figure|Table|Example)\s+(\d+\.\d+)', blk['en'])
            if en_nums and re.search(r'[\u4e00-\u9fff]', zh):
                def _fix_label(m):
                    lab, num = m.group(1), m.group(2)
                    return lab + ' ' + (num if num.startswith(ch_num + '.') else en_nums[0])
                zh = re.sub(r'([图表例])\s*(\d+\.\d+)', _fix_label, zh)
                zh = re.sub(r'(图)\s*(<a\b[^>]*>)([\d.]+)(</a>)',
                            lambda m: m.group(1) + m.group(2) + en_nums[0] + m.group(4), zh)
            for a, b in (('>change<', '>变化<'), ('>initial<', '>初始<'), ('>equilibrium<', '>平衡<'),
                         ('(products)', '（产物）'), ('(reactants)', '（反应物）'),
                         (', forward.', '，正向。'), (', reverse.', '，逆向。'),
                         ('(forward)', '（正向）'), ('(reverse)', '（逆向）'),
                         ('>rate<', '>速率<'), ('>time<', '>时间<'), ('>concentration<', '>浓度<')):
                if a in zh and re.search(r'[\u4e00-\u9fff]', zh): zh = zh.replace(a, b)
            # repair corrupted quotation marks from corpus polish (” used instead of ”)
            zh = re.sub(r'“([^”]{1,120})。', r'“\1”', zh)
            zh = re.sub(r'。([^“]{1,40})”', r'”\1”', zh)
            zh = re.sub(r'""', '”', zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(CLEAN(z) for z in blocks.values())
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
        print(f'{slug:68s} {n:3d} blocks, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks')

if __name__ == '__main__':
    main()
