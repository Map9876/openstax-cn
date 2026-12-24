# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *

S = '3-introduction'
d = load(S)
by = head(S, '', '导言')
by['fig-00001'] = F(d['blocks'][1]['en'],
 '计算机与消息加密使用非常大的素数。（来源：Daderot/Wikimedia Commons 作品“Jefferson cylinder cipher (replica)”的修改版，公有领域）',
 '国家密码博物馆展出的杰斐逊圆筒密码器照片。')
by['blk-00001'] = '<h2 class="os-title">本章大纲</h2>'
by['blk-00003'] = O(d['blocks'][3]['en'], [
 '3.1', '素数与合数', '3.2', '整数', '3.3', '运算顺序',
 '3.4', '有理数', '3.5', '无理数', '3.6', '实数',
 '3.7', '时钟算术', '3.8', '指数', '3.9', '科学记数法',
 '3.10', '等差数列', '3.11', '等比数列',
])
by['blk-00003'] = by['blk-00003'].replace('aria-label="Go to Section ', 'aria-label="前往第 ')
by['page_17741f5b-fdd4-47e3-93b9-b141a1b746b6_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_17741f5b-fdd4-47e3-93b9-b141a1b746b6_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>'
save(S, '导言', by)
