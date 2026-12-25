# -*- coding: utf-8 -*-
"""Aggregated phrase-level glossary for D36-014."""
import sys
sys.path.insert(0, 'tools/translations')
from d36_014_residual import FULL
from d36_014_auto import AUTO
GLOSSARY = {}
GLOSSARY.update(AUTO)
GLOSSARY.update(FULL)
