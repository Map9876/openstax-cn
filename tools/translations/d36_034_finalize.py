# -*- coding: utf-8 -*-
"""D36-034 全量收尾与一致性校验"""
import sys, json
sys.path.insert(0, 'tools/translations')
from d36_034_core import SLUGS, BOOK, load, setup, finish
import d36_034_intro
d36_034_intro.run()
for slug in SLUGS:
    d = load(slug)
    setup(d, slug)
    for b in d['blocks']:
        if b['id'].startswith('page_') and b['id'].endswith('_titlecreatedbycookbook') and not b.get('zh'):
            b['zh'] = b['en'].replace('>Introduction<', '>导言<')
    finish(d, slug)
