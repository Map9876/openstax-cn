# -*- coding: utf-8 -*-
"""D36-169: targeted Chinese corrections for high-frequency residual English and phrase artifacts."""
import json, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_169_titles as T

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'

# Phrase-level replacements applied first (longest first)
PHRASES = {
 'myplate（myplate（myplate（myplate）））': '我的餐盘（MyPlate）',
 '我的餐盘（我的餐盘（我的餐盘（MyPlate）））': '我的餐盘（MyPlate）',
 '我的餐盘（我的餐盘（MyPlate））': '我的餐盘（MyPlate）',
 '学习 Objectives': '学习目标',
 'Specialized 饮食': '特殊饮食',
 '呼吸 治疗 Zone': '呼吸治疗专区',
 'Cleveland 诊所': '克利夫兰诊所',
 '美国 护士 Association': '美国护士协会',
 '美国 疼痛社会': '美国疼痛学会',
 '紧急情况 department': '急诊科',
 '紧急情况 room': '急诊室',
 'United 状态': '美国',
 'Inflammation': '炎症',
 'Beliefs': '信念',
 'Iron (mg)': '铁（mg）',
 '1 cup': '1 杯',
 'respiratory 治疗师': '呼吸治疗师',
 '性 传播': '性传播',
 '生命 体征': '生命体征',
 '疼痛 评分量表': '疼痛评分量表',
 'the gate control theory of pain': '闸门控制理论',
 'gate control theory': '闸门控制理论',
 'non-English 说话': '非英语母语',
 'pain-relief': '疼痛缓解',
 'English -> Chinese': '英译中',
}

WORDS = {
 # common function words and verbs
 'she': '她', 'her': '她的', 'he': '他', 'his': '他的', 'they': '其', 'them': '其',
 'their': '其', 'we': '我们', 'our': '我们的', 'you': '你', 'your': '你的', 'i': '我', 'my': '我的',
 'me': '我', 'it': '其', 'its': '其', 'this': '此', 'that': '该', 'these': '这些', 'those': '那些',
 'there': '此处', 'here': '此处', 'what': '什么', 'which': '哪一项', 'who': '谁', 'whom': '谁',
 'whose': '谁的', 'when': '当', 'where': '何处', 'why': '为何', 'how': '如何',
 'is': '是', 'are': '是', 'was': '是', 'were': '是', 'be': '是', 'been': '是', 'being': '处于',
 'am': '是', 'has': '有', 'have': '有', 'had': '有', 'having': '有', 'has': '有',
 'do': '做', 'does': '做', 'did': '做', 'done': '完成', 'doing': '做',
 'can': '能够', 'could': '能够', 'may': '可以', 'might': '可能', 'must': '必须', 'should': '应当',
 'will': '将', 'would': '会', 'shall': '将', 'ought': '应当',
 'not': '不', 'no': '无', 'none': '无', 'nothing': '无', 'never': '从不', 'cannot': '无法',
 'also': '也', 'too': '也', 'very': '非常', 'more': '更多', 'most': '最多', 'much': '许多',
 'many': '许多', 'few': '少数', 'little': '少量', 'less': '较少', 'least': '最少',
 'well': '良好', 'good': '良好', 'better': '更好', 'best': '最佳', 'bad': '不良',
 'worse': '更差', 'worst': '最差', 'poor': '差', 'rich': '丰富', 'large': '大', 'small': '小',
 'long': '长', 'short': '短', 'high': '高', 'low': '低', 'old': '老', 'new': '新',
 'same': '相同', 'different': '不同', 'differently': '不同地', 'other': '其他', 'others': '其他',
 'another': '另一', 'each': '各', 'every': '每一', 'all': '全部', 'both': '两者',
 'some': '一些', 'someone': '某人', 'something': '某物', 'sometimes': '有时', 'any': '任何',
 'only': '仅', 'just': '仅', 'even': '即使', 'still': '仍', 'already': '已', 'yet': '尚',
 'now': '现在', 'today': '今日', 'then': '随后', 'next': '下一', 'last': '持续', 'first': '首先',
 'second': '第二', 'third': '第三', 'once': '一旦', 'again': '再次', 'soon': '不久',
 'like': '如', 'about': '关于', 'above': '在……上方', 'below': '在……下方', 'over': '超过',
 'under': '在……下', 'between': '在……之间', 'among': '在……之中', 'through': '经',
 'throughout': '贯穿', 'within': '在……内', 'without': '无', 'across': '横跨',
 'along': '沿', 'around': '周围', 'near': '接近', 'behind': '在……后', 'beyond': '超出',
 'toward': '朝向', 'towards': '朝向', 'from': '自', 'into': '进入', 'onto': '至……上',
 'upon': '在……时', 'after': '在……之后', 'before': '在……之前', 'during': '在……期间',
 'while': '而', 'since': '自……以来', 'until': '直至', 'unless': '除非', 'although': '尽管',
 'though': '尽管', 'because': '因为', 'if': '如果', 'whether': '是否', 'however': '然而',
 'therefore': '因此', 'thus': '因此', 'instead': '相反', 'rather': '相当', 'either': '任一',
 'neither': '两者均不', 'nor': '也不', 'but': '但', 'and': '与', 'or': '或', 'so': '因此',
 'as': '作为', 'than': '比', 'via': '经', 'per': '每', 'via': '经', 'not': '不',
 'to': '至', 'of': '的', 'in': '在', 'on': '在', 'at': '在', 'by': '由', 'for': '为',
 'with': '与', 'a': '', 'an': '', 'the': '该',
 # frequent nouns / adjectives / verbs
 'respiratory': '呼吸', 'physical': '身体', 'daily': '每日', 'impact': '影响', 'impacts': '影响',
 'healthcare': '医疗', 'called': '称为', 'people': '人群', 'person': '人', 'able': '能够',
 'ability': '能力', 'rating': '评分', 'carbohydrates': '碳水化合物', 'sympathetic': '交感',
 'helps': '有助于', 'help': '帮助', 'helpful': '有帮助', 'referred': '牵涉', 'cultures': '培养',
 'vegetables': '蔬菜', 'fruits': '水果', 'way': '方式', 'ways': '方式', 'causing': '引起',
 'cause': '引起', 'causes': '原因', 'caused': '引起', 'excess': '过量', 'having': '有',
 'area': '区域', 'areas': '区域', 'caring': '照护', 'facial': '面部', 'actions': '行动',
 'action': '行动', 'comfort': '舒适', 'few': '少数', 'become': '成为', 'becomes': '成为',
 'expressions': '表情', 'expression': '表情', 'alveolar': '肺泡', 'cancer': '癌症',
 'strategies': '策略', 'strategy': '策略', 'cannot': '无法', 'breaths': '呼吸', 'breath': '呼吸',
 'get': '获得', 'gets': '获得', 'inflammation': '炎症', 'prescribed': '处方',
 'prescribe': '开具处方', 'iron': '铁', 'enteral': '肠内', 'tract': '道', 'reports': '报告',
 'report': '报告', 'department': '科', 'measures': '测量', 'measure': '测量',
 'alcohol': '酒精', 'practices': '实践', 'practice': '实践', 'functioning': '功能',
 'easy': '容易', 'deficits': '不足', 'deficit': '不足', 'potassium': '钾', 'nonverbal': '非语言',
 'video': '视频', 'shown': '显示', 'given': '给予', 'ten': '十', 'shift': '班次',
 'made': '使', 'made': '制成', 'auscultation': '听诊', 'seen': '见', 'going': '前往',
 'posture': '姿势', 'females': '女性', 'male': '男性', 'males': '男性', 'female': '女性',
 'allows': '允许', 'allow': '允许', 'nonpharmacological': '非药物', 'macronutrients': '宏量营养素',
 'micronutrients': '微量营养素', 'lab': '实验室', 'genetic': '遗传', 'objectives': '目标',
 'processed': '加工', 'nociceptive': '伤害感受性', 'away': '远离', 'stimulation': '刺激',
 'months': '个月', 'ongoing': '持续', 'cutaneous': '皮肤', 'known': '已知', 'presence': '存在',
 'begins': '开始', 'performed': '实施', 'twenty': '二十', 'technique': '技术',
 'cholesterol': '胆固醇', 'deficiencies': '缺乏', 'acid': '酸', 'acids': '酸',
 'nociceptors': '伤害感受器', 'perceives': '感知', 'perceive': '感知', 'activities': '活动',
 'vary': '变化', 'asked': '询问', 'ask': '询问', 'immediately': '立即', 'told': '告知',
 'tell': '告知', 'numeric': '数字', 'faces': '面部', 'though': '尽管', 'consistent': '一致',
 'specialized': '专用', 'impacts': '影响', 'programs': '项目', 'bacteria': '细菌',
 'excessive': '过量', 'ordered': '医嘱', 'advanced': '高级', 'alveoli': '肺泡',
 'internet': '网络', 'anatomy': '解剖', 'differences': '差异', 'beliefs': '信念',
 'admitted': '入院', 'means': '意指', 'negatively': '负面地', 'effectiveness': '有效性',
 'own': '自身', 'maintains': '维持', 'rich': '丰富', 'amino': '氨基', 'dairy': '乳制品',
 'serving': '份', 'cavity': '腔', 'incentive': '激励', 'diagnoses': '诊断', 'ett': '气管导管',
 'association': '协会', 'idiopathic': '特发性', 'receives': '接收', 'six': '六',
 'international': '国际', 'focused': '专注', 'adverse': '不良', 'thorough': '全面',
 'uses': '使用', 'abnormalities': '异常', 'amounts': '量', 'orally': '口服',
 'preceptor': '带教老师', 'monitored': '监测', 'components': '组成', 'span': '跨度',
 'immune': '免疫', 'skills': '技能', 'stored': '储存', 'followed': '随后', 'cup': '杯',
 'pituitary': '垂体', 'stimulates': '刺激', 'consistency': '稠度', 'cycle': '周期',
 'exhaled': '呼出', 'spirometer': '肺量计', 'nitroglycerin': '硝酸甘油',
 'meet': '满足', 'needs': '需要', 'need': '需要', 'poor': '差', 'quality': '质量',
 'response': '反应', 'responses': '反应', 'treatment': '治疗', 'management': '管理',
 'assessment': '评估', 'patients': '患者', 'patient': '患者', 'nurse': '护士', 'nurses': '护士',
 'pain': '疼痛', 'physical': '身体', 'physiological': '生理', 'physiologic': '生理',
 'psychological': '心理', 'psychosocial': '心理社会', 'behavioral': '行为', 'emotional': '情绪',
 'cardiopulmonary': '心肺', 'cardiovascular': '心血管', 'nutrition': '营养', 'nutritional': '营养',
 'energy': '能量', 'protein': '蛋白质', 'proteins': '蛋白质', 'fat': '脂肪', 'fats': '脂肪',
 'vitamin': '维生素', 'vitamins': '维生素', 'mineral': '矿物质', 'minerals': '矿物质',
 'sodium': '钠', 'fiber': '膳食纤维', 'calorie': '卡路里', 'calories': '热量',
 'carbohydrate': '碳水化合物', 'hydration': '水合', 'malnutrition': '营养不良',
 'dysphagia': '吞咽困难', 'infection': '感染', 'infections': '感染', 'diabetes': '糖尿病',
 'obesity': '肥胖', 'cholesterol': '胆固醇', 'saturated': '饱和', 'vegetables': '蔬菜',
 'fruits': '水果', 'grains': '谷物', 'whole': '全', 'processed': '加工',
 'alveoli': '肺泡', 'bronchi': '支气管', 'airway': '气道', 'airways': '气道',
 'ventilation': '通气', 'perfusion': '灌注', 'hypoxia': '缺氧', 'dyspnea': '呼吸困难',
 'hyperventilation': '过度通气', 'pulse': '脉搏', 'blood': '血液', 'artery': '动脉',
 'arteries': '动脉', 'vein': '静脉', 'veins': '静脉', 'heart': '心脏', 'lungs': '肺',
 'lung': '肺', 'valve': '瓣膜', 'valves': '瓣膜', 'ischemia': '缺血',
 'electrocardiogram': '心电图', 'defibrillation': '除颤', 'intubation': '气管插管',
 'ventilator': '呼吸机', 'oxygen': '氧', 'spirometry': '肺量测定', 'tachycardia': '心动过速',
 'tachypnea': '呼吸过速', 'surfactant': '肺泡表面活性物质', 'compliance': '顺应性',
 'contractility': '收缩性', 'automaticity': '自律性', 'preload': '前负荷', 'afterload': '后负荷',
 'ejection': '射血', 'stroke': '卒中', 'volume': '容量', 'pressure': '压力',
 'sympathetic': '交感', 'parasympathetic': '副交感', 'nociceptor': '伤害感受器',
 'analgesic': '镇痛药', 'analgesics': '镇痛药', 'opioid': '阿片类', 'opioids': '阿片类',
 'nonopioid': '非阿片类', 'adjuvant': '辅助', 'pharmacological': '药物',
 'guided': '引导', 'imagery': '想象', 'distraction': '分散注意力', 'biofeedback': '生物反馈',
 'massage': '按摩', 'physical': '物理', 'therapy': '治疗', 'therapies': '治疗',
 'tolerance': '耐受性', 'addiction': '成瘾', 'dependence': '依赖', 'placebo': '安慰剂',
 'palliative': '姑息', 'catastrophizing': '灾难化思维', 'distress': '痛苦',
 'anxiety': '焦虑', 'depression': '抑郁', 'fear': '恐惧', 'mood': '情绪',
 'experience': '经历', 'experiences': '经历', 'experiencing': '经历', 'expectation': '预期',
 'interpretation': '解读', 'avoidance': '回避', 'trauma': '创伤', 'culture': '文化',
 'cultural': '文化', 'ethnicity': '族裔', 'gender': '性别', 'sex': '性别', 'age': '年龄',
 'vital': '生命', 'signs': '体征', 'sign': '体征', 'symptoms': '症状', 'symptom': '症状',
 'subjective': '主观', 'objective': '客观', 'data': '资料', 'document': '记录',
 'documenting': '记录', 'evaluation': '评价', 'nursing': '护理', 'care': '护理',
 'patient-controlled': '患者自控', 'basal': '基础', 'bolus': '单次追加', 'lockout': '锁定',
 'rating': '评分', 'scale': '量表', 'scales': '量表', 'numeric': '数字',
 'staff': '工作人员', 'team': '团队', 'education': '教育', 'educate': '教育',
 'support': '支持', 'involve': '涉及', 'involved': '涉及', 'include': '包括',
 'including': '包括', 'includes': '包括', 'included': '包括', 'provide': '提供',
 'provides': '提供', 'provided': '提供', 'provide': '提供', 'ensure': '确保',
 'important': '重要', 'critical': '关键', 'essential': '必需', 'necessary': '必要',
 'appropriate': '适当', 'effective': '有效', 'effectively': '有效地', 'accurate': '准确',
 'accurately': '准确地', 'comprehensive': '全面', 'individual': '个体', 'individualized': '个体化',
 'specific': '特定', 'particular': '特定', 'potential': '潜在', 'significant': '显著',
 'severe': '重度', 'mild': '轻度', 'moderate': '中度', 'acute': '急性', 'chronic': '慢性',
 'localized': '局限性', 'neuropathic': '神经病理性', 'visceral': '内脏', 'somatic': '躯体',
 'breakthrough': '暴发性', 'nociception': '伤害感受', 'transduction': '换能',
 'transmission': '传导', 'perception': '感知', 'modification': '调节',
 'affective': '情感', 'behavior': '行为', 'behaviors': '行为', 'vocalization': '发声',
 'crying': '哭泣', 'moaning': '呻吟', 'screaming': '尖叫', 'gasping': '喘息',
 'facial': '面部', 'movement': '活动', 'movements': '活动', 'interaction': '互动',
 'social': '社会', 'economic': '经济', 'socioeconomic': '社会经济', 'environment': '环境',
 'environmental': '环境', 'lifestyle': '生活方式', 'genetics': '遗传', 'health': '健康',
 'status': '状态', 'diets': '饮食', 'diet': '饮食', 'dietary': '膳食', 'food': '食物',
 'foods': '食物', 'meal': '餐', 'meals': '餐', 'label': '标签', 'labels': '标签',
 'labeling': '标签', 'safety': '安全', 'recipe': '食谱', 'recipes': '食谱',
 'enteral': '肠内', 'parenteral': '肠外', 'tube': '管', 'tubes': '管',
 'gastric': '胃', 'nasogastric': '鼻胃', 'gastrostomy': '胃造瘘', 'feeding': '喂养',
 'dehydration': '脱水', 'overhydration': '水合过度', 'albumin': '白蛋白',
 'laboratory': '实验室', 'diagnostic': '诊断性', 'disorders': '障碍',
 'disorder': '障碍', 'eating': '进食', 'vitamins': '维生素', 'minerals': '矿物质',
 'water': '水', 'fluid': '液体', 'fluids': '液体', 'intake': '摄入', 'output': '排出',
 'balance': '平衡', 'balanced': '均衡', 'metabolism': '代谢', 'metabolic': '代谢',
 'basal': '基础', 'caloric': '热量', 'requirements': '需求', 'requirement': '需求',
 'weight': '体重', 'height': '身高', 'body': '身体', 'mass': '质量', 'index': '指数',
 'ideal': '理想', 'status': '状态', 'optimal': '最佳', 'standard': '标准',
 'standards': '标准', 'recommendations': '建议', 'recommendation': '推荐',
 'guidelines': '指南', 'guideline': '指南', 'reference': '参考', 'references': '参考文献',
 'research': '研究', 'study': '研究', 'studies': '研究', 'evidence': '证据',
 'based': '基于', 'practice': '实践', 'competency': '能力', 'competencies': '能力',
 'outcome': '结局', 'outcomes': '结局', 'goal': '目标', 'goals': '目标',
 'plan': '计划', 'intervention': '干预', 'interventions': '干预', 'action': '行动',
 'actions': '行动', 'measure': '测量', 'measures': '措施', 'assessment': '评估',
 'reassessment': '复评', 'monitor': '监测', 'monitoring': '监测', 'evaluate': '评价',
 'check': '检查', 'inspect': '检查', 'observe': '观察', 'observing': '观察',
 'palpate': '触诊', 'auscultate': '听诊', 'document': '记录', 'record': '记录',
 'review': '复习', 'summary': '小结', 'questions': '问题', 'question': '问题',
 'answer': '答案', 'answers': '答案', 'case': '病例', 'cases': '病例',
 'scenario': '情境', 'situation': '情境', 'situations': '情境', 'context': '语境',
 'competency': '能力', 'safety': '安全', 'procedures': '操作', 'procedure': '操作',
 'skills': '技能', 'skill': '技能', 'knowledge': '知识', 'understanding': '理解',
 'learning': '学习', 'objectives': '目标', 'objective': '目标', 'outline': '大纲',
 'chapter': '章', 'section': '节', 'sections': '节', 'figure': '图', 'table': '表',
 'source': '来源', 'sources': '来源', 'image': '图片', 'images': '图片',
 'photo': '照片', 'photograph': '照片', 'diagram': '示意图', 'caption': '图注',
 'credit': '来源', 'publisher': '出版者', 'journal': '期刊', 'volume': '卷',
 'issue': '期', 'pages': '页', 'article': '文章', 'author': '作者', 'authors': '作者',
 'et': '等', 'al': '等', 'updated': '更新', 'accessed': '访问',
 'distance': '距离', 'education': '教育', 'discharge': '出院', 'hospital': '医院',
 'home': '家庭', 'community': '社区', 'clinic': '诊所', 'provider': '医疗服务提供者',
 'providers': '医疗服务提供者', 'physician': '医生', 'clinician': '临床人员',
 'specialist': '专科医生', 'therapist': '治疗师', 'dietitian': '营养师',
 'pharmacist': '药师', 'interdisciplinary': '跨学科', 'collaboration': '协作',
 'communication': '沟通', 'conversation': '交谈', 'interview': '访谈',
 'teaching': '教学', 'teach': '教导', 'educate': '教育', 'counsel': '咨询',
 'instruction': '指导', 'instructions': '指导', 'guidance': '指导',
 'prevention': '预防', 'prevent': '预防', 'prevents': '预防', 'promote': '促进',
 'maintain': '维持', 'maintaining': '维持', 'restore': '恢复', 'improve': '改善',
 'reduce': '减少', 'reduces': '减少', 'increase': '增加', 'increases': '增加',
 'decrease': '降低', 'decreases': '降低', 'control': '控制', 'manage': '管理',
 'treat': '治疗', 'treating': '治疗', 'treatment': '治疗', 'relieve': '缓解',
 'relief': '缓解', 'alleviate': '减轻', 'minimize': '最小化', 'avoid': '避免',
 'assess': '评估', 'assessing': '评估', 'assessed': '评估', 'identify': '识别',
 'identifying': '识别', 'determine': '确定', 'detect': '检测', 'recognize': '识别',
 'analyze': '分析', 'analyzing': '分析', 'compare': '比较', 'consider': '考虑',
 'considering': '考虑', 'describe': '描述', 'discuss': '讨论', 'explain': '解释',
 'demonstrate': '演示', 'apply': '应用', 'use': '使用', 'using': '使用', 'used': '使用',
 'perform': '实施', 'performing': '实施', 'administer': '给予', 'administering': '给予',
 'obtain': '获得', 'obtaining': '获得', 'collect': '采集', 'collecting': '采集',
 'gather': '收集', 'measure': '测量', 'measuring': '测量', 'record': '记录',
 'document': '记录', 'report': '报告', '_notify': '通知', 'notify': '通知',
 'inform': '告知', 'communicate': '沟通', 'interact': '互动', 'collaborate': '协作',
 'participate': '参与', 'engage': '参与', 'encourage': '鼓励', 'assist': '协助',
 'support': '支持', 'guide': '指导', 'direct': '指导', 'supervise': '监督',
 'evaluate': '评价', 'evaluating': '评价', 'reassess': '复评', 'reevaluate': '再评价',
 'adjust': '调整', 'modify': '调整', 'change': '改变', 'alter': '改变',
 'initiate': '启动', 'continue': '继续', 'discontinue': '停止', 'stop': '停止',
 'begin': '开始', 'start': '开始', 'complete': '完成', 'finish': '完成',
 'result': '结果', 'results': '结果', 'effect': '效应', 'effects': '效应',
 'outcome': '结局', 'outcomes': '结局', 'consequence': '后果', 'consequences': '后果',
 'cause': '原因', 'causes': '原因', 'factor': '因素', 'factors': '因素',
 'risk': '风险', 'risks': '风险', 'benefit': '益处', 'benefits': '益处',
 'complication': '并发症', 'complications': '并发症', 'symptom': '症状', 'symptoms': '症状',
 'sign': '体征', 'signs': '体征', 'diagnosis': '诊断', 'test': '检查', 'tests': '检查',
 'testing': '检查', 'result': '结果', 'finding': '发现', 'findings': '发现',
 'cue': '线索', 'cues': '线索', 'clue': '线索', 'clues': '线索',
 'data': '资料', 'information': '信息', 'evidence': '证据', 'record': '记录',
 'note': '记录', 'notes': '记录', 'chart': '图表', 'charts': '图表',
}

PHRASE_RE = re.compile(r'(?i)(' + '|'.join(re.escape(k) for k in sorted(PHRASES, key=len, reverse=True)) + r')')
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')
PHRASE_MAP = {k.lower(): v for k, v in PHRASES.items()}
WORD_MAP = {k.lower(): v for k, v in WORDS.items()}

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def patch_segment(seg):
    s = PHRASE_RE.sub(lambda m: PHRASE_MAP.get(m.group(1).lower(), m.group(1)), seg)
    s = WORD_RE.sub(lambda m: WORD_MAP.get(m.group(1).lower(), m.group(1)), s)
    s = PHRASE_RE.sub(lambda m: PHRASE_MAP.get(m.group(1).lower(), m.group(1)), s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = re.sub(r'\s+([,.;:!?])', r'\1', s)
    s = re.sub(r'\s{2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def patch_block(zh, en):
    if 'data-type="answer-content"' in en:
        return zh
    for attr in ('data-alt', 'alt', 'aria-label'):
        def fix_attr(m):
            val = html.unescape(m.group(2))
            if not re.search(r'[A-Za-z]{3,}', val) or val.startswith(('http://', 'https://')):
                return m.group(0)
            if val.startswith(('View ', 'Go to ', '点击放大：', '查看', '转至')):
                return m.group(0)
            return m.group(1) + html.escape(patch_segment(val), quote=True) + '"'
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', fix_attr, zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', zh):
        if seg.startswith('<') or not re.search(r'[A-Za-z]{3,}', seg):
            out.append(seg)
        else:
            out.append(patch_segment(seg))
    return ''.join(out)

def main():
    total = 0
    for slug in T.TITLES:
        pp = f'{PDIR}/{slug}.json'
        tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            zh = patch_block(tr['blocks'][b['id']], b['en'])
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        total += len(page['blocks'])
    print('PATCHED', total, 'blocks')

if __name__ == '__main__':
    main()
