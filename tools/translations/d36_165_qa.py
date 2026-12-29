# -*- coding: utf-8 -*-
"""D36-165 QA & repair: use mined bilingual glossary to fix English term spans / definitions /
and common clinical phrases without touching URLs or code identifiers."""
import json, re, sys, glob, collections
sys.path.insert(0, 'tools/translations')
import d36_165_engine as eng
import d36_165_lex as LEX
import d36_165_manual as MANUAL
import d36_165_summary as SUMMARY

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = list(LEX.TITLES.keys())

def norm(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()

# 1. Mine glossary from all verified translations (terms + definitions)
terms = collections.defaultdict(collections.Counter)
defs = collections.defaultdict(collections.Counter)
for f in glob.glob('data/translations/*/*.json'):
    bk = f.split('/')[2]; slug = f.split('/')[-1][:-5]
    pp = f'data/books/{bk}/pages/{slug}.json'
    try: P = json.load(open(pp, encoding='utf-8')); T = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    B = T.get('blocks', {})
    if not isinstance(B, dict): continue
    for b in P['blocks']:
        z = B.get(b['id'], '')
        if not isinstance(z, str) or not re.search(r'[\u4e00-\u9fff]', z): continue
        if len(re.findall(r'[A-Za-z]{5,}', norm(z))) > 8: continue
        for em, zm in zip(re.finditer(r'<span[^>]*data-type="term"[^>]*>(.*?)</span>', b['en'], re.S),
                          re.finditer(r'<span[^>]*data-type="term"[^>]*>(.*?)</span>', z, re.S)):
            e = norm(em.group(1)); v = norm(zm.group(1))
            if e and re.search(r'[\u4e00-\u9fff]', v) and len(re.findall(r'[A-Za-z]{5,}', v)) < 3:
                terms[e.lower()][v] += 1
        if b['tag'] == 'dl' and '<dt>' in b['en'] and '<dt>' in z:
            em = re.search(r'<dt>(.*?)</dt>', b['en'], re.S); zm = re.search(r'<dt>(.*?)</dt>', z, re.S)
            if em and zm:
                e = norm(em.group(1)); v = norm(zm.group(1))
                if e and re.search(r'[\u4e00-\u9fff]', v) and len(re.findall(r'[A-Za-z]{5,}', v)) < 3:
                    defs[e.lower()][v] += 1
TERM = {k: c.most_common(1)[0][0] for k, c in terms.items()}
DEF = {k: c.most_common(1)[0][0] for k, c in defs.items()}
TERM.update(LEX.TERM)
TERM.update(DEF)

# 2. Nursing corpus sentence/paragraph reuse (exact English match only)
NURSING_EN = {}
for f in glob.glob('data/translations/clinical-nursing-skills/*.json'):
    slug = f.split('/')[-1][:-5]
    if slug in SLUGS: continue
    pp = f'data/books/{BOOK}/pages/{slug}.json'
    try: P = json.load(open(pp, encoding='utf-8')); T = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for b in P['blocks']:
        z = T['blocks'].get(b['id'], '')
        if not isinstance(z, str) or not re.search(r'[\u4e00-\u9fff]', z): continue
        en = norm(b['en'])
        if len(en) >= 15: NURSING_EN[en] = z
        es = [x.strip() for x in re.split(r'(?<=[.!?])\s+', en) if x.strip()]
        zs = [x.strip() for x in re.split(r'(?<=[。！？])\s*', norm(z)) if x.strip()]
        if len(es) == len(zs) and len(es) > 1:
            for e, v in zip(es, zs): NURSING_EN[e] = v

# Clean up known garbled prior translations
BAD = {'例题': '本章小结', '完成本课后，你将能够：': '学完本节后，你将能够：'}

def fix_term_spans(b, zh):
    """Replace English term spans with glossary Chinese while preserving attributes."""
    en_spans = list(re.finditer(r'<span[^>]*data-type="term"[^>]*>(.*?)</span>', b['en'], re.S))
    zh_spans = list(re.finditer(r'<span[^>]*data-type="term"[^>]*>(.*?)</span>', zh, re.S))
    if len(en_spans) != len(zh_spans): return zh
    out, last = [], 0
    for em, zm in zip(en_spans, zh_spans):
        e = norm(em.group(1)).lower()
        v = TERM.get(e) or LEX.TERM.get(e)
        if not v: continue
        out.append(zh[last:zm.start()])
        out.append(zh[zm.start():zm.end()].replace(zm.group(1), v, 1))
        last = zm.end()
    out.append(zh[last:])
    return ''.join(out)

def fix_defs(b, zh):
    """Fix <dt>/<dd> in a definition list using glossary + manual translation."""
    em = re.search(r'<dt>(.*?)</dt>', b['en'], re.S)
    zm = re.search(r'<dt>(.*?)</dt>', zh, re.S)
    dm = re.search(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', zh, re.S)
    if not em or not zm: return zh
    term = norm(em.group(1))
    zh_term = TERM.get(term.lower()) or LEX.TERM.get(term.lower())
    if not zh_term: return zh
    zh = zh[:zm.start()] + zm.group(1).replace(zm.group(1), '<dt>' + zh_term + '</dt>', 1) + zh[zm.end():]
    # Only translate English-heavy <dd>
    if dm and len(re.findall(r'[A-Za-z]{4,}', norm(dm.group(2)))) >= 3:
        edm = re.search(r'<dd\b[^>]*>([\s\S]*?)</dd>', b['en'], re.S)
        dd_en = norm(edm.group(1)) if edm else ''
        dd_zh = TERM.get(dd_en.lower()) or NURSING_EN.get(dd_en)
        if not dd_zh:
            dd_zh = MANUAL.translate_html(dm.group(2))
        dd_zh = patch_plain(dd_zh)
        zh = zh[:dm.start()] + dm.group(1) + dd_zh + dm.group(3) + zh[dm.end():]
    return zh

CLAUSE = [
 (r'(?i)\bby the end of this section,?\s*you will be able to:?', '学完本节后，你将能够：'),
 (r'(?i)\bin addition,?\s*', '此外，'),
 (r'(?i)\bfor example,?\s*', '例如，'),
 (r'(?i)\bhowever,?\s*', '然而，'),
 (r'(?i)\btherefore,?\s*', '因此，'),
 (r'(?i)\bsuch as\s*', '例如'),
 (r'(?i)\bbased on\s*', '基于'),
 (r'(?i)\baccording to\s*', '根据'),
 (r'(?i)\bin order to\s*', '为了'),
 (r'(?i)\bprior to\s*', '在……之前'),
 (r'(?i)\bas a result of\s*', '由于'),
 (r'(?i)\bdue to\s*', '由于'),
 (r'(?i)\bwith regard to\s*', '关于'),
 (r'(?i)\bto prevent\s*', '以预防'),
 (r'(?i)\bto promote\s*', '以促进'),
 (r'(?i)\bto maintain\s*', '以维持'),
 (r'(?i)\bis defined as\s*', '定义为'),
 (r'(?i)\bare defined as\s*', '定义为'),
 (r'(?i)\bis used to\s*', '用于'),
 (r'(?i)\bare used to\s*', '用于'),
 (r'(?i)\bshould be\s*', '应当'),
 (r'(?i)\bmust be\s*', '必须'),
]

def patch_plain(s):
    for pat, repl in CLAUSE:
        s = re.sub(pat, repl, s)
    for k in sorted(TERM, key=len, reverse=True):
        if ' ' not in k and len(k) < 5: continue
        if k not in s.lower(): continue
        pat = re.compile(r'(?i)(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])')
        s = pat.sub(TERM[k], s)
    def repl(m):
        w = m.group(0); wl = w.lower()
        if wl in {k.lower() for k in LEX.KEEP}: return w
        if wl in LEX.WORD: return LEX.WORD[wl]
        if wl in LEX.TERM: return LEX.TERM[wl]
        if wl in LEX.VERB_INFLECT: return LEX.VERB_INFLECT[wl]
        return w
    s = re.sub(r'(?<![A-Za-z])[A-Za-z]+(?![A-Za-z])', repl, s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r' {2,}', ' ', s)
    for ch in '的是与在为了': s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def patch_html(h):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = eng.PROTECT.sub(stash, h)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01'): out.append(seg)
        elif re.search(r'[A-Za-z]{3,}', seg): out.append(patch_plain(seg))
        else: out.append(seg)
    s = ''.join(out)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    return s

def main():
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'; tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8')); tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            en, zh = b['en'], tr['blocks'][b['id']]
            orig = zh
            if MANUAL.BLOCK.get(slug, {}).get(b['id']):
                zh = MANUAL.BLOCK[slug][b['id']]
            elif SUMMARY.BLOCK.get(slug, {}).get(b['id']):
                zh = SUMMARY.BLOCK[slug][b['id']]
            else:
                # 0. Fix garbled prior translations
                for a, c in BAD.items(): zh = zh.replace(a, c)
                # 1. Exact nursing corpus reuse at block/sentence level
                pe = norm(en)
                if pe in NURSING_EN and len(re.findall(r'[A-Za-z]{4,}', norm(zh))) > 2:
                    v = NURSING_EN[pe]
                    if '<span data-type="term"' not in en or '<span data-type="term"' in v:
                        zh = eng.apply_title(v, LEX.TITLES[slug]) if b['id'].startswith('title-') else v
                # 2. Glossary term span repair
                if '<span data-type="term"' in en:
                    zh = fix_term_spans(b, zh)
                # 3. Definition list repair
                if b['tag'] == 'dl' and '<dt>' in en:
                    zh = fix_defs(b, zh)
                # 4. Remaining English-heavy text
                if len(re.findall(r'[A-Za-z]{4,}', norm(zh))) >= 3:
                    zh = patch_html(zh)
                    zh = eng.localize_caption(zh)
                    zh = eng.localize_attrs(zh)
            if zh != orig:
                tr['blocks'][b['id']] = zh
                b['zh'] = zh
                b['text_zh'] = eng.clean_text(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(eng.clean_text(z) for z in tr['blocks'].values())
        print(f'{slug:58s} residual Latin4 {len(re.findall(r"[A-Za-z]{4,}", plain_all)):4d}')

if __name__ == '__main__':
    main()
