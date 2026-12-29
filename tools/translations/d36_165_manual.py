# -*- coding: utf-8 -*-
"""D36-165 manual overrides & high-frequency nursing phrase/sentence table."""
import re, sys
sys.path.insert(0, 'tools/translations')
import d36_165_engine as eng

# Sentence-level translations for recurring clinical phrases and question stems
SENT = {
 'By the end of this section, you will be able to:': '学完本节后，你将能够：',
 'Describe the different levels of clean and how to achieve each': '描述不同层级的清洁及实现方法',
 'Recall common methods of sterilization and disinfection in the healthcare setting': '回顾医疗卫生环境中常用的灭菌与消毒方法',
 'Demonstrate the different principles of sterile technique': '演示无菌操作技术的各项原则',
 'Identify the different classifications of wounds': '识别不同类型的伤口分类',
 'Recognize the risk factors for pressure injury development': '认识压力性损伤发生的危险因素',
 'Describe the phases of wound healing': '描述伤口愈合的分期',
 'Identify how the nurse can promote patient safety through infection control': '识别护士如何通过感染控制促进患者安全',
 'Recognize important principles when dealing with multidrug-resistant organisms': '认识应对多重耐药菌的重要原则',
 'Explain the importance of proper hand hygiene': '解释规范手卫生的重要性',
 'Discuss the chain of infection and how the chain can be broken.': '讨论感染链以及如何阻断感染链。',
 'How will the treatment of a bacterial infection differ from the treatment of a viral infection?': '细菌感染的治疗与病毒感染的治疗有何不同？',
 'Why is it important for a healthcare worker to know what type of precautions a patient is on before donning PPE?': '为什么医疗卫生工作者在穿戴个人防护装备前必须了解患者采取何种预防措施？',
 'When opening a sterile package, which part of the package is considered nonsterile?': '打开无菌包装时，包装的哪一部分被视为非无菌区？',
 'What precautions should be implemented for a patient on contact precautions?': '对采取接触预防的患者应实施哪些预防措施？',
 'What steps can a nurse take to prevent needlesticks?': '护士可采取哪些步骤预防针刺伤？',
 'Discuss the role nurses play in the prevention of healthcare-associated infections.': '讨论护士在预防医疗卫生相关感染中的作用。',
 'Discuss the principles of sterile technique and how a nurse can maintain sterility.': '讨论无菌操作技术的原则以及护士如何维持无菌状态。',
 'Why are multidrug-resistant organisms a threat to patient safety?': '为什么多重耐药菌会威胁患者安全？',
 'Map out the infection chain, labeling each step. Then, identify three ways that this chain can be broken.': '绘制感染链并标注每个环节，然后指出阻断该链的三种方法。',
 'Create a poster comparing and contrasting medical and surgical asepsis. Share with a peer.': '制作海报比较医疗无菌技术与外科无菌技术的异同，并与同伴分享。',
 'Develop a ten-minute presentation discussing how the nurse can promote patient safety through infection control.': '准备一份十分钟的报告，讨论护士如何通过感染控制促进患者安全。',
 'A wound is defined as an injury that causes a disruption of normal skin or tissue integrity.': '伤口是指导致正常皮肤或组织完整性受损的损伤。',
 'Environmental cleanliness is a foundational concept in nursing.': '环境清洁是护理学的基础概念。',
 'Hand hygiene is regarded as one of the most important elements in the prevention and control of infections.': '手卫生被视为预防和控制感染最重要的措施之一。',
 'The nurse is responsible for consistently providing patient care that adheres to current evidence-based practices and meets professional standards and guidelines.': '护士有责任始终提供符合现行循证实践并达到专业标准与指南要求的患者护理。',
 'Wounds come in all shapes and sizes, from scrapes after a fall to gunshot wounds, ulcers related to pressure or insufficient circulation, and incisions after surgery.': '伤口形态与大小各异，包括跌倒后的擦伤、枪伤、与压力或循环不足相关的溃疡，以及手术后的切口。',
 'Nurses are responsible for assisting patients with personal hygiene while promoting independence and dignity.': '护士有责任协助患者完成个人卫生，同时促进其独立性与尊严。',
 'The skin is the largest organ of the body and serves as the first line of defense against infection.': '皮肤是人体最大的器官，是抵御感染的第一道防线。',
 'Burns are injuries to the skin and underlying tissues caused by heat, chemicals, electricity, or radiation.': '烧伤是由热力、化学品、电流或辐射引起的皮肤及深层组织损伤。',
 'A burn is an injury to the skin or other tissues primarily caused by heat or due to radiation, electricity, friction, or contact with chemicals.': '烧伤是主要由热力，或由辐射、电流、摩擦、化学品接触引起的皮肤或其他组织损伤。',
 'Wound healing is a complex, dynamic process that restores tissue integrity after injury.': '伤口愈合是损伤后恢复组织完整性的复杂动态过程。',
 'Hemostasis occurs immediately after injury to stop bleeding.': '止血在损伤后立即发生，以制止出血。',
 'The purpose of this chapter is to provide the nurse with the knowledge and skills to prevent infection and promote patient safety.': '本章旨在为护士提供预防感染和促进患者安全所需的知识与技能。',
 'Review the competency checklists for this chapter and have a peer or instructor assess your performance of the tasks.': '复习本章的能力核查表，并请同伴或教师评估你的操作表现。',
 'What infection prevention and control precautions should be incorporated into the patient’s care to decrease the risk of spreading infection?': '应将哪些感染预防与控制措施纳入患者护理，以降低感染传播风险？',
 'What education can the student nurse provide to the patient and family?': '实习护士可向患者及家属提供哪些健康教育？',
 'How can being on isolation precautions impact the patient’s mental health?': '采取隔离预防会如何影响患者的心理健康？',
}

MANUAL_SENT = {}
for k, v in SENT.items():
    MANUAL_SENT[eng.norm(k)] = v

# Manual block overrides by (slug, block id)
MANUAL = {}

def translate(text):
    """Translate an English text segment using the sentence table first, then engine."""
    e = eng.norm(text)
    if e in MANUAL_SENT: return MANUAL_SENT[e]
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    out = []
    for p in parts:
        pe = eng.norm(p)
        if pe in MANUAL_SENT: out.append(MANUAL_SENT[pe])
        else: out.append(eng.translate_plain(p))
    return ''.join(out)

def translate_html(en):
    """Translate HTML segment-by-segment using the nursing sentence table first."""
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = eng.PROTECT.sub(stash, en)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01') or not re.search(r'[A-Za-z]{2,}', seg):
            out.append(seg)
        else:
            out.append(translate(seg))
    s = ''.join(out)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    return s

# Manual block overrides for high-visibility composite pages (slug -> {block id: zh HTML})
BLOCK = {
 '6-summary': {
  'para-00035': '<p id="para-00035">通过了解助长感染传播的条件，护士能够实施循证干预措施以打破循环、阻断感染链。护士必须透彻理解如何保护自己、患者及他人免受感染传播，并应用无菌技术与感染控制原则来维持安全的护理环境。</p>',
  'para-00051': '<p id="para-00051">全面的感染预防与控制知识对于护士保护自身和患者免受感染传播至关重要。无菌技术分为医疗无菌技术与外科无菌技术两类。医疗无菌技术常被称为清洁技术，而外科无菌技术用于要求绝对无菌的操作。理解个人防护装备的使用、知晓何时选用何种类型的设备，是感染预防的关键组成部分。通过全面评估并采用适当的策略，护士能够降低感染风险，促进患者安全。</p>',
  'para-00025': '<p id="para-00025">环境因素在感染预防和传播中起重要作用。环境清洁是感染预防的基本原则，因为受污染的设备和表面在传播中扮演重要角色。改进清洁流程、妥善消毒复用器械以及维持整洁的病区环境，有助于减少医疗卫生相关感染的发生。</p>',
  'para-00036': '<p id="para-00036">护士在直接提供护理的同时，对确保患者安全发挥着至关重要的作用。当标准预防不足以保护患者和医疗卫生工作者免受病原体侵害时，护士必须使用基于传播途径的预防，为感染预防提供额外保障。护士应倡导自身、患者及家属，确保机构遵循适当的政策与操作以促进最佳患者结局。全体工作人员必须接受适当培训，了解如何降低暴露风险，包括接触某些物质及锐器安全相关风险。必须强调遵循适当的感染控制措施。</p>',
 },
 '7-summary': {},
 '8-summary': {},
}
