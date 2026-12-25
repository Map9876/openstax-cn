# -*- coding: utf-8 -*-
"""D36-006 translation driver."""
import sys
sys.path.insert(0, 'tools/translations')
import d36_006_core as C

total = 0
for slug in C.SLUGS:
    d = C.load(slug)
    C.save(slug, d)
    total += len(d['blocks'])
    print(f"OK {slug}: {len(d['blocks'])} blocks")
C.sync_counts()
res = C.residual()
print('RESIDUAL', len(res))
for r in res[:20]:
    print('  ', r)
print('TOTAL BLOCKS', total)
