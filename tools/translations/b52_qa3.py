# -*- coding: utf-8 -*-
import json, re, sys
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from b52_qa import check

def P(slug, fixes):
    d=load_page(slug)
    zh=dict(json.load(open(f'data/translations/chemistry-2e/{slug}.json'))['blocks'])
    for bid, pairs in fixes.items():
        s=zh[bid]
        for a,b in pairs:
            assert a in s, (slug,bid,a[:100])
            s=s.replace(a,b)
        zh[bid]=s
    save(slug, d['title']['zh'], zh)
    _,left=check(slug)
    print(slug[:18], 'left', len(left))
    for k,w in left: print('  ',k,w[:100])

P('18-12-occurrence-preparation-and-properties-of-the-noble-gases', {
 'fs-idm17485520': [
  ('Krypton-xenon flash tubes are used to take high-speed photographs. An electric discharge through such a tube gives a very intense light that lasts only ',
   '氪氙闪光灯用于高速摄影。此类灯管中的放电可发出极强但仅持续 '),
  (' of a second.', ' 秒的光。'),
 ],
 'fs-idm82366128': [
  ('Stable compounds of xenon form when xenon reacts with fluorine.', '氙与氟反应可生成稳定的氙化合物。'),
  ('The material forms colorless crystals, which are stable at room temperature in a dry atmosphere.',
   '该物质形成无色晶体，在干燥气氛中室温下稳定。'),
  ('Compounds with oxygen are prepared by replacing fluorine atoms in the xenon fluorides with oxygen.',
   '含氧的氙化合物则通过用氧取代氟化氙中的氟原子制得。'),
 ],
 'fs-idm5757248': [
  ('in which xenon reaches its maximum oxidation sate of 8+.', '其中氙达到最高氧化态 +8。'),
 ],
})
