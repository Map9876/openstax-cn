# -*- coding: utf-8 -*-
"""D36-173: high-precision Chinese overrides for tables, learning objectives, appendix and terminology."""
import re, html

# Exact cell-level translations (English plain text -> Chinese)
CELLS = {
 'Complete blood count (CBC)': '全血细胞计数（CBC）',
 'Assessment': '评估', 'Function': '功能', 'Organ': '器官', 'Description': '描述',
 'Flow Chart': '流程图', 'Nursing Notes': '护理要点', 'Structure': '结构',
 'Skin (outermost layer)': '皮肤（最外层）',
 'Protection, absorption of nutrients, retain moisture': '保护、吸收营养素、保持水分',
 'Superficial fascia': '浅筋膜', 'Protection; houses nerves and blood vessels': '保护；容纳神经与血管',
 'Muscles': '肌肉', 'Protection, movement, and posture': '保护、运动与姿势维持',
 'Transversalis fascia': '腹横筋膜',
 'Protection; houses and anchors structures within the abdomen': '保护；容纳并固定腹腔内结构',
 'Fat': '脂肪', 'Protection, thermoregulation, insulation': '保护、体温调节、隔热',
 'Peritoneum': '腹膜',
 'Protection, insulation, anchors organs in place, secretes lubricating fluids to help reduce friction': '保护、隔热、固定脏器位置，分泌润滑液以减少摩擦',
 'Muscle': '肌肉', 'Location and Function': '位置与功能',
 'External obliques': '腹外斜肌', 'Internal obliques': '腹内斜肌',
 'Rectus abdominis': '腹直肌', 'Transverse abdominis': '腹横肌',
 'Gallbladder': '胆囊', 'Kidneys': '肾', 'Liver': '肝', 'Pancreas': '胰',
 'Spleen': '脾', 'Stomach': '胃', 'Small intestine': '小肠',
 'Large intestine': '大肠', 'Bladder': '膀胱',
 'Change': '变化', 'Effect on the Body': '对机体的影响',
 'Digestion changes': '消化变化', 'Hormone changes': '激素变化',
 'Increased fat accumulation': '脂肪堆积增加', 'Muscle tone': '肌张力',
 'Weakening of the abdominal ligaments': '腹壁韧带减弱',
 'Interview Questions': '问诊问题', 'Follow-Up': '追问',
 'Finding': '评估发现', 'Possible Indications': '可能提示',
 'Expected Findings': '预期发现',
 'Unexpected Findings (document and notify the provider of any new findings*)': '非预期发现（记录任何新发现并通知医疗卫生人员*）',
 'Inspection': '视诊', 'Auscultation': '听诊', 'Palpation': '触诊',
 'Genitourinary': '泌尿生殖系统',
 '*CRITICAL CONDITIONS to report immediately': '*须立即报告的危急情况',
 'Steps': '步骤', 'Diagnosis': '诊断', 'Planning': '计划',
 'Implementation': '实施', 'Evaluation': '评价',
 'Complete Blood Count (CBC)': '全血细胞计数（CBC）',
 'Red blood cell (RBC)': '红细胞（RBC）', 'White blood cell (WBC)': '白细胞（WBC）',
 'Hemoglobin': '血红蛋白', 'Hematocrit': '血细胞比容', 'Platelets': '血小板',
 'Complete Metabolic Panel (CMP)': '综合代谢生化组合（CMP）',
 'Blood urea nitrogen (BUN)': '血尿素氮（BUN）', 'Serum creatinine': '血清肌酐',
 'Estimated glomerular filtration rate (eGFR)': '估算肾小球滤过率（eGFR）',
 'Carbon dioxide': '二氧化碳', 'Glucose': '葡萄糖', 'Chloride': '氯',
 'Potassium': '钾', 'Sodium': '钠', 'Calcium': '钙', 'Phosphorus': '磷',
 'Magnesium': '镁', 'Serum osmolality': '血清渗透压', 'Albumin': '白蛋白',
 'Total protein': '总蛋白', 'Bilirubin': '胆红素',
 'Arterial Blood Gas (ABG)': '动脉血气（ABG）', 'pH': 'pH',
 'Partial pressure of oxygen (PaO 2 )': '氧分压（PaO₂）',
 'Partial pressure of carbon dioxide (PaCO 2 )': '二氧化碳分压（PaCO₂）',
 'Bicarbonate (HCO 3 )': '碳酸氢盐（HCO₃⁻）',
 'Coagulation Labs': '凝血检查',
 'International normalized ratio (INR)': '国际标准化比值（INR）',
 'Prothrombin time (PT)': '凝血酶原时间（PT）',
 'Partial thromboplastin time (PTT)': '部分凝血活酶时间（PTT）',
 'Activated partial thromboplastin time (aPTT)': '活化部分凝血活酶时间（aPTT）',
 'Lipid Panel': '血脂组合',
 'High density lipoprotein (HDL)': '高密度脂蛋白（HDL）',
 'Low density lipoprotein (LDL)': '低密度脂蛋白（LDL）',
 'Triglycerides': '甘油三酯', 'Total cholesterol': '总胆固醇',
 'Hemoglobin A1C': '糖化血红蛋白（HbA1c）',
 'Normal': '正常', 'Prediabetes': '糖尿病前期', 'Diabetes': '糖尿病',
}

# Cell substrings: translate medical terms while preserving numbers/units/parenthetical credits
CELL_SUB = [
 (r'(?i)\bfemale\b', '女性'), (r'(?i)\bmale\b', '男性'),
 (r'(?i)cells/mm\s*3', '个细胞/mm³'), (r'(?i)million cells/mm\s*3', '百万个细胞/mm³'),
 (r'(?i)units/L', '单位/L'), (r'(?i)mmol/L', 'mmol/L'),
 (r'(?i)mL/min/1\.73m\s*2', 'mL/min/1.73m²'),
 (r'(?i)mg/dL', 'mg/dL'), (r'(?i)md/dL', 'mg/dL'),
 (r'(?i)mOsm/kg H\s*2\s*O', 'mOsm/kg H₂O'),
 (r'(?i)on warfarin', '服用华法林'), (r'(?i)on anticoagulants', '服用抗凝药'),
 (r'(?i)seconds', '秒'), (r'(?i)longer', '延长'),
 (r'(?i)Normal for', '正常值为'),
 (r'(?i)\bserum\b', '血清'), (r'(?i)\bestimated\b', '估算'),
]

# Full-cell medical translations for the appendix value column (key fragments)
APPENDIX_SUB = [
 ('4.5 – 5.0 million cells/mm 3 (female) 4.7 – 6.2 million cells/mm 3 (male)', '4.5 – 5.0 百万个细胞/mm³（女性）；4.7 – 6.2 百万个细胞/mm³（男性）'),
 ('4,500 – 11,000 cells/mm 3', '4,500 – 11,000 个细胞/mm³'),
 ('12 – 16 g/dL (female) 13 – 17 g/dL (male)', '12 – 16 g/dL（女性）；13 – 17 g/dL（男性）'),
 ('35 – 47% (female) 42 – 53% (male)', '35 – 47%（女性）；42 – 53%（男性）'),
 ('150,000 – 400,000/mm 3', '150,000 – 400,000/mm³'),
 ('150,000 – 400,000/mm3', '150,000 – 400,000/mm³'),
 ('6 – 24 mg/dL', '6 – 24 mg/dL'),
 ('0.6 – 1.2 mg/dL', '0.6 – 1.2 mg/dL'),
 ('&gt; 60 mL/min/1.73m 2', '&gt; 60 mL/min/1.73m²'),
 ('&gt; 60 mL/min/1.73m2', '&gt; 60 mL/min/1.73m²'),
 ('&gt; 60 mL/min/1.73m2 ', '&gt; 60 mL/min/1.73m²'),
 ('&gt; 60 mL/min/1.73m 2', '&gt; 60 mL/min/1.73m²'),
 ('23 – 29 mmol/L', '23 – 29 mmol/L'),
 ('65 – 110 mg/dL', '65 – 110 mg/dL'),
 ('95 – 105 mEq/L', '95 – 105 mEq/L'),
 ('3.5 – 5.2 mEq/L', '3.5 – 5.2 mEq/L'),
 ('135 – 145 mEq/L', '135 – 145 mEq/L'),
 ('8.3 – 10.2 md/dL', '8.3 – 10.2 mg/dL'),
 ('3.0 – 4.5 mg/dL', '3.0 – 4.5 mg/dL'),
 ('1.3 – 2.1 mEq/L', '1.3 – 2.1 mEq/L'),
 ('285 – 295 mOsm/kg H 2 O', '285 – 295 mOsm/kg H₂O'),
 ('3.5 – 5.5 g/dL', '3.5 – 5.5 g/dL'),
 ('5.5 – 8.3 g/dL', '5.5 – 8.3 g/dL'),
 ('0.1 – 1.2 mg/dL', '0.1 – 1.2 mg/dL'),
 ('9 – 25 units/L (female) 10 – 40 units/L (male) 7 – 20 units/L (female) 10 – 55 units/L (male)',
  '9 – 25 单位/L（女性）；10 – 40 单位/L（男性）；7 – 20 单位/L（女性）；10 – 55 单位/L（男性）'),
 ('7.35 – 7.45', '7.35 – 7.45'),
 ('80 – 100%', '80 – 100%'),
 ('35 – 45 mmHg', '35 – 45 mmHg'),
 ('22 – 26 mEq/L', '22 – 26 mEq/L'),
 ('0.8 – 1.2 2 – 3 is normal for patients on warfarin', '0.8 – 1.2；服用华法林者以 2 – 3 为正常'),
 ('11 – 13 seconds 1.5-2x longer if on anticoagulants', '11 – 13 秒；服用抗凝药者延长 1.5 – 2 倍'),
 ('60 – 70 seconds 1.5 – 2x longer if on anticoagulants', '60 – 70 秒；服用抗凝药者延长 1.5 – 2 倍'),
 ('25 – 35 seconds 1.5 – 2x longer if on anticoagulants', '25 – 35 秒；服用抗凝药者延长 1.5 – 2 倍'),
 ('&gt; 40 mg/d', '&gt; 40 mg/dL'),
 ('&lt; 100 mg/d', '&lt; 100 mg/dL'),
 ('&lt; 120 mg/d', '&lt; 120 mg/dL'),
 ('&lt; 170 mg/d', '&lt; 170 mg/dL'),
 ('&lt; 5.7%', '&lt; 5.7%'),
 ('5.7 – 6.4%', '5.7 – 6.4%'),
 ('&gt; 6.5%', '&gt; 6.5%'),
]

# Full learning-objective bullet translations keyed by lowercase English
OBJECTIVES = {
 'examine common cognitive disorders affecting the neurological system': '检视影响神经系统的常见认知障碍',
 'recognize common spinal cord disorders affecting the neurological system': '识别影响神经系统的常见脊髓疾病',
 'recall common developmental disorders affecting the neurological system': '回顾影响神经系统的常见发育障碍',
 'identify structures of the abdomen': '识别腹部结构',
 'recognize functions of the abdomen': '识别腹部功能',
 'recall effects of impaired function of the abdomen': '回顾腹部功能受损的影响',
 'analyze how to perform a comprehensive abdominal assessment': '分析如何实施全面腹部评估',
 'describe abnormalities identified during the abdominal assessment': '描述腹部评估中发现的异常',
 'review proper documentation of abdominal assessment': '回顾腹部评估的规范记录',
 'analyze the types of thinking used in nursing': '分析护理中使用的思维类型',
 'recognize when to use the different types of thinking in nursing': '识别护理中不同类型思维的适用时机',
 'apply knowledge of cognitive thinking in nursing': '在护理中应用认知思维知识',
 'use critical thinking indicators (ctis) to evaluate decisions': '运用批判性思维指标（CTIs）评价决策',
}

# Sentence-level overrides for high-visibility introductory paragraphs
PARAS = {
 'para-00001': {
  'a-adult-lab-values': '<p id="para-00001">注：具体数值可能因各医疗卫生机构设定的参数而略有差异</p>',
 },
}

def cell_zh(plain, tr_fn):
    t = plain.strip()
    if t in CELLS: return CELLS[t]
    if t in ('7.35 – 7.45', '80 – 100%', '5.7 – 6.4%', '6 – 24 mg/dL', '0.6 – 1.2 mg/dL',
             '23 – 29 mmol/L', '65 – 110 mg/dL', '95 – 105 mEq/L', '3.5 – 5.2 mEq/L',
             '135 – 145 mEq/L', '3.0 – 4.5 mg/dL', '1.3 – 2.1 mEq/L', '3.5 – 5.5 g/dL',
             '5.5 – 8.3 g/dL', '0.1 – 1.2 mg/dL', '7.35 – 7.45', '35 – 45 mmHg',
             '22 – 26 mEq/L', '80 – 100%', '4.5 – 5.0 million cells/mm 3 (female) 4.7 – 6.2 million cells/mm 3 (male)',
 '4.5 – 5.0 million cells/mm3 (female) 4.7 – 6.2 million cells/mm3 (male)',
 '4.5 – 5.0 million cells/mm3 (female)', '4.7 – 6.2 million cells/mm3 (male)',
             '4,500 – 11,000 cells/mm 3', '12 – 16 g/dL (female) 13 – 17 g/dL (male)',
             '35 – 47% (female) 42 – 53% (male)', '150,000 – 400,000/mm 3',
 '150,000 – 400,000/mm3',
             '0.6 – 1.2 mg/dL', '&gt; 60 mL/min/1.73m 2', '8.3 – 10.2 md/dL',
             '285 – 295 mOsm/kg H 2 O',
             '9 – 25 units/L (female) 10 – 40 units/L (male) 7 – 20 units/L (female) 10 – 55 units/L (male)',
             '0.8 – 1.2 2 – 3 is normal for patients on warfarin',
             '11 – 13 seconds 1.5-2x longer if on anticoagulants',
             '60 – 70 seconds 1.5 – 2x longer if on anticoagulants',
             '25 – 35 seconds 1.5 – 2x longer if on anticoagulants',
             '&gt; 40 mg/d', '&lt; 100 mg/d', '&lt; 120 mg/d', '&lt; 170 mg/d',
             '&lt; 5.7%', '5.7 – 6.4%', '&gt; 6.5%'):
        for a, b in APPENDIX_SUB:
            if t == a: return b
    for k, v in CELL_SUB:
        t = re.sub(k, v, t)
    if re.search(r'[A-Za-z]{3,}', t):
        t = tr_fn(t)
    return t

def translate_table(en, tr_fn):
    # Translate text inside <td>/<th> while preserving all tags/attributes
    def do_cell(m):
        whole = m.group(0)
        inner = m.group(1)
        plain = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', inner))).strip()
        if not plain: return whole
        zh = cell_zh(plain, tr_fn)
        # Replace only the text tokens, keeping inner HTML tags intact
        if not re.search(r'<[^>]+>', inner):
            return whole.replace(inner, zh, 1)
        # For cells with inline tags, translate each text segment
        def seg(m2):
            s = m2.group(0)
            if s.startswith('<'): return s
            p = html.unescape(s)
            return cell_zh(p, tr_fn)
        new_inner = re.sub(r'(<[^>]+>|[^<]+)', seg, inner)
        return whole.replace(inner, new_inner, 1)
    return re.sub(r'(<(?:td|th)\b[^>]*>)([\s\S]*?)(</(?:td|th)>)',
                  lambda m: m.group(1) + do_cell_inner(m.group(2), tr_fn) + m.group(3), en)

SUB_TAG = re.compile(r'(<sup>|</sup>|<sub>|</sub>)')

SUB_PHRASES = [
 ('(&gt;|&lt;)?\s*([\d., –\-]+)\s*(?:million\s*)?cells/mm\s*3\s*\((female|male)\)',
  lambda m: (m.group(1) or '') + m.group(2) + ' 百万个细胞/mm³（' + ('女性' if m.group(3)=='female' else '男性') + '）' if 'million' in m.group(0).lower()
  else (m.group(1) or '') + m.group(2) + ' 个细胞/mm³（' + ('女性' if m.group(3)=='female' else '男性') + '）'),
 ('(&gt;|&lt;)?\s*([\d., –\-]+)\s*cells/mm\s*3', r'\1\2 个细胞/mm³'),
 ('(&gt;|&lt;)?\s*([\d., –\-]+)\s*million cells/mm\s*3', r'\1\2 百万个细胞/mm³'),
 ('\(female\)', '（女性）'), ('\(male\)', '（男性）'),
]

def do_cell_inner(inner, tr_fn):
    plain = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', inner))).strip()
    if not plain: return inner
    zh = cell_zh(plain, tr_fn)
    if not re.search(r'<[^>]+>', inner):
        return zh
    for pat, rep in SUB_PHRASES:
        if isinstance(rep, str):
            zh = re.sub(pat, rep, zh)
        else:
            zh = pat.sub(rep, zh) if hasattr(pat, 'sub') else re.sub(pat, rep, zh)
    if re.search(r'<(?:sup|sub)\b', inner):
        # Normalize numeric subscripts/superscripts to plain Unicode for exact phrase lookup
        flat = re.sub(r'<sup>3</sup>', '3', inner)
        flat = re.sub(r'<sub>2</sub>', '2', flat)
        flat = re.sub(r'<sub>3</sub>', '3', flat)
        flat = re.sub(r'<[^>]+>', ' ', flat)
        flat = re.sub(r'\s+', ' ', html.unescape(flat)).strip()
        zh = cell_zh(flat, tr_fn)
        if zh and not re.search(r'[A-Za-z]{4,}', zh):
            return zh
    def seg(m2):
        s = m2.group(0)
        if s.startswith('<'): return s
        p = html.unescape(s)
        if not p.strip(): return s
        return cell_zh(p, tr_fn)
    return re.sub(r'(<[^>]+>|[^<]+)', seg, inner)

CELLS.update({
 'Red blood cell (RBC)': '红细胞（RBC）',
 'Hemoglobin': '血红蛋白',
 'Hematocrit': '血细胞比容',
 'Platelets': '血小板',
 'Complete Metabolic Panel (CMP)': '综合代谢生化组合（CMP）',
 'Blood urea nitrogen (BUN)': '血尿素氮（BUN）',
 'Serum creatinine': '血清肌酐',
 'Estimated glomerular filtration rate (eGFR)': '估算肾小球滤过率（eGFR）',
 'Carbon dioxide': '二氧化碳',
 'Glucose': '葡萄糖',
 'Chloride': '氯',
 'Potassium': '钾',
 'Sodium': '钠',
 'Calcium': '钙',
 'Phosphorus': '磷',
 'Magnesium': '镁',
 'Serum osmolality': '血清渗透压',
 'Albumin': '白蛋白',
 'Total protein': '总蛋白',
 'Bilirubin': '胆红素',
 'Liver function tests (LFTs) Aspartate aminotransferase (AST) Alanine aminotransferase (ALT)': '肝功能检查（LFTs）：天门冬氨酸氨基转移酶（AST）、丙氨酸氨基转移酶（ALT）',
 'Arterial Blood Gas (ABG)': '动脉血气（ABG）',
 'Partial pressure of oxygen (PaO 2 )': '氧分压（PaO₂）',
 'Partial pressure of carbon dioxide (PaCO 2 )': '二氧化碳分压（PaCO₂）',
 'Bicarbonate (HCO 3 )': '碳酸氢盐（HCO₃⁻）',
 'Coagulation Labs': '凝血检查',
 'International normalized ratio (INR)': '国际标准化比值（INR）',
 'Prothrombin time (PT)': '凝血酶原时间（PT）',
 'Partial thromboplastin time (PTT)': '部分凝血活酶时间（PTT）',
 'Activated partial thromboplastin time (aPTT)': '活化部分凝血活酶时间（aPTT）',
 'Lipid Panel': '血脂组合',
 'High density lipoprotein (HDL)': '高密度脂蛋白（HDL）',
 'Low density lipoprotein (LDL)': '低密度脂蛋白（LDL）',
 'Triglycerides': '甘油三酯',
 'Total cholesterol': '总胆固醇',
 'Hemoglobin A1C': '糖化血红蛋白（HbA1c）',
 'Normal': '正常', 'Prediabetes': '糖尿病前期', 'Diabetes': '糖尿病',
})
CELL_SUB.extend([
 (r'(?i)mmol/L', 'mmol/L'),
 (r'(?i)mg/dL', 'mg/dL'),
 (r'(?i)mOsm/kg', 'mOsm/kg'),
 (r'(?i)mmHg', 'mmHg'),
 (r'(?i)mmol', 'mmol'),
 (r'(?i)mOsm', 'mOsm'),
 (r'(?i)mmHg', 'mmHg'),
])

CELLS['Liver function tests (LFTs) Aspartate aminotransferase (AST) Alanine aminotransferase (ALT)'] = '肝功能检查（LFTs）：天门冬氨酸氨基转移酶（AST）、丙氨酸氨基转移酶（ALT）'
CELL_SUB.insert(0, (r'(?i)Aspartate aminotransferase', '天门冬氨酸氨基转移酶'))
CELL_SUB.insert(0, (r'(?i)Alanine aminotransferase', '丙氨酸氨基转移酶'))
CELL_SUB.insert(0, (r'(?i)Liver function tests', '肝功能检查'))
