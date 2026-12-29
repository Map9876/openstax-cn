# -*- coding: utf-8 -*-
"""D36-165 post-pass: repairs common word-order artifacts and translates frequent clinical terms."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_165_lex as LEX
import d36_165_engine as eng

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = list(LEX.TITLES.keys())

# Sentence-level pattern replacements (applied to plain text before HTML restoration)
SENT_PATTERNS = [
 (r'(?i)by the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'(?i)完成本课后，你将能够：', '学完本节后，你将能够：'),
 (r'(?i)^the (nurse|patient|client) (is|was|should|will|can|may|must|has|had) ', r'xxx'),
]

# Phrase-level translations for clinical noun phrases
PHRASES = {
 'clinical guidelines for wound assessment': '伤口评估临床指南',
 'different tools available for wound assessment': '可用于伤口评估的不同工具',
 'important aspects of nursing documentation of wound assessment': '伤口评估护理记录的重要方面',
 'important aspects of': '……的重要方面',
 'guidelines used for': '用于……的指南',
 'tools available for': '可用于……的工具',
 'production of antibodies': '抗体的产生',
 'help protect the body from': '帮助保护机体免受',
 'a pathogen that has entered the body': '已进入机体的病原体',
 'immunity that results from the production of antibodies': '由抗体产生而获得的免疫力',
 'a protein created in the body in response to an antigen': '机体针对抗原产生的一种蛋白质',
 'in order to fight the identified substance or toxin': '以对抗已识别的物质或毒素',
 'breathing, heart rate, blood pressure, temperature, and oxygen saturation': '呼吸、心率、血压、体温和血氧饱和度',
 'activities of daily living (adls)': '日常生活活动（ADL）',
 'activities of daily living': '日常生活活动',
 'total body surface area (tbsa)': '体表面积百分比（TBSA）',
 'body surface area (bsa)': '体表面积（BSA）',
 'body surface area': '体表面积',
 'body surface': '体表面积',
 'body temperature': '体温',
 'body image': '身体意象',
 'body fluids': '体液',
 'body weight': '体重',
 'healthcare-associated infection (hai)': '医疗卫生相关感染（HAI）',
 'healthcare-associated infections (hais)': '医疗卫生相关感染（HAI）',
 'healthcare-associated infection': '医疗卫生相关感染',
 'healthcare-associated infections': '医疗卫生相关感染',
 'personal protective equipment (ppe)': '个人防护装备（PPE）',
 'personal protective equipment': '个人防护装备',
 'standard precautions': '标准预防',
 'transmission-based precautions': '基于传播途径的预防',
 'contact precautions': '接触预防',
 'droplet precautions': '飞沫预防',
 'airborne precautions': '空气传播预防',
 'sterile technique': '无菌操作技术',
 'medical asepsis': '医疗无菌技术',
 'surgical asepsis': '外科无菌技术',
 'hand hygiene': '手卫生',
 'wound healing': '伤口愈合',
 'wound bed preparation': '伤口床准备',
 'wound assessment': '伤口评估',
 'wound management': '伤口管理',
 'pressure injury': '压力性损伤',
 'pressure injuries': '压力性损伤',
 'burn injury': '烧伤损伤',
 'burn injuries': '烧伤损伤',
 'personal hygiene': '个人卫生',
 'oral hygiene': '口腔卫生',
 'perineal care': '会阴护理',
 'catheter care': '导管护理',
 'skin breakdown': '皮肤破损',
 'skin integrity': '皮肤完整性',
 'skin tone': '肤色',
 'skin temperature': '皮肤温度',
 'full-thickness burn': '全层烧伤',
 'partial-thickness burn': '部分层烧伤',
 'superficial burn': '浅层烧伤',
 'third-degree burn': '三度烧伤',
 'second-degree burn': '二度烧伤',
 'first-degree burn': '一度烧伤',
 'fourth-degree burn': '四度烧伤',
 'fluid resuscitation': '液体复苏',
 'inhalation injury': '吸入性损伤',
 'inhalation injuries': '吸入性损伤',
 'rule of nines': '九分法',
 'palmar method': '手掌法',
 'granulation tissue': '肉芽组织',
 'debridement': '清创',
 'autolytic debridement': '自溶性清创',
 'mechanical debridement': '机械性清创',
 'enzymatic debridement': '酶性清创',
 'surgical debridement': '外科清创',
 'primary intention healing': '一期愈合',
 'secondary intention healing': '二期愈合',
 'tertiary intention healing': '三期愈合',
 'chain of infection': '感染链',
 'multidrug-resistant organisms': '多重耐药菌',
 'qsen competency': 'QSEN 能力',
 'clinical judgment measurement model': '临床判断测量模型',
 'learning objectives': '学习目标',
 'chapter outline': '章节大纲',
 'link to learning': '拓展学习',
 'patient conversations': '患者对话',
 'real rn stories': '真实注册护士故事',
 'unfolding case study': '逐步展开的案例研究',
 'what if you think your patient is refusing a bath?': '若您认为患者拒绝沐浴该怎么办？',
 'what if your patient does not have adequate knowledge about oral hygiene?': '若患者缺乏口腔卫生知识该怎么办？',
 'nursing documentation of wound assessment': '伤口评估的护理记录',
 'clinical guidelines': '临床指南',
 'wound assessment tools': '伤口评估工具',
 'recognize cues': '识别线索',
 'analyze cues': '分析线索',
 'take action': '采取行动',
 'recommendation for reevaluation': '重新评估建议',
 'generating solutions': '提出解决方案',
 'prioritize hypotheses': '排定假设优先顺序',
 'evaluate outcomes': '评价结果',
 'clinical safety and procedures (qsen)': '临床安全与操作（QSEN）',
 'patients with diabetes': '糖尿病患者',
 'people with diabetes': '糖尿病患者',
 'older adults': '老年人',
 'older adult': '老年人',
 'people who are': '……的人',
 'patients who are': '……的患者',
 'patients with': '患有……的患者',
 'at risk for': '有……风险',
 'in addition to': '除……之外',
 'as a result of': '由于',
 'in terms of': '就……而言',
 'with regard to': '关于',
 'in accordance with': '依照',
 'regardless of': '不论',
 'prior to': '在……之前',
 'subsequent to': '在……之后',
 'due to': '由于',
 'because of': '由于',
 'such as': '例如',
 'including': '包括',
 'based on': '基于',
 'depending on': '取决于',
 'in order to': '为了',
 'is defined as': '定义为',
 'are defined as': '定义为',
 'is characterized by': '以……为特征',
 'are characterized by': '以……为特征',
 'is referred to as': '称为',
 'are referred to as': '称为',
 'is known as': '称为',
 'are known as': '称为',
 'is used to': '用于',
 'are used to': '用于',
 'should be': '应当',
 'must be': '必须',
 'can be': '可以',
 'may be': '可能',
 'will be': '将是',
 'is important to': '重要的是',
 'it is important to': '重要的是',
 'is essential to': '对……至关重要',
 'is critical to': '对……至关重要',
 'is necessary to': '有必要',
 'the first step': '第一步',
 'the next step': '下一步',
 'the most common': '最常见的',
 'the most important': '最重要的',
 'a variety of': '多种',
 'a number of': '若干',
 'one of the most': '最……之一',
 'for example': '例如',
 'for instance': '例如',
 'in general': '一般地',
 'in particular': '特别地',
 'in fact': '事实上',
 'in other words': '换言之',
 'in this section': '在本节中',
 'in this chapter': '在本章中',
 'in summary': '总之',
 'note that': '注意，',
 'recall that': '回顾，',
 'keep in mind': '请记住',
 'therefore': '因此',
 'however': '然而',
 'moreover': '此外',
 'furthermore': '此外',
 'similarly': '类似地',
 'conversely': '反之',
 'finally': '最后',
 'additionally': '此外',
 'specifically': '具体而言',
 'typically': '通常',
 'usually': '通常',
 'generally': '一般',
 'often': '常常',
 'sometimes': '有时',
 'rarely': '很少',
 'never': '绝不',
 'always': '始终',
 'frequently': '频繁地',
 'commonly': '常见地',
 'especially': '尤其',
 'particularly': '特别是',
 'watch this video': '观看本视频',
 'visit this website': '访问本网站',
 'visit this site': '访问本网站',
 'click here': '点击此处',
 'see figure': '见图',
 'see table': '见表',
 'as shown in': '如……所示',
 'the following': '下列',
 'centers for disease control and prevention (cdc)': '美国疾病控制与预防中心（CDC）',
 'world health organization (who)': '世界卫生组织（WHO）',
 'american nurses association (ana)': '美国护士协会（ANA）',
 'national council of state boards of nursing (ncsbn)': '美国州际护理委员会全国理事会（NCSBN）',
 'the joint commission': '美国医疗机构评审联合委员会',
 'occupational safety and health administration (osha)': '职业安全与健康管理局（OSHA）',
 'agency for healthcare research and quality (ahrq)': '医疗卫生研究与质量局（AHRQ）',
 'bates-jensen wound assessment tool (bwat)': 'Bates-Jensen 伤口评估工具（BWAT）',
 'braden scale': 'Braden 量表',
 'wagner ulcer classification system': 'Wagner 溃疡分级系统',
 'parkland burn formula': 'Parkland 烧伤补液公式',
 'simplified surgical site event risk assessment (ssera) model': '简化手术部位事件风险评估（SSERA）模型',
 'surgical site event risk assessment (ssera) model': '手术部位事件风险评估（SSERA）模型',
 'five rights of delegation': '授权五要素',
 'centers for medicare & medicaid services (cms)': '医疗保险和医疗补助服务中心（CMS）',
}

EXTRA_WORD = {
 'practices':'实践','practice':'实践','body':'机体','health':'健康','healthcare':'医疗卫生',
 'nursing':'护理','nurses':'护士','nurse':'护士','patient':'患者','patients':'患者',
 'disease':'疾病','diseases':'疾病','prevention':'预防','control':'控制','skin':'皮肤',
 'wound':'伤口','wounds':'伤口','burn':'烧伤','burns':'烧伤','hygiene':'卫生',
 'personal':'个人的','related':'相关的','there':'那里','about':'关于','others':'其他',
 'classified':'分类的','classify':'分类','classification':'分类','long':'长的',
 'layers':'层','layer':'层','membranes':'膜','membrane':'膜','play':'发挥','plays':'发挥',
 'individual':'个体','term':'术语','terms':'术语','healing':'愈合','saturated':'饱和的',
 'remaining':'剩余的','agents':'制剂','agent':'制剂','greatly':'大大地','human':'人类',
 'production':'产生','state':'状态','differ':'不同','differs':'不同','elevated':'升高的',
 'preserving':'保护','preserve':'保护','involvement':'参与','dermis':'真皮',
 'disruption':'破坏','fibroblasts':'成纤维细胞','fibroblast':'成纤维细胞',
 'characterized':'以……为特征','adhesive':'粘性的','careful':'仔细的','direct':'直接的',
 'suspected':'疑似','single':'单一','harmful':'有害的','line':'线','expected':'预期的',
 'emergency':'紧急','serious':'严重的','twenty':'二十','epithelial':'上皮的',
 'lesions':'病变','lesion':'病变','last':'最后','shearing':'剪切','forces':'力',
 'prominences':'骨突','slides':'幻灯片','saliva':'唾液','wiere':'伤口',
 'infected':'感染的','darker':'较深的','differ':'不同','present':'呈现',
 'prescribed':'开具的','medications':'药物','medication':'药物',
 'staff':'工作人员','facility':'机构','home':'家庭','family':'家属',
 'caregiver':'照护者','community':'社区','population':'人群',
 'risk':'风险','safety':'安全','quality':'质量','standard':'标准',
 'guideline':'指南','guidelines':'指南','protocol':'规程','policy':'政策',
 'procedure':'操作','procedures':'操作','assessment':'评估','documentation':'记录',
 'treatment':'治疗','therapy':'治疗','management':'管理','intervention':'干预',
 'interventions':'干预','education':'教育','training':'培训','competency':'能力',
 'competencies':'能力','skill':'技能','skills':'技能','evidence':'证据',
 'setting':'环境','settings':'环境','environment':'环境','patient':'患者',
 'provider':'医疗卫生专业人员','providers':'医疗卫生专业人员','team':'团队',
 'medication':'药物','symptom':'症状','symptoms':'症状','sign':'体征','signs':'体征',
 'vital':'生命体征','vital signs':'生命体征','blood':'血液','pressure':'压力',
 'fluid':'液体','fluids':'液体','oxygen':'氧气','temperature':'体温',
 'nutrition':'营养','hydration':'水分摄入','mobility':'活动能力','cognition':'认知',
 'pain':'疼痛','feeling':'感觉','feelings':'感受','mental':'心理的',
 'psychological':'心理的','physical':'身体的','cultural':'文化的',
 'social':'社会的','emotional':'情绪的','developmental':'发育的',
 'age':'年龄','older':'年长的','adult':'成人','adults':'成人','child':'儿童',
 'life':'生命','living':'生活','death':'死亡','loss':'丧失','dignity':'尊严',
 'independence':'独立性','privacy':'隐私','preference':'偏好','preferences':'偏好',
 'belief':'信念','beliefs':'信念','value':'价值观','values':'价值观',
 'infection':'感染','infections':'感染','microorganism':'微生物','microorganisms':'微生物',
 'pathogen':'病原体','pathogens':'病原体','bacteria':'细菌','virus':'病毒',
 'viruses':'病毒','fungi':'真菌','parasites':'寄生虫','spores':'芽孢',
 'contamination':'污染','contaminated':'污染的','sterile':'无菌的','nonsterile':'非无菌的',
 'sterility':'无菌状态','asepsis':'无菌技术','sanitization':'清洁去污','disinfection':'消毒',
 'sterilization':'灭菌','cleaning':'清洁','handwashing':'洗手',
 'gloves':'手套','glove':'手套','gown':'隔离衣','mask':'口罩','respirator':'呼吸防护器',
 'ppe':'个人防护装备','precautions':'预防措施','precaution':'预防措施','isolation':'隔离',
 'dressing':'敷料','dressings':'敷料','gauze':'纱布','bandage':'绷带','tape':'胶带',
 'sutures':'缝线','suture':'缝线','staples':'缝合钉','drain':'引流管','drains':'引流管',
 'catheter':'导管','catheters':'导管','exudate':'渗出液','drainage':'引流液',
 'slough':'腐肉','eschar':'焦痂','granulation':'肉芽','epithelialization':'上皮化',
 'collagen':'胶原蛋白','inflammation':'炎症','hemostasis':'止血','edema':'水肿',
 'erythema':'红斑','induration':'硬结','maceration':'浸渍','tunneling':'窦道',
 'undermining':'潜行','ulcer':'溃疡','ulcers':'溃疡','trauma':'创伤','injury':'损伤',
 'injuries':'损伤','shock':'休克','sepsis':'脓毒症','necrosis':'坏死',
 'debridement':'清创','irrigation':'冲洗','dressing':'敷料','thermoregulation':'体温调节',
 'hydration':'水分摄入','percentage':'百分比','surface':'表面','area':'区域',
 'thickness':'厚度','depth':'深度','size':'大小','location':'部位','color':'颜色',
 'odor':'气味','moisture':'潮湿','friction':'摩擦力','shear':'剪切力','pressure':'压力',
 'immobility':'制动','incontinence':'失禁','diabetes':'糖尿病','smoking':'吸烟',
 'obesity':'肥胖','malnutrition':'营养不良','medication':'药物','steroid':'类固醇',
 'antibiotic':'抗生素','antiseptic':'消毒剂','disinfectant':'消毒剂','saline':'生理盐水',
 'water':'水','soap':'肥皂','alcohol':'酒精','detergent':'清洁剂','solution':'溶液',
 'equipment':'设备','device':'装置','instrument':'器械','supply':'用品','supplies':'用品',
 'container':'容器','tray':'托盘','package':'包装','field':'区域','sharps':'锐器',
 'needle':'针头','syringe':'注射器','waste':'废物','exposure':'暴露','hazard':'隐患',
}
for k, v in EXTRA_WORD.items(): LEX.WORD.setdefault(k, v)

def patch_plain(s):
    # Apply phrase replacements (longest first)
    for k in sorted(PHRASES, key=len, reverse=True):
        pat = re.compile(r'(?i)(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])')
        s = pat.sub(PHRASES[k], s)
    # Translate remaining English words
    def repl(m):
        w = m.group(0)
        wl = w.lower()
        if wl in {k.lower() for k in LEX.KEEP}: return w
        if wl in LEX.WORD: return LEX.WORD[wl]
        if wl in LEX.TERM: return LEX.TERM[wl]
        return w
    s = re.sub(r'(?<![A-Za-z])[A-Za-z]+(?![A-Za-z])', repl, s)
    # Cleanup spacing and punctuation
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r' {2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def patch_html(h):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = eng.PROTECT.sub(stash, h)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01'): out.append(seg)
        elif re.search(r'[A-Za-z]{3,}', seg): out.append(patch_plain(seg))
        else: out.append(seg)
    s = ''.join(out)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    # Localize figure captions / alt / aria labels still in English
    s = eng.localize_caption(s)
    s = eng.localize_attrs(s)
    return s

def main():
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'
        tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            zh = tr['blocks'][b['id']]
            # Only patch blocks that still contain meaningful untranslated English prose
            plain = eng.clean_text(zh)
            if len(re.findall(r'[A-Za-z]{4,}', plain)) >= 3:
                zh2 = patch_html(zh)
                if zh2 != zh:
                    tr['blocks'][b['id']] = zh2
                    b['zh'] = zh2
                    b['text_zh'] = eng.clean_text(zh2)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(eng.clean_text(z) for z in tr['blocks'].values())
        print(f'{slug:58s} residual Latin4 {len(re.findall(r"[A-Za-z]{4,}", plain_all)):4d}')

if __name__ == '__main__':
    main()
