# -*- coding: utf-8 -*-
"""Fix D36-129 QA blocks: replace all text nodes with clean Chinese, keep attributes/order."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, BOOK
from d36_129_short import TITLES, QA_EN, QA_ZH

def fix_stem(en, zh):
    assert re.search(r'[\u4e00-\u9fff]', zh), zh
    return '<div data-type="question-stem">' + zh + '</div>'

def fix_ol(en, zh_opts):
    lis = re.findall(r'(<li data-type="question-answer"[^>]*>)([\s\S]*?)(</li>)', en)
    assert len(lis) == len(zh_opts), (len(lis), len(zh_opts))
    it = iter(zh_opts)
    return re.sub(r'(<li data-type="question-answer"[^>]*>)([\s\S]*?)(</li>)',
                  lambda m: m.group(1) + '<div data-type="answer-content">' + next(it) + '</div>' + m.group(3), en)

def build():
    out = {}
    for slug in ('8-assessment-questions','9-assessment-questions','10-assessment-questions'):
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        items = QA_ZH[slug]
        m = {}
        qi = 0
        for b in d['blocks']:
            bid, en = b['id'], b['en']
            if bid.startswith('title-'):
                m[bid] = re.sub(r'>([^<]*Assessment Questions[^<]*)<', '>评价题<', en)
            elif bid == 'blk-00001' and b['tag'] == 'h2':
                m[bid] = '<h2 data-type="document-title" data-rex-keep="true">评价题</h2>'
            elif 'question-stem' in en:
                m[bid] = fix_stem(en, items[qi])
                qi += 1
            elif 'question-answers' in en:
                m[bid] = fix_ol(en, QA_EN[slug][qi-1][1])
        assert qi == len(items), (slug, qi, len(items))
        b0, b1 = d['blocks'][2], d['blocks'][3]
        assert 'question-stem' in b0['en'] and 'question-answers' in b1['en']
        m[b0['id']] = fix_stem(b0['en'], items[0])
        m[b1['id']] = fix_ol(b1['en'], QA_EN[slug][0][1])
        assert '联邦法律强制要求' in m['blk-00005'] if slug == '8-assessment-questions' else True
        out[slug] = m
    return out

if __name__ == '__main__':
    apply(build(), TITLES)
