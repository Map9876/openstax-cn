# -*- coding: utf-8 -*-
"""D36-049 anatomy-and-physiology ch19-22 translation core."""
import json, re, html as htmllib

BOOK = 'anatomy-and-physiology'

TITLES = {
 '19-4-cardiac-physiology': '19.4 心脏生理学',
 '19-5-development-of-the-heart': '19.5 心脏的发育',
 '19-key-terms': '关键术语', '19-chapter-review': '本章小结',
 '19-interactive-link-questions': '互动链接题', '19-review-questions': '复习题',
 '19-critical-thinking-questions': '批判性思考题',
 '20-introduction': '引言',
 '20-1-structure-and-function-of-blood-vessels': '20.1 血管的结构与功能',
 '20-2-blood-flow-blood-pressure-and-resistance': '20.2 血流、血压与阻力',
 '20-3-capillary-exchange': '20.3 毛细血管物质交换',
 '20-4-homeostatic-regulation-of-the-vascular-system': '20.4 血管系统的稳态调节',
 '20-5-circulatory-pathways': '20.5 循环通路',
 '20-6-development-of-blood-vessels-and-fetal-circulation': '20.6 血管的发育与胎儿循环',
 '20-key-terms': '关键术语', '20-chapter-review': '本章小结',
 '20-interactive-link-questions': '互动链接题', '20-review-questions': '复习题',
 '20-critical-thinking-questions': '批判性思考题',
 '21-introduction': '引言',
 '21-1-anatomy-of-the-lymphatic-and-immune-systems': '21.1 淋巴系统与免疫系统的解剖',
 '21-2-barrier-defenses-and-the-innate-immune-response': '21.2 屏障防御与固有免疫应答',
 '21-3-the-adaptive-immune-response-t-lymphocytes-and-their-functional-types': '21.3 适应性免疫应答：T 淋巴细胞及其功能类型',
 '21-4-the-adaptive-immune-response-b-lymphocytes-and-antibodies': '21.4 适应性免疫应答：B 淋巴细胞与抗体',
 '21-5-the-immune-response-against-pathogens': '21.5 针对病原体的免疫应答',
 '21-6-diseases-associated-with-depressed-or-overactive-immune-responses': '21.6 免疫应答低下或过度相关的疾病',
 '21-7-transplantation-and-cancer-immunology': '21.7 移植与肿瘤免疫学',
 '21-key-terms': '关键术语', '21-chapter-review': '本章小结',
 '21-interactive-link-questions': '互动链接题', '21-review-questions': '复习题',
 '21-critical-thinking-questions': '批判性思考题',
 '22-introduction': '引言',
 '22-1-organs-and-structures-of-the-respiratory-system': '22.1 呼吸系统的器官与结构',
 '22-2-the-lungs': '22.2 肺',
 '22-3-the-process-of-breathing': '22.3 呼吸过程',
}

LABELS = {
 'Chapter Objectives': '本章目标', 'Learning Objectives': '学习目标', 'Interactive Link': '互动链接',
 'Everyday Connection': '生活联系', 'Career Connection': '职业联系',
 'Homeostatic Imbalances': '稳态失衡', 'Aging and the...': '衰老与……',
 'Disorders of the...': '……的失调', 'Disorders of the…': '……的失调',
 'Diseases of the...': '……的疾病',
 'Key Terms': '关键术语', 'Chapter Review': '本章小结', 'Interactive Link Questions': '互动链接题',
 'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思考题', 'Introduction': '引言',
}

HEADINGS = {
 'Resting Cardiac Output': '静息心输出量', 'Cardiac Output': '心输出量',
 'Heart Rates': '心率', 'Correlation Between Heart Rates and Cardiac Output': '心率与心输出量的关系',
 'Exercise and Maximum Cardiac Output': '运动与最大心输出量',
 'Stroke Volume': '每搏输出量', 'Preload': '前负荷', 'Afterload': '后负荷',
 'Contractility': '收缩性', 'Major Factors Influencing Stroke Volume': '影响每搏输出量的主要因素',
 'Summary of Major Factors Influencing Cardiac Output': '影响心输出量主要因素小结',
 'Factors Decreasing Heart Rate': '降低心率的因素',
 'Other Factors Influencing Heart Rate': '影响心率的其他因素',
 'Cardiovascular Centers': '心血管中枢', 'The Cardiovascular Centers in the Brain': '脑内的心血管中枢',
 'Autonomic Innervation of the Heart': '心脏的自主神经支配',
 'Cardiac Reflexes': '心血管反射',
 'Baroreceptor Reflexes': '压力感受器反射', 'Chemoreceptor Reflexes': '化学感受器反射',
 'Input to the Cardiovascular Center': '心血管中枢的传入信息',
 'Effects of Parasympathetic and Sympathetic Stimulation on Normal Sinus Rhythm': '副交感与交感神经兴奋对正常窦性心律的影响',
 'Heart: Abnormal Heart Rates': '心脏：异常心率',
 'Heart: Broken Heart Syndrome': '心脏：心碎综合征',
 'Development of the Human Heart': '人类心脏的发育',
 'Shared Structures': '共同结构', 'Tunica Intima': '内膜', 'Tunica Media': '中膜',
 'Tunica Externa': '外膜', 'Arteries': '动脉', 'Arterioles': '微动脉',
 'Capillaries': '毛细血管', 'Continuous Capillaries': '连续型毛细血管',
 'Fenestrated Capillaries': '有孔毛细血管', 'Sinusoid Capillaries': '窦状毛细血管',
 'Veins': '静脉', 'Venules': '微静脉', 'Capillary Bed': '毛细血管床',
 'Metarterioles and Capillary Beds': '后微动脉与毛细血管床',
 'Comparison of Veins and Venules': '静脉与微静脉的比较',
 'Veins as Blood Reservoirs': '作为血液储存库的静脉',
 'Varicose Veins': '静脉曲张', 'Cardiovascular System: Arteriosclerosis': '心血管系统：动脉硬化',
 'Cardiovascular System: Edema and Varicose Veins': '心血管系统：水肿与静脉曲张',
 'Variables Affecting Blood Flow and Blood Pressure': '影响血流与血压的变量',
 'A Mathematical Approach to Factors Affecting Blood Flow': '影响血流诸因素的数学处理',
 'Vessel Length and Diameter': '血管长度与直径',
 'The Roles of Vessel Diameter and Total Area in Blood Flow and Blood Pressure': '血管直径与总横截面积在血流和血压中的作用',
 'Blood Volume': '血容量', 'Blood Viscosity': '血液黏度',
 'Components of Arterial Blood Pressure': '动脉血压的构成',
 'Systolic and Diastolic Pressures': '收缩压与舒张压', 'Pulse Pressure': '脉压',
 'Mean Arterial Pressure': '平均动脉压', 'Measurement of Blood Pressure': '血压测量',
 'Pulse': '脉搏', 'Pulse Sites': '脉搏触摸部位',
 'Distribution of Blood Flow': '血流分布', 'Systemic Blood Pressure': '体循环血压',
 'Relationships among Vessels in the Systemic Circuit': '体循环各血管间的关系',
 'Capillary Exchange': '毛细血管物质交换', 'Diffusion': '扩散',
 'Bulk Flow': '整体流动', 'Hydrostatic Pressure': '静水压', 'Osmotic Pressure': '渗透压',
 'Interaction of Hydrostatic and Osmotic Pressures': '静水压与渗透压的相互作用',
 'Filtration': '滤过', 'Reabsorption': '重吸收',
 'The Role of Lymphatic Capillaries': '毛细淋巴管的作用',
 'Clinical Considerations in Vascular Homeostasis': '血管稳态的临床考量',
 'Homeostatic Regulation of the Vascular System': '血管系统的稳态调节',
 'Neural Regulation': '神经调节', 'Endocrine Regulation': '内分泌调节',
 'Baroreceptor Reflexes': '压力感受器反射', 'Chemoreceptor Reflexes': '化学感受器反射',
 'Hormones Involved in Renal Control of Blood Pressure': '参与肾脏血压调控的激素',
 'Epinephrine and Norepinephrine': '肾上腺素与去甲肾上腺素',
 'Antidiuretic Hormone': '抗利尿激素', 'Atrial Natriuretic Hormone': '心房钠尿肽',
 'Erythropoietin': '促红细胞生成素', 'Thyroid Hormones': '甲状腺激素',
 'Renin-Angiotensin-Aldosterone Mechanism': '肾素-血管紧张素-醛固酮机制',
 'Calcium': '钙', 'Caffeine and Nicotine': '咖啡因与尼古丁',
 'Effect of Exercise on Vascular Homeostasis': '运动对血管稳态的影响',
 'Homeostatic Responses to Loss of Blood Volume': '血容量丢失时的稳态反应',
 'Hemorrhage': '出血', 'Circulatory Shock': '循环性休克',
 'Summary of Factors Maintaining Vascular Homeostasis': '维持血管稳态诸因素小结',
 'Summary of Mechanisms Regulating Arteriole Smooth Muscle and Veins': '调节微动脉平滑肌与静脉的机制小结',
 'Interaction of the Circulatory System with Other Body Systems': '循环系统与其他身体系统的相互作用',
 'Vascular Surgeons and Technicians': '血管外科医师与技师',
 'Pulmonary Circulation': '肺循环', 'Systemic Circulation': '体循环',
 'Systemic Arteries': '体循环动脉', 'Overview of Systemic Arteries': '体循环动脉概述',
 'The Aorta': '主动脉', 'Aorta': '主动脉', 'Aortic Arch Branches': '主动脉弓的分支',
 'Arteries Supplying the Head and Neck': '头颈部动脉',
 'Arteries Serving the Brain': '脑部供血动脉',
 'Arteries of the Thoracic and Abdominal Regions': '胸腹部动脉',
 'Thoracic Aorta and Major Branches': '胸主动脉及其主要分支',
 'Abdominal Aorta and Major Branches': '腹主动脉及其主要分支',
 'Major Branches of the Aorta': '主动脉主要分支',
 'Major Branches of the Iliac Arteries': '髂动脉主要分支',
 'Arteries Serving the Upper Limbs': '上肢供血动脉',
 'Major Arteries Serving the Thorax and Upper Limb': '胸部与上肢主要动脉',
 'Major Arteries of the Upper Limb': '上肢主要动脉',
 'Arteries Serving the Lower Limbs': '下肢供血动脉',
 'Major Arteries Serving the Lower Limb': '下肢主要动脉',
 'Systemic Arteries of the Lower Limb': '下肢体循环动脉',
 'Overview of Systemic Veins': '体循环静脉概述',
 'Veins of the Head and Neck': '头颈部静脉', 'Venous Drainage of the Brain': '脑的静脉引流',
 'Veins Draining the Upper Limbs': '上肢引流静脉',
 'Veins of the Upper Limb': '上肢静脉', 'Veins Flowing into the Superior Vena Cava': '汇入上腔静脉的静脉',
 'The Superior Vena Cava': '上腔静脉', 'The Inferior Vena Cava': '下腔静脉',
 'Veins of the Thoracic and Abdominal Regions': '胸腹部静脉',
 'Veins Draining the Lower Limbs': '下肢引流静脉',
 'Venous Flow into Inferior Vena Cava': '汇入下腔静脉的静脉血流',
 'Major Systemic Veins of the Body': '全身主要体循环静脉',
 'Hepatic Portal System': '肝门静脉系', 'Coronary Circulation': '冠脉循环',
 'Fetal Shunts': '胎儿分流', 'Development of Blood Vessels': '血管的发育',
 'Functions of the Lymphatic System': '淋巴系统的功能',
 'The Organization of Immune Function': '免疫功能的组织',
 'Structure of the Lymphatic System': '淋巴系统的结构',
 'Lymphatic Capillaries': '毛细淋巴管', 'Larger Lymphatic Vessels, Trunks, and Ducts': '较大淋巴管、淋巴干与淋巴导管',
 'Lymph Nodes': '淋巴结', 'Spleen': '脾', 'Thymus': '胸腺',
 'Bone Marrow': '骨髓', 'Tonsils': '扁桃体',
 'Lymphoid Nodules': '淋巴小结', 'Mucosa-associated Lymphoid Tissue (MALT) Nodule': '黏膜相关淋巴组织（MALT）小结',
 'Primary Lymphoid Organs and Lymphocyte Development': '中枢淋巴器官与淋巴细胞发育',
 'Secondary Lymphoid Organs and their Roles in Active Immune Responses': '外周淋巴器官及其在主动免疫应答中的作用',
 'Lymphocytes: B Cells, T Cells, Plasma Cells, and Natural Killer Cells': '淋巴细胞：B 细胞、T 细胞、浆细胞与自然杀伤细胞',
 'B Cells': 'B 细胞', 'T Cells': 'T 细胞', 'Plasma Cells': '浆细胞',
 'Natural Killer Cells': '自然杀伤细胞',
 'Phagocytes: Macrophages and Neutrophils': '吞噬细胞：巨噬细胞与中性粒细胞',
 'Professional Antigen-presenting Cells': '专职抗原提呈细胞',
 'Cells of the Innate Immune Response': '固有免疫应答的细胞',
 'Barrier Defenses': '屏障防御', 'Inflammatory Response': '炎症反应',
 'Soluble Mediators of the Innate Immune Response': '固有免疫应答的可溶性介质',
 'Early induced Proteins': '早期诱导蛋白', 'Complement System': '补体系统',
 'Cytokines and Chemokines': '细胞因子与趋化因子',
 'Recognition of Pathogens': '病原体识别', 'Phagocytosis': '吞噬作用',
 'Antigens': '抗原', 'Antibody Structure': '抗体结构',
 'Four-chain Models of Antibody Structures': '抗体结构的四链模型',
 'Antibody and IgG2 Structures': '抗体与 IgG2 结构',
 'Five Classes of Antibodies and their Functions': '抗体的五类及其功能',
 'Antigen Processing and Presentation': '抗原加工与提呈',
 'Antigen Presentation': '抗原提呈', 'Pathogen Presentation': '病原体提呈',
 'T Cell Development and Differentiation': 'T 细胞发育与分化',
 'T Cell Types and their Functions': 'T 细胞的类型及其功能',
 'T Cell-Mediated Immune Responses': 'T 细胞介导的免疫应答',
 'Mechanisms of T Cell-mediated Immune Responses': 'T 细胞介导免疫应答的机制',
 'Helper T Cells and their Cytokines': '辅助性 T 细胞及其细胞因子',
 'Cytotoxic T cells': '细胞毒性 T 细胞', 'Regulatory T Cells': '调节性 T 细胞',
 'Clonal Selection and Expansion': '克隆选择与扩增',
 'Clonal Selection and Expansion of T Lymphocytes': 'T 淋巴细胞的克隆选择与扩增',
 'B Cell Differentiation and Activation': 'B 细胞的分化与活化',
 'Clonal Selection of B Cells': 'B 细胞的克隆选择',
 'Primary versus Secondary B Cell Responses': '初次与再次 B 细胞应答',
 'Primary and Secondary Antibody Responses': '初次与再次抗体应答',
 'Active versus Passive Immunity': '主动免疫与被动免疫',
 'The Benefits of the Adaptive Immune Response': '适应性免疫应答的意义',
 'Defenses against Viruses': '抗病毒防御', 'Defenses against Bacteria and Fungi': '抗细菌与真菌防御',
 'Defenses against Parasites': '抗寄生虫防御',
 'Evasion of the Immune System by Pathogens': '病原体对免疫系统的逃逸',
 'The Immune Response against Pathogens': '针对病原体的免疫应答',
 'Hypersensitivities': '超敏反应',
 'Immediate (Type I) Hypersensitivity': '速发型（I 型）超敏反应',
 'Type II and Type III Hypersensitivities': 'II 型与 III 型超敏反应',
 'Delayed (Type IV) Hypersensitivity': '迟发型（IV 型）超敏反应',
 'Autoimmune Responses': '自身免疫应答',
 'Immunodeficiencies': '免疫缺陷', 'Inherited Immunodeficiencies': '遗传性免疫缺陷',
 'Human Immunodeficiency Virus/AIDS': '人类免疫缺陷病毒／艾滋病',
 'HIV Disease Progression': 'HIV 病程进展', 'The Worldwide AIDS Epidemic': '全球艾滋病流行',
 'How Stress Affects the Immune Response: The Connections between the Immune, Nervous, and Endocrine Systems of the Body': '应激如何影响免疫应答：免疫、神经与内分泌系统的联系',
 'Tissue Transplantation': '组织移植', 'Immune Responses Against Cancer': '抗肿瘤免疫应答',
 'Self Recognition': '自身识别', 'Primary Disease and Immunological Memory': '初次患病与免疫记忆',
 'The Cellular Basis of Immunological Memory': '免疫记忆的细胞基础',
 'Major Respiratory Structures': '主要呼吸结构', 'Upper Airway': '上气道',
 'The Nose and its Adjacent Structures': '鼻及其邻近结构', 'Nose': '鼻',
 'Divisions of the Pharynx': '咽的分部', 'Pharynx': '咽', 'Larynx': '喉',
 'Trachea': '气管', 'Bronchial Tree': '支气管树',
 'Conducting Zone': '导气部', 'Respiratory Zone': '呼吸部',
 'Alveoli': '肺泡', 'Gross Anatomy of the Lungs': '肺的大体解剖',
 'Pleura of the Lungs': '胸膜', 'Blood Supply and Nervous Innervation of the Lungs': '肺的血供与神经支配',
 'The Lungs': '肺', 'Pulmonary Ventilation': '肺通气',
 'Pressure Relationships': '压力关系',
 'Intrapulmonary and Intrapleural Pressure Relationships': '肺内压与胸膜腔内压的关系',
 'Mechanisms of Breathing': '呼吸机制', 'Inspiration and Expiration': '吸气与呼气',
 'Physical Factors Affecting Ventilation': '影响通气的物理因素',
 'Pulmonary Function Testing': '肺功能检查', 'Respiratory Volumes and Capacities': '肺容积与肺容量',
 'Nervous Innervation': '神经支配', 'Ventilation Control Centers': '呼吸中枢',
 'Respiratory Centers of the Brain': '脑内呼吸中枢',
 'Factors That Affect the Rate and Depth of Respiration': '影响呼吸频率与深度的因素',
 'The Effects of Second-Hand Tobacco Smoke': '二手烟的影响',
 'Normal and Bronchial Asthma Tissues': '正常组织与支气管哮喘组织',
 'Respiratory System: Sleep Apnea': '呼吸系统：睡眠呼吸暂停',
}
HEADINGS.update(LABELS)

FIG_TITLES = {
 'Major Factors Influencing Cardiac Output': '影响心输出量的主要因素',
 'Autonomic Innervation of the Heart': '心脏的自主神经支配',
 'Effects of Parasympathetic and Sympathetic Stimulation on Normal Sinus Rhythm': '副交感与交感神经兴奋对正常窦性心律的影响',
 'Major Factors Influencing Stroke Volume': '影响每搏输出量的主要因素',
 'Summary of Major Factors Influencing Cardiac Output': '影响心输出量主要因素小结',
 'Development of the Human Heart': '人类心脏的发育',
 'Blood Vessels': '血管', 'Cardiovascular Circulation': '心血管循环',
 'Structure of Blood Vessels': '血管的结构', 'Types of Arteries and Arterioles': '动脉与微动脉的类型',
 'Types of Capillaries': '毛细血管的类型', 'Capillary Bed': '毛细血管床',
 'Comparison of Veins and Venules': '静脉与微静脉的比较', 'Varicose Veins': '静脉曲张',
 'Distribution of Blood Flow': '血流分布', 'Systemic Blood Pressure': '体循环血压',
 'Pulse Sites': '脉搏触摸部位', 'Blood Pressure Measurement': '血压测量',
 'Relationships among Vessels in the Systemic Circuit': '体循环各血管间的关系',
 'Atherosclerosis': '动脉粥样硬化', 'Skeletal Muscle Pump': '骨骼肌泵',
 'Capillary Exchange': '毛细血管物质交换',
 'Summary of Factors Maintaining Vascular Homeostasis': '维持血管稳态诸因素小结',
 'Baroreceptor Reflexes for Maintaining Vascular Homeostasis': '维持血管稳态的压力感受器反射',
 'Hormones Involved in Renal Control of Blood Pressure': '参与肾脏血压调控的激素',
 'Summary of Mechanisms Regulating Arteriole Smooth Muscle and Veins': '调节微动脉平滑肌与静脉的机制小结',
 'Homeostatic Responses to Loss of Blood Volume': '血容量丢失时的稳态反应',
 'Interaction of the Circulatory System with Other Body Systems': '循环系统与其他身体系统的相互作用',
 'Pulmonary Circuit': '肺循环', 'Systemic Arteries': '体循环动脉', 'Aorta': '主动脉',
 'Arteries Supplying the Head and Neck': '头颈部动脉', 'Arteries Serving the Brain': '脑部供血动脉',
 'Arteries of the Thoracic and Abdominal Regions': '胸腹部动脉',
 'Major Branches of the Aorta': '主动脉主要分支',
 'Major Branches of the Iliac Arteries': '髂动脉主要分支',
 'Major Arteries Serving the Thorax and Upper Limb': '胸部与上肢主要动脉',
 'Major Arteries of the Upper Limb': '上肢主要动脉',
 'Major Arteries Serving the Lower Limb': '下肢主要动脉',
 'Systemic Arteries of the Lower Limb': '下肢体循环动脉',
 'Major Systemic Veins of the Body': '全身主要体循环静脉',
 'Veins Flowing into the Superior Vena Cava': '汇入上腔静脉的静脉',
 'Veins of the Head and Neck': '头颈部静脉',
 'Veins of the Thoracic and Abdominal Regions': '胸腹部静脉',
 'Veins of the Upper Limb': '上肢静脉',
 'Venous Flow into Inferior Vena Cava': '汇入下腔静脉的静脉血流',
 'Major Veins Serving the Lower Limbs': '下肢主要静脉',
 'Major Veins of the Lower Limb': '下肢主要静脉',
 'Hepatic Portal System': '肝门静脉系', 'Fetal Shunts': '胎儿分流',
 'Erythroblastosis Fetalis': '胎儿红细胞增多症',
 'Anatomy of the Lymphatic System': '淋巴系统解剖',
 'Lymphatic Capillaries': '毛细淋巴管',
 'Major Trunks and Ducts of the Lymphatic System': '淋巴系统主要淋巴干与导管',
 'Structure and Histology of a Lymph Node': '淋巴结的结构与组织学',
 'Spleen': '脾', 'Thymus': '胸腺',
 'Location, Structure, and Histology of the Thymus': '胸腺的位置、结构与组织学',
 'Bone Marrow': '骨髓', 'Hematopoietic System of the Bone Marrow': '骨髓的造血系统',
 'Locations and Histology of the Tonsils': '扁桃体的位置与组织学',
 'Mucosa-associated Lymphoid Tissue (MALT) Nodule': '黏膜相关淋巴组织（MALT）小结',
 'Major Respiratory Structures': '主要呼吸结构', 'Upper Airway': '上气道',
 'Nose': '鼻', 'Divisions of the Pharynx': '咽的分部', 'Larynx': '喉',
 'Vocal Cords': '声带', 'Trachea': '气管',
 'Pseudostratified Ciliated Columnar Epithelium': '假复层纤毛柱状上皮',
 'Parietal and Visceral Pleurae of the Lungs': '肺的壁胸膜与脏胸膜',
 'Gross Anatomy of the Lungs': '肺的大体解剖',
 'Structures of the Respiratory Zone': '呼吸部的结构',
 'Respiratory Zone': '呼吸部', 'Boyle\'s Law': '玻意耳定律',
 'Inspiration and Expiration': '吸气与呼气',
 'Intrapulmonary and Intrapleural Pressure Relationships': '肺内压与胸膜腔内压的关系',
 'Pulmonary Function Testing': '肺功能检查',
 'Respiratory Volumes and Capacities': '肺容积与肺容量',
 'Respiratory Centers of the Brain': '脑内呼吸中枢',
 'Mountain Climbers': '登山者', 'Normal and Bronchial Asthma Tissues': '正常组织与支气管哮喘组织',
 'Alpha-beta T Cell Receptor': 'αβ T 细胞受体',
 'Antibody and IgG2 Structures': '抗体与 IgG2 结构',
 'Antigen Processing and Presentation': '抗原加工与提呈',
 'Antigenic Determinants': '抗原决定簇',
 'Clonal Selection and Expansion of T Lymphocytes': 'T 淋巴细胞的克隆选择与扩增',
 'Clonal Selection of B Cells': 'B 细胞的克隆选择',
 'Complement Cascade and Function': '补体级联及其功能',
 'Cooperation between Innate and Adaptive Immune Responses': '固有免疫与适应性免疫应答的协作',
 'Differentiation of T Cells within the Thymus': '胸腺内 T 细胞的分化',
 'Five Classes of Antibodies': '抗体的五类',
 'HIV Disease Progression': 'HIV 病程进展',
 'IgA Immunity': 'IgA 免疫',
 'Immune Hypersensitivity': '免疫超敏反应',
 'Autoimmune Disorders: Rheumatoid Arthritis and Lupus': '自身免疫性疾病：类风湿关节炎与狼疮',
 'Karposi’s Sarcoma Lesions': '卡波西肉瘤病灶',
 'Pathogen Presentation': '病原体提呈',
 'Primary and Secondary Antibody Responses': '初次与再次抗体应答',
 'T and B Cell Binding': 'T 细胞与 B 细胞结合',
 'The Worldwide AIDS Epidemic': '全球艾滋病流行',
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to the animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
]

def cite_aria(z):
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def text_node(h, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + zh + m.group(3), h, count=1)

def html_para(bid, zh):
    return '<p id="' + bid + '">' + cite_aria(zh) + '</p>'

def html_ul(bid, items):
    return '<ul id="' + bid + '">\n' + ''.join('<li>' + cite_aria(x) + '</li>' for x in items) + '</ul>'

def fig_localize(en, title_zh=None, caption_zh=None, alt_zh=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    if title_zh:
        z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + title_zh + m.group(3), z, count=1)
    if caption_zh is not None:
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
                   lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    if alt_zh:
        for key in ('data-alt', 'alt', 'aria-label'):
            z = re.sub(r'\b' + key + r'="([^"]*)"',
                       lambda m: key + '="' + alt_zh.replace('"', '&quot;') + '"', z)
    return cite_aria(z)

from d36_049_terms import TERM_ZH, LINK_ZH

def inline_tokens(en):
    pat = re.compile(r'<(a|em|strong|span)\b([^>]*)>([\s\S]*?)</\1>')
    out = []
    for m in pat.finditer(en):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag == 'span' and any(k in attrs for k in ('os-number','os-divider','os-title-label','os-caption','os-text',
                                                      'os-reference-link-separator','os-subtitle-label')):
            continue
        out.append((tag, attrs, re.sub(r'<[^>]+>', '', inner), m.start(), m.end()))
    return out

def zh_inline(s):
    s = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', s)
    s = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', s)
    return LINK_ZH.get(s, TERM_ZH.get(s, s))

def render_token(tok):
    tag, attrs, inner, _, _ = tok
    if tag == 'a':
        return '<a' + attrs + '>' + zh_inline(inner) + '</a>'
    if tag == 'em':
        return '<em data-effect="italics">' + zh_inline(inner) + '</em>'
    if tag == 'strong':
        return '<strong>' + zh_inline(inner) + '</strong>'
    return '<' + tag + attrs + '>' + zh_inline(inner) + '</' + tag + '>'

def inline_fill(en, zh):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120], [t[2] for t in toks])
    out = [segs[0]]
    for i, t in enumerate(toks):
        inner = t[2]
        out.append('' if inner == 's' or not inner.strip() else render_token(t))
        out.append(segs[2 * i + 2])
    return cite_aria(''.join(out))

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def setup(d, slug, title_zh=None):
    title_zh = title_zh or TITLES[slug]
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = text_node(h, title_zh)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + (title_zh.split(' ', 1)[-1] if ' ' in title_zh else title_zh) + x.group(3), h)
            b['zh'] = cite_aria(b['zh'])
        elif b['tag'] in ('h2','h3','h4'):
            txt = clean(h)
            if txt in HEADINGS:
                b['zh'] = text_node(h, HEADINGS[txt])
            else:
                lab = re.search(r'<span class="os-(?:title-label|subtitle-label)">([\s\S]*?)</span>', h)
                if lab and lab.group(1) in LABELS:
                    b['zh'] = h.replace(lab.group(0), lab.group(0).replace(lab.group(1), LABELS[lab.group(1)]))
            if b['zh']: b['zh'] = cite_aria(b['zh'])
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif b['tag'] == 'p' and clean(h) == 'After studying this chapter, you will be able to:':
            b['zh'] = html_para(i, '学完本章后，你将能够：')
    return d

def put(d, bid, zh):
    B = {b['id']: b for b in d['blocks']}
    assert bid in B, (bid, 'missing')
    B[bid]['zh'] = zh if B[bid]['tag'] == 'table' else cite_aria(zh)

def finish(d, slug):
    tr = {'title_zh': TITLES[slug], 'blocks': {}}
    for b in d['blocks']:
        if not b['zh']:
            raise ValueError(f'{slug}/{b["id"]} missing zh')
        tr['blocks'][b['id']] = b['zh']
        b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = TITLES[slug]
    d['status'] = 'translated'
    json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'✓ {slug}: {len(d["blocks"])} blocks')
