# -*- coding: utf-8 -*-
"""S071: 10-suggested-readings"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-suggested-readings'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + '延伸阅读' + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Suggested Readings', '延伸阅读')

READ = {
'para-00027': 'Cheibub, José Antonio、Zachary Elkins 与 Tom Ginsburg：《Beyond Presidentialism and Parliamentarianism》，<em data-effect="italics">British Journal of Political Science</em> 44 卷第 3 期（2014 年 7 月）：515–544。',
'para-00029': 'Goodsell, Charles T.：<em data-effect="italics">The New Case for Bureaucracy</em>。华盛顿特区：Sage/CQ Press，2015 年。',
'para-00030': 'Howell, William G. 与 Terry M. Moe：<em data-effect="italics">Presidents, Populism, and the Crisis of Democracy</em>。芝加哥：芝加哥大学出版社，2020 年。',
'para-00031': 'Lijphart, Arend 编：<em data-effect="italics">Parliamentary versus Presidential Government</em>。纽约：牛津大学出版社，1992 年。',
'para-00032': 'Mayhew, David：<em data-effect="italics">Divided We Govern</em>。第 2 版。纽黑文，康涅狄格州：耶鲁大学出版社，2005 年。',
'para-00033': 'Neustadt, Richard：<em data-effect="italics">Presidential Power and the Modern Presidents: The Politics of Leadership from Roosevelt to Reagan</em>。修订版。纽约：自由出版社，1991 年。',
'para-00034': 'Samuels, David：《Executive-Legislative Relations》。载于 Charles Boix 与 Susan Stokes 编 <em data-effect="italics">Oxford Handbook of Comparative Politics</em>。纽约：牛津大学出版社，2006 年。',
'para-00035': 'Schmitter, Philippe 与 Terry L. Karl：《What Democracy Is . . . and Is Not》，<em data-effect="italics">Journal of Democracy</em> 2 卷（1991 年）：75–88。',
'para-00036': 'Yackee, Susan Webb：《The Politics of Rulemaking》，<em data-effect="italics">Annual Review of Political Science</em> 22 卷（2019 年）：37–55。',
}
for bid, zh in READ.items():
    en = B[bid]['en']
    B[bid]['zh'] = en[:en.index('>') + 1] + zh + '</p>'

save(slug, d)
