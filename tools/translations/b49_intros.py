# -*- coding: utf-8 -*-
import sys, re, html as H
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig

OUTLINE = {
 '15-introduction': {
   'Precipitation and Dissolution': '沉淀与溶解',
   'Lewis Acids and Bases': '路易斯酸碱',
   'Multiple Equilibria': '多重平衡',
 },
 '16-introduction': {
   'Spontaneity': '自发性',
   'Entropy': '熵',
   'The Second and Third Laws of Thermodynamics': '热力学第二定律与第三定律',
   'Free Energy': '自由能',
 },
}

def outline_zh(en, names):
    z = en
    for eng, zh in names.items():
        z = z.replace('<span class="os-text">' + eng + '</span>', '<span class="os-text">' + zh + '</span>')
        z = z.replace(f'aria-label="Go to Section {eng}"', f'aria-label="转到 {zh}"')
    return z

for slug, names in OUTLINE.items():
    d=load_page(slug); by={b['id']:b for b in d['blocks']}
    num = slug.split('-')[0]
    zh={}
    zh['title-'+slug]=f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">引言</span></h2>'
    zh['abstract-1']='<ul>'+''.join(f'<li>{v}</li>' for v in names.values())+'</ul>'
    zh['blk-00001']='<h2 class="os-title">章节大纲</h2>'
    zh['blk-00003']=outline_zh(by['blk-00003']['en'], names)
    for bid,b in by.items():
        if b['tag']=='div':
            cap = None
            if slug=='15-introduction':
                cap = '萤石晶体簇。萤石（氟化钙，CaF<sub>2</sub>）是难溶离子型固体的典型例子，其溶解度可用溶度积描述。（来源：修改自 James St. John 的作品）'
            else:
                cap = '间歇泉是自然界中热力学原理的生动展示。地下通道深处的水处于高压下并被岩浆加热至高温。当靠近地表的一处水达到沸点并被排出时，压力骤降使更大量的水闪蒸沸腾，猛烈喷出蒸汽和水，形成壮观的喷发。（来源：修改自黄石国家公园的作品）'
            alt = '一簇透明晶体照片，以立方体为主，兼有八面体；中央大立方晶体中心呈深祖母绿色，边角为深紫色，中心偏右有一小块宝蓝色区域。' if slug=='15-introduction' else '建筑物、树木和大片无植被区域的航拍照片，上方升起一股蒸汽羽流。'
            zh[bid]=localize_fig(b['en'], caption_zh=cap, alt_zh=alt)
        elif b['tag']=='h2' and bid.startswith('page_'):
            zh[bid]=b['en'].replace('<span class="os-text">Introduction</span>','<span class="os-text">引言</span>')
    save(slug,'引言',zh)
