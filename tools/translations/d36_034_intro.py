# -*- coding: utf-8 -*-
"""D36-034 第 12–14 章导言译文"""
import sys
sys.path.insert(0, 'tools/translations')
from d36_034_core import load, setup, inline_fill, html_para, fig_localize, put, finish, cite_aria
from d36_034_caps import CAPTIONS

P = {
'12-introduction': {
'OSC_AmGov_12_00_Inaugurate': CAPTIONS['OSC_AmGov_12_00_Inaugurate'],
'fs-id1172503351016': '总统职位是美国政府中最引人注目的职位（{{0}}）。1787 年制宪会议上，代表们接受必须赋予一位相对强大有力的行政首长以权力，但也要求这位行政首长受联邦其他部门及宪法本身的制衡。随时间推移，总统权力因应情势与挑战而增长；然而时至今日，总统仍须与其他部门协作方能最有成效。单边行动——总统在重大且后果深远的事项上独自决断，如贝拉克·奥巴马总统针对伊朗核协议的策略——必然引发争议，并暗示联邦政府内部可能存在严重问题。卓有成效的总统，尤其在和平时期，是那些通过说服与妥协同其他部门合作以实现政策目标者。',
'fs-id1172503325207': '总统拥有哪些权力、机遇与限制？行政首长在当代政治体制中如何领导？什么指引着行政首长的行动，包括单边行动？若与他人协作办事最为有效，总统又如何做到？哪些因素会妨碍这一目标？本章回答这些及关于全国最醒目领导者的问题。',
},
'13-introduction': {
'OSC_AmGov_13_00_Unions': CAPTIONS['OSC_AmGov_13_00_Unions'],
'fs-id1163757302562': '若民主制度难以平衡个人自由与集体福祉，司法部门可以说是个人最有希望被听见的部门。例如，对寻求基于性取向获得保护者而言，近年法院扩展了权利，如 2015 年最高法院裁定同性伴侣有权在全部五十州结婚（{{0}}）。{{1}}',
'fs-id1163757532926': '美国法院以两项成就自豪：（1）作为制衡体系一环，捍卫美国宪法免受其他政府部门侵犯；（2）保护个人权利免遭社会与政府压迫。联邦层面，九名最高法院大法官由总统提名、参议院确认并终身任职，从而拥有履职所需独立性；但法院权力仅限于其决定受理之案件的裁决。{{0}}',
'fs-id1163757200482': '法院如何作出决定？如何运用权力保护个人权利？法院如何组织，最高法院又与其他法院有何不同？本章通过勾勒美国司法部门的权力，回答这些及其他问题。',
},
'14-introduction': {
'OSC_AmGov_14_00_StCapitol': CAPTIONS['OSC_AmGov_14_00_StCapitol'],
'fs-id1163756416136': '立法者与大法官作出的争议性国家政策决定往往占据头条、刷屏社媒，州与地方政务却较少激发热情。然而若想一想哪一级政府每日对我们影响最直接，无疑是最贴近我们的那一层：市、县、学区与州政府。无论是养护我们每日行驶的道路、提供刷牙用的清洁水，还是为高等教育分配财政支持，州与地方政府提供的资源塑造着我们的日常生活，包括你最终的学费账单（{{0}}）。',
'fs-id1163756144684': '州与地方政府如何获得作出这些决定的权威？各州文化及其他差异又如何引导其行动？国家与州政府在政策事务间存在哪些张力？市长与州长享有哪些独特权力？本章通过回答这些及其他问题，探讨州与地方政府在我们生活中的角色。',
},
}

def run():
    for slug, P0 in P.items():
        d = load(slug); setup(d, slug)
        B = {b['id']: b['en'] for b in d['blocks']}
        for bid in ('title-'+slug, 'blk-00001', 'blk-00003'):
            pass
        for bid, zh in P0.items():
            assert bid in B, (slug, bid)
            if bid.startswith(('OSC_', 'OSX_')):
                put(d, bid, fig_localize(B[bid], zh))
            elif '{{' in zh:
                put(d, bid, inline_fill(B[bid], zh))
            else:
                put(d, bid, html_para(bid, zh))
        # setup handles titles, outline and figure if missing
        for b in d['blocks']:
            if b['id'].startswith('page_') and b['id'].endswith('_titlecreatedbycookbook') and not b.get('zh'):
                b['zh'] = cite_aria(b['en'].replace('>Introduction<', '>导言<'))
        finish(d, slug)

if __name__ == '__main__':
    run()
