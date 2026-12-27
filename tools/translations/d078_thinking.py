# -*- coding: utf-8 -*-
"""D078: 7-thinking-ahead & 8-thinking-ahead"""
import sys
sys.path.insert(0, 'tools/translations')
from d078_common import *

def do_think(s, title_zh, chapters, fig_title, fig_cap, fig_alt, ps):
    b = {k: v['en'] for k, v in by(s).items()}
    z = {
      f'title-{s}': title_block(s, title_zh),
      'blk-00001': '<h2 class="os-title">章节大纲</h2>',
      'blk-00003': local(sub_items(b['blk-00003'], chapters)),
      f'page_{"0bb91d10-14bd-49f7-ae1c-d97d421465b6" if s.startswith("7") else "05a1c8d2-7400-4b6a-ada6-c3179952f725"}_titlecreatedbycookbook':
        section_span(b[f'page_{"0bb91d10-14bd-49f7-ae1c-d97d421465b6" if s.startswith("7") else "05a1c8d2-7400-4b6a-ada6-c3179952f725"}_titlecreatedbycookbook'], title_zh),
    }
    for bid, (fcap, falt) in ps.items():
        z[bid] = local(R(b[bid], [(fcap[0], fcap[1])]))
    # figures
    for bid, blk in b.items():
        if blk.startswith('<div class="os-figure has-splash"'):
            z[bid] = fig_zh(blk, fig_title, fig_cap, fig_alt)
            # caption text may be truncated in source; handle
    save(s, title_zh, z)

# 7-thinking-ahead
s = '7-thinking-ahead'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '超前思考'),
 'blk-00001': '<h2 class="os-title">章节大纲</h2>',
 'blk-00003': local(sub_items(b['blk-00003'], [
   '<a class="os-chapter-objective" href="7-1-overview-of-our-planetary-system" aria-label="Go to Section 7.1 Overview of Our Planetary System" data-page-slug="7-1-overview-of-our-planetary-system" data-page-uuid="c9239bd9-a44b-4187-a3f9-d0a5511b45e4" data-page-fragment=""><span class="os-number">7.1</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">太阳系概览</span></a>',
   '<a class="os-chapter-objective" href="7-2-composition-and-structure-of-planets" aria-label="Go to Section 7.2 Composition and Structure of Planets" data-page-slug="7-2-composition-and-structure-of-planets" data-page-uuid="89bccab6-a207-484d-95ac-e59f72e0a4f8" data-page-fragment=""><span class="os-number">7.2</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">行星的组成与结构</span></a>',
   '<a class="os-chapter-objective" href="7-3-dating-planetary-surfaces" aria-label="Go to Section 7.3 Dating Planetary Surfaces" data-page-slug="7-3-dating-planetary-surfaces" data-page-uuid="9e21231f-4dd5-4589-87a4-f0abd02bde90" data-page-fragment=""><span class="os-number">7.3</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">行星表面测年</span></a>',
   '<a class="os-chapter-objective" href="7-4-origin-of-the-solar-system" aria-label="Go to Section 7.4 Origin of the Solar System" data-page-slug="7-4-origin-of-the-solar-system" data-page-uuid="777e7e4d-3bf1-4488-b693-d43f89c58994" data-page-fragment=""><span class="os-number">7.4</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">太阳系的起源</span></a>',
 ])),
 'page_0bb91d10-14bd-49f7-ae1c-d97d421465b6_titlecreatedbycookbook':
   section_span(b['page_0bb91d10-14bd-49f7-ae1c-d97d421465b6_titlecreatedbycookbook'], '超前思考'),
 'OSC_Astro_07_00_MarsSurfac': fig_zh(b['OSC_Astro_07_00_MarsSurfac'],
   '火星“自画像”。', '这张照片由火星“好奇号”漫游车拍摄。',
   '好奇号漫游车在火星表面的图像。在这幅拼接照片中，漫游车停在锈红色的火星土壤上，背景是连绵山丘与带着尘色的天空；由于多帧合成，图像边缘呈锯齿状。'),
 'fs-id1170325248960': p('fs-id1170325248960', '太阳周围是一个由众多世界构成的复杂系统，环境条件千差万别：八颗大行星、许多矮行星、数百颗卫星以及无数较小天体。很大程度上多亏航天器造访，如今我们已能把太阳系成员想象成和地球一样的“其他世界”，各有自己的化学与地质史、以及星际游客有朝一日或许能亲临的独特景观。有人把近几十年称为“行星探测的黄金时代”，可与 15 世纪的大航海时代相比：那时巨型帆船穿梭于地球大洋，人类开始熟悉自己星球的全貌。'),
 'fs-id1170324935901': p('fs-id1170324935901', '本章讨论我们的行星系，并引入比较行星学这一思想——通过相互比较来研究行星如何运作。我们不仅想认识各颗行星本身，更想了解它们能告诉我们关于整个太阳系起源与演化的什么。接下来几章将描述太阳系中较知名的成员，并开始把它们与近期发现的、绕其他恒星运行的数千颗行星作比较。'),
}
save(s, '超前思考', z)

s = '8-thinking-ahead'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '超前思考'),
 'blk-00001': '<h2 class="os-title">章节大纲</h2>',
 'blk-00003': local(sub_items(b['blk-00003'], [
   '<a class="os-chapter-objective" href="8-1-the-global-perspective" aria-label="Go to Section 8.1 The Global Perspective" data-page-slug="8-1-the-global-perspective" data-page-uuid="7c4fae08-3cc6-4e08-9ee0-12158c0f3071" data-page-fragment=""><span class="os-number">8.1</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">全球视角</span></a>',
   '<a class="os-chapter-objective" href="8-2-earths-crust" aria-label="Go to Section 8.2 Earth’s Crust" data-page-slug="8-2-earths-crust" data-page-uuid="06448fca-ae6c-4146-a3e1-b13d8c765c63" data-page-fragment=""><span class="os-number">8.2</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">地球的地壳</span></a>',
   '<a class="os-chapter-objective" href="8-3-earths-atmosphere" aria-label="Go to Section 8.3 Earth’s Atmosphere" data-page-slug="8-3-earths-atmosphere" data-page-uuid="c5fa6993-c0ee-45f0-ab80-c983b0677452" data-page-fragment=""><span class="os-number">8.3</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">地球的大气</span></a>',
   '<a class="os-chapter-objective" href="8-4-life-chemical-evolution-and-climate-change" aria-label="Go to Section 8.4 Life, Chemical Evolution, and Climate Change" data-page-slug="8-4-life-chemical-evolution-and-climate-change" data-page-uuid="f9261cd1-436c-498c-aa22-b81749400913" data-page-fragment=""><span class="os-number">8.4</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">生命、化学演化与气候变化</span></a>',
   '<a class="os-chapter-objective" href="8-5-cosmic-influences-on-the-evolution-of-earth" aria-label="Go to Section 8.5 Cosmic Influences on the Evolution of Earth" data-page-slug="8-5-cosmic-influences-on-the-evolution-of-earth" data-page-uuid="b90e376a-c576-4e98-88fc-de2b19526a40" data-page-fragment=""><span class="os-number">8.5</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">宇宙因素对地球演化的影响</span></a>',
 ])),
 'page_05a1c8d2-7400-4b6a-ada6-c3179952f725_titlecreatedbycookbook':
   section_span(b['page_05a1c8d2-7400-4b6a-ada6-c3179952f725_titlecreatedbycookbook'], '超前思考'),
 'OSC_Astro_08_00_MoltenLava': fig_zh(b['OSC_Astro_08_00_MoltenLava'],
   '活跃的地质活动。',
   '本图于 2006 年由国际空间站拍摄，显示阿留申群岛克利夫兰火山喷出的火山灰柱。灰柱虽仅可见约两小时，却见证了地球地壳的动态本质。（来源：NASA 作品的修改版）',
   '从太空拍摄的火山喷发。一大股深灰色烟柱从阿拉斯加克利夫兰火山积雪覆盖的山顶升起。'),
 'fs-id1170324938482': p('fs-id1170324938482', '太阳系中没有大气的世界似乎布满大小不一的撞击坑；相反，地球撞击坑很少，却有浓厚大气和活跃的地表活动。尽管撞击在地球上的发生速率曾与其他世界相同，但撞击坑后来被地壳与大气的作用抹去了。许多其他世界撞击坑清晰持久，而地球面貌迥异——对比二者，能告诉我们关于地球历史的什么？'),
 'fs-id1170325445347': R(b['fs-id1170325445347'], [
   ('As our first step in exploring the solar system in more detail, we turn to the most familiar planet, our own <span data-type="term" class="no-emphasis" id="term-00001" group-by="E">Earth</span>.',
    '作为更细致探索太阳系的第一步，我们转向最熟悉的行星——我们自己的<span data-type="term" class="no-emphasis" id="term-00001" group-by="E">地球</span>。'),
   ('The first humans to see Earth as a blue sphere floating in the blackness of space were the astronauts who made the first voyage around the Moon in 1968.',
    '最早看到地球如蓝色球体悬浮在漆黑太空中的人，是 1968 年首次绕月飞行的宇航员。'),
   ('For many people, the historic images showing our world as a small, distant globe represent a pivotal moment in human history, when it became difficult for educated human beings to view our world without a global perspective.',
    '对许多人而言，这些把我们的世界呈现为一颗遥远小球的historic 图像，标志着人类历史的一个转折点：从此受过教育的人很难再不以全球视角看待我们的世界。'),
   ('In this chapter, we examine the composition and structure of our planet with its envelope of ocean and atmosphere.',
    '本章考察我们这颗被海洋与大气包裹的星球的组成与结构。'),
   ('We ask how our terrestrial environment came to be the way it is today, and how it compares with other planets.',
    '我们追问地球环境何以成为今日样貌，以及它与其他行星相比如何。'),
 ]),
}
z['fs-id1170325445347'] = z['fs-id1170325445347'].replace('这些把我们的世界呈现为一颗遥远小球的historic 图像', '这些把我们的世界呈现为一颗遥远小球的历史性图像')
save(s, '超前思考', z)
