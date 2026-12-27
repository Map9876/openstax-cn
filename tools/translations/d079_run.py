# -*- coding: utf-8 -*-
"""D36-079 master patch runner."""
import sys
sys.path.insert(0, 'tools/translations')
import d079_core
import d079_p1, d079_p2, d079_p3, d079_p4, d079_p5, d079_p6, d079_p7, d079_p8, d079_figs, d079_tables, d079_polish, d079_refs, d079_fix_head
from d079_patch import apply_patch

if __name__ == '__main__':
    d079_core.run()
    apply_patch()
