# -*- coding: utf-8 -*-
from b081_core import load, save, tr, fig_caps

slug = '29-introduction'
d = load(slug)
z = {}
z['title-29-introduction'] = '<h2 data-type="document-title"><span class="os-number">29</span> <span class="os-text">引言</span></h2>'
z['fig-ch29_00_01'] = fig_caps(d['blocks'][1]['en'], [
    ('Examples of critically endangered vertebrate species include (a) the Siberian tiger', '极度濒危脊椎动物的例子包括（a）西伯利亚虎'),
    ('(b) the mountain gorilla', '（b）山地大猩猩'),
    ('(c) the harpy eagle', '（c）角雕'),
    ('(The harpy eagle is considered "near threatened" globally, but critically endangered in much of its former range in Mexico and Central America.)', '（角雕在全球范围内被列为“近危”，但在其墨西哥和中美洲的大部分原有分布区内属于极度濒危。）'),
    ('(credit a: modification of work by Dave Pape; credit b: modification of work by Dave Proffer; credit c: modification of work by Haui Ared)', '（图片来源：a 由 Dave Pape 修改；b 由 Dave Proffer 修改；c 由 Haui Ared 修改）'),
], '照片显示一只老虎、一只大猩猩和一只雕。')
z['blk-00001'] = '<h2 class="os-title">本章纲要</h2>'
z['blk-00003'] = tr(d['blocks'][3]['en'], [
    ('Go to Section 29.1 Chordates', '前往 29.1 脊索动物'),
    ('Go to Section 29.2 Fishes', '前往 29.2 鱼类'),
    ('Go to Section 29.3 Amphibians', '前往 29.3 两栖动物'),
    ('Go to Section 29.4 Reptiles', '前往 29.4 爬行动物'),
    ('Go to Section 29.5 Birds', '前往 29.5 鸟类'),
    ('Go to Section 29.6 Mammals', '前往 29.6 哺乳动物'),
    ('Go to Section 29.7 The Evolution of Primates', '前往 29.7 灵长类的演化'),
    ('>Chordates<', '>脊索动物<'),
    ('>Fishes<', '>鱼类<'),
    ('>Amphibians<', '>两栖动物<'),
    ('>Reptiles<', '>爬行动物<'),
    ('>Birds<', '>鸟类<'),
    ('>Mammals<', '>哺乳动物<'),
    ('>The Evolution of Primates<', '>灵长类的演化<'),
])
z['page_b49a0d13-c3b3-46e5-a0f1-074ef9836fd5_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_b49a0d13-c3b3-46e5-a0f1-074ef9836fd5_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">引言</span></h2>'
save(slug, '引言', z)
