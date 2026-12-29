# -*- coding: utf-8 -*-
"""D36-171: second pass over translated blocks to remove residual English and repair wording."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_171_titles as T
import d36_171_terms as G
import d36_171_core as CORE
import d36_171_engine as eng
import d36_171_more as M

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
            zh = polish_block(tr['blocks'][b['id']], b['en'])
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        total += len(page['blocks'])
    print('POLISHED', total, 'blocks')

if __name__ == '__main__':
    main()
