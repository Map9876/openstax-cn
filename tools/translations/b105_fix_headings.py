# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from b105_core import *

def head_any(en, zh):
    m = re.match(r'^(\s*<h[2-4]\b[^>]*>)([\s\S]*)(</h[2-4]>\s*)$', en)
    assert m, en[:80]
    return m.group(1) + text_nodes(m.group(2), [zh]) + m.group(3)

for slug, title_zh, heads in [
 ('10-1-cloning-and-genetic-engineering', '10.1 克隆与基因工程', {
  'blk-00001': '操作遗传物质', 'blk-00003': '核酸结构回顾', 'blk-00005': '核酸的分离',
  'blk-00007': '凝胶电泳', 'blk-00009': '聚合酶链式反应', 'blk-00011': '克隆',
  'blk-00013': '分子克隆', 'blk-00015': '生殖性克隆', 'blk-00017': '基因工程'}),
 ('10-2-biotechnology-in-medicine-and-agriculture', '10.2 医学与农业中的生物技术', {
  'blk-00001': '遗传诊断与基因治疗', 'blk-00003': '疫苗、抗生素与激素的生产',
  'blk-00005': '转基因动物', 'blk-00007': '转基因植物',
  'blk-00009': '利用根癌农杆菌（Agrobacterium tumefaciens）转化植物',
  'blk-00011': '有机杀虫剂苏云金芽孢杆菌（Bacillus thuringiensis）',
  'blk-00013': 'FlavrSavr 番茄'}),
 ('10-3-genomics-and-proteomics', '10.3 基因组学与蛋白质组学', {
  'blk-00001': '基因组作图', 'blk-00003': '全基因组测序', 'blk-00005': '基因组学的应用',
  'blk-00007': '在个体水平预测疾病风险', 'blk-00009': '基因编辑', 'blk-00011': '全基因组关联研究',
  'blk-00013': '药物基因组学', 'blk-00015': '宏基因组学', 'blk-00017': '新型生物燃料的开发',
  'blk-00019': '线粒体基因组学', 'blk-00021': '基因组学在法医分析中的应用', 'blk-00023': '基因组学在农业中的应用',
  'blk-00025': '蛋白质组学'}),
]:
    d = load(slug)
    tr = json.load(open(f'data/translations/concepts-biology/{slug}.json'))
    by = {b['id']: tr['blocks'][b['id']] for b in d['blocks']}
    for b in d['blocks']:
        if b['id'] in heads:
            by[b['id']] = head_any(b['en'], heads[b['id']])
    save(slug, title_zh, by)
