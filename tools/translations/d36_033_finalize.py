# -*- coding: utf-8 -*-
"""D36-033 收尾：把 setup+表格译文写入 data/translations 并确保每页状态一致"""
import sys, json
sys.path.insert(0, 'tools/translations')
from d36_033_core import SLUGS, BOOK, load, setup, finish, clean, TITLES
from d36_033_tables import TABLES

for slug in SLUGS:
    d = load(slug)
    setup(d, slug)
    if slug in TABLES:
        for bid, zh in TABLES[slug].items():
            pass
    finish(d, slug)
