# -*- coding: utf-8 -*-
from b085_core import load, save, dl

slug = '34-key-terms'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
TERMS = [
 ('alimentary canal', '消化道', '具有口和肛门的管状消化系统'),
 ('aminopeptidase', '氨肽酶', '将肽分解为单个氨基酸的蛋白酶；由小肠刷状缘分泌'),
 ('anus', '肛门', '废物排出的出口'),
 ('bile', '胆汁', '由肝脏产生的消化液；对脂类消化十分重要'),
 ('bolus', '食团', '经咀嚼并被唾液润湿后形成的食物团块'),
 ('carboxypeptidase', '羧肽酶', '将肽分解为单个氨基酸的蛋白酶；由小肠刷状缘分泌'),
 ('carnivore', '肉食动物', '以动物肉体为食的动物'),
 ('cephalic phase', '头期', '消化的第一阶段，由食物刺激引发的神经反应所控制'),
 ('cholecystokinin', '胆囊收缩素', '刺激胆囊收缩以释放胆汁的激素'),
 ('chylomicron', '乳糜微粒', '小脂类球粒'),
 ('chyme', '食糜', '部分消化的食物与胃液的混合物'),
 ('chymotrypsin', '胰凝乳蛋白酶', '胰腺蛋白酶'),
 ('digestion', '消化', '将食物机械性和化学性分解为小有机碎片的过程'),
 ('dipeptidase', '二肽酶', '将肽分解为单个氨基酸的蛋白酶；由小肠刷状缘分泌'),
 ('duodenum', '十二指肠', '小肠的第一部分，碳水化合物和脂肪的大部分消化在此进行'),
 ('elastase', '弹性蛋白酶', '胰腺蛋白酶'),
 ('endocrine system', '内分泌系统', '控制体内各腺体反应并在适当时间释放激素的系统'),
 ('esophagus', '食管', '连接口腔与胃的管状器官'),
 ('essential nutrient', '必需营养素', '机体无法合成、必须从食物中获取的营养素'),
 ('gallbladder', '胆囊', '储存并浓缩胆汁的器官'),
 ('gastric inhibitory peptide', '胃抑制肽', '小肠在脂肪酸和糖存在时分泌的激素；抑制胃酸产生与蠕动，以减缓食物进入小肠的速率'),
 ('gastric phase', '胃期', '食物进入胃后开始的消化阶段；胃酸与酶处理摄入的物质'),
 ('gastrin', '胃泌素', '刺激胃分泌盐酸的激素'),
 ('gastrovascular cavity', '消化循环腔', '仅有一个开口的消化系统'),
 ('gizzard', '砂囊', '磨碎食物的肌肉器官'),
 ('herbivore', '草食动物', '仅以植物为食的动物'),
 ('ileum', '回肠', '小肠的最后一段；连接小肠与大肠；对维生素 B-12 的吸收很重要'),
 ('ingestion', '摄食', '摄入食物的动作'),
 ('intestinal phase', '肠期', '消化的第三阶段；食糜进入小肠时开始，触发消化分泌并控制胃排空速率'),
 ('jejunum', '空肠', '小肠的第二部分'),
 ('lactase', '乳糖酶', '将乳糖分解为葡萄糖和半乳糖的酶'),
 ('large intestine', '大肠', '从未消化物质中重吸收水分并处理废物的消化器官'),
 ('lipase', '脂肪酶', '化学性分解脂类的酶'),
 ('liver', '肝脏', '产生胆汁用于消化并处理维生素与脂类的器官'),
 ('maltase', '麦芽糖酶', '将麦芽糖分解为葡萄糖的酶'),
 ('mineral', '矿物质', '在体内发挥重要作用的无机元素分子'),
 ('monogastric', '单胃的', '由单室胃构成的消化系统'),
 ('omnivore', '杂食动物', '既食植物又食动物的动物'),
 ('pancreas', '胰腺', '分泌消化液的腺体'),
 ('pepsin', '胃蛋白酶', '胃中的酶，主要作用是消化蛋白质'),
 ('pepsinogen', '胃蛋白酶原', '胃蛋白酶的无活性形式'),
 ('peristalsis', '蠕动', '肌肉组织波浪状的运动'),
 ('proventriculus', '腺胃', '鸟胃的腺体部分'),
 ('rectum', '直肠', '排便前储存粪便的身体部位'),
 ('roughage', '粗饲料', '能量低、纤维含量高的食物成分'),
 ('ruminant', '反刍动物', '胃分为四个室的动物'),
 ('salivary amylase', '唾液淀粉酶', '唾液中的酶，将碳水化合物转化为麦芽糖'),
 ('secretin', '胰泌素', '刺激小肠分泌碳酸氢钠的激素'),
 ('small intestine', '小肠', '蛋白质、脂肪和碳水化合物消化最终完成的器官'),
 ('somatostatin', '生长抑素', '胃排空时释放以停止胃酸分泌的激素'),
 ('sphincter', '括约肌', '控制物质在消化道内移动的环状肌带'),
 ('stomach', '胃', '含酸性消化液的囊状器官'),
 ('sucrase', '蔗糖酶', '将蔗糖分解为葡萄糖和果糖的酶'),
 ('trypsin', '胰蛋白酶', '分解蛋白质的胰腺蛋白酶'),
 ('villi', '绒毛', '小肠内表面的褶皱，作用是增大吸收面积'),
 ('vitamin', '维生素', '维持生命所必需、需少量摄取有机物质'),
]
assert len(TERMS) == len(d['blocks']) - 2
z = {
 'title-34-key-terms': '<h2 data-type="document-title"><span class="os-number">34</span> <span class="os-text">关键术语</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">关键术语</span></h2>',
}
for b, (en_term, zh_term, zh_def) in zip(d['blocks'][2:], TERMS):
    assert b['en'].split('<dt>')[1].split('</dt>')[0] == en_term, (b['id'], en_term)
    z[b['id']] = dl(b['en'], zh_term, zh_def)
save(slug, '关键术语', z)
