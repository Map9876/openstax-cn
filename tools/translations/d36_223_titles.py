# -*- coding: utf-8 -*-
"""D36-223 Chinese page titles for college-physics-ap-courses (ch20-22)."""
import html

TITLES = {
 '20-6-electric-hazards-and-the-human-body': '20.6 用电危险与人体',
 '20-7-nerve-conduction-electrocardiograms': '20.7 神经传导与心电图',
 '20-glossary': '第 20 章 术语表',
 '20-section-summary': '第 20 章 本节小结',
 '20-conceptual-questions': '第 20 章 概念题',
 '20-problems-exercises': '第 20 章 习题与练习',
 '20-test-prep-for-ap-r-courses': '第 20 章 AP® 课程备考',
 '21-connection-for-ap-r-courses': 'AP® 课程联系',
 '21-1-resistors-in-series-and-parallel': '21.1 串联与并联电阻',
 '21-2-electromotive-force-terminal-voltage': '21.2 电动势：端电压',
 '21-3-kirchhoffs-rules': '21.3 基尔霍夫定律',
 '21-4-dc-voltmeters-and-ammeters': '21.4 直流电压表与电流表',
 '21-5-null-measurements': '21.5 零示法测量',
 '21-6-dc-circuits-containing-resistors-and-capacitors': '21.6 含电阻与电容的直流电路',
 '21-glossary': '第 21 章 术语表',
 '21-section-summary': '第 21 章 本节小结',
 '21-conceptual-questions': '第 21 章 概念题',
 '21-problems-exercises': '第 21 章 习题与练习',
 '21-test-prep-for-ap-r-courses': '第 21 章 AP® 课程备考',
 '22-connection-for-ap-r-courses': 'AP® 课程联系',
 '22-1-magnets': '22.1 磁体',
 '22-2-ferromagnets-and-electromagnets': '22.2 铁磁体与电磁体',
 '22-3-magnetic-fields-and-magnetic-field-lines': '22.3 磁场与磁感线',
 '22-4-magnetic-field-strength-force-on-a-moving-charge-in-a-magnetic-field': '22.4 磁场强度：运动电荷在磁场中所受的力',
 '22-5-force-on-a-moving-charge-in-a-magnetic-field-examples-and-applications': '22.5 运动电荷在磁场中所受的力：实例与应用',
 '22-6-the-hall-effect': '22.6 霍尔效应',
 '22-7-magnetic-force-on-a-current-carrying-conductor': '22.7 载流导体所受的磁力',
 '22-8-torque-on-a-current-loop-motors-and-meters': '22.8 载流线圈所受的力矩：电动机与电表',
 '22-9-magnetic-fields-produced-by-currents-amperes-law': '22.9 电流产生的磁场：安培定律',
 '22-10-magnetic-force-between-two-parallel-conductors': '22.10 两条平行导体之间的磁力',
 '22-11-more-applications-of-magnetism': '22.11 磁学的更多应用',
 '22-glossary': '第 22 章 术语表',
 '22-section-summary': '第 22 章 本节小结',
 '22-conceptual-questions': '第 22 章 概念题',
 '22-problems-exercises': '第 22 章 习题与练习',
 '22-test-prep-for-ap-r-courses': '第 22 章 AP® 课程备考',
}

def title_for(slug, en_title):
    if slug in TITLES:
        return TITLES[slug]
    # fallback: translate generic titles with chapter prefix if needed
    return html.unescape(en_title)
