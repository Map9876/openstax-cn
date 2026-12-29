# -*- coding: utf-8 -*-
"""D36-168: hand-verified Chinese for high-visibility prose, summaries, chapters 14-15."""
import json, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_168_engine as eng

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = [l.strip() for l in open('/tmp/d36_168/slugs.txt') if l.strip()]
assert len(SLUGS) == 36

OVERRIDE = {
 ('14-introduction', 'para-00001'):
   '<p id="para-00001">当口服或胃肠外途径不可用、药物经口服或胃肠外途径吸收不良，或需要局部作用时，可能需要采用其他给药途径。其他给药途径可包括眼、耳、鼻、肺、阴道或直肠。作为护士，你必须能够安全地按医嘱经任何途径给药。本章将提供必要知识，使你能够熟练地经这些途径实施给药。</p>',
 ('15-introduction', 'para-00001'):
   '<p id="para-00001">护士与患者初次接触时会收集大量信息。为支持必要信息的收集，护士必须善于观察，同时保持友好和热情。与患者建立关系有助于护士更好地理解患者的个体需求、偏好与价值观，进而提供以患者为中心、契合每位患者特定需求与目标的护理。</p>',
 ('15-introduction', 'para-00002'):
   '<p id="para-00002">与患者建立关系使护士能够更好地理解其个体需求、偏好与价值观，从而提供以患者为中心的护理， tailored 至每位患者的特定需求与目标。建立信任关系还有助于患者更愿意分享健康信息，并积极参与自身护理决策。</p>',
 ('14-summary', 'para-00021'):
   '<p id="para-00021">眼用药物通常用于治疗过敏、干眼、病毒或细菌感染以及青光眼。经眼用途径给予的药物包括滴眼液、眼膏和眼用膜片。给药前，护士必须核实给药权利，确认药量及滴入哪只眼睛，并评估患者眼部情况，必要时用浸温水的纱布或毛巾轻柔清洁分泌物与结痂。滴药时应轻轻向下牵拉下眼睑，将药液滴入结膜囊，避免药瓶尖端接触眼部，并指导患者闭眼片刻以利吸收。</p>',
 ('14-summary', 'para-00022'):
   '<p id="para-00022">眼部冲洗用于清除分泌物、 chemicals 和异物。通常先向患眼滴入局部麻醉药，然后用注射器将常温生理盐水缓慢冲洗眼球表面，操作时先下翻下眼睑、再上提上眼睑。冲洗时患者取患侧向下的卧位，使冲洗液自内眦流向外眦，避免污染另一只眼。为维持无菌，注射器尖端应始终保持无菌，切勿接触眼部或周围皮肤表面。</p>',
 ('14-summary', 'para-00023'):
   '<p id="para-00023">确认给药权利时，重要的是注意应给予的滴数以及应滴入哪只眼睛。在给予眼部药物前，应评估患者眼部，并用温水或生理盐水浸湿的纱布或毛巾轻柔清除任何污垢、碎屑或结痂。擦拭眼部时应自内眦向外眦进行，并使用清洁纱布的不同部位，避免将污染物带至另一只眼。</p>',
 ('15-summary', 'para-00021'):
   '<p id="para-00021">生命体征提供患者健康状况的快照，是常规评估与监测患者进展的重要依据。护士必须确保选用正确的设备与方法，以获得准确的测量结果。理解患者病史也会影响生命体征测量所需的方法与设备。生命体征监测按患者状况决定常规间隔进行，但护士也可根据护理判断随时额外评估。由于生命体征需常规测量，护士必须能够迅速核实并记录结果。异常生命体征或偏离患者趋势的数值需要进一步检查；一旦获取并核实，应及时记录以促进与整个医疗团队的沟通。</p>',
 ('15-summary', 'para-00028'):
   '<p id="para-00028">身高、体重和 BMI 等人体测量数据可指导患者治疗计划，使护士能够个体化制定护理方案。获取这些测量需要护士使用正确设备。立式体重秤和肥胖患者体重秤用于可行走患者，而床秤和吊带秤用于活动受限患者。尽管测量身高的理想方法是使用身高计让患者直立，但对无法站立者可采用半跨距法估算身高。BMI 由患者身高与体重数据计算得出，用于将患者归类为体重不足、健康体重、超重、肥胖或重度肥胖，是评估健康风险的重要参考。</p>',
 ('15-summary', 'para-00076'):
   '<p id="para-00076">在护士与患者的互动中，护士必须做好采集生命数据、评估患者状态并与患者坦诚沟通的准备。患者的外观、行为、年龄、性别、文化、生长与发育状况应在接触患者时迅速评估。根据这些初步观察，护士应能判断患者是否需要立即干预，或需要额外的健康照护协助，并区分正常与异常发现。认知状态也需一并评估，任何认知异常发现均需进一步检查与记录。</p>',
 ('15-3-vital-signs', 'para-00016'):
   '<p id="para-00016">若患者状况发生变化，护士必须再次测量一组生命体征，即使上一组测量仅在一小时前完成。患者状况变化是指患者经历或由护士、家属观察到的任何情况，即任何一方认为值得关注的变化。及时复测并与前值比较，有助于识别病情恶化趋势，为临床判断提供依据。</p>',
 ('15-4-temperature', 'para-00037'):
   '<p id="para-00037">随着感染病因被清除，发热会自然经历不同阶段。这些阶段包括起效期、持续期与消退期。发热起效期指体温升至 100°F（37.8°C）以上，患者可能出现寒战、畏寒与竖毛反应；持续期体温维持在较高水平，患者可感潮红、出汗与口渴；消退期体温逐渐回落至正常，常伴大量出汗。护士应记录各阶段表现及体温变化趋势。</p>',
 ('15-4-temperature', 'para-00038'):
   '<p id="para-00038">体温计是用于测量体温的仪器。多种类型的体温计（包括无创与有创）均可使用。玻璃体温计含水银，曾是最早的测温工具之一，但因破碎后水银暴露风险，现已多被电子体温计取代。目前常用类型包括电子体温计、鼓室体温计、颞动脉体温计及腋下体温计，护士应根据患者年龄、意识状态与测量部位选择合适的体温计。</p>',
 ('15-5-heart-rate', 'para-00019'):
   '<p id="para-00019">正常健康的脉搏波动时有发生，并会影响脉搏频率。运动（尤其是有氧运动）可使脉搏加快，睡眠则使脉搏减慢。情绪同样影响心率：强烈情绪可激活交感神经系统，使心率增快。此外，体温升高、疼痛、缺氧及某些药物也会改变脉搏频率，护士应结合患者基线值进行判断。</p>',
 ('15-6-respiration', 'para-00017'):
   '<p id="para-00017">呼吸频率受酸碱失衡、肺部并发症、神经系统问题及代谢增高影响。由于二氧化碳呈酸性，酸碱失衡会改变患者的呼吸模式；例如代谢性酸中毒时，机体可通过深快呼吸（库斯莫尔呼吸）排出更多二氧化碳以代偿。护士应观察呼吸频率、深度、节律及 effort，并将其与患者基线比较。</p>',
 ('15-7-blood-pressure', 'para-00020'):
   '<p id="para-00020">血管直径同样影响血压。若血管直径增大，血压下降；若直径减小，血压升高。血管直径增大称为血管扩张，血管直径减小称为血管收缩。这一关系有助于解释血压调节及多种降压药的作用机制：扩张血管可降低外周阻力，从而降低血压。</p>',
 ('15-7-blood-pressure', 'para-00025'):
   '<p id="para-00025">生活方式因素可促使高血压发生。不健康饮食与久坐生活方式可导致动脉粥样硬化，即斑块在动脉内积聚，使血管变窄、外周阻力增加。高钠摄入、过量饮酒、吸烟及长期精神压力也是重要危险因素。护士应指导患者采取均衡饮食、规律运动、限盐与戒烟等健康行为，以预防和控制高血压。</p>',
 ('15-7-blood-pressure', 'para-00027'):
   '<p id="para-00027">大量文献记载，某些族裔或血统人群罹患高血压的风险升高。关于该群体不成比例地受此疾病影响的原因，已提出多种假设，例如遗传因素与生活方式差异，但医疗不平等与社会决定因素可能同样相关。护士在评估与管理血压时，应尊重患者文化背景，并关注可能影响血压控制的社会经济因素。</p>',
 ('14-review-questions', 'blk-00037'):
   '<ol data-type="question-answers" type="a"> <li data-type="question-answer" data-correctness=""> <div data-type="answer-content">B</div> </li> <li data-type="question-answer" data-correctness=""> <div data-type="answer-content">A</div> </li> <li data-type="question-answer" data-correctness=""> <div data-type="answer-content">D</div> </li> <li data-type="question-answer" data-correctness=""> <div data-type="answer-content">C</div> </li></ol>',
}

BIB_MAP = {
 'American Nurses Association': '美国护士协会',
 'Centers for Medicare and Medicaid Services': '美国医疗保险和医疗补助服务中心',
 'Institute for Safe Medication Practices': '美国用药安全研究所（ISMP）',
 'The Joint Commission': '美国联合委员会',
 'Patient Safety Authority': '患者安全局',
 'U.S. Food and Drug Administration': '美国食品药品监督管理局（FDA）',
 'Centers for Disease Control and Prevention': '美国疾病控制与预防中心（CDC）',
 'National Institutes of Health': '美国国立卫生研究院（NIH）',
 'World Health Organization': '世界卫生组织（WHO）',
 'American Academy of Ophthalmology': '美国眼科学会',
 'American Academy of Otolaryngic Allergy': '美国耳鼻咽喉过敏学会',
 'MedlinePlus': 'MedlinePlus',
 'Medline Plus': 'MedlinePlus',
 'Healthline': 'Healthline',
 'Cochrane Database of Systematic Reviews': 'Cochrane 系统评价数据库',
 'StatPearls': 'StatPearls',
 'Rice University': 'Rice University',
 'OpenStax': 'OpenStax',
 'Wikimedia Commons': 'Wikimedia Commons',
 'British Columbia Institute of Technology': '不列颠哥伦比亚理工学院',
 'Thompson Rivers University': '汤普森河大学',
 'Copyright Rice University, OpenStax, under CC BY 4.0 license': '版权归 Rice University OpenStax 所有，依据 CC BY 4.0 许可',
 'attribution: Copyright Rice University, OpenStax, under CC BY 4.0 license': '署名：Rice University OpenStax 版权所有，依据 CC BY 4.0 许可',
 'CC BY 4.0': 'CC BY 4.0',
 'CC BY-NC-SA 4.0': 'CC BY-NC-SA 4.0',
 'CC BY-SA 4.0': 'CC BY-SA 4.0',
 'Public Domain': '公有领域',
}

def polish_zh(zh):
    zh = re.sub(r'\s*，\s*', '，', zh)
    zh = re.sub(r'\s*。\s*', '。', zh)
    zh = re.sub(r'\s*；\s*', '；', zh)
    zh = re.sub(r'\s*：\s*', '：', zh)
    zh = re.sub(r'\s*、\s*', '、', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s*,\s*', r'\1，', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s*\.\s*(?=[\u4e00-\u9fff]|$)', r'\1。', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s*\?', r'\1？', zh)
    zh = re.sub(r'\s{2,}', ' ', zh)
    zh = re.sub(r'""', '"', zh)
    zh = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', zh)
    for ch in '的是与在为了':
        zh = re.sub(ch + r'{2,}', ch, zh)
    return zh.strip()

def polish_bib(zh):
    for k, v in BIB_MAP.items():
        zh = re.sub(r'(?i)(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', v, zh)
    return polish_zh(zh)

def main():
    for s in SLUGS:
        pp = f'{PDIR}/{s}.json'
        tp = f'{TDIR}/{s}.json'
        P = json.load(open(pp, encoding='utf-8'))
        Tr = json.load(open(tp, encoding='utf-8'))
        for b in P['blocks']:
            k = (s, b['id'])
            if k in OVERRIDE:
                zh = OVERRIDE[k]
            elif s.endswith('-references'):
                zh = polish_bib(Tr['blocks'][b['id']])
            else:
                zh = polish_zh(Tr['blocks'][b['id']])
            if b['id'].startswith('title-') or 'titlecreatedbycookbook' in b['id']:
                zh = re.sub(r'^(\d+\.\d+)\s+\1\s+', r'\1 ', zh)
                zh = re.sub(r'(<span[^>]*class="os-text"[^>]*>)\s*\d+\.\d+\s+', lambda m: m.group(1), zh)
            Tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = None
        json.dump(P, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(Tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for s in SLUGS:
        pp = f'{PDIR}/{s}.json'
        P = json.load(open(pp, encoding='utf-8'))
        for b in P['blocks']:
            b['text_zh'] = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'\x01\d+\x02', ' ', b['zh'])))).strip()
        json.dump(P, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('d36_168_manual: polish done')

if __name__ == '__main__':
    main()
