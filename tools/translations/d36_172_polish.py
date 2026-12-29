# -*- coding: utf-8 -*-
"""D36-172: second pass over translated blocks to remove residual English and repair wording."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_172_titles as T
import d36_172_terms as G
import d36_172_core as CORE
import d36_172_engine as eng
import d36_172_more as M

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'

PH = {
 '第一管路防御': '第一道防线',
 '第一线防御': '第一道防线',
 '最多常见': '最常见',
 '保护保护': '保护',
 '至关重要': '重要',
 '器官身体': '人体器官',
 '健康健康福祉': '健康与福祉',
 '呼吸呼吸': '呼吸',
 '评估评估': '评估',
 '护理护理': '护理',
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'by the end of this section': '学完本节后',
 'the end of this section': '本节末尾',
 'first line of defense': '第一道防线',
 'line of defense': '防线',
 'physical barrier': '物理屏障',
 'external environment': '外部环境',
 'internal environment': '内部环境',
 'special populations': '特殊人群',
 'health promotion': '健康促进',
 'skin integrity': '皮肤完整性',
 'wound healing': '伤口愈合',
 'health history': '健康史',
 'nursing intervention': '护理干预',
 'nursing interventions': '护理干预',
 'risk factors': '危险因素',
 'risk factor': '危险因素',
 'vital role': '重要作用',
 'a vital role': '重要作用',
 'is characterized by': '以……为特征',
 'are characterized by': '以……为特征',
 'because of': '由于',
 'with the exception of': '除……之外',
 'in addition to': '除……之外',
 'in addition': '此外',
 'for example': '例如',
 'such as': '例如',
 'in order to': '为了',
 'as well as': '以及',
 'regardless of': '无论',
 'instead of': '而非',
 'due to': '由于',
 'according to': '根据',
 'based on': '基于',
 'prior to': '在……之前',
 'as a result of': '由于',
 'with regard to': '关于',
 'in terms of': '就……而言',
 'in the event of': '若发生',
 'in the absence of': '在缺乏……的情况下',
 'under the supervision of': '在……监督下',
 'in accordance with': '依照',
 'in compliance with': '遵循',
 'in conjunction with': '结合',
 'on the basis of': '基于',
 'as needed': '按需',
 'as ordered': '按医嘱',
 'link to learning': '拓展学习',
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'in addition to': '除……之外', 'in addition': '此外', 'for example': '例如',
 'for instance': '例如', 'such as': '例如', 'in general': '一般地',
 'in this section': '在本节中', 'in this chapter': '在本章中',
 'however': '然而', 'therefore': '因此', 'thus': '因此', 'additionally': '此外',
 'moreover': '此外', 'furthermore': '此外', 'similarly': '类似地', 'finally': '最后',
 'note that': '注意，', 'recall that': '回顾，', 'according to': '根据',
 'based on': '基于', 'in order to': '为了', 'prior to': '在……之前',
 'as a result of': '由于', 'due to': '由于', 'with regard to': '关于',
 'in terms of': '就……而言', 'is defined as': '定义为', 'are defined as': '定义为',
 'is known as': '称为', 'are known as': '称为', 'refers to': '是指',
 'is used to': '用于', 'are used to': '用于', 'is responsible for': '负责',
 'are responsible for': '负责', 'is required to': '必须', 'are required to': '必须',
 'should be': '应当', 'must be': '必须', 'may be': '可以是', 'will be': '将是',
 'it is important to': '重要的是', 'it is important that': '重要的是',
 'it is critical to': '至关重要', 'it is essential to': '必不可少的是',
 'the nurse should': '护士应当', 'the nurse must': '护士必须', 'the nurse may': '护士可以',
 'the nurse will': '护士将', 'the nurse is': '护士是', 'the nurse': '护士',
 'nurses should': '护士应当', 'nurses must': '护士必须', 'nurses': '护士',
 'the patient’s': '患者的', "the patient's": '患者的', 'the patient': '患者',
 'patients’': '患者的', "patients'": '患者的', 'patients': '患者',
 'the provider’s': '医疗提供者的', "the provider's": '医疗提供者的',
 'the provider': '医疗提供者', 'health care provider': '医疗提供者',
 'healthcare provider': '医疗提供者', 'primary care provider': '初级保健提供者',
 'in the event of': '若发生', 'in the absence of': '在缺乏……的情况下',
 'regardless of': '无论', 'instead of': '而非', 'as well as': '以及',
 'along with': '连同', 'at least': '至少', 'at a time': '一次',
 'one or more': '一个或多个', 'a variety of': '多种', 'a number of': '若干',
 'in compliance with': '遵循', 'in accordance with': '依照',
 'under the supervision of': '在……监督下', 'with the exception of': '除……之外',
 'on the basis of': '基于', 'in conjunction with': '结合',
 'refer back to': '回顾', 'refer to': '参见', 'see chapter': '参见第',
 'as needed': '按需', 'as ordered': '按医嘱',
 'per institutional policy': '按机构规定', 'according to the': '根据',
 'link to learning': '拓展学习', 'real rn stories': '真实注册护士故事',
 'patient conversations': '患者对话', 'life-stage context': '生命阶段背景',
 'cultural context': '文化语境', 'clinical judgment measurement model': '临床判断测量模型',
 'clinical safety and procedures (qsen)': '临床安全与程序（QSEN）',
 'unfolding case study': '逐步展开的案例研究', 'take action': '采取行动',
 'recognize cues': '识别线索', 'analyze cues': '分析线索',
 'generate solutions': '生成方案', 'form a hypothesis': '提出假设',
 'evaluate outcomes': '评价结局', 'prioritize hypotheses': '优先假设',
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'by the end of this section': '学完本节后',
 'by the end': '到最后', 'end of this section': '本节末尾',
 'the end of': '……的末尾', 'first line of defense': '第一道防线',
 'line of defense': '防线',

 'subjective data': '主观资料', 'objective data': '客观资料',
 'nursing assessment': '护理评估', 'health history': '健康史',
 'breath sounds': '呼吸音', 'skin integrity': '皮肤完整性',
}
for k, v in G.TERMS.items():
    if ' ' in k:
        PH.setdefault(k, v)
for k, v in eng.PHRASE.items():
    if ' ' in k and v:
        PH.setdefault(k, v)

WORDS = {}
for src in (CORE.WORDS, CORE.FUNC, CORE.EXTRA, CORE.MORE, CORE.MORE2, M.WORDS, eng.TERM, eng.PHRASE):
    for k, v in src.items():
        if ' ' not in k and not re.search(r'[A-Za-z]{5,}', str(v)):
            WORDS.setdefault(k.lower(), v)
for k, v in G.TERMS.items():
    if ' ' not in k:
        WORDS[k.lower()] = v
WORDS.update({
 'that': '', 'which': '', 'who': '', 'whom': '', 'whose': '', 'being': '',
 'does': '', 'doesn': '', 'didn': '', 'isn': '', 'aren': '', 'wasn': '', 'weren': '',
 'cannot': '无法', 'can’t': '无法', "can't": '无法', 'don’t': '不', "don't": '不',
 'doesn’t': '不', "doesn't": '不', 'didn’t': '不', "didn't": '不',
 'isn’t': '不是', "isn't": '不是', 'aren’t': '不是', "aren't": '不是',
 'stimulation': '刺激', 'stimulate': '刺激', 'stimulates': '刺激',
 'act': '作用', 'acts': '作用', 'active': '活跃', 'activity': '活动',
 'growth': '生长', 'growths': '赘生物', 'development': '发育',
 'assessment': '评估', 'assessments': '评估', 'assess': '评估',
 'findings': '评估结果', 'finding': '发现', 'results': '结果',
 'symptoms': '症状', 'symptom': '症状', 'signs': '体征', 'sign': '体征',
 'risk': '风险', 'risks': '风险', 'factors': '因素', 'factor': '因素',
 'layers': '层', 'layer': '层', 'cells': '细胞', 'cell': '细胞',
 'tissues': '组织', 'tissue': '组织', 'structures': '结构', 'structure': '结构',
 'functions': '功能', 'function': '功能', 'surfaces': '表面', 'surface': '表面',
 'membrane': '膜', 'membranes': '膜', 'muscles': '肌肉', 'muscle': '肌肉',
 'nerves': '神经', 'nerve': '神经', 'vessels': '血管', 'vessel': '血管',
 'blood': '血液', 'fluid': '液体', 'fluids': '液体', 'air': '空气',
 'skin': '皮肤', 'eyes': '眼', 'eye': '眼', 'ears': '耳', 'ear': '耳',
 'nose': '鼻', 'mouth': '口腔', 'throat': '咽喉', 'head': '头部', 'neck': '颈部',
 'chest': '胸部', 'thorax': '胸廓', 'lungs': '肺', 'lung': '肺',
 'breast': '乳房', 'breasts': '乳房', 'lymph': '淋巴',
 'pain': '疼痛', 'swelling': '肿胀', 'color': '颜色', 'temperature': '温度',
 'moisture': '湿度', 'texture': '质地', 'turgor': '弹性',
 'healing': '愈合', 'injury': '损伤', 'injuries': '损伤', 'trauma': '创伤',
 'disease': '疾病', 'diseases': '疾病', 'disorder': '疾患', 'disorders': '疾患',
 'condition': '状况', 'conditions': '状况', 'syndrome': '综合征',
 'infection': '感染', 'infections': '感染', 'inflammation': '炎症',
 'lesions': '皮损', 'lesion': '皮损', 'rash': '皮疹', 'rashes': '皮疹',
 'blisters': '水疱', 'blister': '水疱', 'ulcers': '溃疡', 'ulcer': '溃疡',
 'scars': '瘢痕', 'scar': '瘢痕', 'crust': '结痂', 'scales': '鳞屑',
 'sweat': '汗液', 'sebum': '皮脂', 'hair': '毛发', 'hairs': '毛发',
 'glands': '腺体', 'gland': '腺体', 'hormones': '激素', 'hormone': '激素',
 'oxygen': '氧气', 'carbon dioxide': '二氧化碳', 'ventilation': '通气',
 'inspiration': '吸气', 'expiration': '呼气', 'respiration': '呼吸',
 'respiratory': '呼吸的', 'breathing': '呼吸', 'breaths': '呼吸',
 'pulse': '脉搏', 'rate': '速率', 'rates': '速率', 'volume': '容量', 'volumes': '容积',
 'pressure': '压力', 'pressures': '压力', 'sounds': '音', 'sound': '音',
 'vibration': '振动', 'vibrations': '振动', 'fremitus': '触觉语颤',
 'symmetry': '对称性', 'symmetrical': '对称的', 'asymmetry': '不对称',
 'position': '体位', 'positions': '体位', 'posture': '姿势',
 'patient': '患者', 'patients': '患者', 'nurse': '护士', 'nurses': '护士',
 'provider': '医疗提供者', 'providers': '医疗提供者', 'clinician': '临床医师',
 'documentation': '记录', 'document': '记录', 'record': '记录',
 'interview': '问诊', 'questions': '问题', 'question': '问题',
 'history': '史', 'physical': '身体的', 'exam': '检查', 'examination': '检查',
 'procedure': '操作', 'procedures': '操作', 'technique': '技术',
 'equipment': '设备', 'stethoscope': '听诊器', 'thermometer': '体温计',
 'normal': '正常', 'abnormal': '异常', 'usual': '通常', 'typical': '典型',
 'common': '常见', 'rare': '罕见', 'severe': '严重', 'mild': '轻度',
 'acute': '急性', 'chronic': '慢性', 'significant': '显著', 'important': '重要',
 'necessary': '必要', 'essential': '必不可少', 'appropriate': '适当',
 'possible': '可能', 'likely': '可能', 'potential': '潜在',
 'different': '不同', 'various': '各种', 'several': '若干', 'multiple': '多个',
 'similar': '相似', 'specific': '特定', 'particular': '特定', 'certain': '某些',
 'increased': '增加', 'decreased': '减少', 'higher': '较高', 'lower': '较低',
 'larger': '较大', 'smaller': '较小', 'greater': '较大', 'less': '较少',
 'more': '更多', 'most': '最多', 'least': '最少', 'many': '许多', 'much': '大量',
 'few': '少量', 'little': '少量', 'very': '很', 'extremely': '极其',
 'especially': '尤其', 'particularly': '尤其', 'often': '经常',
 'frequently': '频繁', 'usually': '通常', 'typically': '通常', 'always': '始终',
 'never': '从不', 'sometimes': '有时', 'rarely': '罕见', 'still': '仍然',
 'already': '已经', 'again': '再次', 'only': '仅', 'just': '仅仅', 'even': '甚至',
 'quickly': '迅速', 'rapidly': '迅速', 'slowly': '缓慢', 'gradually': '逐渐',
 'easily': '容易', 'closely': '密切', 'carefully': '仔细', 'accurately': '准确',
 'directly': '直接', 'immediately': '立即', 'promptly': '及时', 'fully': '完全',
 'commonly': '通常', 'generally': '一般', 'specifically': '具体', 'mainly': '主要',
 'primarily': '主要', 'mostly': '主要', 'during': '在……期间',
 'before': '在……之前', 'after': '在……之后', 'since': '自……以来',
 'until': '直到', 'while': '而', 'when': '当', 'where': '在……处',
 'whereas': '而', 'although': '尽管', 'though': '尽管', 'because': '因为',
 'if': '如果', 'unless': '除非', 'whether': '是否', 'also': '也', 'too': '也',
 'both': '两者', 'each': '每', 'every': '每', 'all': '全部', 'some': '一些',
 'any': '任何', 'no': '无', 'none': '无', 'not': '不', 'either': '任一',
 'neither': '两者均不', 'within': '在……内', 'outside': '在……外',
 'inside': '在……内', 'through': '通过', 'throughout': '贯穿',
 'between': '在……之间', 'among': '在……之间', 'across': '横跨',
 'along': '沿', 'against': '对抗', 'toward': '朝向', 'towards': '朝向',
 'around': '周围', 'about': '关于', 'above': '高于', 'below': '低于',
 'under': '低于', 'over': '超过', 'beyond': '超出', 'upon': '在……时',
 'without': '无', 'with': '伴', 'from': '从', 'into': '进入', 'onto': '至……上',
 'to': '至', 'of': '的', 'for': '为', 'by': '通过', 'in': '在', 'on': '在', 'at': '在',
 'and': '与', 'or': '或', 'but': '但', 'is': '是', 'are': '是', 'be': '是',
 'was': '是', 'were': '是', 'been': '是', 'has': '已', 'have': '有', 'had': '已',
 'can': '可以', 'may': '可以', 'will': '将', 'would': '将', 'should': '应当',
 'could': '可以', 'must': '必须', 'this': '此', 'these': '这些', 'those': '那些',
 'its': '其', 'their': '其', 'our': '我们的', 'we': '我们', 'it': '其',
 'than': '比', 'then': '然后', 'there': '那里', 'here': '这里', 'what': '什么',
 'how': '如何', 'why': '为何', 'please': '请', 'note': '注意', 'recall': '回顾',
 'type': '类型', 'types': '类型', 'form': '形式', 'forms': '形式',
 'level': '水平', 'levels': '水平', 'amount': '量', 'amounts': '量',
 'number': '数量', 'ratio': '比值', 'measure': '测量', 'measurement': '测量',
 'value': '值', 'values': '值', 'range': '范围', 'ranges': '范围',
 'limit': '限制', 'limits': '限制', 'site': '部位', 'area': '区域', 'areas': '区域',
 'space': '间隙', 'spaces': '间隙', 'side': '侧', 'sides': '侧', 'part': '部分',
 'cause': '原因', 'causes': '引起', 'caused': '引起', 'causing': '引起',
 'lead': '导致', 'leads': '导致', 'result': '结果', 'resulting': '导致',
 'affect': '影响', 'affects': '影响', 'provide': '提供', 'provides': '提供',
 'require': '需要', 'requires': '需要', 'indicate': '提示', 'indicates': '提示',
 'suggest': '提示', 'suggests': '提示', 'reflect': '反映', 'reflects': '反映',
 'occur': '发生', 'occurs': '发生', 'include': '包括', 'includes': '包括',
 'including': '包括', 'contain': '含有', 'contains': '含有', 'consist': '由……组成',
 'consists': '由……组成', 'protect': '保护', 'protects': '保护',
 'help': '帮助', 'helps': '帮助', 'allow': '允许', 'allows': '允许',
 'prevent': '预防', 'prevents': '预防', 'reduce': '减少', 'reduces': '减少',
 'increase': '增加', 'increases': '增加', 'decrease': '减少', 'decreases': '减少',
 'control': '控制', 'controls': '控制', 'regulate': '调节', 'regulates': '调节',
 'produce': '产生', 'produces': '产生', 'secrete': '分泌', 'secretes': '分泌',
 'absorb': '吸收', 'absorbs': '吸收', 'transport': '转运', 'transports': '转运',
 'detect': '检测', 'detects': '检测', 'identify': '识别', 'identifies': '识别',
 'observe': '观察', 'observes': '观察', 'palpate': '触诊', 'inspect': '视诊',
 'auscultate': '听诊', 'measure': '测量', 'record': '记录', 'document': '记录',
 'report': '报告', 'reports': '报告', 'ask': '询问', 'asks': '询问',
 'check': '检查', 'checks': '检查', 'confirm': '确认', 'verify': '核实',
 'perform': '执行', 'performs': '执行', 'assist': '协助', 'assists': '协助',
 'educate': '宣教', 'teach': '指导', 'instruct': '指导', 'advise': '建议',
 'monitor': '监测', 'monitors': '监测', 'evaluate': '评价', 'evaluates': '评价',
 'treat': '治疗', 'treatment': '治疗', 'manage': '管理', 'management': '管理',
 'care': '护理', 'nursing': '护理', 'clinical': '临床', 'medical': '医疗',
 'health': '健康', 'healthcare': '医疗', 'hospital': '医院', 'setting': '环境',
 'education': '教育', 'training': '培训', 'research': '研究', 'evidence': '证据',
 'guidelines': '指南', 'guideline': '指南', 'standards': '标准', 'standard': '标准',
 'protocol': '方案', 'policy': '规定', 'safety': '安全', 'quality': '质量',
 'communication': '沟通', 'interaction': '互动', 'relationship': '关系',
 'support': '支持', 'information': '信息', 'data': '资料', 'knowledge': '知识',
 'understanding': '理解', 'awareness': '意识', 'confidence': '信心',
 'comfort': '舒适', 'hygiene': '卫生', 'nutrition': '营养', 'hydration': '水分',
 'mobility': '活动能力', 'sleep': '睡眠', 'rest': '休息', 'stress': '压力',
 'aging': '衰老', 'older': '年长', 'elderly': '老年', 'infant': '婴儿',
 'infants': '婴儿', 'child': '儿童', 'children': '儿童', 'adult': '成人',
 'adults': '成人', 'newborn': '新生儿', 'newborns': '新生儿', 'adolescent': '青少年',
 'women': '女性', 'woman': '女性', 'men': '男性', 'man': '男性',
 'male': '男性', 'female': '女性', 'ethnic': '族群的', 'cultural': '文化的',
 'culture': '文化', 'genetic': '遗传的', 'genetics': '遗传学', 'environmental': '环境的',
 'behavioral': '行为的', 'lifestyle': '生活方式', 'psychosocial': '心理社会',
 'physical': '身体的', 'mental': '心理的', 'emotional': '情绪的',
})
KEEP = {k.lower() for k in CORE.KEEP}
KEEP.update({'qsen', 'openstax', 'richard', 'baker', 'terry', 'rice', 'flickr', 'wikimedia',
             'pubmed', 'statpearls', 'ncbi', 'nih', 'cdc', 'who', 'fda', 'hipaa',
             'tbi', 'gerd', 'copd', 'osa', 'pnd', 'sle', 'tlc', 'ac', 'bc',
             'mmhg', 'bpm', 'meq', 'ml', 'mg', 'mcg', 'kg', 'na', 'k', 'ca',
             'cl', 'o2', 'co2', 'ph', 's1', 's2', 's3', 'adl', 'ppe', 'rn',
             'lpn', 'cna', 'ehr', 'emr', 'sbar', 'figure', 'table', 'chapter',
             'section', 'click', 'view', 'image', 'credit', 'flickr'})
PH_KEYS = sorted({k for k in PH if k and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)
PH_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PH_KEYS) + r')(?![A-Za-z])')
W_KEYS = sorted({k for k in WORDS if k and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)
W_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in W_KEYS) + r')(?![A-Za-z])')

def zhify(text):
    s = PH_RE.sub(lambda m: PH.get(m.group(1).lower()) or m.group(1), text)
    s = W_RE.sub(lambda m: WORDS.get(m.group(1).lower()) or m.group(1), s)
    s = PH_RE.sub(lambda m: PH.get(m.group(1).lower()) or m.group(1), s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = s.replace('&amp;', '&')
    s = re.sub(r'\(\s*&\s*,\s*(\d{4}[a-z]?)\)', r'(作者等, \1)', s)
    s = re.sub(r'\(\s*&\s*([A-Za-z]+)\s*,\s*(\d{4}[a-z]?)\)', r'(等与\1, \2)', s)
    s = re.sub(r'\(\s*([A-Za-z]+)\s*&\s*,\s*(\d{4}[a-z]?)\)', r'(\1等, \2)', s)
    s = re.sub(r'([\u4e00-\u9fff])\s*,\s*(?=[\u4e00-\u9fff])', r'\1，', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=\s|$)', '。', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s*;\s*', '；', s)
    s = re.sub(r'\s*\.\s*(?=[\u4e00-\u9fff])', '。', s)
    s = re.sub(r'\s*,\s*(?=[\u4e00-\u9fff])', '，', s)
    s = re.sub(r'\s+([，。；：、])', r'\1', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'\s{2,}', ' ', s)
    s = re.sub(r'\s+([,.;:!?])', r'\1', s)
    s = re.sub(r'\s{2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    s = s.replace('&amp;', '&')
    s = s.replace('，,', '，').replace('，。', '。').replace('，，', '，')
    s = re.sub(r'\(\s*&\s*,\s*(\d{4}[a-z]?)\)', r'(作者等, \1)', s)
    s = re.sub(r'\(\s*&\s*amp;\s*,\s*(\d{4}[a-z]?)\)', r'(作者等, \1)', s)
    return s.strip()

def polish_block(zh, en):
    zh = re.sub(r'末端节，能够\s*[:：]?', '学完本节后，你将能够：', zh)
    zh = re.sub(r'第一[管路]?线防御', '第一道防线', zh)
    zh = zh.replace('最多常见', '最常见').replace('保护保护', '保护')
    zh = zh.replace('至关重要人类健康健康福祉', '对人类健康与福祉至关重要')
    zh = zh.replace('身体健康’s', '人体').replace('身体’s', '人体的')
    zh = zh.replace('护士发挥重要角色', '护士发挥着重要作用')
    zh = zh.replace('末端节', '本节末尾')
    zh = zh.replace('身体’s', '人体').replace('身体’', '人体')
    zh = zh.replace('最多重要', '最重要').replace('最多常见', '最常见')
    zh = zh.replace('，,', '，').replace('，。', '。').replace('；;', '；')
    zh = re.sub(r'\s+([，。；：、])', r'\1', zh)
    zh = re.sub(r'([，。；：、])\s+', r'\1', zh)
    if 'data-rex-keep="true"' in en:
        m = re.search(r'<span class="os-number">([\d.]+)</span>', en)
        if m:
            num = m.group(1)
            zh = re.sub(r'(<span[^>]*\bos-text\b[^>]*>)' + re.escape(num) + r'\s*', r'\1', zh, count=1)
    for attr in ('data-alt', 'alt', 'aria-label'):
        def fix_attr(m):
            val = html.unescape(m.group(2))
            if not re.search(r'[A-Za-z]{3,}', val) or val.startswith(('http://', 'https://')):
                return m.group(0)
            if val.startswith('Click to enlarge image of '):
                return m.group(1) + html.escape('点击放大：' + zhify(val[len('Click to enlarge image of '):]), quote=True) + '"'
            if val.startswith('View '):
                mm = re.fullmatch(r'View (Figure|Table)\s*([\d.]+)', val)
                if mm:
                    return m.group(1) + html.escape('查看' + ('图 ' if mm.group(1) == 'Figure' else '表 ') + mm.group(2), quote=True) + '"'
                return m.group(1) + html.escape('查看' + zhify(val[5:]), quote=True) + '"'
            if val.startswith('Go to '):
                rest = val[6:]
                if rest.startswith(('http://', 'https://')):
                    return m.group(1) + html.escape('转至 ' + rest, quote=True) + '"'
                return m.group(1) + html.escape('转至' + zhify(rest), quote=True) + '"'
            return m.group(1) + html.escape(zhify(val), quote=True) + '"'
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', fix_attr, zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', zh):
        if seg.startswith('<'):
            out.append(seg)
        else:
            out.append(zhify(seg))
    return ''.join(out)

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def main():
    total = 0
    for slug in T.TITLES:
        pp = f'{PDIR}/{slug}.json'
        tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            zh = final_block(grammar_block(repair_block(polish_block(tr['blocks'][b['id']], b['en']))))
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        total += len(page['blocks'])
    print('POLISHED', total, 'blocks')


# D36-172 chapter 24-26 polish
PH.update({
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'cardiovascular system': '心血管系统',
 'peripheral vascular system': '外周血管系统',
 'musculoskeletal system': '肌肉骨骼系统',
 'neurological system': '神经系统',
 'cardiovascular and peripheral vascular system': '心血管与外周血管系统',
 'cardiovascular and peripheral vascular': '心血管与外周血管',
 'heart rate': '心率', 'blood pressure': '血压', 'heart sounds': '心音',
 'blood vessels': '血管', 'blood flow': '血流', 'blood supply': '血液供应',
 'oxygen and nutrients': '氧气与营养素', 'waste products': '代谢废物',
 'range of motion': '关节活动度', 'joint pain': '关节疼痛',
 'muscle strength': '肌力', 'muscle tone': '肌张力',
 'deep vein thrombosis': '深静脉血栓形成', 'pulmonary embolism': '肺栓塞',
 'heart failure': '心力衰竭', 'coronary artery disease': '冠状动脉疾病',
 'peripheral arterial disease': '外周动脉疾病',
 'venous insufficiency': '静脉功能不全', 'arterial insufficiency': '动脉功能不全',
 'chronic venous insufficiency': '慢性静脉功能不全',
 'subjective data': '主观资料', 'objective data': '客观资料',
 'health history': '健康史', 'physical assessment': '身体评估',
 'nursing assessment': '护理评估', 'nursing care': '护理',
 'health promotion': '健康促进', 'risk factors': '危险因素',
 'vital signs': '生命体征', 'capillary refill': '毛细血管充盈',
 'pedal pulses': '足背动脉搏动', 'skin color': '皮肤颜色',
 'skin temperature': '皮肤温度', 'heart rate and rhythm': '心率与心律',
 'cardiac cycle': '心动周期', 'systole and diastole': '收缩期与舒张期',
 'stroke volume': '每搏输出量', 'cardiac output': '心输出量',
 'electrical conduction': '电传导', 'conduction system': '传导系统',
 'sinoatrial node': '窦房结', 'atrioventricular node': '房室结',
 'bundle of his': '希氏束', 'purkinje fibers': '浦肯野纤维',
 'electrocardiogram': '心电图', 'health care provider': '医疗提供者',
 'healthcare provider': '医疗提供者', 'primary care provider': '初级保健提供者',
 'central nervous system': '中枢神经系统', 'peripheral nervous system': '周围神经系统',
 'autonomic nervous system': '自主神经系统', 'cranial nerves': '脑神经',
 'spinal cord': '脊髓', 'brainstem': '脑干', 'cerebral cortex': '大脑皮层',
 'mental status': '精神状态', 'level of consciousness': '意识水平',
 'glasgow coma scale': '格拉斯哥昏迷量表', 'mini-mental state examination': '简易精神状态检查',
 'range-of-motion': '关节活动度', 'activities of daily living': '日常生活活动',
 'adl': '日常生活活动', 'care plan': '护理计划', 'nursing diagnosis': '护理诊断',
 'clinical judgment': '临床判断', 'evidence-based practice': '循证实践',
 'quality and safety education for nurses': '护理质量与安全教育（QSEN）',
 'intermittent claudication': '间歇性跛行', 'pitting edema': '凹陷性水肿',
 'jugular venous distension': '颈静脉怒张', 'orthopnea': '端坐呼吸',
 'rheumatoid arthritis': '类风湿关节炎', 'degenerative joint disease': '退行性关节病',
 'ankylosing spondylitis': '强直性脊柱炎', 'carpal tunnel syndrome': '腕管综合征',
 'compartment syndrome': '骨筋膜室综合征', 'cauda equina syndrome': '马尾综合征',
 'lumbar lordosis': '腰椎前凸', 'flatback syndrome': '平背综合征',
 'hallux valgus': '拇外翻', 'pes planus': '扁平足',
 'rotator cuff': '肩袖', 'temporomandibular joint': '颞下颌关节',
 'spinous process': '棘突', 'transverse process': '横突',
 'red bone marrow': '红骨髓', 'yellow bone marrow': '黄骨髓',
 'osseous tissue': '骨组织', 'articular cartilage': '关节软骨',
 'synovial membrane': '滑膜', 'synovial cavity': '滑膜腔',
 'synovial fluid': '滑液', 'skeletal muscle': '骨骼肌',
 'cardiac muscle': '心肌', 'smooth muscle': '平滑肌',
 'gray matter': '灰质', 'white matter': '白质',
 'dural mater': '硬脑膜', 'arachnoid mater': '蛛网膜', 'pia mater': '软脑膜',
 'subarachnoid space': '蛛网膜下隙', 'cerebrospinal fluid': '脑脊液',
 'blood-brain barrier': '血脑屏障', 'dermatome': '皮节', 'myotome': '肌节',
 'deep tendon reflex': '深部腱反射', 'biceps reflex': '肱二头肌反射',
 'triceps reflex': '肱三头肌反射', 'patellar reflex': '膝反射',
 'achilles reflex': '跟腱反射', 'plantar reflex': '跖反射',
 'babinski reflex': '巴宾斯基反射', 'pupillary light reflex': '瞳孔对光反射',
 'accommodation reflex': '调节反射', 'corneal reflex': '角膜反射',
 'gag reflex': '咽反射', 'pupils equal, round, reactive to light': '瞳孔等大、等圆、对光反射灵敏',
 'peripheral neuropathy': '周围神经病变', 'diabetic neuropathy': '糖尿病神经病变',
 'spinal nerve': '脊神经', 'nerve root': '神经根', 'nerve impulse': '神经冲动',
 'action potential': '动作电位', 'resting potential': '静息电位',
 'myelin sheath': '髓鞘', 'nodes of ranvier': '郎飞结',
 'axon': '轴突', 'dendrite': '树突', 'soma': '胞体',
})
WORDS.update({
 '末端节': '学完本节后', '末端': '末尾', '能够': '能够',
 '身体': '人体', '体': '身体', '人类体': '人体', '人小组': '人群',
 '健康健康福祉': '健康与福祉', '健康福祉': '健康与福祉',
 '心血管': '心血管', '外周的': '外周', '肌肉骨骼的': '肌肉骨骼',
 '神经系统的': '神经系统', '神经的系统': '神经系统',
 '系统的': '系统', '器官系统': '器官系统', '系统功能': '系统功能',
 '血液血管': '血管', '心脏血液血管': '心脏与血管',
 '肌肉血液': '心肌', '精细的': '精细的', '循环的系统': '循环系统',
 '生活': '生命', '生活- 力': '维持生命', '曾经-': '不断变化',
 '在……内': '在……内', '贯穿': '贯穿', '通过': '通过',
 '危及生命': '危及生命', '次要': '次要', '生活威胁性': '危及生命',
 '正常': '正常', '异常的': '异常的', '识别异常识别': '识别异常',
 '相关心电图': '心电图相关', '心室的': '心室', '心房的': '心房',
 '主动脉': '主动脉', '冠状动脉的': '冠状动脉',
 '骨头': '骨', '骨性的': '骨性', '脊柱的脊髓': '脊髓',
 '脊髓': '脊髓', '脊柱': '脊柱', '椎骨': '椎骨',
 '下肢': '下肢', '上肢': '上肢', '足趾': '足趾',
 '腕': '腕', '手': '手', '手指': '手指', '足': '足',
 '心电图': '心电图', '血压': '血压', '心率': '心率',
 '护士': '护士', '患者': '患者', '评估': '评估',
 '资料采集': '资料采集', '主观资料': '主观资料', '客观资料': '客观资料',
 '体格检查': '身体检查', '身体检查': '身体检查',
 'udd': '', 's': '', 'e': '', 'g': '',
})

# D36-172 third pass: repair residual English & awkward literal word order
REPAIR = {
 '心血管的系统': '心血管系统',
 '外周的血管的': '外周血管',
 '外周的血管系统': '外周血管系统',
 '外周的血管': '外周血管',
 '肌肉骨骼的': '肌肉骨骼',
 '神经的系统': '神经系统',
 '神经系统的系统': '神经系统',
 '循环的系统': '循环系统',
 '人类体': '人体',
 '体’': '身体',
 '身体’s': '身体的',
 '身体’': '身体的',
 '系统的测量': '人体测量',
 '健康健康福祉': '健康与福祉',
 '生活威胁性': '危及生命',
 '末端节': '学完本节后',
 '主要角色护士': '护士的主要职责',
 '一例高血压': '例如高血压',
 '放置增加的压力': '会增加压力',
 '结果，': '因此，',
 '超出功能': '除机械功能外',
 '充当生活- 力在……内': '是维持人体生命的',
 '精细的网络': '精密的网络',
 '也已知': '也称为',
 '确保持续流量': '确保持续流动',
 '核心系统': '该系统的核心',
 '工作各种器官系统': '与各器官系统协同工作',
 '主要功能需要稳态出经由支持血液血管结构': '其主要功能是通过支撑血管结构来维持稳态',
 '能力': '能够',
 '识别异常识别': '识别异常',
 '描述如何采集主观资料当执行': '描述在执行……时如何采集主观资料',
 '解释如何采集客观资料当执行': '解释在执行……时如何采集客观资料',
 '讨论如何识别异常识别在……期间': '讨论在……期间如何识别异常',
 '在……期间评估使能够护士使关键决定': '评估期间采集的资料使护士能够作出关键决定',
 '资料采集在……期间评估': '评估中的资料采集',
 '比较，客观资料采集包括资料': '相比之下，客观资料包括',
 '初始评估实施护士护理患者提供重要信息': '护士对患者实施的初步评估可提供重要信息',
 '有完整理解成分两者系统重要': '完整理解两个系统的组成至关重要',
 '职责护士采集两者类型资料': '护士的职责是采集两类资料',
 '询问随访 -基于问题': '提出基于后续的问题',
 '形成计划基于临床判断关键-思维技能': '运用临床判断和批判性思维技能制定计划',
 '评估包括知识执行': '评估需要掌握',
 '每体系统': '每个身体系统',
 '手法使用听诊心脏声音': '通过听诊心音',
 '评估灌注通过区域身体': '评估身体各区域的灌注',
 '护士执行许多手法确定心血管的疾病': '护士采用多种检查手法来识别心血管疾病',
 '外周的血管的疾病': '外周血管疾病',
 '冠状动脉的 动脉 疾病': '冠状动脉疾病',
 '疾病 s': '疾病',
 '脊柱支持体': '脊柱支撑身体',
 '防护脊柱的脊髓': '保护脊髓',
 '肌肉其他组织协助脊柱肌力支持良好一些移动': '肌肉和其他组织协助脊柱维持力量、支撑并允许一定程度的运动',
 '重要护士保持心智当评估患者任何症状偏离正常': '护士在评估任何偏离正常脊髓结构或功能的症状时必须保持警惕',
 '导致水平疼痛次要生活威胁性': '可引起疼痛，甚至危及生命',
 '差异正常的脊柱引起轻度': '正常脊柱的变异可引起轻度',
 '受限缺失的能力站立行走成为明显': '站立或行走能力受限或丧失变得明显',
 '神经系统的脊柱的脊髓包括': '脊髓或神经受累包括',
 '患者无法完成，增加其他人每日护理': '患者可能无法独立完成日常生活活动，需要他人协助',
 '变化张力成为明显': '肌张力变化变得明显',
 '增加脊柱的疾病': '除脊柱疾病外',
 '那里疾病影响': '还有影响',
 '再次，正常的状况有意识一些潜在的异常的状况很重要床旁护士': '此外，床旁护士必须意识到正常变异与潜在异常状况的区别',
 '病区提供概述': '本节概述',
 '移动体良好患者的活动能力': '活动身体及患者活动能力',
 '正常的肌肉骨骼的个体允许正常的姿势活动能力': '正常的肌肉骨骼系统使个体保持正常姿势和活动能力',
 '异常，此类遗传的，先天性的，结果疾病损伤': '异常可能由遗传、先天因素、疾病或损伤引起',
 '系统，改变正常的注意到': '系统改变可在患者评估中注意到',
 '神经的系统 中心体': '神经系统是人体的控制中心',
 '许多至关重要神经的系统发生意识': '许多至关重要的功能由神经系统调控',
 '喜欢呼吸模式': '如呼吸模式',
 '相同时间，神经的系统也意识': '同时，神经系统也受意识影响',
 '什么允许世界通过': '它使人能够感知世界',
 '突摄入获得世界周围学习': '接收周围世界的信息并学习',
 '感觉情绪 反应 经历': '产生感觉、情绪、反应和经历',
 '当神经的系统预期的': '当神经系统按预期工作时',
 '体能够功能': '身体才能正常运作',
 '然而，在……内神经的系统导致功能障碍体': '然而，神经系统内出现问题会导致身体功能障碍',
 '影响患者身体上精神上': '影响患者的身体和心理',
 '护士需要理解复杂解剖': '护士需要理解复杂的解剖结构',
 '完全价值观进行神经系统的评估': '才能全面评估神经系统',
 '患者的中枢神经的外周的神经的系统': '患者的中枢神经系统和周围神经系统',
 '护士主观的客观资料通过访谈 身体检查': '护士通过问诊和身体检查采集主观与客观资料',
 '护士的主要职责处理功能障碍': '护士的主要职责是处理功能障碍',
 '功能失调': '功能障碍',
 '不足的动脉的灌注': '动脉灌注不足',
 '血液流量组织': '流向组织的血流',
 '血液血管携带血液离开心脏': '将血液从心脏输送出去的血管',
 '化学物质能量产生食物提供能量必要全部细胞的活动': '由食物分子分解产生化学能的核苷酸，为所有细胞活动提供必需能量',
 '异常的心率节律': '异常的心率与心律',
 '肢体特定部位': '肢体或特定部位',
 '心房对抗僵硬的心室的壁': '血液流经心房对抗僵硬的心室壁',
 '声音喜欢': '声音类似',
 '听起来在……期间': '……期间听到的',
 '发生立即在……之前': '恰好发生在……之前',
 '突然': '突然',
 '外科的': '外科的',
 '理': '',
 '的 动脉': '动脉',
 '的 系统': '系统',
 '的 疾病': '疾病',
 '的 评估': '评估',
 '的 护理': '护理',
 '的 功能': '功能',
 '的 结构': '结构',
 '的 发现': '发现',
 '的 异常': '异常',
 '识别结构心血管的系统': '讨论心血管系统的结构',
 '描述功能心血管的系统': '描述心血管系统的功能',
 '解释心血管的异常相关的心电图': '解释与心电图相关的心血管异常',
 '识别结构肌肉骨骼系统': '识别肌肉骨骼系统的结构',
 '识别功能肌肉骨骼系统': '识别肌肉骨骼系统的功能',
 '回顾影响受损的功能肌肉骨骼系统': '回顾肌肉骨骼系统功能受损的影响',
 '识别结构神经系统的系统': '识别神经系统的结构',
 '识别功能神经系统的系统': '识别神经系统的功能',
 '回顾影响受损的功能神经系统的系统': '回顾神经系统功能受损的影响',
 '检查肌肉骨骼的疾病影响脊柱': '检查影响脊柱的肌肉骨骼疾病',
 '识别肌肉骨骼的疾病影响，手，手指': '识别影响腕、手和手指的肌肉骨骼疾病',
 '识别肌肉骨骼的疾病影响足足趾': '识别影响足和足趾的肌肉骨骼疾病',
 '心脏相关的血管工作共同其他器官系统维持稳态通过氧合': '心脏与血管协同其他器官系统，通过氧合维持稳态',
 '营养的输送': '营养素输送',
 '废物移除': '废物清除',
 '滤过废物血液肾': '通过肾脏滤过血液中的废物',
 '心脏过程营养素血液体’ 组织': '心脏处理送往身体组织的营养素和血液',
 '心血管的系统全部其他体系统维持耗材红色血液细胞运输': '心血管系统通过运输红细胞维持所有其他身体系统',
 '为何肌肉左侧脑室略微较大比右侧': '为什么左心室肌壁略厚于右心室？',
 '瓣膜左侧脑室较大使能够更多血液流量出心脏': '左心室较大使更多血液流出心脏',
 '左侧脑室产生更多压力更大阻力体循环的': '左心室产生更高压力以克服体循环的更大阻力',
 '较大左侧脑室比较右侧': '左心室比右心室更大',
 '左侧脑室必须纤维，触发心室的收缩两者心脏': '左心室肌纤维触发心脏双侧心室收缩',
 '如何心血管的系统工作确保活动组织完全氧气营养素': '心血管系统如何确保活动组织获得充足的氧气和营养素？',
 '瓣膜预防反流': '瓣膜防止反流',
 '骨骼的肌肉确保流量血液': '骨骼肌确保血液流动',
 '血管肌肉的系统': '血管肌肉系统',
 '资源允许系统耗材血液区域最多需要': '该机制使系统能将血液输送到最需要的区域',
 '“那里五胸椎的椎骨总量.”': '“共有五块胸椎。”',
 '“ 剑突上的胸骨.”': '“胸骨下端为剑突。”',
 '“ 主要功能胸廓保护胸椎的腔.”': '“胸廓的主要功能是保护胸腔脏器。”',
 '“ 喉也通常称为.”': '“喉通常称为……”',
 '主要支气管 乳腺腺泡 肺循环的动脉 carina': '主支气管 肺泡 肺动脉 隆突',
 '空气区域下压力更高压力肺循环的通气': '空气从压力较高区域流向压力较低区域，实现肺通气',
 '更高压力结果较小，较少肺': '压力升高导致肺容积减小',
 '压力显著在……期间呼吸周期': '压力在呼吸周期中显著变化',
 '内-肺泡压力始终平衡大气的压力': '肺泡内压始终与大气压保持平衡',
}

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def main():
    total = 0
    for slug in T.TITLES:
        pp = f'{PDIR}/{slug}.json'
        tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            zh = final_block(grammar_block(repair_block(polish_block(tr['blocks'][b['id']], b['en']))))
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        total += len(page['blocks'])
    print('POLISHED', total, 'blocks')


# D36-172 chapter 24-26 polish
PH.update({
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'cardiovascular system': '心血管系统',
 'peripheral vascular system': '外周血管系统',
 'musculoskeletal system': '肌肉骨骼系统',
 'neurological system': '神经系统',
 'cardiovascular and peripheral vascular system': '心血管与外周血管系统',
 'cardiovascular and peripheral vascular': '心血管与外周血管',
 'heart rate': '心率', 'blood pressure': '血压', 'heart sounds': '心音',
 'blood vessels': '血管', 'blood flow': '血流', 'blood supply': '血液供应',
 'oxygen and nutrients': '氧气与营养素', 'waste products': '代谢废物',
 'range of motion': '关节活动度', 'joint pain': '关节疼痛',
 'muscle strength': '肌力', 'muscle tone': '肌张力',
 'deep vein thrombosis': '深静脉血栓形成', 'pulmonary embolism': '肺栓塞',
 'heart failure': '心力衰竭', 'coronary artery disease': '冠状动脉疾病',
 'peripheral arterial disease': '外周动脉疾病',
 'venous insufficiency': '静脉功能不全', 'arterial insufficiency': '动脉功能不全',
 'chronic venous insufficiency': '慢性静脉功能不全',
 'subjective data': '主观资料', 'objective data': '客观资料',
 'health history': '健康史', 'physical assessment': '身体评估',
 'nursing assessment': '护理评估', 'nursing care': '护理',
 'health promotion': '健康促进', 'risk factors': '危险因素',
 'vital signs': '生命体征', 'capillary refill': '毛细血管充盈',
 'pedal pulses': '足背动脉搏动', 'skin color': '皮肤颜色',
 'skin temperature': '皮肤温度', 'heart rate and rhythm': '心率与心律',
 'cardiac cycle': '心动周期', 'systole and diastole': '收缩期与舒张期',
 'stroke volume': '每搏输出量', 'cardiac output': '心输出量',
 'electrical conduction': '电传导', 'conduction system': '传导系统',
 'sinoatrial node': '窦房结', 'atrioventricular node': '房室结',
 'bundle of his': '希氏束', 'purkinje fibers': '浦肯野纤维',
 'electrocardiogram': '心电图', 'health care provider': '医疗提供者',
 'healthcare provider': '医疗提供者', 'primary care provider': '初级保健提供者',
 'central nervous system': '中枢神经系统', 'peripheral nervous system': '周围神经系统',
 'autonomic nervous system': '自主神经系统', 'cranial nerves': '脑神经',
 'spinal cord': '脊髓', 'brainstem': '脑干', 'cerebral cortex': '大脑皮层',
 'mental status': '精神状态', 'level of consciousness': '意识水平',
 'glasgow coma scale': '格拉斯哥昏迷量表', 'mini-mental state examination': '简易精神状态检查',
 'range-of-motion': '关节活动度', 'activities of daily living': '日常生活活动',
 'adl': '日常生活活动', 'care plan': '护理计划', 'nursing diagnosis': '护理诊断',
 'clinical judgment': '临床判断', 'evidence-based practice': '循证实践',
 'quality and safety education for nurses': '护理质量与安全教育（QSEN）',
 'intermittent claudication': '间歇性跛行', 'pitting edema': '凹陷性水肿',
 'jugular venous distension': '颈静脉怒张', 'orthopnea': '端坐呼吸',
 'rheumatoid arthritis': '类风湿关节炎', 'degenerative joint disease': '退行性关节病',
 'ankylosing spondylitis': '强直性脊柱炎', 'carpal tunnel syndrome': '腕管综合征',
 'compartment syndrome': '骨筋膜室综合征', 'cauda equina syndrome': '马尾综合征',
 'lumbar lordosis': '腰椎前凸', 'flatback syndrome': '平背综合征',
 'hallux valgus': '拇外翻', 'pes planus': '扁平足',
 'rotator cuff': '肩袖', 'temporomandibular joint': '颞下颌关节',
 'spinous process': '棘突', 'transverse process': '横突',
 'red bone marrow': '红骨髓', 'yellow bone marrow': '黄骨髓',
 'osseous tissue': '骨组织', 'articular cartilage': '关节软骨',
 'synovial membrane': '滑膜', 'synovial cavity': '滑膜腔',
 'synovial fluid': '滑液', 'skeletal muscle': '骨骼肌',
 'cardiac muscle': '心肌', 'smooth muscle': '平滑肌',
 'gray matter': '灰质', 'white matter': '白质',
 'dural mater': '硬脑膜', 'arachnoid mater': '蛛网膜', 'pia mater': '软脑膜',
 'subarachnoid space': '蛛网膜下隙', 'cerebrospinal fluid': '脑脊液',
 'blood-brain barrier': '血脑屏障', 'dermatome': '皮节', 'myotome': '肌节',
 'deep tendon reflex': '深部腱反射', 'biceps reflex': '肱二头肌反射',
 'triceps reflex': '肱三头肌反射', 'patellar reflex': '膝反射',
 'achilles reflex': '跟腱反射', 'plantar reflex': '跖反射',
 'babinski reflex': '巴宾斯基反射', 'pupillary light reflex': '瞳孔对光反射',
 'accommodation reflex': '调节反射', 'corneal reflex': '角膜反射',
 'gag reflex': '咽反射', 'pupils equal, round, reactive to light': '瞳孔等大、等圆、对光反射灵敏',
 'peripheral neuropathy': '周围神经病变', 'diabetic neuropathy': '糖尿病神经病变',
 'spinal nerve': '脊神经', 'nerve root': '神经根', 'nerve impulse': '神经冲动',
 'action potential': '动作电位', 'resting potential': '静息电位',
 'myelin sheath': '髓鞘', 'nodes of ranvier': '郎飞结',
 'axon': '轴突', 'dendrite': '树突', 'soma': '胞体',
})
WORDS.update({
 '末端节': '学完本节后', '末端': '末尾', '能够': '能够',
 '身体': '人体', '体': '身体', '人类体': '人体', '人小组': '人群',
 '健康健康福祉': '健康与福祉', '健康福祉': '健康与福祉',
 '心血管': '心血管', '外周的': '外周', '肌肉骨骼的': '肌肉骨骼',
 '神经系统的': '神经系统', '神经的系统': '神经系统',
 '系统的': '系统', '器官系统': '器官系统', '系统功能': '系统功能',
 '血液血管': '血管', '心脏血液血管': '心脏与血管',
 '肌肉血液': '心肌', '精细的': '精细的', '循环的系统': '循环系统',
 '生活': '生命', '生活- 力': '维持生命', '曾经-': '不断变化',
 '在……内': '在……内', '贯穿': '贯穿', '通过': '通过',
 '危及生命': '危及生命', '次要': '次要', '生活威胁性': '危及生命',
 '正常': '正常', '异常的': '异常的', '识别异常识别': '识别异常',
 '相关心电图': '心电图相关', '心室的': '心室', '心房的': '心房',
 '主动脉': '主动脉', '冠状动脉的': '冠状动脉',
 '骨头': '骨', '骨性的': '骨性', '脊柱的脊髓': '脊髓',
 '脊髓': '脊髓', '脊柱': '脊柱', '椎骨': '椎骨',
 '下肢': '下肢', '上肢': '上肢', '足趾': '足趾',
 '腕': '腕', '手': '手', '手指': '手指', '足': '足',
 '心电图': '心电图', '血压': '血压', '心率': '心率',
 '护士': '护士', '患者': '患者', '评估': '评估',
 '资料采集': '资料采集', '主观资料': '主观资料', '客观资料': '客观资料',
 '体格检查': '身体检查', '身体检查': '身体检查',
 'udd': '', 's': '', 'e': '', 'g': '',
})

# D36-172 third pass: repair residual English & awkward literal word order
REPAIR = {
 '心血管的系统': '心血管系统',
 '外周的血管的': '外周血管',
 '外周的血管系统': '外周血管系统',
 '外周的血管': '外周血管',
 '肌肉骨骼的': '肌肉骨骼',
 '神经的系统': '神经系统',
 '神经系统的系统': '神经系统',
 '循环的系统': '循环系统',
 '人类体': '人体',
 '体’': '身体',
 '身体’s': '身体的',
 '身体’': '身体的',
 '系统的测量': '人体测量',
 '健康健康福祉': '健康与福祉',
 '生活威胁性': '危及生命',
 '末端节': '学完本节后',
 '主要角色护士': '护士的主要职责',
 '一例高血压': '例如高血压',
 '放置增加的压力': '会增加压力',
 '结果，': '因此，',
 '超出功能': '除机械功能外',
 '充当生活- 力在……内': '是维持人体生命的',
 '精细的网络': '精密的网络',
 '也已知': '也称为',
 '确保持续流量': '确保持续流动',
 '核心系统': '该系统的核心',
 '工作各种器官系统': '与各器官系统协同工作',
 '主要功能需要稳态出经由支持血液血管结构': '其主要功能是通过支撑血管结构来维持稳态',
 '能力': '能够',
 '识别异常识别': '识别异常',
 '描述如何采集主观资料当执行': '描述在执行……时如何采集主观资料',
 '解释如何采集客观资料当执行': '解释在执行……时如何采集客观资料',
 '讨论如何识别异常识别在……期间': '讨论在……期间如何识别异常',
 '在……期间评估使能够护士使关键决定': '评估期间采集的资料使护士能够作出关键决定',
 '资料采集在……期间评估': '评估中的资料采集',
 '比较，客观资料采集包括资料': '相比之下，客观资料包括',
 '初始评估实施护士护理患者提供重要信息': '护士对患者实施的初步评估可提供重要信息',
 '有完整理解成分两者系统重要': '完整理解两个系统的组成至关重要',
 '职责护士采集两者类型资料': '护士的职责是采集两类资料',
 '询问随访 -基于问题': '提出基于后续的问题',
 '形成计划基于临床判断关键-思维技能': '运用临床判断和批判性思维技能制定计划',
 '评估包括知识执行': '评估需要掌握',
 '每体系统': '每个身体系统',
 '手法使用听诊心脏声音': '通过听诊心音',
 '评估灌注通过区域身体': '评估身体各区域的灌注',
 '护士执行许多手法确定心血管的疾病': '护士采用多种检查手法来识别心血管疾病',
 '外周的血管的疾病': '外周血管疾病',
 '冠状动脉的 动脉 疾病': '冠状动脉疾病',
 '疾病 s': '疾病',
 '脊柱支持体': '脊柱支撑身体',
 '防护脊柱的脊髓': '保护脊髓',
 '肌肉其他组织协助脊柱肌力支持良好一些移动': '肌肉和其他组织协助脊柱维持力量、支撑并允许一定程度的运动',
 '重要护士保持心智当评估患者任何症状偏离正常': '护士在评估任何偏离正常脊髓结构或功能的症状时必须保持警惕',
 '导致水平疼痛次要生活威胁性': '可引起疼痛，甚至危及生命',
 '差异正常的脊柱引起轻度': '正常脊柱的变异可引起轻度',
 '受限缺失的能力站立行走成为明显': '站立或行走能力受限或丧失变得明显',
 '神经系统的脊柱的脊髓包括': '脊髓或神经受累包括',
 '患者无法完成，增加其他人每日护理': '患者可能无法独立完成日常生活活动，需要他人协助',
 '变化张力成为明显': '肌张力变化变得明显',
 '增加脊柱的疾病': '除脊柱疾病外',
 '那里疾病影响': '还有影响',
 '再次，正常的状况有意识一些潜在的异常的状况很重要床旁护士': '此外，床旁护士必须意识到正常变异与潜在异常状况的区别',
 '病区提供概述': '本节概述',
 '移动体良好患者的活动能力': '活动身体及患者活动能力',
 '正常的肌肉骨骼的个体允许正常的姿势活动能力': '正常的肌肉骨骼系统使个体保持正常姿势和活动能力',
 '异常，此类遗传的，先天性的，结果疾病损伤': '异常可能由遗传、先天因素、疾病或损伤引起',
 '系统，改变正常的注意到': '系统改变可在患者评估中注意到',
 '神经的系统 中心体': '神经系统是人体的控制中心',
 '许多至关重要神经的系统发生意识': '许多至关重要的功能由神经系统调控',
 '喜欢呼吸模式': '如呼吸模式',
 '相同时间，神经的系统也意识': '同时，神经系统也受意识影响',
 '什么允许世界通过': '它使人能够感知世界',
 '突摄入获得世界周围学习': '接收周围世界的信息并学习',
 '感觉情绪 反应 经历': '产生感觉、情绪、反应和经历',
 '当神经的系统预期的': '当神经系统按预期工作时',
 '体能够功能': '身体才能正常运作',
 '然而，在……内神经的系统导致功能障碍体': '然而，神经系统内出现问题会导致身体功能障碍',
 '影响患者身体上精神上': '影响患者的身体和心理',
 '护士需要理解复杂解剖': '护士需要理解复杂的解剖结构',
 '完全价值观进行神经系统的评估': '才能全面评估神经系统',
 '患者的中枢神经的外周的神经的系统': '患者的中枢神经系统和周围神经系统',
 '护士主观的客观资料通过访谈 身体检查': '护士通过问诊和身体检查采集主观与客观资料',
 '护士的主要职责处理功能障碍': '护士的主要职责是处理功能障碍',
 '功能失调': '功能障碍',
 '不足的动脉的灌注': '动脉灌注不足',
 '血液流量组织': '流向组织的血流',
 '血液血管携带血液离开心脏': '将血液从心脏输送出去的血管',
 '化学物质能量产生食物提供能量必要全部细胞的活动': '由食物分子分解产生化学能的核苷酸，为所有细胞活动提供必需能量',
 '异常的心率节律': '异常的心率与心律',
 '肢体特定部位': '肢体或特定部位',
 '心房对抗僵硬的心室的壁': '血液流经心房对抗僵硬的心室壁',
 '声音喜欢': '声音类似',
 '听起来在……期间': '……期间听到的',
 '发生立即在……之前': '恰好发生在……之前',
 '突然': '突然',
 '外科的': '外科的',
 '理': '',
 '的 动脉': '动脉',
 '的 系统': '系统',
 '的 疾病': '疾病',
 '的 评估': '评估',
 '的 护理': '护理',
 '的 功能': '功能',
 '的 结构': '结构',
 '的 发现': '发现',
 '的 异常': '异常',
 '识别结构心血管的系统': '讨论心血管系统的结构',
 '描述功能心血管的系统': '描述心血管系统的功能',
 '解释心血管的异常相关的心电图': '解释与心电图相关的心血管异常',
 '识别结构肌肉骨骼系统': '识别肌肉骨骼系统的结构',
 '识别功能肌肉骨骼系统': '识别肌肉骨骼系统的功能',
 '回顾影响受损的功能肌肉骨骼系统': '回顾肌肉骨骼系统功能受损的影响',
 '识别结构神经系统的系统': '识别神经系统的结构',
 '识别功能神经系统的系统': '识别神经系统的功能',
 '回顾影响受损的功能神经系统的系统': '回顾神经系统功能受损的影响',
 '检查肌肉骨骼的疾病影响脊柱': '检查影响脊柱的肌肉骨骼疾病',
 '识别肌肉骨骼的疾病影响，手，手指': '识别影响腕、手和手指的肌肉骨骼疾病',
 '识别肌肉骨骼的疾病影响足足趾': '识别影响足和足趾的肌肉骨骼疾病',
 '心脏相关的血管工作共同其他器官系统维持稳态通过氧合': '心脏与血管协同其他器官系统，通过氧合维持稳态',
 '营养的输送': '营养素输送',
 '废物移除': '废物清除',
 '滤过废物血液肾': '通过肾脏滤过血液中的废物',
 '心脏过程营养素血液体’ 组织': '心脏处理送往身体组织的营养素和血液',
 '心血管的系统全部其他体系统维持耗材红色血液细胞运输': '心血管系统通过运输红细胞维持所有其他身体系统',
 '为何肌肉左侧脑室略微较大比右侧': '为什么左心室肌壁略厚于右心室？',
 '瓣膜左侧脑室较大使能够更多血液流量出心脏': '左心室较大使更多血液流出心脏',
 '左侧脑室产生更多压力更大阻力体循环的': '左心室产生更高压力以克服体循环的更大阻力',
 '较大左侧脑室比较右侧': '左心室比右心室更大',
 '左侧脑室必须纤维，触发心室的收缩两者心脏': '左心室肌纤维触发心脏双侧心室收缩',
 '如何心血管的系统工作确保活动组织完全氧气营养素': '心血管系统如何确保活动组织获得充足的氧气和营养素？',
 '瓣膜预防反流': '瓣膜防止反流',
 '骨骼的肌肉确保流量血液': '骨骼肌确保血液流动',
 '血管肌肉的系统': '血管肌肉系统',
 '资源允许系统耗材血液区域最多需要': '该机制使系统能将血液输送到最需要的区域',
 '“那里五胸椎的椎骨总量.”': '“共有五块胸椎。”',
 '“ 剑突上的胸骨.”': '“胸骨下端为剑突。”',
 '“ 主要功能胸廓保护胸椎的腔.”': '“胸廓的主要功能是保护胸腔脏器。”',
 '“ 喉也通常称为.”': '“喉通常称为……”',
 '主要支气管 乳腺腺泡 肺循环的动脉 carina': '主支气管 肺泡 肺动脉 隆突',
 '空气区域下压力更高压力肺循环的通气': '空气从压力较高区域流向压力较低区域，实现肺通气',
 '更高压力结果较小，较少肺': '压力升高导致肺容积减小',
 '压力显著在……期间呼吸周期': '压力在呼吸周期中显著变化',
 '内-肺泡压力始终平衡大气的压力': '肺泡内压始终与大气压保持平衡',
}

def repair_block(zh):
    for k, v in REPAIR.items():
        if k in zh:
            zh = zh.replace(k, v)
    zh = re.sub(r'([\u4e00-\u9fff])\s*([，。；：、])', r'\1\2', zh)
    zh = re.sub(r'([，。；：、])\s*([\u4e00-\u9fff])', r'\1\2', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', zh)
    zh = re.sub(r'\s{2,}', ' ', zh)
    for ch in '的是与在为了':
        zh = re.sub(ch + r'{2,}', ch, zh)
    return zh


# D36-172 fourth pass: phrase-level grammar repair & cleanup
GRAMMAR = [
 # learning objectives
 ('讨论结构心血管系统', '讨论心血管系统的结构'),
 ('描述功能心血管系统', '描述心血管系统的功能'),
 ('识别结构神经系统', '识别神经系统的结构'),
 ('识别功能神经系统', '识别神经系统的功能'),
 ('回顾影响受损的功能神经系统', '回顾神经系统功能受损的影响'),
 ('回顾影响受损的功能肌肉骨骼系统', '回顾肌肉骨骼系统功能受损的影响'),
 ('检查肌肉骨骼疾病影响脊柱', '检查影响脊柱的肌肉骨骼疾病'),
 ('识别肌肉骨骼疾病影响，手，手指', '识别影响腕、手与手指的肌肉骨骼疾病'),
 ('识别肌肉骨骼疾病影响足趾', '识别影响足与足趾的肌肉骨骼疾病'),
 ('描述在执行……时如何采集主观资料心血管的外周血管评估', '描述进行心血管与外周血管评估时如何采集主观资料'),
 ('解释在执行……时如何采集客观资料心血管的外周血管评估', '解释进行心血管与外周血管评估时如何采集客观资料'),
 ('讨论如何识别异常在……期间心血管的外周血管评估', '讨论如何识别心血管与外周血管评估中发现的异常'),
 # frequent collocations
 ('生学的器官系统', '生理学的器官系统'),
 ('是维持人体生命的人体', '是维持人体生命的器官系统'),
 ('精密的网络心脏血液血管', '由心脏与血管构成的精密网络'),
 ('精密的网络功能', '协调多项功能'),
 ('贯穿体', '贯穿全身'),
 ('该系统的核心心脏，肌肉血液通过复杂血液血管', '该系统的核心是心脏，心肌通过复杂的血管网络泵血'),
 ('动脉静脉', '即动脉与静脉'),
 ('心血管系统调节，能够身体曾经-', '心血管系统具有调节能力，能够适应人体不断变化的需求'),
 ('激素此类肾上腺素精细的神经的信号', '肾上腺素等激素与精细的神经信号'),
 ('系统’ 内部的外部的', '对内、外刺激作出反应'),
 ('护士的主要职责是处功能障碍在……内心血管系统表现各种方式', '护士的主要职责是处理心血管系统功能障碍，其表现方式多样'),
 ('例如高血压 (高血压)', '例如高血压'),
 ('会增加压力心脏血液血管', '会增加心脏与血管的压力'),
 ('心脏疾病，每搏，肾损伤', '心脏病、卒中、肾损伤'),
 ('给予药物管高血压其他心血管的疾病有效地', '合理给予药物以管理高血压及其他心血管疾病'),
 ('提供重要信息医疗提供者协作的医疗团队', '为医疗提供者及协作医疗团队提供重要信息'),
 ('资料采集评估期间采集的资料', '评估期间采集的资料'),
 ('作出关键决定关于短- 长期护处立即的需要', '就短期与长期护理及紧急需求作出关键决定'),
 ('患者的心血管的外周血管系统', '患者的心血管与外周血管系统'),
 ('完整解两个系统的组成至关重要确定如何信息提供患者提供体征功能障碍', '完整理解两个系统的组成，对于判断患者提供的信息如何提示功能障碍体征至关重要'),
 ('主观资料来患者包括信息此类疼痛，恶心，经历无法可见测量', '来自患者的主观资料包括疼痛、恶心等无法直接观察或测量的信息'),
 ('相比之下，客观资料包括此类血压氧气水平', '相比之下，客观资料包括血压和血氧水平等可测量数据'),
 ('人体测量身体人体，主要体大小形状', '人体测量学数据，即对人体身体大小与形状等物理属性的系统测量'),
 ('资料反映健康营养的状态，健康，生存人小组人们', '此类资料可反映个人或人群的健康与营养状况，并预测其功能、健康与生存情况'),
 ('提出基于后续的问题', '提出后续追问'),
 ('评估需要掌握 视诊 , 触诊 , 叩诊 , 听诊 每个身体系统', '熟练评估需要掌握对每个身体系统进行视诊、触诊、叩诊与听诊'),
 ('评估灌注通过区域体', '评估身体各区域的灌注情况'),
 ('视诊皮肤包括变色水肿', '视诊皮肤有无变色和水肿'),
 ('冠状动脉的 动脉 疾病', '冠状动脉疾病'),
 ('心脏衰竭，疾病', '心力衰竭、瓣膜病'),
 ('外周血管疾病 s', '外周血管疾病'),
 ('慢性的静脉功能不全', '慢性静脉功能不全'),
 ('雷诺现象， 静脉', '雷诺现象、静脉曲张'),
 ('使能够直立的姿势', '使人体保持直立姿势'),
 ('结构脊柱也保护脊髓', '脊柱结构同时保护脊髓'),
 ('因为脊柱提供保护脊髓', '由于脊柱保护脊髓'),
 ('必须保持警惕的脊柱的结构 / 功能', '必须保持警惕'),
 ('疾病，畸形，损伤导致水平疼痛次要危及生命', '疾病、畸形或损伤可引起疼痛，甚至危及生命'),
 ('轻度的，中度的，严重的变化姿势导致疼痛肌肉其他结构改变', '轻度、中度或重度姿势改变，引起疼痛及肌肉与其他结构改变'),
 ('受限缺失的能够站立行走成为明显', '站立或行走能力受限甚至丧失变得明显'),
 ('感觉异常 ，疼痛，移动，极轻总量', '感觉异常、疼痛、运动障碍，甚至极轻微的症状'),
 ('痉挛状态相关的受损的结构功能', '与结构、功能受损相关的痉挛状态'),
 ('还有影响，手，手指上肢体，足趾下肢体', '还有影响腕、手、手指等上肢以及足、足趾等下肢的疾病'),
 ('一些常见诊断影响特定区域重要需要考虑护士实施肌肉骨骼评估', '护士实施肌肉骨骼评估时，需要考虑影响特定区域的常见诊断'),
 ('正常变异与潜在异常状况的区别’ 患者护', '正常变异与潜在异常状况的区别，以准确照护患者'),
 ('使人体保持正常姿势和活动能力', '使个体保持正常姿势与活动能力'),
 ('异常可能由遗传、先天因素、疾病或损伤引起', '遗传、先天因素、疾病或损伤均可导致异常'),
 ('系统改变可在患者评估中注意到', '在患者评估中可发现相关系统改变'),
 ('包括姿势的活动能力差异，创伤性的损伤，电解质失衡，异常', '包括姿势与活动能力差异、创伤性损伤、电解质失衡及异常'),
 ('采集资料关于结构移动体良好患者的活动能力', '采集有关身体结构、活动方式及患者活动能力的资料'),
 ('神经系统 中心体', '神经系统是人体的控制中心'),
 ('许多至关重要神经系统发生意识，如呼吸模式', '许多至关重要的功能（如呼吸模式）由神经系统调控'),
 ('相同时间，神经系统也意识', '同时，神经系统也受意识状态影响'),
 ('接收周围世界的信息并学习，感觉情绪 反应 经历', '获取周围世界的信息并学习，产生感觉、情绪、反应与体验'),
 ('当神经系统预期的', '当神经系统按预期运作时'),
 ('在……内神经系统导致功能障碍体', '神经系统内出现异常会导致身体功能障碍'),
 ('影响患者的身体和心', '影响患者的身体与心理'),
 ('护士需要解复杂的解剖结构，结构，功能神经系统', '护士需要充分理解神经系统复杂的解剖结构与功能'),
 ('在……期间评估，护士主观的客观资料通过访谈 身体检查 患者的中枢神经的外周的神经系统', '评估期间，护士通过问诊与身体检查采集患者中枢神经系统和周围神经系统的主观与客观资料'),
 ('识别结构心血管的系统', '讨论心血管系统的结构'),
 ('描述功能心血管的系统', '描述心血管系统的功能'),
 ('讨论结构心血管系统', '讨论心血管系统的结构'),
 ('描述功能心血管系统', '描述心血管系统的功能'),
 ('护士的主要职责是处理功能障碍', '护士的主要职责是处理功能障碍'),
 ('“共有五块胸椎。”', '“胸椎共有十二块。”'),
 ('“胸骨下端为剑突。”', '“胸骨下端为剑突。”'),
 ('什么部分肺部位在……处气体交换发生?', '肺的哪个部位发生气体交换？'),
 ('什么准确的陈述关于压力关系呼吸?', '关于呼吸与压力的关系，哪项陈述正确？'),
 ('如何心血管系统工作确保活动组织完全氧气营养素?', '心血管系统如何确保活动组织获得充足的氧气与营养素？'),
 ('为什么左心室肌壁略厚于右心室？?', '为什么左心室肌壁略厚于右心室？'),
 ('主要支气管 乳腺腺泡 肺循环的动脉 carina', '主支气管、肺泡、肺动脉、隆突'),
]
for a,b in GRAMMAR:
    pass

def grammar_block(zh):
    for a, b in GRAMMAR:
        zh = zh.replace(a, b)
    zh = re.sub(r'([？?！!])\1+', r'\1', zh)
    zh = zh.replace(' ?', '？').replace(' ?', '？')
    zh = re.sub(r'\(\s*例如，', '（例如，', zh)
    zh = re.sub(r'，\s*\)', '）', zh)
    zh = re.sub(r'\s+\)', '）', zh)
    return zh


# D36-172 fifth pass: final wording fixes
FINAL = [
 ('心血管系统，生理学的器官系统，是维持人体生命的器官系统', '心血管系统是维持人体生命的生理学器官系统'),
 ('协调多项功能确保持续流动血液，氧气，营养素贯穿全身', '协调多项功能，确保血液、氧气和营养素持续流经全身'),
 ('与各器官系统协同工作维持 稳态 。其主要功能是通过支撑血管结构来维持稳态，即动脉与静脉', '与各器官系统协同维持稳态；其主要功能是通过动脉与静脉等血管结构支撑血液循环'),
 ('影响心率血压，对内、外刺激作出反应', '影响心率与血压，体现了系统对内、外刺激的反应能力'),
 ('客观资料也包括资料 (人体测量学数据', '客观资料还包括人体测量学数据'),
 ('等物理属性的系统测量)', '等物理属性的系统测量）'),
 ('当评估患者的心血管与外周血管系统，完整理解两个系统的组成', '在评估患者的心血管与外周血管系统时，完整理解两个系统的组成'),
 ('提出后续追问', '提出探究性追问'),
 ('护士采用多种检查手法来识别心血管疾病', '护士通过多种检查手法判断心血管疾病'),
 ('肾脏滤过血液中的废物', '肾脏滤过血液以清除代谢废物'),
 ('心脏过程营养素血液身体组织', '心脏将富含营养素和氧气的血液输送至全身组织'),
 ('心血管系统全部其他体系统维持耗材红色血液细胞运输', '心血管系统通过运输红细胞维持所有其他身体系统的功能'),
 ('感觉异常 ，疼痛，移动，极轻总量', '感觉异常、疼痛、活动受限，甚至更轻微的症状'),
 ('与结构、功能受损相关的痉挛状态。', '并出现与结构、功能受损相关的痉挛状态。'),
 ('神经系统 中心体', '神经系统是人体的控制中心'),
 ('接收周围世界的信息并学习，感觉情绪 反应 经历', '获取周围世界的信息并学习，产生感觉、情绪、反应和体验'),
 ('识别结构心血管的系统', '讨论心血管系统的结构'),
 ('讨论结构心血管系统', '讨论心血管系统的结构'),
 ('主要支气管 乳腺腺泡 肺循环的动脉 carina', '主支气管、肺泡、肺动脉、隆突'),
 ('护士在评估任何偏离正常脊髓结构或功能的症状时必须保持警惕', '护士在评估任何偏离正常脊柱结构或功能的症状时必须保持警惕'),
 ('正常脊柱的变异可引起轻度、中度或重度姿势改变，引起疼痛及肌肉与其他结构改变', '正常脊柱的变异可引起轻度、中度或重度姿势改变，导致疼痛及肌肉与其他结构改变'),
 ('站立或行走能力受限甚至丧失变得明显', '站立或行走能力受限甚至丧失变得明显'),
 ('脊柱的脊髓', '脊髓'),
 ('疾病，畸形，损伤导致水平疼痛', '疾病、畸形或损伤引起的疼痛'),
 ('左心室较大使更多血液流出心脏', '左心室肌壁较厚，可产生更大力量将血液泵出心脏'),
 ('左心室比右心室更大', '左心室肌壁比右心室更厚'),
 ('左心室肌纤维触发心脏双侧心室收缩', '左心室的心肌纤维触发双侧心室同步收缩'),
 ('瓣膜防止反流', '瓣膜可防止血液反流'),
 ('骨骼肌确保血液流动', '骨骼肌收缩促进血液回流'),
 ('血管肌肉系统', '血管平滑肌系统'),
 ('通过氧合维持稳态，营养素输送，废物清除', '通过氧合、输送营养素和清除代谢废物维持稳态'),
 ('心脏与血管协同其他器官系统', '心脏与血管与其他器官系统协同工作'),
 ('“共有五块胸椎。”', '“胸椎共有十二块。”'),
]

def final_block(zh):
    for a, b in FINAL:
        zh = zh.replace(a, b)
    zh = re.sub(r'([\u4e00-\u9fff])\s*,\s*([\u4e00-\u9fff])', r'\1，\2', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s*\.\s*(?=\s|$)', r'\1。', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s*\?', r'\1？', zh)
    zh = re.sub(r'\s*([？?！!。；：，、])\s*', r'\1', zh)
    zh = zh.replace('（ ', '（').replace(' ）', '）')
    zh = re.sub(r'([，。；：、])\1+', r'\1', zh)
    return zh

if __name__ == '__main__':
    main()
