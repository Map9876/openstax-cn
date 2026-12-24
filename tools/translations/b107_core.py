# -*- coding: utf-8 -*-
from b106_core import *

def head12(slug, num, zh):
    return {f'title-{slug}': f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>',
            'blk-00001': f'<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">{zh}</span></h2>'}
