# -*- coding: utf-8 -*-
"""D36-227: retranslate blocks with residual English prose using tighter sentence splitting."""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_227_engine as E
import d36_227_run as R
import d36_227_titles as T

CJK = re.compile(r'[\u4e00-\u9fff]')
MATH = re.compile(r'<math\b[^>]*>[\s\S]*?</math>')
# Common non-prose tokens to ignore when measuring residual English
NOISE = re.compile(r'\b(?:MeV|keV|GeV|TeV|eV|DNA|CERN|PET|CT|GUT|GUTs|QCD|TOE|TOEs|SSC|SI|u|Z|N|A|X|Y|q|E|m|v|c|h|f|T|eV/c2|eV/c2)\b')

def residual_score(zh):
    txt = E.clean(MATH.sub(' ', zh))
    txt = NOISE.sub(' ', txt)
    words = re.findall(r'[A-Za-z]{2,}', txt)
    return len(words)

def split_fine(text):
    # split on sentence enders, semicolons, and clause punctuation followed by capital/space
    parts = re.split(r'(?<=[.!?;:])\s+(?=[A-Z0-9(\[“"])', text)
    out = []
    for p in parts:
        while len(p) > 260:
            cut = max(p.rfind(' ', 0, 260), p.rfind(', ', 0, 260))
            if cut < 80: cut = 260
            out.append(p[:cut])
            p = p[cut:].lstrip()
        if p: out.append(p)
    return out

def translate_text(t):
    if t in E.CACHE and CJK.search(E.CACHE[t]):
        return E.CACHE[t]
    out = []
    for s in split_fine(t):
        if s not in E.CACHE or not CJK.search(E.CACHE[s]):
            z = E.mt(s)
            if CJK.search(z): E.CACHE[s] = z
        out.append(E.CACHE.get(s, s))
    return ''.join(out)

def translate_html(en):
    s, prot = E.stash_protect(en)
    parts = re.split(r'(<[^>]+>)', s)
    out = []
    for p in parts:
        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
            out.append(p)
        else:
            out.append(translate_text(re.sub(r'\s+', ' ', p).strip()))
    return E.polish(E.restore_protect(''.join(out), prot))

def set_zh(slug, bid, zh):
    pp = f'{R.PDIR}/{slug}.json'
    trp = f'{R.TDIR}/{slug}.json'
    page = json.load(open(pp, encoding='utf8'))
    tr = json.load(open(trp, encoding='utf8'))
    for blk in page['blocks']:
        if blk['id'] == bid:
            blk['zh'] = zh
            blk['text_zh'] = E.clean(zh)
            tr['blocks'][bid] = zh
            json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            return True
    return False

def main():
    todo = []
    for slug in R.SLUGS:
        page = json.load(open(f'{R.PDIR}/{slug}.json', encoding='utf8'))
        for blk in page['blocks']:
            score = residual_score(blk['zh'])
            if score >= 6:
                todo.append((slug, blk['id'], blk['en'], blk['tag'], score))
    todo.sort(key=lambda x: -x[4])
    print('blocks with residual English >=6:', len(todo), flush=True)
    done = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        items = [(s, b, e, t) for s, b, e, t, _ in todo]
        for (s, b, e, t), zh in zip(items, ex.map(lambda x: translate_html(x[2]), items)):
            before = residual_score(json.load(open(f'{R.PDIR}/{s}.json', encoding='utf8'))['blocks'][[i for i, x in enumerate(json.load(open(f'{R.PDIR}/{s}.json', encoding='utf8'))['blocks']) if x['id'] == b][0]]['zh'])
            after = residual_score(zh)
            if after < before and CJK.search(E.clean(zh)):
                set_zh(s, b, zh)
                done += 1
    E.save_cache()
    print('improved', done, 'of', len(todo), flush=True)
    rem = []
    for slug in R.SLUGS:
        page = json.load(open(f'{R.PDIR}/{slug}.json', encoding='utf8'))
        for blk in page['blocks']:
            sc = residual_score(blk['zh'])
            if sc >= 10: rem.append((slug, blk['id'], sc))
    print('remaining >=10:', len(rem), flush=True)
    for x in rem[:20]: print('  ', x)

if __name__ == '__main__':
    main()
