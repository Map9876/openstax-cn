# -*- coding: utf-8 -*-
import json, re, sys
sys.path.insert(0, 'tools/translations')
from b104_core import clean

slugs=['8-3-extensions-of-the-laws-of-inheritance','8-key-terms','8-chapter-summary','8-visual-connection-questions','8-review-questions','8-critical-thinking-questions','9-introduction','9-1-the-structure-of-dna','9-2-dna-replication','9-3-transcription','9-4-translation','9-5-how-genes-are-regulated']
for s in slugs:
    tp=f'data/books/concepts-biology/pages/{s}.json'
    trp=f'data/translations/concepts-biology/{s}.json'
    p=json.load(open(tp)); t=json.load(open(trp))
    assert p['title']['zh']==t['title_zh']
    assert [b['id'] for b in p['blocks']]==list(t['blocks'].keys())
    for b in p['blocks']:
        z=t['blocks'][b['id']]
        assert b['zh']==z and b['text_zh']==clean(z)
        # fix double closing </p> and English "Click to enlarge image of"
        fixed=z.replace('</p></p>','</p>').replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
        if fixed!=z:
            z=fixed; t['blocks'][b['id']]=z; b['zh']=z; b['text_zh']=clean(z)
        # check no untranslated aria-label / goto section
        for m in re.findall(r'aria-label="([^"]*)"', z):
            assert not (re.search(r'\b(the|and|of|with|for|shows|photo|View|Go to|Section)\b', m, re.I)
                and not re.search(r'[\u4e00-\u9fff]', m) or m.startswith('Click to enlarge') or 'View Figure' in m or 'View Table' in m or 'Go to ' in m), (s, b['id'], m)
    json.dump(p, open(tp,'w'), ensure_ascii=False, indent=2)
    json.dump(t, open(trp,'w'), ensure_ascii=False, indent=2)
print('QA OK')
