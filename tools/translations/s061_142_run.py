# -*- coding: utf-8 -*-
"""S061: assemble 14.2 translation and verify English residue."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s061_142_p1 import bm, Z, P as P1
from s061_142_p2 import P as P2
from s061_142_p3 import P as P3
from s061_142_lists import P as PL
from s061_q import save_direct

Z = dict(Z); Z.update(P1); Z.update(P2); Z.update(P3); Z.update(PL)
# Fix inline English leftovers
Z['para-00217'] = Z['para-00217'].replace('将 stored 在云端', '将存储在云端')
Z['para-00230'] = Z['para-00230'].replace('also 带来一些潜在风险', '也带来一些潜在风险')
Z['para-00191'] = Z['para-00191'].replace('“ leap of faith（信任跃迁）”', '“信任跃迁（leap of faith）”')
Z['list-00052'] = Z['list-00052'].replace('从云 pivoting 进入', '从云横向移动进入')
Z['list-00006'] = Z['list-00006'].replace('（见第 14.4 节）', '')
Z['fig-00034'] = Z['fig-00034'].replace('(attribution: Copyright Rice University, OpenStax, under CC BY NC-SA 4.0 license; credit: reproduced with permission from Dave Levin)',
                                        '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可；经 Dave Levin 许可转载）')

ids = [b['id'] for b in bm.values()]
missing = set(ids) - set(Z)
extra = set(Z) - set(ids)
assert not missing and not extra, ('missing', missing, 'extra', extra)
# ensure no English sentences remain (>4 consecutive English words)
for bid, zh in Z.items():
    txt = re.sub(r'<[^>]+>', ' ', zh)
    bad = re.findall(r'(?:[A-Za-z][A-Za-z0-9_.\'-]*\s+){4,}[A-Za-z][A-Za-z0-9_.\'-]*', txt)
    if bad:
        print('ENGLISH-PHRASE', bid, bad[:4])

save_direct('14-2-cybersecurity-deep-dive', '14.2 网络安全深入探讨', Z)
