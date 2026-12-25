# -*- coding: utf-8 -*-
"""S071 chapter 10 translation helpers: id-preserving HTML localization."""
import html as htmllib
import json
import os
import re

ROOT = '/workspace'
BOOK = 'introduction-political-science'
PAGES = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TRS = os.path.join(ROOT, 'data/translations', BOOK)

TITLES = {
    '10-introduction': '导言',
    '10-1-democracies-parliamentary-presidential-and-semi-presidential-regimes': '10.1 民主政体：议会制、总统制与半总统制',
    '10-2-the-executive-in-presidential-regimes': '10.2 总统制下的行政机关',
    '10-3-the-executive-in-parliamentary-regimes': '10.3 议会制下的行政机关',
    '10-4-advantages-disadvantages-and-challenges-of-presidential-and-parliamentary-regimes': '10.4 总统制与议会制的优势、劣势及挑战',
    '10-5-semi-presidential-regimes': '10.5 半总统制',
    '10-6-how-do-cabinets-function-in-presidential-and-parliamentary-regimes': '10.6 内阁在总统制与议会制中如何运作？',
    '10-7-what-are-the-purpose-and-function-of-bureaucracies': '10.7 官僚机构的宗旨与职能是什么？',
    '10-summary': '本章小结',
    '10-key-terms': '关键术语',
    '10-review-questions': '复习题',
    '10-suggested-readings': '延伸阅读',
}


def load(slug):
    return json.load(open(os.path.join(PAGES, slug + '.json'), encoding='utf-8'))


def save(slug, d, title_zh=None):
    clean = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
    for b in d['blocks']:
        if b['zh']:
            b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = title_zh or TITLES[slug]
    with open(os.path.join(PAGES, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(os.path.join(TRS, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    missing = [b['id'] for b in d['blocks'] if not b['zh']]
    print(f"{'OK' if not missing else 'MISSING'} {slug}: {len(d['blocks'])} blocks" + (f" -> {missing}" if missing else ''))
    return not missing


def tag_repl(tag, zh):
    """Build a regex replacement for a tag's inner text between > and </tag>."""
    return lambda m: m.group(1) + zh + m.group(3)


def sub_tag(html, tag, mapping):
    """Replace inner content of <tag ...>...</tag> by exact stripped text match."""
    pat = re.compile(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)')
    def repl(m):
        inner = m.group(2)
        key = re.sub(r'\s+', ' ', inner).strip()
        if key in mapping:
            return m.group(1) + mapping[key] + m.group(3)
        return m.group(0)
    return pat.sub(repl, html)


def sub_all_tags(html, tag, mapping):
    """Replace inner content of every <tag> whose normalized text is in mapping."""
    pat = re.compile(r'(<' + tag + r'\b[^>]*>)([\s\S]*?)(</' + tag + r'>)')
    def repl(m):
        key = re.sub(r'\s+', ' ', m.group(2)).strip()
        return m.group(1) + mapping[key] + m.group(3) if key in mapping else m.group(0)
    return pat.sub(repl, html)


def sub_text(html, mapping):
    """Replace exact text substrings (HTML-aware: skip inside tags/attributes)."""
    if not mapping:
        return html
    pat = re.compile('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)))
    out = []
    i = 0
    for m in re.finditer(r'<[^>]+>', html):
        if m.start() > i:
            out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    if i < len(html):
        out.append(pat.sub(lambda x: mapping[x.group(0)], html[i:]))
    return ''.join(out)


def sub_attr(html, attr, mapping):
    """Replace values of given HTML attribute via mapping (e.g. aria-label)."""
    pat = re.compile(r'(\b' + attr + r'=")([^"]*)(")')
    def repl(m):
        v = htmllib.unescape(m.group(2))
        if v in mapping:
            return m.group(1) + mapping[v].replace('"', '&quot;') + m.group(3)
        return m.group(0)
    return pat.sub(repl, html)


def fig_localize(en, caption_zh, alt_map):
    """Localize figure caption, alt/data-alt/aria-label and credit link aria-label."""
    z = en
    z = re.sub(r'(<span class="os-title-label"[^>]*>)\s*Figure\s*(</span>)', r'\1图\2', z, count=1)
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    for attr in ('data-alt', 'alt', 'aria-label'):
        z = sub_attr(z, attr, alt_map)
    return z


def dl_localize(en, term_zh, def_zh):
    z = sub_tag(en, 'dt', term_zh)
    return sub_tag(z, 'dd', def_zh)


def ul_localize(en, items_zh):
    return sub_all_tags(en, 'li', items_zh)


def ol_localize(en, items_zh):
    return sub_all_tags(en, 'div', items_zh)


def table_localize(en, cells_zh):
    return sub_all_tags(en, 'td', cells_zh)


def setup_headings(d, title_zh, section_zh, outcomes_zh, obj_zh=None, extra_headings=None):
    """Translate title block, section h2, Learning Outcomes heading & objective line."""
    m = dict(extra_headings or {})
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = sub_tag(h, 'span', {'Chapter Outline': '本章大纲', 'Learning Outcomes': '学习成果',
                                         'Summary': '本章小结', 'Key Terms': '关键术语',
                                         'Review Questions': '复习题', 'Suggested Readings': '延伸阅读',
                                         'Introduction': '导言'})
            b['zh'] = sub_text(b['zh'], {'Chapter Outline': '本章大纲', 'Introduction': '导言',
                                         'Summary': '本章小结', 'Key Terms': '关键术语',
                                         'Review Questions': '复习题', 'Suggested Readings': '延伸阅读'})
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = sub_tag(h, 'span', {'Chapter Outline': '本章大纲', 'Introduction': '导言',
                                          'Summary': '本章小结', 'Key Terms': '关键术语',
                                          'Review Questions': '复习题', 'Suggested Readings': '延伸阅读',
                                          section_zh: section_zh}) if False else h
            # replace only the os-text span content, preserving number & divider
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + title_zh + x.group(3), h)
        elif h.strip().startswith('<h3') and 'Learning Outcomes' in h:
            b['zh'] = h.replace('Learning Outcomes', '学习成果')
        elif i == 'para-00001' and 'By the end of this section' in h:
            b['zh'] = h.replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
        elif i == 'list-00001' and obj_zh:
            b['zh'] = ul_localize(h, obj_zh)
        elif h.strip().startswith('<h4') and m:
            pass
    if m:
        for b in d['blocks']:
            key = re.sub(r'<[^>]+>', '', b['en']).strip()
            if key in m:
                b['zh'] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda x, z=m[key]: x.group(1) + z + x.group(3), b['en'])
