# -*- coding: utf-8 -*-
"""Heading / figure / title translations for S015 chapter 8 sections."""
import sys, re
sys.path.insert(0, 'tools/translations')
from s015_core import *

HEAD = {
'8-1-gathering-and-organizing-data': {
 'title': '8.1 收集与整理数据',
 'blk-00001': '学习目标', 'blk-00003': '抽样与收集数据', 'blk-00005': '随机抽样',
 'blk-00013': '乔治·盖洛普', 'blk-00015': '整理数据', 'blk-00017': '分类数据的整理',
 'blk-00019': '创建分类频数分布', 'blk-00021': '定量数据', 'blk-00023': '创建定量频数分布',
 'blk-00025': '创建分组频数分布', 'blk-00027': '检验你的理解', 'blk-00041': '第 8.1 节 练习',
},
'8-2-visualizing-data': {
 'title': '8.2 数据可视化',
 'blk-00001': '学习目标', 'blk-00003': '分类数据的可视化', 'blk-00005': '求比例',
 'blk-00009': '条形图', 'blk-00011': '绘制条形图', 'blk-00013': '读取条形图',
 'blk-00015': '糖果颜色：频数与分布', 'blk-00017': '饼图', 'blk-00019': '制作饼图',
 'blk-00023': '弗洛伦斯·南丁格尔', 'blk-00025': '定量数据的可视化', 'blk-00027': '茎叶图',
 'blk-00029': '读取茎叶图', 'blk-00033': '绘制茎叶图', 'blk-00035': '直方图',
 'blk-00037': '绘制直方图', 'blk-00039': '用 Google 表格创建直方图', 'blk-00041': '带标签数据的条形图',
 'blk-00043': '绘制带标签数据的条形图', 'blk-00047': '误导性图形', 'blk-00049': '误导性图形',
 'blk-00053': '拿破仑失败的入侵', 'blk-00055': '检验你的理解', 'blk-00057': '第 8.2 节 练习',
},
'8-3-mean-median-and-mode': {
 'title': '8.3 平均数、中位数与众数',
 'blk-00001': '学习目标', 'blk-00003': '众数', 'blk-00005': '用茎叶图求众数',
 'blk-00009': '用频数分布求众数', 'blk-00013': '中位数', 'blk-00017': '用茎叶图求中位数',
 'blk-00021': '求中位数', 'blk-00025': '用频数分布求中位数', 'blk-00027': '平均数',
 'blk-00029': '求平均数', 'blk-00033': '用频数分布求平均数',
 'blk-00035': '用 Google 表格计算集中趋势度量', 'blk-00037': '众数、中位数与平均数，哪个更好？',
 'blk-00039': '选择集中趋势度量', 'blk-00047': '检验你的理解', 'blk-00061': '第 8.3 节 练习',
},
'8-4-range-and-standard-deviation': {
 'title': '8.4 极差与标准差',
 'blk-00001': '学习目标', 'blk-00003': '极差', 'blk-00005': '求极差',
 'blk-00009': '用 Google 表格求极差', 'blk-00013': '标准差', 'blk-00015': '计算标准差',
 'blk-00017': '用 Google 表格求标准差', 'blk-00021': '检验你的理解', 'blk-00043': '第 8.4 节 练习',
},
'8-5-percentiles': {
 'title': '8.5 百分位数',
 'blk-00001': '学习目标', 'blk-00003': '求百分位数', 'blk-00005': '求百分位数',
 'blk-00011': '用 Google 表格计算百分位数：平均 SAT 成绩',
 'blk-00021': '用 Google 表格计算百分位数：州内学费',
 'blk-00031': '检验你的理解', 'blk-00053': '第 8.5 节 练习',
},
'8-6-the-normal-distribution': {
 'title': '8.6 正态分布',
 'blk-00001': '学习目标', 'blk-00003': '走向正态', 'blk-00005': '约翰·凯里奇',
 'blk-00007': '正态分布', 'blk-00009': '识别正态分布的均值', 'blk-00011': '识别正态分布的标准差',
 'blk-00013': '识别正态分布的均值与标准差', 'blk-00015': '正态分布的性质：68-95-99.7 法则',
 'blk-00017': '用 68-95-99.7 法则求百分比', 'blk-00025': '用 68-95-99.7 法则求数据值',
 'blk-00033': '用 68-95-99.7 法则求其他比例', 'blk-00041': '标准化分数',
 'blk-00043': '数据标准化', 'blk-00045': '把标准化分数换算为原始值',
 'blk-00047': '用 Google 表格求正态百分位数', 'blk-00049': '用 Google 表格求百分位数',
 'blk-00053': '用 Google 表格求百分位数对应的数据值',
 'blk-00057': '检验你的理解', 'blk-00073': '第 8.6 节 练习',
},
'8-7-applications-of-the-normal-distribution': {
 'title': '8.7 正态分布的应用',
 'blk-00001': '学习目标', 'blk-00003': '大学入学考试', 'blk-00005': '评估大学入学考试成绩',
 'blk-00013': '抛硬币', 'blk-00015': '抛硬币', 'blk-00023': '分析正态分布的数据',
 'blk-00025': '用正态方法分析数据', 'blk-00029': '政治干预被揭露',
 'blk-00031': '检验你的理解', 'blk-00053': '第 8.7 节 练习',
},
}

FIG = {
'8-1-gathering-and-organizing-data': {
 'fig-00002': '调查常用于收集数据。（来源：“survey”，作者 Donnell King/Flickr，CC0 1.0 公共领域）',
 'fig-00001': '乔治·盖洛普是抽样调查技术的奠基人之一，其影响延续至今。（来源：“George Gallup at the National Press Club, Washington, D.C., 1969”，作者 Bernard Gotfryd/美国国会图书馆版画与摄影部，公共领域）',
},
'8-2-visualizing-data': {
 'fig-00010': '数据可视化有助于人们快速理解数据集的重要特征。（来源：“Group of diverse people having a business meeting”，作者 Rawpixel Ltd/Flickr，CC BY 2.0）',
 'fig-00011': '（数据来源：consumerreports.org/cars）',
 'fig-00015': '弗洛伦斯·南丁格尔对统计图形领域的重大贡献无论如何强调都不为过。（来源：“Florence Nightingale”，美国国会图书馆版画与摄影部）',
 'fig-00035': '米纳尔的拿破仑侵俄地图（来源：Carte de Charles Minard/Wikimedia，公共领域）',
},
'8-3-mean-median-and-mode': {
 'fig-00001': '说某人身高“平均”是什么意思？（来源：改编自作品 “I’m the tallest”，作者 Jenn Durfey/Flickr，CC BY 2.0）',
},
'8-4-range-and-standard-deviation': {
 'fig-00001': '离散程度的度量有助于我们更好地理解考试成绩。（来源：“Standardized test exams form with answers bubbled”，作者 Marco Verch Professional Photographer/Flickr，CC BY 2.0）',
},
'8-5-percentiles': {
 'fig-00001': '两名班级排名相同的毕业生，因学校人数不同，所处的百分位数可能不同。（来源：“graduation caps”，作者 John Walker/Flickr，CC BY 2.0）',
},
'8-6-the-normal-distribution': {
 'fig-00001': '对称的钟形分布自然出现在许多不同情境中，包括抛硬币。',
},
'8-7-applications-of-the-normal-distribution': {
 'fig-00001': '标准化考试成绩通常服从正态分布。（来源：“Taking a Test”，作者 Marco Verch Professional Photographer/Flickr，CC BY 2.0）',
 'fig-00003': '（数据来源：https://data.ed.gov）',
},
}

def apply_headings(slug):
    d = load(slug); B = {b['id']: b['en'] for b in d['blocks']}
    m = {}
    H = HEAD[slug]
    m[f'title-{slug}'] = head(slug, '', H['title'])[f'title-{slug}']
    k = [0]
    for b in d['blocks']:
        if b['tag'] in ('h2','h3','h4') and b['id'] in H:
            en = b['en']
            if '<span class="os-text">' in en:
                m[b['id']] = H2(en, H[b['id']])
            else:
                m[b['id']] = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                                    lambda x: x.group(1) + H[b['id']] + x.group(3), en, count=1)
        elif b['id'] in FIG.get(slug, {}):
            cap = FIG[slug][b['id']]
            z = B[b['id']].replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
            z = z.replace('aria-label="Click to enlarge image of ', 'aria-label="放大查看图片：')
            mt = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
            if mt:
                z = z[:mt.start(2)] + cap + z[mt.end(2):]
            else:
                z = z.replace('</figcaption>', '<span class="os-caption">' + cap + '</span></figcaption>')
            # translate alt/data-alt text
            for val in set(re.findall(r'(?:data-alt|alt|aria-label)="([^"]*)"', z)):
                if any(c.isalpha() for c in val) and 'Click to enlarge' not in val:
                    pass
            m[b['id']] = z
    return m

def H2(en, zh):
    return re.sub(r'(<span class="os-text">)[\s\S]*?(</span>)', lambda x: x.group(1) + zh + x.group(2), en)

def H34(en, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda x: x.group(1) + zh + x.group(3), en, count=1)

def fix_alt(zh):
    """Localize common English alt/aria-label strings while preserving markup."""
    return zh
