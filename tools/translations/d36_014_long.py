# -*- coding: utf-8 -*-
"""Aggregated long-segment translations for D36-014."""
import sys
sys.path.insert(0, 'tools/translations')
from d36_014_long_a import LONG as A
from d36_014_long_b import LONG as B
from d36_014_long_c import LONG as C
from d36_014_long_d import LONG as D
LONG = {}
for m in (A, B, C, D):
    LONG.update(m)
