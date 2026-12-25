# -*- coding: utf-8 -*-
"""D36-002 translation driver."""
import sys, re
sys.path.insert(0, 'tools/translations')
import d36_002_core as C

total = 0
for slug in C.SLUGS:
    d = C.load(slug)
    C.save(slug, d, {})
    total += len(d['blocks'])
    # report residual English prose nodes
    residual = []
    for b in d['blocks']:
        en_nodes = [C.norm(re.split(r'(<[^>]+>)', b['en'])[i]) for i in C.prose_indices(b['en'])]
        zh_nodes = [C.norm(re.split(r'(<[^>]+>)', b['zh'])[i]) for i in C.prose_indices(b['zh'])]
        for e, z in zip(en_nodes, zh_nodes):
            if re.search(r'[A-Za-z]{3}', e) and not re.search(r'[\u4e00-\u9fff]', z):
                if not re.search(r'(Math|MathML|os-number|os-text|checkmark|nbsp)', e):
                    residual.append((b['id'], e[:90], z[:90]))
    print(f"OK {slug}: {len(d['blocks'])} blocks, {len(residual)} residual")
    for r in residual[:15]:
        print('   ', r)
C.sync_counts()
print('TOTAL BLOCKS', total)
