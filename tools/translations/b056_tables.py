# -*- coding: utf-8 -*-
import sys, re, html as H
sys.path.insert(0, 'tools/translations')
from b056_core import finish, table_localize, tr

# ---------- L | Standard Electrode (Half-Cell) Potentials ----------
slug = 'l-standard-electrode-half-cell-potentials'
zh = {
    'title-l-standard-electrode-half-cell-potentials':
        '<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">L | 标准电极（半电池）电势</span></h2>',
    'fs-idm126797824': table_localize(
        __import__('b056_core').load_page(slug)['blocks'][1]['en'],
        [('Half-Reaction', '半反应'), ('E', 'E')],
        summary_zh='表题“标准电极（半电池）电势”含两列：第一列为“半反应”，第二列为斜体大写 E 上标 0，单位为大写 V。表中列出各半反应及其标准电极电势数值。',
    ),
}
finish(slug, 'L | 标准电极（半电池）电势', zh)

# ---------- M | Half-Lives for Several Radioactive Isotopes ----------
slug = 'm-half-lives-for-several-radioactive-isotopes'
d = __import__('b056_core').load_page(slug)
by = {b['id']: b['en'] for b in d['blocks']}
zh = {
    'title-m-half-lives-for-several-radioactive-isotopes':
        '<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">M | 若干放射性同位素的半衰期</span></h2>',
    'fs-idp343615296': table_localize(
        by['fs-idp343615296'],
        [('Isotope', '同位素'), ('Half-Life', '半衰期'), ('Type of Emission', '衰变辐射类型')],
        summary_zh='本表列出若干放射性同位素的半衰期与衰变辐射类型，包含同位素、半衰期和辐射类型三栏，分左右两组排列。',
        aria_zh='若干放射性同位素的半衰期与衰变辐射类型表',
    ),
    'blk-00001': '<h3 data-type="footnote-refs-title">脚注</h3>',
    'blk-00003': tr(by['blk-00003'], [
        ('y = years, d = days, h = hours, m = minutes, s = seconds',
         'y = 年，d = 天，h = 小时，m = 分，s = 秒'),
        ('E.C. = electron capture, S.F. = Spontaneous fission',
         'E.C. = 电子俘获，S.F. = 自发裂变'),
    ]),
}
finish(slug, 'M | 若干放射性同位素的半衰期', zh)
