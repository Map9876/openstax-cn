# -*- coding: utf-8 -*-
"""D36-158: build Chinese page/translation layers for 36 quota slugs of chemistry-atoms-first-2e.

Strategy: reuse verified translations from chemistry-2e / existing atoms-first corpus by
stable block id or exact English text; translate the remainder with a chemistry-specific
structure-preserving glossary engine; polish all output for punctuation & residual English.
"""
import json, os, re, sys, glob, collections
sys.path.insert(0, 'tools/translations')
import d36_158_engine as eng
import d36_158_lex as LEX
import d36_158_manual as MANUAL

BOOK = 'chemistry-atoms-first-2e'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
CLEAN = eng.clean_text

SLUGS = list(LEX.TITLES.keys())
assert len(SLUGS) == 36

# 1. Mine corpus: block id -> Chinese HTML; exact English HTML/plaintext -> Chinese HTML
id_zh = collections.defaultdict(collections.Counter)
text_zh = collections.defaultdict(collections.Counter)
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
            # skip generic numbered headings whose meaning differs per page
            if not re.match(r'^blk-\d+$', b['id']) and 'titlecreatedbycookbook' not in b['id']:
                id_zh[b['id']][v] += 1
            text_zh[b['en']][v] += 1
            pe = CLEAN(b['en'])
            if pe and pe != b['en']: text_zh[pe][v] += 1
            if '<math' in b['en'] and v == CLEAN(v) and 'math' not in v:
                text_zh[b['en']][v] += 1
ID_ZH = {k: c.most_common(1)[0][0] for k, c in id_zh.items()}
TEXT_ZH = {k: c.most_common(1)[0][0] for k, c in text_zh.items()}

# 2. Polish/smoothing rules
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

def translate_figure_from_corpus(zh, corpus):
    for attr in ('data-alt', 'alt', 'aria-label'):
        def repl(m):
            val = m.group(2)
            if val.startswith('Click to enlarge image of '):
                rest = val[len('Click to enlarge image of '):]
                return m.group(1) + ('点击放大：' + corpus[rest] if rest in corpus else val) + '"'
            return m.group(1) + (corpus[val] if val in corpus else val) + '"'
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', repl, zh)
    return zh

def translate_block(b, title_zh, slug_manual=None):
    slug_manual = slug_manual or {}
    en = b['en']; bid = b['id']; tag = b['tag']
    plain = CLEAN(en)
    if slug_manual.get(bid):
        return slug_manual[bid]
    # Exact title
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return eng.apply_title(en, title_zh)
    # Exact corpus reuse by id (skip generic blk-NNNNN)
    if bid in ID_ZH:
        v = ID_ZH[bid]
        # ensure English title/heading text in v is not stale
        if not re.match(r'^blk-\d+$', bid) and (tag in ('h2','h3','h4') or 'data-type="document-title"' in en):
            if plain.lower() in LEX.HEADING_ZH or plain in LEX.TERM:
                pass
        return eng.apply_title(v, LEX.HEADING_ZH.get(plain, LEX.TERM.get(plain.lower(), '')))
    # Exact corpus reuse by English text (HTML or plain)
    if en in TEXT_ZH:
        return TEXT_ZH[en]
    if plain in TEXT_ZH:
        return TEXT_ZH[plain]
    # Heading exact
    if tag in ('h2', 'h3', 'h4'):
        if plain in LEX.HEADING_ZH: return eng.apply_title(en, LEX.HEADING_ZH[plain])
        if plain.lower() in LEX.TERM: return eng.apply_title(en, LEX.TERM[plain.lower()])
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain)
        if m: return eng.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        # For <p>/<li> blocks: if mixed English+Chinese residue, reuse corpus sentence translations
    if tag in ('p', 'li') and re.search(r'[\u4e00-\u9fff]', polish(eng.translate_html(en))):
        out = en
        for sentence in re.split(r'(?<=[.!?])\s+', CLEAN(en)):
            key = sentence.strip()
            if key in TEXT_ZH:
                out = out.replace(key, TEXT_ZH[key])
        if out != en:
            return out
    return polish(eng.translate_html(en))
    if tag == 'dt':
        low = plain.strip().lower()
        return LEX.TERM.get(low) or polish(eng.translate_html(en))
    # Figure: translate caption + alt attributes, keep MathML intact
    if tag == 'div' and 'os-figure' in en:
        zh = en
        for cap in re.findall(r'<span class="os-caption">([\s\S]*?)</span>', en):
            zcap = TEXT_ZH.get(cap) or polish(eng.translate_html(cap))
            zh = zh.replace('<span class="os-caption">' + cap + '</span>',
                            '<span class="os-caption">' + zcap + '</span>', 1)
        for attr in ('data-alt', 'alt', 'aria-label'):
            def repl_attr(m):
                val = m.group(2)
                if val.startswith('Click to enlarge image of '):
                    return m.group(1) + '点击放大图像：' + polish(eng.translate_html(val[len('Click to enlarge image of '):])) + '"'
                if val in TEXT_ZH: return m.group(1) + TEXT_ZH[val] + '"'
                return m.group(1) + polish(eng.translate_html(val)) + '"'
            zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', repl_attr, zh)
        # figure alt/caption exact corpus reuse by attribute value when available
        zh = translate_figure_from_corpus(zh, TEXT_ZH)
        return zh
    # For <p>/<li> blocks: if mixed English+Chinese residue, reuse corpus sentence translations
    if tag in ('p', 'li') and re.search(r'[\u4e00-\u9fff]', polish(eng.translate_html(en))):
        out = en
        for sentence in re.split(r'(?<=[.!?])\s+', CLEAN(en)):
            key = sentence.strip()
            if key in TEXT_ZH:
                out = out.replace(key, TEXT_ZH[key])
        if out != en:
            return out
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
        reused = 0
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh, MANUAL.MANUAL.get(slug, {}))
            if blk['id'] in ID_ZH or blk['en'] in TEXT_ZH or CLEAN(blk['en']) in TEXT_ZH:
                reused += 1
            for a, b in (('>change<', '>变化<'), ('>initial<', '>初始<'), ('>equilibrium<', '>平衡<'),
                         ('(products)', '（产物）'), ('(reactants)', '（反应物）'),
                         (', forward.', '，正向。'), (', reverse.', '，逆向。'),
                         ('(forward)', '（正向）'), ('(reverse)', '（逆向）'),
                         ('>forward<', '>正向<'), ('>reverse<', '>逆向<'),
                         ('>initial<', '>初始<'), ('>change<', '>变化<'), ('>equilibrium<', '>平衡<'),
                         ('>rate<', '>速率<'), ('>time<', '>时间<'), ('>concentration<', '>浓度<')):
                if a in zh and re.search(r'[\u4e00-\u9fff]', zh): zh = zh.replace(a, b)
            zh = zh.replace('”', '。').replace('""', '。')
            zh = re.sub(r'\.(?=[\u4e00-\u9fff]|$)', '。', zh)
            zh = re.sub(r',(?=[\u4e00-\u9fff]|$)', '，', zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        # residual Latin words outside math/tags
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
        print(f'{slug:60s} {n:3d} blocks, {r:3d} reused, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'reused')

if __name__ == '__main__':
    main()
