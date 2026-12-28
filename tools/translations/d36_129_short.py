# -*- coding: utf-8 -*-
"""D36-129 短页面与客观题精译：答案键、章节摘要、关键术语、评价题、章标题、尾注。"""
import html as H, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, SLUGS, BOOK

TITLES = {
 '8-summary': '本章小结', '8-assessment-questions': '评价题', '8-endnotes': '尾注',
 '9-introduction': '导论', '9-1-entrepreneurship-and-start-up-culture': '9.1 创业与初创文化',
 '9-2-the-influence-of-advertising': '9.2 广告的影响', '9-3-the-insurance-industry': '9.3 保险业',
 '9-4-ethical-issues-in-the-provision-of-health-care': '9.4 医疗服务提供中的伦理议题',
 '9-key-terms': '关键术语', '9-summary': '本章小结', '9-assessment-questions': '评价题', '9-endnotes': '尾注',
 '10-introduction': '导论', '10-1-more-telecommuting-or-less': '10.1 远程办公多一点还是少一点？',
 '10-2-workplace-campuses': '10.2 工作场所园区', '10-3-alternatives-to-traditional-patterns-of-work': '10.3 传统工作模式的替代方案',
 '10-4-robotics-artificial-intelligence-and-the-workplace-of-the-future': '10.4 机器人、人工智能与未来工作场所',
 '10-key-terms': '关键术语', '10-summary': '本章小结', '10-assessment-questions': '评价题', '10-endnotes': '尾注',
 '11-introduction': '导论', '11-1-business-ethics-in-an-evolving-environment': '11.1 不断演变环境中的商业伦理',
 '11-2-committing-to-an-ethical-view': '11.2 恪守伦理观', '11-3-becoming-an-ethical-professional': '11.3 成为合乎伦理的职业人',
 '11-4-making-a-difference-in-the-business-world': '11.4 在商业世界中有所作为', '11-endnotes': '尾注',
 'a-the-lives-of-ethical-philosophers': '附录 A | 伦理哲学家的生平',
 'b-profiles-in-business-ethics-contemporary-thought-leaders': '附录 B | 商业伦理人物：当代思想领袖',
 'c-a-succinct-theory-of-business-ethics': '附录 C | 商业伦理简明理论',
 'answer-key': '答案键', 'chapter-1': '第 1 章', 'chapter-2': '第 2 章', 'chapter-3': '第 3 章',
 'chapter-4': '第 4 章', 'chapter-5': '第 5 章',
}

TITLE_HEAD = {
 'Summary': '本章小结', 'Assessment Questions': '评价题', 'Endnotes': '尾注',
 'Introduction': '导论', 'Key Terms': '关键术语', 'Chapter Outline': '本章大纲',
 'Chapter 1': '第 1 章', 'Chapter 2': '第 2 章', 'Chapter 3': '第 3 章', 'Chapter 4': '第 4 章', 'Chapter 5': '第 5 章',
 'A | The Lives of Ethical Philosophers': '附录 A | 伦理哲学家的生平',
 'B | Profiles in Business Ethics: Contemporary Thought Leaders': '附录 B | 商业伦理人物：当代思想领袖',
 'C | A Succinct Theory of Business Ethics': '附录 C | 商业伦理简明理论',
 'Answer Key': '答案键', 'Learning Objectives': '学习目标',
 'Link to Learning': '拓展学习', 'Cases from the Real World': '真实世界案例',
 'Critical Thinking': '批判性思考',
}

PARAS = {
 'A diverse workforce yields many positive outcomes for a company.':
  '多元化的员工队伍会给公司带来许多积极成果。接触深厚的人才库、良好的客户体验和出色的业绩，都是有据可查的优势。多元化也可能带来一些初期挑战，部分员工或许不愿看到其好处，但尽心尽责的管理者能够有效应对这些障碍，通过包容使多元化取得成功。',
 'To accommodate religious beliefs, the absence of formal religious faith, or disabilities, businesses should make every reasonable accommodation they can':
  '为照顾宗教信仰、无正式宗教信仰或残障状况，企业应尽一切合理便利，使员工能够为公司作出贡献。这可能包括调整工作时间、提供无障碍设施或允许宗教着装与习俗，只要这些安排不会给企业造成过度困难。',
 'Although about half the states prohibit sexual orientation discrimination in private and public workplaces':
  '尽管约半数州禁止在私营和公共工作场所歧视性取向，少数州仅在公共工作场所禁止，但联邦法律并未作出全面禁止。成功的企业不仅会遵守法律，还会主动营造包容的环境，平等对待所有员工，无论其性取向或性别认同如何。',
 'Income inequality has grown sharply while the U.S. middle class':
  '收入不平等急剧加剧，而美国中产阶级虽对经济增长至关重要，却持续萎缩。目前联邦最低工资为每小时 7.25 美元，许多州只是照搬这一标准。将工人聘为独立承包商可节省福利成本，但由此引发的问题促使人们重新审视公平工资与就业保障。',
 'Mainstream businesses from pharmaceutical and medical companies to grocers and restaurants':
  '从制药与医疗公司到杂货店和餐馆，主流企业都必须正视公众日益增强的非人动物伦理待遇意识。这一不断演变的社会关切，正影响化妆品检测、食品供应与医学研究等领域的商业决策。',
 'The atmosphere surrounding entrepreneurs and their start-ups can provide a dizzying rush.':
  '围绕创业者及其初创企业的氛围令人目眩神迷。打造新事物的机会、迅速成功的前景以及掌控自身命运的自主性，都极具吸引力。然而，这种兴奋背后往往伴随着高风险、巨大压力，以及随着企业成长而出现的伦理挑战。',
 'The Internet and social media present new canvasses for marketing':
  '互联网与社交媒体为营销提供了崭新的画布，既蕴含强大力量，也带来被滥用的风险。定向广告、海量数据收集以及潜意识诉求，使企业在追求商业效果的同时，必须认真考量消费者自主权、隐私与诚实披露的伦理边界。',
 'Business owners and individuals are willing to pay insurance premiums':
  '企业主与个人愿意缴纳保险费，希望自己永远无需提出理赔，但保险业的存续正建立在风险共担之上。核保、理赔与定价中的公平问题，例如「划红线」做法，以及洪水、医疗等险种的可及性，都提出了重要的伦理议题。',
 'The United States, unlike countries in Europe, has little tradition of merging the efforts of the state':
  '与欧洲国家不同，美国几乎没有将国家、雇主与私人保险力量结合起来提供全民医疗的传统。美国的医疗体系以多方支付为特征，而《平价医疗法案》等改革试图扩大覆盖范围，围绕单一支付者或全民医疗的伦理争论仍在继续。',
 'Remote workers save themselves the time and cost of a commute':
  '远程工作者省去了通勤的时间与费用，也更能平衡工作与生活。然而，这种安排也带来监督、团队协作、职业晋升与孤立感方面的挑战，管理者需要在效率与公平之间取得平衡。',
 'Traditional office buildings with separate workspaces for each worker are giving way to multifunctional':
  '为每位员工设置独立工位的传统办公楼，正让位于多功能、协作式的办公园区。这类空间旨在促进交流与创新，但也可能模糊工作与休息的界限，并引发关于隐私、归属感与包容性的疑问。',
 'When undertaken with equity and fairness, job sharing and flextime can create flexibility for workers':
  '只要秉持公平与公正，岗位共享与弹性工时就能为员工创造灵活性，同时保持业务连续性。但若实施方式不当，也可能造成负担转移、晋升机会不均或考核标准模糊。',
 'Given flexible hours and job-sharing arrangements, the traditional employment-based U.S. economy appears':
  '在弹性工时与岗位共享等安排下，以传统雇佣关系为基础的美国经济似乎正转向更加多元的用工形态。零工经济与共享经济带来自主与机会，也引发收入不稳定、福利缺失与劳动者保护不足等伦理关切。',
 'Initially, robots and AI inspire both intrigue and fear in most of us.':
  '起初，机器人与人工智能让大多数人既好奇又畏惧。对失业的担忧真实存在，但这些技术同样能够提高生产效率、承担危险任务并创造新岗位。关键在于管理者如何以负责任的方式规划转型、再培训与利益分配。',
 'Even though they are business decisions, the choices we make at work can be personal in that they be':
  '尽管这些属于商业决策，我们在工作中作出的选择却带有个人色彩，因为它们反映了我们的价值观，并影响身边人的生活质量。',
 'Facing the right direction may be difficult at first, but with each decision toward wholeness, the p':
  '起初要找准方向并不容易，但每作出一次趋于完整的决定，道路便会更清晰一分。职业伦理并非抽象信条，而是通过日复一日的判断、沟通与承担逐步养成。',
 'Business ethics should be grounded in deontology more than in utilitarianism':
  '商业伦理应当更多以义务论而非功利主义为基础。也就是说，目的不能为手段开脱；某些行为本身即属不当，无论其带来多大的总体收益。',
 'The honor or shame that accrues to business as a profession is directly attributable to the ethical':
  '商业作为一项职业所获得的光荣或蒙受的耻辱，直接归因于从业者的伦理行为。',
 'To pit ethics against profits and insist that a business leader must choose between the two is a fal':
  '把伦理与利润对立起来，断言企业领导者必须在二者之间二选一，是一种错误的二分法。合乎伦理的经营可以建立长期信任与可持续的业绩。',
 'Similarly, it diminishes ethics to insist that it is useful only for keeping business leaders out of':
  '同样，若宣称伦理只是让企业领导者免于牢狱之灾的工具，也是贬低了伦理的价值。',
 'When it comes to hiring for and promoting within the workplace, merit and commitment should be assig':
  '在招聘与晋升中，功绩与投入应当成为主要依据，同时兼顾公平机会与对多元背景的尊重。',
 'The Nature of the Ethical Business Leader': '合乎伦理的商业领导者的特质',
 'An ethical business leader appreciates the existence of multiple stakeholders and accepts responsi':
  '合乎伦理的商业领导者认识到多方利益相关者的存在，并愿意承担对员工、客户、投资者、社区与环境的责任。',
 'Ethical entrepreneurs are good stewards of the social and physical environments where they do busine':
  '合乎伦理的创业者是所处社会与自然环境的好管家，在追求利润的同时尽可能减少负面影响。',
 'In addition, the ethical executive engages in both private and corporate philanthropy. Thus, he or s':
  '此外，合乎伦理的高管也会参与个人与企业慈善，以此回馈支持其事业的社会。',
 'Corporate professionals earn respect through the manner in which they lead and conduct business. The':
  '企业职业人通过领导与经营的方式赢得尊重，而非仅凭头衔或财富。',
 'In truth, leaders who are in business only for the salary and attending perquisites have found the w':
  '事实上，那些仅为薪水与附加待遇而从商的领导者，选错了行当。',
 'And while successful executives are compensated more than their subordinates, it should not to be ma':
  '成功高管的报酬虽高于下属，但不应被当作凌驾他人或脱离团队的正当理由。',
 'Additionally, an MBA is not a license for arrogance on the part of its holder. Ethical leaders are j':
  '此外，工商管理硕士学位并非傲慢的通行证。合乎伦理的领导者公正待人，愿意倾听不同意见。',
 'An accomplished executive is not insulated from his or her employees and should not be a “sir” or “m':
  '有成就的高管不应与员工隔绝，也不应被当作「长官」或「大人」来称呼。',
 'In this same way, ethical leaders are welcomed and admired instead of feared and resented. Respect f':
  '同样，合乎伦理的领导者受到欢迎与敬重，而非畏惧与怨恨；尊重来自品格与行动，而非职权。',
 'Worthy managers sustain the dignity and self-respect of all who surround them. This at once acknowle':
  '称职的管理者维护身边所有人的尊严与自尊，既承认每个人的价值，也营造彼此信任的氛围。',
 'Similarly, the best business leaders take pride in the accomplishments of the business and its emplo':
  '同样，最优秀的商业领导者为企业与员工的成就感到自豪，并乐于让功劳归于团队。',
 'In short, ethical business executives become the enablers of professional success among their collea':
  '简言之，合乎伦理的企业高管会成为同事与员工职业成功的助推者。',
 'A goal of a more egalitarian workplace—one in which managers and employees respect one another—is a':
  '建设更平等的工作场所——管理者与员工彼此尊重——是值得追求的目标，也是可持续业绩的基础。',
}

# 英文题干索引（保留与页面一致）
QA_EN = {
 '8-assessment-questions': [
  ('Diversity and inclusion at all levels of a private-sector company is ________.',
   ['联邦法律强制要求', '许多公司倾向采用的做法', '三十个州的法律要求', '违背公司对股东的受托责任']),
  ('Google ________.',
   ['拥有美国主要公司中最多元化的员工队伍', '在招聘中实行严格的配额制度', '与其他科技公司相似，而多数科技公司在多元化方面落后', '晋升女性的比例高于男性']),
  ('Diversity programs may fail due to resistance from employees within a company.', ['正确', '错误']),
  ('Studies have been conducted on the financial performance of companies with high levels of diversity. Briefly discuss the results of such studies.', None),
  ('Since the passage of federal laws such as the Civil Rights Act of 1964', None),
  ('The primary law prohibiting religious discrimination in the private sector workplace is ________.',
   ['宪法第一修正案', '州法律', '《民权法案》第七章', '《独立宣言》']),
  ('If an ADA accommodation is significantly expensive, ________.',
   ['法院可能裁定其不合理', '法院仍可能裁定必须提供', '平等就业机会委员会的准则不适用', '联邦政府必须补贴该费用']),
  ('There are no similarities between legal protections in the workplace for religion and disability.', ['正确', '错误']),
  ('The primary law prohibiting discrimination against disabled workers is the ADA.', None),
  ('Religious apparel and/or appearance are protected under Title VII', None),
  ('Are individual states allowed to have laws protecting LGBTQ applicant or employee rights?',
   ['可以，但并无必要，因为联邦法律已经提供保护', '不可以，因为这会违反禁止此类立法的联邦法律', '可以，部分州提供此类保护，因为联邦层面尚无相关法律', '不可以，因为最高法院在《奥贝格费尔诉霍奇斯》案中的裁决已保护这些权利']),
  ('Title VII of the Civil Rights Act prohibits discrimination based on sexual orientation.', ['正确', '错误']),
  ('Federal law does not currently protect LGBTQ applicants from discrimination in hiring.', None),
  ('Though federal law does not mandate it, do some companies nevertheless allow LGBTQ employees', None),
  ('As of 2018, the current federal minimum wage is _______.', ['每小时 7.25 美元', '每小时 10 美元', '每小时 12.50 美元', '每小时 15 美元']),
  ('The middle class in the United States ________.',
   ['自第二次世界大战以来逐年稳步增长', '自 1990 年以来逐年稳步下降', '自 2000 年以来显著下降', '自 2008 年经济衰退以来有所增长']),
  ('The percentage of income earned by the top 1 percent of households in the United States', ['正确', '错误']),
  ('Hiring a worker as an independent contractor saves an employer about 30 percent', None),
  ('Do some states have laws mandating a higher wage than the federal minimum?', None),
  ('Laws protecting animal rights in cosmetic testing are ________.',
   ['美国比欧盟更先进', '欧盟比美国更先进', '亚洲比美国更先进', '亚洲比欧盟更先进']),
  ('Alternatives to animal testing for cancer drugs ________.',
   ['并不存在', '存在但费用高得难以承受', '存在且并不比动物实验更昂贵', '存在且远比动物实验便宜']),
  ('Cosmetics manufacturing is an area where testing with synthetic human skin', ['正确', '错误']),
  ('There are not yet viable alternatives to animal testing in medical research.', ['正确', '错误']),
  ('Generally, Europe has more restrictions on animal testing than does the United States.', None),
 ],
 '9-assessment-questions': [
  ('What characteristic is common to most entrepreneurs?', ['高阶学位', '深厚的管理经验', '进取且高度竞争的性格', '庞大的人脉网络']),
  ('Entrepreneurs are usually motivated by the teamwork spirit.', ['正确', '错误']),
  ('Corporate culture comes from ________.',
   ['公司员工的投入', '创始人关于工作环境应为何样的理念', '有关劳资关系的政府法规', '公司产品或服务的性质']),
  ('One danger a growing start-up can face is ________.',
   ['官僚体制的侵蚀', '缺乏优秀员工', '法律纠纷', '风险投资家']),
  ('The phrase caveat emptor means the seller is principally responsible', ['正确', '错误']),
  ('Children are discerning viewers of television advertising.', ['正确', '错误']),
  ('Psychological appeals succeed when they ________.',
   ['让消费者自我感觉更好', '让消费者与同龄人比较', '向消费者展示如何省钱', '推出新产品']),
  ('Even rational adults often fail to cast a suspicious eye', ['正确', '错误']),
  ('Should insurance coverage be mandatory for in some U.S. areas', None),
  ('How prevalent has redlining been in the United States?', None),
  ('Premium rates for insurance coverage are based on statistical calculations', None),
  ('Business insurance is a relatively recent offering.', ['正确', '错误']),
  ('Insurance coverage offers a benefit we hope never to claim.', ['正确', '错误']),
  ('Employer-sponsored wellness programs have no downsides for employees.', ['正确', '错误']),
  ('Most European countries have multipayer health care systems like the United States.', ['正确', '错误']),
  ('In the European tradition, the main responsibility for supplying workers with health care lies with which of these groups?',
   ['政府与工会', '工会', '非营利机构与私营公司', '劳动者个人']),
  ('A job setting in which an employee gym and a snack bar featuring healthy foods',
   ['业主／管理者', '公司的客户', '员工', '以上全部']),
  ('Could an ethical case be made for managers dictating that employees adopt', None),
 ],
 '10-assessment-questions': [
  ('Which of the following is not a prospective benefit to the firm of implementing a telecommuting program?',
   ['远程员工生产力更高', '员工之间联系与协作更紧密', '运营成本更低', '员工满意度更高']),
  ('A successful telecommuting program would include which of the following?',
   ['明确规定期望的书面政策', '管理者可随意更改的口头政策', '针对每位员工的主观标准', '偏好部分人而非他人远程办公']),
  ('Telecommuting presents some difficulties for on-site technology departments', ['正确', '错误']),
  ('Some telecommuters may be penalized by a perception that they are lazy.', ['正确', '错误']),
  ('How can an employer develop trust in a telecommuting employee?', None),
  ('In what ways does telecommuting help companies recruit and retain employees?', None),
  ('When considering the issue of work-life balance, which of the following points does not apply?',
   ['每位员工可能对此有不同评估', '管理者与员工群体往往视角不同', '有家庭负担的员工应享有「更好」的平衡', '所有员工都有权追求这种平衡']),
  ('Which of the following is not a potential downside of a corporate campus?',
   ['生产力受损', '劳动力市场适应变化的能力下降', '对本地企业造成不利影响', '加重地方政府财政负担']),
  ('The design of corporate campuses is meant to enhance opportunities for employees to collaborate.', ['正确', '错误']),
  ('Why do some companies provide free or inexpensive meals for their employees?', None),
  ('If you were designing an office building for a mid-size advertising firm', None),
  ('Some employers allow workers a compressed work week as long as ________.',
   ['工作可以推迟到下周', '工作场所是商店', '周一恰逢节假日的那一周', '员工能够在更短时间内彻底完成工作']),
  ('The primary reason small-business entrepreneurs might want to hire mostly contract labor is that ________.',
   ['附加福利成本降低', '只有合同工可以兼职而正式员工必须全职', '只有正式员工可提出工伤赔偿申请', '这有助于提高公司股价']),
  ('One drawback to job sharing is that employees may become competitive', ['正确', '错误']),
  ('The terms "sharing economy" and "access economy" both refer to', ['正确', '错误']),
  ('How could offering a shared job help an employer recruit more employees?', None),
  ('Participating in the gig economy often means working for a company as a part-time worker', None),
  ('What advantages does a company gain from hiring gig workers?', None),
  ('Robots have usually been operated by a human at the controls but now are becoming more independent.', None),
  ('Artificial intelligence and robotics in the United States are thus far largely unregulated.', None),
  ('The use of robots at work ________.',
   ['可减少人类暴露于危险工作条件的风险', '成本高于人力', '必须先经职业安全与健康管理局批准', '不太可能影响整体劳动力人数']),
  ('Worker displacement is a problem that companies have a legal duty to address', ['正确', '错误']),
  ('Worker retraining programs for employees who lose their jobs to robots ________.',
   ['多数情况下只是权宜之计', '仅惠及失业者中的极少数', '只有在足够数量的员工要求时才由雇主提供并出资', '是有伦理担当的企业主动承担的义务']),
 ],
}

QA_ZH = {
 '8-assessment-questions': [
  '私营企业各层级的多元化与包容是 ________。',
  '谷歌 ________。',
  '多元化项目可能因公司内部员工的抵触而失败。',
  '已有研究考察了高度多元化公司的财务绩效。请简要讨论此类研究的结果。',
  '自 1964 年《民权法案》等联邦法律通过以来，女性在领导岗位的比例有所改善，但仍未达到与男性持平。请简要讨论人们所感知的障碍。',
  '在私营部门工作场所禁止宗教歧视的主要法律是 ________。',
  '若《美国残疾人法》（ADA）要求的合理便利费用极高，________。',
  '工作场所对宗教与残障的法律保护之间毫无相似之处。',
  '禁止歧视残障劳动者的主要法律是 ADA。其最主要的要求是什么？',
  '宗教服饰与／或外貌受《民权法案》第七章宗教反歧视保护。请举一例。',
  '各州是否允许制定法律保护 LGBTQ 求职者或员工权利？',
  '《民权法案》第七章禁止基于性取向的歧视。',
  '联邦法律目前不保护 LGBTQ 求职者在招聘中免受歧视。是否有适用的州法律提供此类保护？',
  '尽管联邦法律并无强制要求，一些公司是否仍允许 LGBTQ 员工将保险保障扩展至伴侣？',
  '截至 2018 年，现行联邦最低工资为 _______。',
  '美国的中产阶级 ________。',
  '自 20 世纪 80 年代初以来，美国收入最高的 1% 家庭所占收入比例已翻倍有余。',
  '把工人聘为独立承包商可为雇主节省约 30% 的员工福利成本。请指出其中一两项福利。',
  '有些州是否制定了高于联邦最低工资标准的法律？',
  '保护化妆品检测中动物权利的法律 ________。',
  '用于癌症药物动物实验的替代方法 ________。',
  '化妆品制造领域中，以合成人类皮肤检测替代动物实验是可接受的。',
  '医学研究中尚无可行的动物实验替代方法。',
  '总体而言，欧洲对动物实验的限制多于美国。这如何影响美国公司？',
 ],
 '9-assessment-questions': [
  '多数创业者共有的特征是什么？',
  '创业者通常受团队合作精神驱动。',
  '企业文化源自 ________。',
  '成长中的初创企业可能面临的一种危险是 ________。',
  '「买者自负」（caveat emptor）意为卖方对购买决定负主要责任，而非买方。',
  '儿童是辨识力强的电视广告受众。',
  '心理诉求在 ________ 时奏效。',
  '即便是理性的成年人，也常未能以怀疑眼光看待精巧的广告游说，最终作出轻率购买。',
  '美国某些地区（如东南部的飓风险、中西部的龙卷风险、太平洋沿岸的地震险）是否应强制要求投保？为什么？',
  '「划红线」在美国有多普遍？',
  '保险费率基于对各类事故、灾害与盗窃历史发生率的统计计算。这一做法在伦理上是否恰当？',
  '企业保险是相对晚近才出现的险种。',
  '保险提供的是我们希望永远不必申领的保障。',
  '雇主赞助的健康促进计划对员工毫无弊端。',
  '多数欧洲国家与美国一样实行多方支付医疗体系。',
  '在欧洲传统中，为劳动者提供医疗的主要责任由下列哪一群体制承担？',
  '若工作场所设有员工健身房与供应健康食品饮品的零食吧，哪一群体会受益？',
  '管理者规定员工即便下班后也须采取或避免某些生活方式（如合法吸食大麻），能否提出合乎伦理的论证？为什么？',
 ],
 '10-assessment-questions': [
  '以下哪项不是企业实施远程办公计划可能带来的预期收益？',
  '成功的远程办公计划应包括以下哪项？',
  '远程办公给现场技术部门提供安全保障与技术支持带来一些困难。',
  '部分远程员工可能因被认为懒惰而受到不利对待。',
  '雇主如何对远程员工建立信任？',
  '远程办公在哪些方面帮助公司招募并留住员工？',
  '考虑工作与生活平衡时，下列哪一点不适用？',
  '以下哪项不是企业园区潜在的不利之处？',
  '企业园区的设计旨在增加员工协作机会。',
  '有些公司为何为员工提供免费或低价餐食？这样做是否合乎伦理？',
  '若要为一家中型广告公司设计办公楼，你可借鉴本节哪些理念来促进协作？',
  '有些雇主允许员工实行压缩工作周，只要 ________。',
  '小企业创业者倾向主要雇用合同工，主要原因是 ________。',
  '岗位共享的一个缺点是员工之间可能相互竞争，从而引发沟通困难。',
  '「共享经济」与「获取经济」均指不同于传统资本密集、股东所有企业的市场形态。',
  '提供共享岗位如何帮助雇主招募更多员工？',
  '参与零工经济往往意味着作为兼职人员为公司工作，且无法保证工作持续。为什么会有人这样做？',
  '公司雇用零工劳动者能获得哪些优势？',
  '机器人过去通常由人操控，如今正变得越来越自主。如何实现？',
  '美国的人工智能与机器人技术迄今基本不受监管。你认为会有更多监管吗？为什么？',
  '在工作场所使用机器人 ________。',
  '劳动者被替代是公司在引入机器人时有法律义务解决的问题。',
  '针对因机器人而失业员工的再培训项目 ________。',
 ],
}
# 关键术语精译：按 (slug, id) 与 dt 术语名
TERMS = {
 '9-key-terms': {
  'advertising': ('广告', '通过印刷、网络、数字、电视、广播和户外等一切媒介向公众传达、促使购买新产品或改良产品或服务的商业信息'),
  'Affordable Care Act (ACA)': ('《平价医疗法案》（ACA）', '2010 年《患者保护与平价医疗法案》，常简称《平价医疗法案》或「奥巴马医改」，是一项综合性联邦医疗管理体系'),
  'claim': ('理赔', '客户就所遭受的损失向保险承保人提出的金钱赔偿请求'),
  'copayment': ('共付额', '由医疗服务提供方与雇主协商、由员工支付的承保医疗服务部分费用'),
  'deductible': ('免赔额', '在保险全面承保生效前，患者须自行承担的年度医疗费用部分'),
  'entrepreneur': ('创业者', '愿意承担创办新公司并提供产品或服务、以期获利风险的企业领导者'),
  'entrepreneurial culture': ('创业文化', '创业者借以塑造企业初始经营方式与伦理环境的个性与管理风格之结合'),
  'multipayer health care system': ('多方支付医疗体系', '由患者以及雇主、私人医疗保险公司等多方共同支付患者医疗费用的医疗提供方式'),
  'premiums': ('保费', '客户为不同形式的保险保障支付的费用'),
  'psychological appeal': ('心理诉求', '意在通过购买特定产品或服务来提升消费者自尊的广告'),
  'redlining': ('划红线', '一种歧视性且通常违法的保险做法，即拒绝在特定社区提供某些险种或以更高价格出售'),
  'single-payer health care system': ('单一支付者医疗体系', '由州或国家税收收入支付公民医疗费用、政府为唯一支付者的医疗提供方式'),
  'subliminal advertising': ('潜意识广告', '以低于意识阈限的程度影响受众的文字与图像诉求'),
  'universal health care system': ('全民医疗体系', '由税收资助、由中央或联邦政府监管、面向所有人的医疗提供方式'),
  'wellness programs': ('健康促进计划', '雇主发起的举措，强调健康饮食、运动、体重管理、戒烟等，以维持员工健康并降低医疗成本'),
 },
 '10-key-terms': {
  'access economy': ('共享获取经济', '一种非传统商业模式，消费者在同一交易中同时参与交易双方，通过平台获取而非拥有商品或服务'),
  'artificial intelligence (AI)': ('人工智能（AI）', '利用计算机算法模拟人类智能与决策的科学分支'),
  'flextime': ('弹性工时', '员工可自行选择上下班时间的工作时间安排'),
  'gig economy': ('零工经济', '个人与企业与独立劳动者签订合同、按任务或短期项目用工的环境'),
  'job sharing': ('岗位共享', '由两名或更多员工共同承担一个全职岗位工作的安排'),
  'robotics': ('机器人学', '涵盖计算机科学、机械与电子工程等领域的研究，致力于设计、制造与应用机器人'),
  'telecommuting': ('远程办公', '通过电子连接方式在远程地点（家中或其他空间）开展工作'),
 },
}

INTRO_OUTLINE = {
 '9-introduction': ['9.1 创业与初创文化', '9.2 广告的影响', '9.3 保险业', '9.4 医疗服务提供中的伦理议题'],
 '10-introduction': ['10.1 远程办公多一点还是少一点？', '10.2 工作场所园区', '10.3 传统工作模式的替代方案', '10.4 机器人、人工智能与未来工作场所'],
 '11-introduction': ['11.1 不断演变环境中的商业伦理', '11.2 恪守伦理观', '11.3 成为合乎伦理的职业人', '11.4 在商业世界中有所作为'],
}

def para_zh(text):
    t = re.sub(r'\s+', ' ', text.replace('\xa0', ' ')).strip()
    for k, v in PARAS.items():
        if t.startswith(k): return v
    return None

def title_html(zh, orig='<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">%s</span></h2>'):
    return orig

def build():
    import json
    out = {}
    for slug in ('8-summary','9-summary','9-key-terms','10-summary','10-key-terms'):
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        m = {}
        for b in d['blocks']:
            bid, tag, en, t = b['id'], b['tag'], b['en'], b['text_en']
            if bid.startswith('title-'):
                m[bid] = re.sub(r'>([^<]*(?:Summary|Assessment Questions|Endnotes|Introduction|Key Terms)[^<]*)<',
                                lambda x: '>' + TITLE_HEAD.get(x.group(1).strip(), x.group(1)) + '<', en)
                continue
            if bid == 'blk-00001' and tag == 'h2':
                mm = re.search(r'<span class="os-text">(.*?)</span>', en)
                m[bid] = en.replace(mm.group(1), TITLE_HEAD[mm.group(1)]) if mm else en
                continue
            if tag == 'p':
                z = para_zh(t)
                assert z, f'untranslated para {slug}/{bid}: {t[:120]}'
                m[bid] = f'<p id="{bid}">{z}</p>'
            elif tag == 'dl':
                mm = re.match(r'(<dl id="[^"]+">\s*<dt>)(.*?)(</dt>\s*<dd id="([^"]+)">)([\s\S]*?)(</dd></dl>)', en)
                assert mm, f'bad dl {slug}/{bid}'
                term, dd, dddef = mm.group(2), mm.group(4), mm.group(5)
                tz, dz = TERMS[slug][term]
                m[bid] = mm.group(1) + tz + mm.group(3) + dz + mm.group(6)
            else:
                raise RuntimeError(f'unexpected tag {slug}/{bid}/{tag}')
        out[slug] = m
    return out

if __name__ == '__main__':
    apply(build(), TITLES)
