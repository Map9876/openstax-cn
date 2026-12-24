# -*- coding: utf-8 -*-
from b095_core import load, save, fig, text_nodes

slug = '45-introduction'
B = {b['id']: b['en'] for b in load(slug)['blocks']}
Z = {
 'title-45-introduction': text_nodes(B['title-45-introduction'], ['导言']),
 'fig-ch45_00_01': fig(B['fig-ch45_00_01'],
   '亚洲鲤鱼为躲避电捕而跃出水面。右图照片中的亚洲鲤鱼是 2010 年 5 月在美国伊利诺伊州小卡卢梅特河使用鱼藤酮（一种常用作杀虫剂的毒素）捕获的，目的是进一步了解该物种的种群状况。（图片来源：左图：USGS 修改；右图：美国海岸警卫队 David French 中尉修改）',
   '主图显示鱼跃出水面，插图显示容器中堆放的死鱼。'),
 'blk-00001': text_nodes(B['blk-00001'], ['本章大纲']),
 'blk-00003': text_nodes(B['blk-00003'], [
   '45.1', '种群人口统计学', '45.2', '生活史与自然选择',
   '45.3', '种群增长的环境限制', '45.4', '种群动态与调节',
   '45.5', '人类种群增长', '45.6', '群落生态学',
   '45.7', '行为生物学：行为的近因与终因',
 ]).replace('aria-label="Go to Section ', 'aria-label="前往第 ').replace('Population Demography"', '种群人口统计学"').replace('Life Histories and Natural Selection"', '生活史与自然选择"').replace('Environmental Limits to Population Growth"', '种群增长的环境限制"').replace('Population Dynamics and Regulation"', '种群动态与调节"').replace('Human Population Growth"', '人类种群增长"').replace('Community Ecology"', '群落生态学"').replace('Behavioral Biology: Proximate and Ultimate Causes of Behavior"', '行为生物学：行为的近因与终因"'),
 'page_f1b7e026-9ebf-4115-a1f6-f3c4ef365e21_titlecreatedbycookbook': text_nodes(B['page_f1b7e026-9ebf-4115-a1f6-f3c4ef365e21_titlecreatedbycookbook'], ['导言']),
 'fs-idm44169040': '<p id="fs-idm44169040">想象一下周末下午驾驶一艘小机动船顺河而下：水面平静，你正享受温暖的阳光和凉爽的微风，突然一条重达 20 磅的银鲤砸在头上。由于亚洲鲤鱼的存在，这如今已成为伊利诺伊州和密苏里州许多河流与运河系统上的现实风险。</p>',
}
save(slug, '导言', Z)
