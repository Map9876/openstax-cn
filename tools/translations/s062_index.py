# -*- coding: utf-8 -*-
"""Build translated Index page for introduction-computer-science (S062)."""
import html as htmllib
import json
import os
import re

ROOT = '/workspace'
BOOK = 'introduction-computer-science'
HTML = '/tmp/openstax-introduction-computer-science-index.html'

SECTION_ZH = {
    'Introduction': '导论',
    'Preface': '前言',
    'Index': '索引',
}


def load_titles():
    """Map page slug -> Chinese title from translated pages / translations."""
    tr_dir = os.path.join(ROOT, 'data/translations', BOOK)
    pages_dir = os.path.join(ROOT, 'data/books', BOOK, 'pages')
    by_slug = {}
    by_text = {}
    for fn in os.listdir(tr_dir):
        if not fn.endswith('.json'):
            continue
        slug = fn[:-5]
        data = json.load(open(os.path.join(tr_dir, fn), encoding='utf-8'))
        zh = (data.get('title_zh') or '').strip()
        if not zh:
            continue
        by_slug[slug] = zh
        by_text[zh] = zh
        p = os.path.join(pages_dir, fn)
        if os.path.exists(p):
            page = json.load(open(p, encoding='utf-8'))
            en = (page.get('title', {}).get('en') or '').strip()
            if en:
                by_text[en] = zh
    return by_slug, by_text


def main():
    raw = open(HTML, encoding='utf-8').read()
    s = raw.index('<main class="page-content"')
    e = raw.index('</main>', s)
    body = raw[raw.index('>', s) + 1:e].strip()
    idx = body.index('<div class="os-eob os-index-container"')
    frag = body[idx:]
    frag = frag[:frag.rindex('</div>')].strip()

    by_slug, by_text = load_titles()

    # Group labels
    def group_label(m):
        g = m.group(1)
        return '<span class="group-label">符号</span>' if g == 'Symbols' else m.group(0)
    frag = re.sub(r'<span class="group-label">(Symbols)</span>', group_label, frag)

    # Section link text & aria-label
    def section_link(m):
        open_tag, inner = m.group(1), m.group(2)
        slug = re.search(r'data-page-slug="([^"]+)"', open_tag)
        aria = re.search(r'aria-label="Go to ([^"]+)"', open_tag)
        if slug and slug.group(1) in by_slug:
            zh = by_slug[slug.group(1)]
        elif aria and aria.group(1) in by_text:
            zh = by_text[aria.group(1)]
        else:
            zh = re.sub(r'<[^>]+>', '', inner).strip()
        new_open = re.sub(r'aria-label="Go to [^"]+"', 'aria-label="转至 ' + zh + '"', open_tag)
        return new_open + '<span class="os-term-section">' + zh + '</span></a>'
    frag = re.sub(
        r'(<a class="os-term-section-link"[^>]*>)(<span class="os-term-section">[^<]*</span>)</a>',
        section_link, frag)

    # Build terminology glossary from translated <dt> terms in all pages
    glossary = []
    pages_dir = os.path.join(ROOT, 'data/books', BOOK, 'pages')
    for fn in sorted(os.listdir(pages_dir)):
        if not fn.endswith('.json'):
            continue
        tr_path = os.path.join(ROOT, 'data/translations', BOOK, fn)
        if not os.path.exists(tr_path):
            continue
        page = json.load(open(os.path.join(pages_dir, fn), encoding='utf-8'))
        tr = json.load(open(tr_path, encoding='utf-8'))
        for b in page['blocks']:
            if b['id'] not in tr['blocks']:
                continue
            for en_m, zh_m in zip(re.finditer(r'<dt[^>]*>([\s\S]*?)</dt>', b['en']),
                                  re.finditer(r'<dt[^>]*>([\s\S]*?)</dt>', tr['blocks'][b['id']])):
                en = htmllib.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', en_m.group(1)))).strip()
                zh_raw = htmllib.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', zh_m.group(1)))).strip()
                zh = re.sub(r'（[^）]*）\s*$', '', zh_raw).strip()
                if en and zh and en != zh:
                    glossary.append((en, zh))
    glossary.sort(key=lambda x: -len(x[0]))
    by_lower = {}
    for en, zh in glossary:
        by_lower.setdefault(en.lower(), zh)

    def term_text(m):
        g, raw_term = m.group(1), m.group(2)
        plain = htmllib.unescape(raw_term).strip()
        low = plain.lower()
        if low in by_lower:
            zh = by_lower[low]
        else:
            zh = raw_term
        gzh = '符号' if g == 'Symbols' else g
        return '<span class="os-term" group-by="' + gzh + '">' + zh + '</span>'
    frag = re.sub(r'<span class="os-term" group-by="([^"]+)">([^<]*)</span>', term_text, frag)

    title_zh = '索引'
    title_html = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">索引</span></h2>'
    page = json.load(open(os.path.join(ROOT, 'data/books', BOOK, 'pages', 'index.json'), encoding='utf-8'))
    page['title']['zh'] = title_zh
    page['status'] = 'translated'
    page['blocks'] = [
        {'id': 'title-index', 'tag': 'h2',
         'en': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Index</span></h2>',
         'zh': title_html, 'text_en': ' Index', 'text_zh': ' 索引'},
        {'id': 'idx-index-01', 'tag': 'div', 'en': frag, 'zh': frag,
         'text_en': re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', frag)).strip(),
         'text_zh': re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', frag)).strip()}
    ]
    json.dump(page, open(os.path.join(ROOT, 'data/books', BOOK, 'pages', 'index.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)
    tr = {'title_zh': title_zh, 'blocks': {b['id']: b['zh'] for b in page['blocks']}}
    json.dump(tr, open(os.path.join(ROOT, 'data/translations', BOOK, 'index.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)
    print('index: glossary', len(glossary), 'frag len', len(frag))


if __name__ == '__main__':
    main()
