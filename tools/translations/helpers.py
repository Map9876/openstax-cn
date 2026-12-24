# Helpers for producing Chinese HTML translations while preserving OpenStax markup.
import json, re, html as htmlmod

def load_page(slug):
    return json.load(open(f'data/books/chemistry-2e/pages/{slug}.json'))

def save(slug, title_zh, blocks_zh):
    p = f'data/books/chemistry-2e/pages/{slug}.json'
    d = json.load(open(p))
    ids = [b['id'] for b in d['blocks']]
    assert set(blocks_zh.keys()) == set(ids), (slug, set(ids)-set(blocks_zh.keys()), set(blocks_zh.keys())-set(ids))
    def clean(h): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h)).strip()
    if title_zh:
        d['title']['zh'] = title_zh
    for b in d['blocks']:
        b['zh'] = blocks_zh[b['id']]
        b['text_zh'] = clean(b['zh'])
    d['status'] = 'translated'
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    json.dump(tr, open(f'data/translations/chemistry-2e/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def T(term):
    """Translate text nodes (outside markup) with a glossary dict."""
    def repl(m):
        s = m.group(0)
        return GLOSSARY.get(s, s)
    return re.sub(r'[A-Za-z][A-Za-z0-9\s\-\'’°μ×/()]+', lambda m: GLOSSARY.get(m.group(0), m.group(0)), term)

GLOSSARY = {}
