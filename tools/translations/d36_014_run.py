# -*- coding: utf-8 -*-
"""D36-014 translation driver."""
import sys, re
sys.path.insert(0, 'tools/translations')
import d36_014_core as C

total = 0
for slug in C.SLUGS:
    d = C.load(slug)
    C.save(slug, d)
    total += len(d['blocks'])
    print(f"OK {slug}: {len(d['blocks'])} blocks")
C.sync_counts()
print('TOTAL BLOCKS', total)
