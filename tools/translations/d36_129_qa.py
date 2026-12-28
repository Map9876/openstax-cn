# -*- coding: utf-8 -*-
"""D36-129 评价题与章标题/尾注精译。"""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, SLUGS, BOOK
from d36_129_short import TITLES, TITLE_HEAD, QA

def clean(s): return re.sub(r'\s+', ' ', s.replace('\xa0', ' ')).strip()

def build():
    out = {}
    for slug in ('8-assessment-questions','9-assessment-questions','10-assessment-questions'):
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        items = QA[slug]
        m = {}
        qi = 0
        for b in d['blocks']:
            bid, tag, en = b['id'], b['tag'], b['en']
            if bid.startswith('title-'):
                m[bid] = re.sub(r'>([^<]*Assessment Questions[^<]*)<', lambda x: '>评价题<', en)
            elif bid == 'blk-00001' and tag == 'h2':
                m[bid] = '<h2 data-type="document-title" data-rex-keep="true">评价题</h2>'
            elif tag == 'div' and 'question-stem' in en:
                stem, opts = items[qi]; qi += 1
                assert clean(stem).startswith(clean(items[qi-1][0])[:45]) or clean(items[qi-1][0]).startswith(clean(stem)[:45]), (slug, qi, stem[:80], items[qi-1][0][:80])
                inner = re.search(r'<div data-type="question-stem">([\s\S]*?)</div>', en).group(1)
                # keep inline markup where present, replace plain English text with Chinese
                if '<' in inner:
                    inner_zh = re.sub(r'[A-Za-z][^<]*', lambda x: stem, inner, count=1)
                    inner_zh = re.sub(r'<i>(.*?)</i>', lambda x: '<em data-effect="italics">' + x.group(1) + '</em>', inner_zh)
                else:
                    inner_zh = stem
                m[bid] = '<div data-type="question-stem">' + inner_zh + '</div>'
            elif tag == 'ol' and 'question-answers' in en:
                # find preceding stem options
                if opts is None: pass
                lis = re.findall(r'(<li data-type="question-answer"[^>]*>)([\s\S]*?)(</li>)', en)
                assert len(lis) == len(opts), (slug, qi, len(lis), len(opts))
                def repl(li):
                    inner = li[1]
                    cc = re.search(r'<div data-type="answer-content">([\s\S]*?)</div>', inner)
                    body = cc.group(1) if cc else re.sub(r'<[^>]+>', '', inner).strip()
                    zhopt = opts.pop(0)
                    if '<' in body:
                        zhopt = re.sub(r'<i>(.*?)</i>', lambda x: '<em data-effect="italics">' + x.group(1) + '</em>', zhopt) if False else zhopt
                    return li[0] + (inner.replace(body, zhopt, 1) if cc else inner.replace(body, zhopt, 1)) + li[2]
                m[bid] = re.sub(r'(<li data-type="question-answer"[^>]*>)([\s\S]*?)(</li>)', repl, en)
            else:
                raise RuntimeError(f'unexpected {slug}/{bid}/{tag}')
        assert qi == len(items), (slug, qi, len(items))
        out[slug] = m

    for slug in ('chapter-1','chapter-2','chapter-3','chapter-4','chapter-5','8-endnotes','9-endnotes','10-endnotes','11-endnotes'):
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        m = {}
        for b in d['blocks']:
            bid, tag, en = b['id'], b['tag'], b['en']
            zh_head = TITLE_HEAD.get(b['text_en'].strip(), TITLES.get(slug))
            if bid.startswith('title-'):
                m[bid] = re.sub(r'>([^<]*)<', '>' + zh_head + '<', en)
            elif bid == 'blk-00001' and tag == 'h2':
                m[bid] = re.sub(r'<span class="os-text">([^<]*)</span>', lambda x: '<span class="os-text">' + zh_head + '</span>', en)
            elif tag == 'h3':
                m[bid] = '<h3 data-type="title">\n  <span class="os-title-label">评价题</span></h3>'
            else:
                raise RuntimeError(f'unexpected {slug}/{bid}/{tag}')
        out[slug] = m
    return out

if __name__ == '__main__':
    apply(build(), TITLES)
