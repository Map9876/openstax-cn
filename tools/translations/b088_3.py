# -*- coding: utf-8 -*-
from b088_core import load, save, nodes, fig, p

slug = '37-3-regulation-of-body-processes'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
Z = {}
def add(bid, texts, arialabels=None):
    z = nodes(B[bid], texts)
    for a, b in (arialabels or {}).items():
        z = z.replace(f'aria-label="{a}"', f'aria-label="{b}"')
    Z[bid] = z

Z['title-37-3-regulation-of-body-processes'] = '<h2 data-type="document-title"><span class="os-number">37</span> <span class="os-text">37.3 机体过程的调节</span></h2>'
Z['abstract-1'] = '<p>读完本节后，你将能够完成以下目标：</p>'
Z['abstract-2'] = '<ul><li>解释激素如何调节排泄系统</li><li>讨论激素在生殖系统中的作用</li><li>描述激素如何调节代谢</li><li>解释激素在不同疾病中的作用</li></ul>'
Z['page_4cb3e405-2aad-4648-bb58-f20c71df0bcc_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_4cb3e405-2aad-4648-bb58-f20c71df0bcc_titlecreatedbycookbook" data-rex-keep="true"><span class="os-text">机体过程的调节</span></h2>'
Z['para-00001'] = '<p id="para-00001">读完本节后，你将能够完成以下目标：</p>'
Z['list-00001'] = '<ul id="list-00001">\n<li>解释激素如何调节排泄系统</li>\n<li>讨论激素在生殖系统中的作用</li>\n<li>描述激素如何调节代谢</li>\n<li>解释激素在不同疾病中的作用</li></ul>'
Z['fs-idp7973504'] = p(B['fs-idp7973504'], '激素具有广泛的作用，可调节多种不同的机体过程。本节重点考察的调节过程包括排泄系统、生殖系统、代谢、血钙浓度、生长以及应激反应。')
Z['blk-00001'] = '<h3 data-type="title">排泄系统的激素调节</h3>'
add('fs-idp238720', [
 '维持机体适当的水分平衡对于避免脱水或水中毒（低钠血症）十分重要。机体水分浓度由下丘脑中的', '渗透压感受器', '监测，它们检测细胞外液中的电解质浓度。当过度出汗、饮水不足或失血导致血容量降低而引起水分丢失时，血液中电解质浓度升高。血电解质水平升高会使下丘脑核团中的渗透压感受器发出神经信号。垂体分为前叶和后叶两部分：腺垂体由分泌蛋白质激素的腺细胞组成；神经垂体是下丘脑的延伸，主要由与下丘脑连续的神经元构成。',
])
add('fs-idm523184', [
 '下丘脑产生一种多肽激素，称为', '抗利尿激素（ADH）', '，它被运送至垂体后叶并由此释放。ADH 的主要作用是调节肾脏排出的水量。ADH（又称血管升压素）促使肾小管直接重吸收水，盐和废物因而浓缩在最终将作为尿液排出的液体中。下丘脑通过调节血容量或血中水分浓度控制 ADH 分泌。脱水或生理应激可使渗透压升至 300 mOsm/L 以上，从而提高 ADH 分泌，使水被保留，血压升高。ADH 经血流到达肾脏后，通过暂时将水通道蛋白（aquaporin）插入肾小管使肾脏对水的通透性增加。水经水通道蛋白离开肾小管，尿量减少；水被重吸收进毛细血管，使血浆渗透压回落至正常。随着血浆渗透压下降，负反馈机制降低下丘脑渗透压感受器活性，ADH 分泌减少。某些物质（包括酒精）可减少 ADH 释放，导致尿量增加和脱水。',
])
add('fs-idp89776', [
 'ADH 长期分泌不足或 ADH 受体突变会导致', '尿崩症', '。若垂体后叶释放的 ADH 不足，肾脏无法保留水分，水便随尿液流失。这会引起口渴加剧，但摄入的水又会流失，因此必须不断饮水。若病情不严重，可能不会发生脱水；但重症可因脱水导致电解质失衡。',
])
add('fs-idp8080016', [
 '另一种维持细胞外液电解质浓度的激素是', '醛固酮', ', a steroid hormone that is produced by the adrenal cortex. In contrast to ADH, which promotes the reabsorption of water to maintain proper water balance, aldosterone maintains proper water balance by enhancing Na', '+', ' reabsorption and K', '+', ' secretion from extracellular fluid of the cells in kidney tubules. Because it is produced in the cortex of the adrenal gland and affects the concentrations of minerals Na', '+ ', 'and K', '+', ', aldosterone is referred to as a ', '盐皮质激素', ', a corticosteroid that affects ion and water balance. Aldosterone release is stimulated by a decrease in blood sodium levels, blood volume, or blood pressure, or an increase in blood potassium levels. It also prevents the loss of Na', '+', ' from sweat, saliva, and gastric juice. The reabsorption of Na', '+', ' also results in the osmotic reabsorption of water, which alters blood volume and blood pressure.',
])
add('fs-idp123408', [
 '低血压可刺激醛固酮产生，引发一系列化学物质释放，如', '图 37.7', '. When blood pressure drops, the renin-angiotensin-aldosterone system (RAAS) is activated. Cells in the juxtaglomerular apparatus, which regulates the functions of the nephrons of the kidney, detect this and release ', '肾素', '. Renin, an enzyme, circulates in the blood and reacts with a plasma protein produced by the liver called angiotensinogen. When angiotensinogen is cleaved by renin, it produces angiotensin I, which is then converted into angiotensin II in the lungs. Angiotensin II functions as a hormone and then causes the release of the hormone aldosterone by the adrenal cortex, resulting in increased Na', '+', ' reabsorption, water retention, and an increase in blood pressure. Angiotensin II in addition to being a potent vasoconstrictor also causes an increase in ADH and increased thirst, both of which help to raise blood pressure.',
], {'View Figure 37.7': '查看图 37.7'})
Z['fig-ch37_03_01'] = fig(B['fig-ch37_03_01'],
  'ADH 与醛固酮增加血压与血容量。血管紧张素 II 刺激这些激素的释放；而肾素切割血管紧张素原后形成血管紧张素 II。（来源：Mikael Häggström 作品的修改版）',
  '肾素—血管紧张素—醛固酮通路涉及四种激素：肾脏产生的肾素、肝脏产生的血管紧张素原、肾上腺产生的醛固酮，以及下丘脑产生、垂体后叶分泌的 ADH。肾上腺位于肾脏上方，下丘脑与垂体位于脑内。该通路始于肾素将血管紧张素原转化为血管紧张素 I，随后转化为血管紧张素 II。血管紧张素 II 有多种直接效应，包括收缩动脉升高血压、降低肾小球滤过率导致水潴留，以及增强口渴。它还触发醛固酮和 ADH 的释放。醛固酮使肾单位远曲小管重吸收更多钠和水，增加血容量；ADH 促使水通道蛋白插入肾集合管，使更多水被血液重吸收，同时使动脉收缩。')
Z['blk-00003'] = '<h3 data-type="title">生殖系统的激素调节</h3>'
add('fs-idp7918288', [
 '生殖系统的调节需要垂体、肾上腺皮质和性腺激素的共同作用。在男性和女性的青春期，下丘脑产生促性腺激素释放激素（GnRH），刺激腺垂体产生并释放', '促卵泡激素（FSH）', ' and luteinizing hormone (LH) from the anterior pituitary gland. These hormones regulate the gonads (testes in males and ovaries in females) and therefore are called ', '促性腺激素', '. In both males and females, FSH stimulates gamete production and LH stimulates production of hormones by the gonads. An increase in gonad hormone levels inhibits GnRH production through a negative feedback loop.',
])
Z['blk-00005'] = '<h4 data-type="title">睾丸生殖系统的调节</h4>'
add('fs-idm239920', [
 '在睾丸中，FSH 刺激精子细胞成熟。睾丸释放的抑制素会抑制 FSH 产生。LH 刺激睾丸间质细胞产生性激素（', '雄激素', '） by the interstitial cells of the testes and therefore is also called interstitial cell-stimulating hormone.',
])
Z['fs-idp9184176'] = p(B['fs-idp9184176'], '男性最广为人知的雄激素是睾酮。睾酮促进精子产生以及一系列第二性征，如睾丸和阴茎的生长发育、骨骼与肌肉生长增加、喉部增大、体毛生长与分布改变以及性欲增强。肾上腺皮质也产生少量睾酮前体，但这一额外激素产生的作用尚未完全明确。睾酮分泌受下丘脑和腺垂体共同调节：下丘脑发送释放激素，刺激腺垂体释放促性腺激素。')
Z['blk-00007'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">合成激素的危害</span></h4>'
Z['fig-ch37_03_02'] = fig(B['fig-ch37_03_02'],
  '职业棒球运动员杰森·吉姆比公开承认并就其使用教练提供的合成代谢类固醇致歉。（来源：Bryce Edwards）',
  '照片显示棒球运动员杰森·吉姆比在比赛中。')
Z['fs-idp347184'] = p(B['fs-idp347184'], '一些运动员试图通过使用增强肌肉性能的人工激素来提高成绩。合成代谢类固醇是睾酮的一种形式，是最广为人知的性能增强药物之一。类固醇在体育中用于增加肌肉量。其他用于提升运动表现的激素包括促红细胞生成素（刺激红细胞生成）和人生长激素（有助于增加肌肉量）。大多数性能增强药物在非医疗用途下属于非法，并被国际奥委会、美国奥委会、美国大学体育协会、美国职业棒球大联盟和国家橄榄球联盟等国家和国际管理机构禁用。')
Z['blk-00009'] = '<h4 data-type="title">卵巢生殖系统的调节</h4>'
add('fs-idm212464', [
 '在卵巢中，FSH 刺激卵细胞（卵子）的发育，卵子在称为卵泡的结构中发育。卵泡细胞产生抑制素，抑制 FSH 产生。LH 也参与卵子发育、排卵的诱发以及卵巢分泌雌二醇和孕酮（以及睾丸分泌睾酮）的刺激，如', '图 37.9', '.Estradiol and progesterone are steroid hormones that serve several functions in the human body. Estradiol causes the egg to mature and release during the menstrual cycle, and thickens the uterine lining prior to egg implantation. Estradiol also helps with bone health, nitric oxide production, and brain function. (Low levels of estradiol have been connected to osteoporosis, mood swings, weight gain, and interrupted menstrual cycle. High levels of estradiol correlate with an increased risk of uterine and breast cancer, and cardiovascular disease.) During puberty, estradiol produces a suite of characteristics such as the increased development of breast tissue, redistribution of fat towards hips, legs, and breast, and the maturation of the uterus and vagina. Both estradiol and progesterone regulate the menstrual cycle.',
], {'View Figure 37.9': '查看图 37.9'})
Z['fig-ch37_03_03'] = fig(B['fig-ch37_03_03'],
  '卵巢生殖系统的激素调节涉及下丘脑、垂体和卵巢产生的激素。',
  '下丘脑分泌 GnRH，刺激垂体分泌 FSH 和 LH。下丘脑和垂体均位于脑内。FSH 和 LH 刺激卵巢内卵泡生长，LH 激增触发排卵。位于子宫两侧的两个卵巢分泌雌二醇、孕酮和抑制素。雌二醇与孕酮调节女性性征和月经周期；抑制素通过负反馈环路抑制垂体产生 FSH。')
add('fs-idm518464', [
 '除产生 FSH 和 LH 外，腺垂体还产生', '催乳素（PRL）', '. Prolactin stimulates the production of milk by the mammary glands following childbirth. Prolactin release inhibits the release of GnRH from the hypothalamus, resulting in a loss of FSH and LH release from the anterior pituitary. Prolactin levels are regulated by the hypothalamic hormones ', '催乳素释放激素（PRH）', ' and ', '催乳素抑制激素（PIH）', ', which is now known to be dopamine. PRH stimulates the release of prolactin and PIH inhibits it.',
])
Z['blk-00011'] = '<h3 data-type="title">代谢的激素调节</h3>'
Z['fs-idp7985232'] = p(B['fs-idp7985232'], '随着进食与禁食交替，一天中血糖水平波动很大。胰岛素和胰高血糖素是维持血糖稳态的两种主要激素，甲状腺激素也参与额外的调节。')
Z['blk-00013'] = '<h4 data-type="title">胰岛素与胰高血糖素对血糖水平的调节</h4>'
add('fs-idp47312', [
 '机体细胞需要营养物质才能发挥功能，这些营养物质通过进食获得。为管理营养摄入、储存多余摄入并在必要时动用储备，机体利用激素调节能量储备。', '胰岛素', ' is produced by the beta cells of the pancreas, which are stimulated to release insulin as blood glucose levels rise (for example, after a meal is consumed). Insulin lowers blood glucose levels by enhancing the rate of glucose uptake and utilization by target cells, which use glucose for ATP production. It also stimulates the liver to convert glucose to glycogen, which is then stored by cells for later use. Insulin also increases glucose transport into certain cells, such as muscle cells and the liver. This results from an insulin-mediated increase in the number of glucose transporter proteins in cell membranes, which remove glucose from circulation by facilitated diffusion. As insulin binds to its target cell via insulin receptors and signal transduction, it triggers the cell to incorporate glucose transport proteins into its membrane. This allows glucose to enter the cell, where it can be used as an energy source. However, this does not occur in all cells: some cells, including those in the kidneys and brain, can access glucose without the use of insulin. Insulin also stimulates the conversion of glucose to fat in adipocytes and the synthesis of proteins. These actions mediated by insulin cause blood glucose concentrations to fall, called a hypoglycemic “low sugar” effect, which inhibits further insulin release from beta cells through a negative feedback loop.',
])
Z['fs-idm212016'] = '<p id="fs-idm212016">这段动画描述了胰岛素和胰腺在糖尿病中的作用。</p>'
add('fs-idp8236880', [
 '胰岛素功能受损可导致', '糖尿病', ', the main symptoms of which are illustrated in ', '图 37.10', '. This can be caused by low levels of insulin production by the beta cells of the pancreas, or by reduced sensitivity of tissue cells to insulin. This prevents glucose from being absorbed by cells, causing high levels of blood glucose, or ', '高血糖', ' (high sugar). High blood glucose levels make it difficult for the kidneys to recover all the glucose from nascent urine, resulting in glucose being lost in urine. High glucose levels also result in less water being reabsorbed by the kidneys, causing high amounts of urine to be produced; this may result in dehydration. Over time, high blood glucose levels can cause nerve damage to the eyes and peripheral body tissues, as well as damage to the kidneys and cardiovascular system. Oversecretion of insulin can cause ', '低血糖', ', low blood glucose levels. This causes insufficient glucose availability to cells, often leading to muscle weakness, and can sometimes cause unconsciousness or death if left untreated.',
], {'View Figure 37.10': '查看图 37.10'})
Z['fig-ch37_03_04'] = fig(B['fig-ch37_03_04'],
  '图中显示糖尿病的主要症状。（来源：Mikael Häggström 作品的修改版）',
  '影响中枢神经系统的糖尿病症状包括极度口渴、极度饥饿、嗜睡和木僵；影响眼部可致视物模糊；全身性症状为体重减轻；呼吸有丙酮味，并因过度通气影响呼吸系统；胃肠道症状包括恶心、呕吐和腹痛；泌尿系统症状包括尿频和尿糖。')
add('fs-idp2310864', [
 '当血糖降至正常水平以下（例如两餐之间或运动时葡萄糖被快速利用），胰岛 α 细胞释放', '胰高血糖素', ' is released from the alpha cells of the pancreas. Glucagon raises blood glucose levels, eliciting what is called a hyperglycemic effect, by stimulating the breakdown of glycogen to glucose in skeletal muscle cells and liver cells in a process called ', '糖原分解', '. Glucose can then be utilized as energy by muscle cells and released into circulation by the liver cells. Glucagon also stimulates absorption of amino acids from the blood by the liver, which then converts them to glucose. This process of glucose synthesis is called ', '糖异生', '. Glucagon also stimulates adipose cells to release fatty acids into the blood. These actions mediated by glucagon result in an increase in blood glucose levels to normal homeostatic levels. Rising blood glucose levels inhibit further glucagon release by the pancreas via a negative feedback mechanism. In this way, insulin and glucagon work together to maintain homeostatic glucose levels, as shown in ', '图 37.11', '.',
], {'View Figure 37.11': '查看图 37.11'})
Z['fig-ch37_03_05'] = fig(B['fig-ch37_03_05'],
  '胰岛素与胰高血糖素调节血糖水平。',
  '血糖下降时，胰腺分泌胰高血糖素；它使肝脏分解糖原，向血液释放葡萄糖，血糖随之升高。血糖升高时，胰腺释放胰岛素；靶细胞摄取葡萄糖，肝脏将葡萄糖转化为糖原，血糖随之下降。')
Z['fs-idm179584'] = '<p id="fs-idm179584">胰腺肿瘤可能导致胰高血糖素分泌过多。I 型糖尿病源于胰腺无法产生胰岛素。关于这两种疾病，下列哪项陈述正确？</p>'
Z['fs-idp8228992'] = '<ol id="fs-idp8228992" type="a">\n<li>胰腺肿瘤与 I 型糖尿病对血糖水平的影响相反。</li>\n<li>胰腺肿瘤与 I 型糖尿病都会引起高血糖。</li>\n<li>胰腺肿瘤与 I 型糖尿病都会引起低血糖。</li>\n<li>胰腺肿瘤与 I 型糖尿病都会导致细胞无法摄取葡萄糖。</li></ol>'
Z['blk-00015'] = '<h4 data-type="title">甲状腺激素对代谢率的调节</h4>'
add('fs-idp821040', [
 '基础代谢率（机体静息时所需的热量）由甲状腺产生的两种激素决定：', '甲状腺素', ', also known as tetraiodothyronine or T', '4', ', and ', '三碘甲状腺原氨酸', ', also known as T', '3', '. These hormones affect nearly every cell in the body except for the adult brain, uterus, testes, blood cells, and spleen. They are transported across the plasma membrane of target cells and bind to receptors on the mitochondria resulting in increased ATP production. In the nucleus, T', '3 ', 'and T', '4 ', 'activate genes involved in energy production and glucose oxidation. This results in increased rates of metabolism and body heat production, which is known as the hormone’s calorigenic effect.',
])
add('fs-idp10565344', [
 'T', '3 ', 'and T', '4 ', 'release from the thyroid gland is stimulated by ', '促甲状腺激素（TSH）', ', which is produced by the anterior pituitary. TSH binding at the receptors of the follicle of the thyroid triggers the production of T', '3', ' and T', '4', ' from a glycoprotein called ', '甲状腺球蛋白', '. Thyroglobulin is present in the follicles of the thyroid, and is converted into thyroid hormones with the addition of iodine. Iodine is formed from iodide ions that are actively transported into the thyroid follicle from the bloodstream. A peroxidase enzyme then attaches the iodine to the tyrosine amino acid found in thyroglobulin. T', '3', ' has three iodine ions attached, while T', '4', ' has four iodine ions attached. T', '3', ' and T', '4', ' are then released into the bloodstream, with T', '4', ' being released in much greater amounts than T', '3', '. As T', '3', ' is more active than T', '4', ' and is responsible for most of the effects of thyroid hormones, tissues of the body convert T', '4', ' to T', '3', ' by the removal of an iodine ion. Most of the released T', '3 ', 'and T', '4 ', 'becomes attached to transport proteins in the bloodstream and is unable to cross the plasma membrane of cells. These protein-bound molecules are only released when blood levels of the unattached hormone begin to decline. In this way, a week’s worth of reserve hormone is maintained in the blood. Increased T', '3 ', 'and T', '4 ', 'levels in the blood inhibit the release of TSH, which results in lower T', '3 ', 'and T', '4 ', 'release from the thyroid.',
])
add('fs-idp7990160', [
 'The follicular cells of the thyroid require iodides (anions of iodine) in order to synthesize T', '3 ', 'and T', '4', '. Iodides obtained from the diet are actively transported into follicle cells resulting in a concentration that is approximately 30 times higher than in blood. The typical diet in North America provides more iodine than required due to the addition of iodide to table salt. Inadequate iodine intake, which occurs in many developing countries, results in an inability to synthesize T', '3 ', 'and T', '4 ', 'hormones. The thyroid gland enlarges in a condition called ', '甲状腺肿', ', which is caused by overproduction of TSH without the formation of thyroid hormone. Thyroglobulin is contained in a fluid called colloid, and TSH stimulation results in higher levels of colloid accumulation in the thyroid. In the absence of iodine, this is not converted to thyroid hormone, and colloid begins to accumulate more and more in the thyroid gland, leading to goiter.',
])
Z['blk-00017'] = '<h3 data-type="title">血钙水平的激素控制</h3>'
Z['fs-idp11956336'] = p(B['fs-idp11956336'], '血钙浓度调节对于产生肌肉收缩和电刺激的神经冲动十分重要。若钙水平过高，膜对钠的通透性降低，膜反应性下降；若钙水平过低，膜对钠的通透性升高，可能引起惊厥或肌肉痉挛。')
add('fs-idm421872', [
 'Blood calcium levels are regulated by ', '甲状旁腺激素（PTH）', ', which is produced by the parathyroid glands, as illustrated in ', '图 37.12', '. PTH is released in response to low blood Ca', '2+', ' levels. PTH increases Ca', '2+ ', 'levels by targeting the skeleton, the kidneys, and the intestine. In the skeleton, PTH stimulates osteoclasts, which causes bone to be reabsorbed, releasing Ca', '2+ ', 'from bone into the blood. PTH also inhibits osteoblasts, reducing Ca', '2+ ', 'deposition in bone. In the intestines, PTH increases dietary Ca', '2+', ' absorption, and in the kidneys, PTH stimulates reabsorption of the Ca', '2+', '. While PTH acts directly on the kidneys to increase Ca', '2+', ' reabsorption, its effects on the intestine are indirect. PTH triggers the formation of calcitriol, an active form of vitamin D, which acts on the intestines to increase absorption of dietary calcium. PTH release is inhibited by rising blood calcium levels.',
], {'View Figure 37.12': '查看图 37.12'})
Z['fig-ch37_03_06'] = fig(B['fig-ch37_03_06'],
  '血钙水平降低时释放甲状旁腺激素（PTH）。它通过作用于骨骼、肾脏和肠道提高血钙水平。（来源：Mikael Häggström 作品的修改版）',
  '位于颈部的甲状旁腺释放甲状旁腺激素（PTH）。PTH 促使骨释放钙，并触发肾脏从尿液中重吸收钙，还促使维生素 D 形成骨化三醇。骨化三醇使肠道吸收更多钙，最终使血钙升高。')
Z['fs-idp322912'] = p(B['fs-idp322912'], '甲状旁腺功能亢进源于甲状旁腺激素分泌过多，导致过量钙从骨中移出进入血液循环，使骨的结构强度下降，可能引起变形与骨折，并因高血钙损害神经系统。甲状旁腺功能减退即 PTH 分泌不足，会导致血钙极低，引起肌肉功能障碍，并可能出现手足搐搦（严重持续的肌肉收缩）。')
Z['blk-00019'] = '<h3 data-type="title">生长的激素调节</h3>'
add('fs-idp7977264', [
 'Hormonal regulation is required for the growth and replication of most cells in the body. ', '生长激素（GH）', ', produced by the anterior portion of the pituitary gland, accelerates the rate of protein synthesis, particularly in skeletal muscle and bones. Growth hormone has direct and indirect mechanisms of action. The first direct action of GH is stimulation of triglyceride breakdown (lipolysis) and release into the blood by adipocytes. This results in a switch by most tissues from utilizing glucose as an energy source to utilizing fatty acids. This process is called a ', '节糖效应', '. In another direct mechanism, GH stimulates glycogen breakdown in the liver; the glycogen is then released into the blood as glucose. Blood glucose levels increase as most tissues are utilizing fatty acids instead of glucose for their energy needs. The GH mediated increase in blood glucose levels is called a ', '致糖尿病效应', ' because it is similar to the high blood glucose levels seen in diabetes mellitus.',
])
add('fs-idp2520848', [
 'The indirect mechanism of GH action is mediated by ', '胰岛素样生长因子（IGFs）', ' or somatomedins, which are a family of growth-promoting proteins produced by the liver, which stimulates tissue growth. IGFs stimulate the uptake of amino acids from the blood, allowing the formation of new proteins, particularly in skeletal muscle cells, cartilage cells, and other target cells, as shown in ', '图 37.13', '. This is especially important after a meal, when glucose and amino acid concentration levels are high in the blood. GH levels are regulated by two hormones produced by the hypothalamus. GH release is stimulated by ', '生长激素释放激素（GHRH）', ' and is inhibited by ', '生长激素抑制激素（GHIH）', ', also called somatostatin.',
], {'View Figure 37.13': '查看图 37.13'})
Z['fig-ch37_03_07'] = fig(B['fig-ch37_03_07'],
  '生长激素直接加快骨骼肌和骨中的蛋白质合成速率。胰岛素样生长因子 1（IGF-1）受生长激素激活，也促进肌细胞和骨中新蛋白质的形成。（来源：Mikael Häggström 作品的修改版）',
  '生长激素（GH）由垂体释放，刺激骨和肌肉生长，也刺激脂肪细胞分解脂肪及肝脏分解糖原。肝脏释放胰岛素样生长因子（IGFs），促使靶细胞摄取氨基酸、促进蛋白质合成。GH 释放激素刺激 GH 释放，GH 抑制激素抑制 GH 释放。')
Z['blk-00021'] = '<h3 data-type="title">应激的激素调节</h3>'
Z['fs-idp9110944'] = p(B['fs-idp9110944'], '当感知到威胁或危险时，机体通过释放激素作出反应，为“战斗或逃跑”反应做好准备。任何经历过应激情境的人都熟悉其效应：心率加快、口干和竖毛。')
Z['blk-00023'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">战斗或逃跑反应</span></h4>'
Z['fs-idp9408944'] = p(B['fs-idp9408944'], '内分泌激素的相互作用在演化中形成，以确保机体内环境稳定。应激原是破坏稳态的刺激。脊椎动物自主神经系统的交感部分演化出战斗或逃跑反应，以对抗应激引起的稳态破坏。在最初的警觉阶段，交感神经通过升高血糖来提高能量水平，使机体为应对压力所需的体力活动做好准备：要么为生存而战，要么逃离危险。')
add('fs-idp7979840', [
 'The sympathetic nervous system regulates the stress response via the hypothalamus. Stressful stimuli cause the hypothalamus to signal the adrenal medulla (which mediates short-term stress responses) via nerve impulses, and the adrenal cortex, which mediates long-term stress responses, via the hormone ', '促肾上腺皮质激素（ACTH）', ', which is produced by the anterior pituitary.',
])
Z['blk-00025'] = '<h4 data-type="title">短期应激反应</h4>'
add('fs-idp7984256', [
 'When presented with a stressful situation, the body responds by calling for the release of hormones that provide a burst of energy. The hormones ', '肾上腺素', ' (also known as adrenaline) and ', '去甲肾上腺素', ' (also known as noradrenaline) are released by the adrenal medulla. How do these hormones provide a burst of energy? Epinephrine and norepinephrine increase blood glucose levels by stimulating the liver and skeletal muscles to break down glycogen and by stimulating glucose release by liver cells. Additionally, these hormones increase oxygen availability to cells by increasing the heart rate and dilating the bronchioles. The hormones also prioritize body function by increasing blood supply to essential organs such as the heart, brain, and skeletal muscles, while restricting blood flow to organs not in immediate need, such as the skin, digestive system, and kidneys. Epinephrine and norepinephrine are collectively called catecholamines.',
])
Z['blk-00027'] = '<h4 data-type="title">长期应激反应</h4>'
add('fs-idp7868720', [
 '长期应激反应不同于短期应激反应。机体无法长时间维持由肾上腺素和去甲肾上腺素介导的能量爆发，此时其他激素开始发挥作用。在长期应激反应中，下丘脑触发腺垂体释放 ACTH。ACTH 刺激肾上腺皮质释放称为', '皮质类固醇', '的类固醇激素。皮质类固醇启动靶细胞核内特定基因的转录，改变胞质中酶的浓度并影响细胞代谢。主要有两类皮质类固醇：糖皮质激素（如', '皮质醇', '）和盐皮质激素（如醛固酮）。这些激素促使脂肪组织中脂肪分解为脂肪酸，释放入血供其他组织产生 ATP。', '糖皮质激素', '主要通过刺激葡萄糖合成影响糖代谢，并通过抑制免疫系统发挥抗炎作用。例如可的松用作抗炎药物，但由于免疫抑制效应会增加患病易感性，不能长期使用。',
])
Z['fs-idp7866256'] = p(B['fs-idp7866256'], '盐皮质激素的功能是调节机体的离子与水分平衡。醛固酮刺激肾脏重吸收水和钠离子，从而使血压和血容量升高。')

save(slug, '37.3 机体过程的调节', Z)
