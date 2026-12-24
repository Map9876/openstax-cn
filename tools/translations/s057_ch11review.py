# -*- coding: utf-8 -*-
import json, sys, re
sys.path.insert(0, 'tools/translations')
from s047_core import title_block

BOOK = 'introduction-computer-science'
SLUG = '11-chapter-review'
TITLE = '章节复习'
items = [
 ('11-summary', '小结'),
 ('11-key-terms', '关键术语'),
 ('11-review-questions', '复习题'),
 ('11-conceptual-questions', '概念题'),
 ('11-practice-exercises', '练习题'),
 ('11-problem-set-a', '习题集 A'),
 ('11-problem-set-b', '习题集 B'),
 ('11-thought-provokers', '思考题'),
 ('11-labs', '实验'),
]
ul = '<ul>' + ''.join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in items) + '</ul>'
title_en = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Chapter Review</span></h2>'
d = {
 'book': BOOK, 'slug': SLUG,
 'title': {'en': 'Chapter Review', 'zh': TITLE},
 'chapter': '', 'chapter_title': '11 Web Applications Development',
 'unit': 'Building Modern End-to-End Solutions to Business and Social Problems',
 'source_url': 'https://openstax.org/books/introduction-computer-science/pages/11-chapter-review',
 'status': 'translated',
 'blocks': [
  {'id': 'title-11-chapter-review', 'tag': 'h2', 'en': title_en,
   'zh': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">%s</span></h2>' % TITLE,
   'text_en': 'Chapter Review', 'text_zh': TITLE},
  {'id': 'blk-00001', 'tag': 'h2', 'en': '<h2 data-type="title">Chapter Review</h2>',
   'zh': '<h2 data-type="title">%s</h2>' % TITLE, 'text_en': 'Chapter Review', 'text_zh': TITLE},
  {'id': 'blk-00002', 'tag': 'ul',
   'en': '<ul>' + ''.join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in [
     ('11-summary','Summary'),('11-key-terms','Key Terms'),('11-review-questions','Review Questions'),
     ('11-conceptual-questions','Conceptual Questions'),('11-practice-exercises','Practice Exercises'),
     ('11-problem-set-a','Problem Set A'),('11-problem-set-b','Problem Set B'),
     ('11-thought-provokers','Thought Provokers'),('11-labs','Labs')]) + '</ul>',
   'zh': ul,
   'text_en': ' '.join(t for _, t in [('11-summary','Summary'),('11-key-terms','Key Terms'),('11-review-questions','Review Questions'),('11-conceptual-questions','Conceptual Questions'),('11-practice-exercises','Practice Exercises'),('11-problem-set-a','Problem Set A'),('11-problem-set-b','Problem Set B'),('11-thought-provokers','Thought Provokers'),('11-labs','Labs')]),
   'text_zh': ' '.join(t for _, t in items)}
 ]
}
json.dump(d, open('data/books/%s/pages/%s.json' % (BOOK, SLUG), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump({'title_zh': TITLE, 'blocks': {b['id']: b['zh'] for b in d['blocks']}},
          open('data/translations/%s/%s.json' % (BOOK, SLUG), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('OK %s: %d blocks' % (SLUG, len(d['blocks'])))
