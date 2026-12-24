# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0,'tools/translations')
from b054_core import tr, fig, common, finish, load_page

slug='21-6-biological-effects-of-radiation'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
zh=common(slug,'21.6','辐射的生物效应',[
 '描述电离辐射的生物影响','定义衡量辐射暴露的单位','解释常见放射性检测工具的工作原理',
 '列举美国常见的辐射暴露来源'],
 'f2f866c2-bcfb-434a-b3f4-918cbd2c61de')
zh['title-'+slug]='<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">21.6 辐射的生物效应</span></h2>'

def D(bid, pairs):
    z=by[bid]
    for a,b in pairs:
        assert a in z, (bid,a[:80])
        z=z.replace(a,b,1)
    zh[bid]=z
def F(bid,cap,alt=None): zh[bid]=fig(by[bid],cap,alt)

D('fs-idp155340368',[
 ('The increased use of radioisotopes has led to increased concerns over the effects of these materials on biological systems (such as humans).',
  '放射性同位素使用的增加，引发了人们对其影响生物系统（如人类）的更多担忧。'),
 ('All radioactive nuclides emit high-energy particles or electromagnetic waves.',
  '所有放射性核素都会放出高能粒子或电磁波。'),
 ('When this radiation encounters living cells, it can cause heating, break chemical bonds, or ionize molecules.',
  '当这种辐射遇到活细胞时，可引起发热、打断化学键或使分子电离。'),
 ('The most serious biological damage results when these radioactive emissions fragment or ionize molecules.',
  '最严重的生物损伤来自这些放射性发射使分子碎裂或电离。'),
 ('For example, alpha and beta particles emitted from nuclear decay reactions possess much higher energies than ordinary chemical bond energies.',
  '例如，核衰变放出的 α 粒子和 β 粒子能量远高于普通化学键能。'),
 ('When these particles strike and penetrate matter, they produce ions and molecular fragments that are extremely reactive.',
  '当这些粒子撞击并穿透物质时，会产生活性极高的离子和分子碎片。'),
 ('The damage this does to biomolecules in living organisms can cause serious malfunctions in normal cell processes, taxing the organism’s repair mechanisms and possibly causing illness or even death (',
  '它们对生物体内生物分子的损伤可导致正常细胞过程严重失常，加重机体修复机制负担，甚至引发疾病或死亡（'),
 ('Figure 21.30','图 21.30'),
 (').','）。'),
])
F('CNX_Chem_21_06_Damage1',
 '辐射可通过损伤细胞 DNA 危害生物系统。若此类损伤未得到正确修复，细胞可能失控分裂并导致癌症。',
 '电离辐射造成 DNA 双链断裂及细胞癌变示意图。')
zh['blk-00001']='<h3 data-type="title">电离辐射与非电离辐射</h3>'
# 修正非电离辐射句
z=by['fs-idp26867440'].replace('There is a large difference in the magnitude of the biological effects of nonionizing radiation (for example, light and microwaves) and ',
 '非电离辐射（如光和微波）与')
z=z.replace('ionizing radiation','电离辐射')
z=z.replace(', emissions energetic enough to knock electrons out of molecules (for example, α and β particles, γ rays, X-rays, and high-energy ultraviolet radiation) (',
 '的生物效应强度差异很大；后者能量足以将电子击出分子（如 α 和 β 粒子、γ 射线、X 射线和高能紫外辐射）（')
z=z.replace('Figure 21.31','图 21.31').replace(').','）。')
zh['fs-idp26867440']=z
F('CNX_Chem_21_06_IonRadSpec',
 '频率较低、能量较低的电磁辐射属于非电离辐射，频率较高、能量较高的电磁辐射属于电离辐射。',
 '电磁波谱中频率与能量的划分，标出非电离与电离辐射区域。')
z=by['fs-idp146155504']
z=z.replace('Energy absorbed from nonionizing radiation speeds up the movement of atoms and molecules, which is equivalent to heating the sample.',
 '从非电离辐射吸收的能量加快原子和分子的运动，相当于加热样品。')
z=z.replace('Although biological systems are sensitive to heat (as we might know from touching a hot stove or spending a day at the beach in the sun), a large amount of nonionizing radiation is necessary before dangerous levels are reached.',
 '尽管生物系统对热敏感（触摸热炉或在海滩晒一天便可知），但需大量非电离辐射才会达到危险水平。')
z=z.replace('Ionizing radiation, however, may cause much more severe damage by breaking bonds or removing electrons in biological molecules, disrupting their structure and function.',
 '然而，电离辐射可通过打断生物分子中的化学键或移除电子，破坏其结构与功能，造成严重得多的损伤。')
z=z.replace('The damage can also be done indirectly, by first ionizing H','损伤也可间接造成：先使 H')
z=z.replace(' (the most abundant molecule in living organisms), which forms a H','（生物体内最丰富的分子）电离，生成 H')
z=z.replace(' ion that reacts with water, forming a hydronium ion and a hydroxyl radical:',' 离子，该离子再与水反应生成水合氢离子和羟基自由基：')
zh['fs-idp146155504']=z
D('fs-idp73842464',[
 ('Because the hydroxyl radical has an unpaired electron, it is highly reactive.',
  '由于羟基自由基含未成对电子，反应活性极高。'),
 ('(This is true of any substance with unpaired electrons, known as a free radical.)','（任何含未成对电子的物质皆如此，称为自由基。）'),
 ('This hydroxyl radical can react with all kinds of biological molecules (DNA, proteins, enzymes, and so on), causing damage to the molecules and disrupting physiological processes.',
  '这种羟基自由基可与各类生物分子（DNA、蛋白质、酶等）反应，损伤分子并扰乱生理过程。'),
 ('Examples of direct and indirect damage are shown in ','直接损伤与间接损伤的示例如'),
 ('Figure 21.32','图 21.32'),
 ('.</p>',' 所示。</p>'),
])
F('CNX_Chem_21_06_Damage2',
 '电离辐射可 (a) 通过使生物分子电离或断键直接损伤它，或 (b) 生成 H₂O⁺ 离子，与 H₂O 反应生成羟基自由基，后者再与生物分子反应造成间接损伤。',
 '电离辐射直接损伤 DNA 与通过水辐解生成羟基自由基间接损伤生物分子的对比示意图。')
zh['blk-00003']='<h4 data-type="title">辐射暴露的生物效应</h4>'
D('fs-idp207785984',[
 ('Radiation can harm either the whole body (somatic damage) or eggs and sperm (genetic damage).',
  '辐射可损伤全身（体细胞损伤），也可损伤卵子和精子（遗传损伤）。'),
 ('Its effects are more pronounced in cells that reproduce rapidly, such as the stomach lining, hair follicles, bone marrow, and embryos.',
  '其效应在快速增殖的细胞中更为显著，如胃黏膜、毛囊、骨髓和胚胎。'),
 ('This is why patients undergoing radiation therapy often feel nauseous or sick to their stomach, lose hair, have bone aches, and so on, and why particular care must be taken when undergoing radiation therapy during pregnancy.',
  '这也是接受放射治疗的患者常感恶心、胃部不适、脱发、骨痛等的原因，以及妊娠期接受放疗须格外谨慎的原因。'),
])
D('fs-idp39143744',[
 ('Different types of radiation have differing abilities to pass through material (','不同类型的辐射穿透物质的能力各不相同（'),
 ('Figure 21.33','图 21.33'),
 ('). A very thin barrier, such as a sheet or two of paper, or the top layer of skin cells, usually stops alpha particles.',
  '）。极薄的屏障（如一两张纸或表皮细胞层）通常即可阻挡 α 粒子。'),
 ('Because of this, alpha particle sources are usually not dangerous if outside the body, but are quite hazardous if ingested or inhaled (see the Chemistry in Everyday Life feature on Radon Exposure).',
  '因此 α 粒子源在体外通常并不危险，但若摄入或吸入则相当危险（见关于氡暴露的“生活中的化学”专栏）。'),
 ('Beta particles will pass through a hand, or a thin layer of material like paper or wood, but are stopped by a thin layer of metal.',
  'β 粒子可穿过手掌或纸、木等薄层材料，但会被薄金属层阻挡。'),
 ('Gamma radiation is very penetrating and can pass through a thick layer of most materials.',
  'γ 辐射穿透力很强，可穿过大多数材料的厚层。'),
 ('Some high-energy gamma radiation is able to pass through a few feet of concrete.',
  '某些高能 γ 辐射甚至能穿过数英尺厚的混凝土。'),
 ('Certain dense, high atomic number elements (such as lead) can effectively attenuate gamma radiation with thinner material and are used for shielding.',
  '某些高密度、高原子序数元素（如铅）可用较薄材料有效衰减 γ 辐射，因而用作屏蔽材料。'),
 ('The ability of various kinds of emissions to cause ionization varies greatly, and some particles have almost no tendency to produce ionization.',
  '不同发射物引起电离的能力差别很大，有些粒子几乎不产生电离。'),
 ('Alpha particles have about twice the ionizing power of fast-moving neutrons, about 10 times that of β particles, and about 20 times that of γ rays and X-rays.',
  'α 粒子的电离能力约为快中子的 2 倍、β 粒子的 10 倍、γ 射线和 X 射线的 20 倍。'),
])
F('CNX_Chem_21_06_Penetrate',
 '图示不同类型辐射穿透物质的能力。由弱到强依次为 α &lt; β &lt; 中子 &lt; γ。',
 'α、β、中子、γ 四种辐射依次穿透纸张、金属板、混凝土的示意图。')
zh['blk-00005']='<h4 data-type="title">氡暴露</h4>'
D('fs-idp5928944',[
 ('For many people, one of the largest sources of exposure to radiation is from radon gas (Rn-222).',
  '对许多人而言，辐射暴露的最大来源之一是氡气（Rn-222）。'),
 ('Radon-222 is an α emitter with a half–life of 3.82 days.',
  '氡-222 是半衰期 3.82 天的 α 放射源。'),
 ('It is one of the products of the radioactive decay series of U-238 (','它是 U-238 放射性衰变系的产物之一（'),
 ('Figure 21.9','图 21.9'),
 ('), which is found in trace amounts in soil and rocks.',
  '），铀在土壤和岩石中痕量存在。'),
 ('The radon gas that is produced slowly escapes from the ground and gradually seeps into homes and other structures above.',
  '生成的氡气缓慢逸出地面，逐渐渗入上方住宅及其他建筑。'),
 ('Since it is about eight times more dense than air, radon gas accumulates in basements and lower floors, and slowly diffuses throughout buildings (',
  '由于密度约为空气的 8 倍，氡气积聚在地下室和低层，并缓慢扩散至整栋建筑（'),
 ('Figure 21.34','图 21.34'),
 (').','）。'),
])
F('CNX_Chem_21_06_RadonExpos',
 '氡-222 从含铀-238（氡的母体）的岩石中渗入房屋及其他建筑。氡经混凝土基础与地下室地面裂缝、石砌或多孔煤渣砌块基础以及水管、煤气管开口进入。',
 '氡气从含铀土壤岩石经地基裂缝渗入地下室与房屋的示意图。')
zh['blk-00007']='<h3 data-type="title">辐射暴露的测量</h3>'
z=by['fs-idm3484976']
z=z.replace('Several different devices are used to detect and measure radiation, including Geiger counters, scintillation counters (scintillators), and radiation dosimeters (',
 '用于探测和测量辐射的仪器有多种，包括盖革计数器、闪烁计数器（闪烁体）和辐射剂量计（')
z=z.replace('Figure 21.35','图 21.35')
z=z.replace('). Probably the best-known radiation instrument, the ','）。最知名的辐射仪器大概要数')
z=z.replace('Geiger counter','盖革计数器')
z=z.replace(' (also called the Geiger-Müller counter) detects and measures radiation.','（也称盖革—米勒计数器），它可探测并测量辐射。')
z=z.replace('Radiation causes the ionization of the gas in a Geiger-Müller tube.','辐射使盖革—米勒管内的气体电离。')
z=z.replace('The rate of ionization is proportional to the amount of radiation.','电离速率与辐射量成正比。')
z=z.replace('A scintillation counter','闪烁计数器')
z=z.replace(' contains a scintillator—a material that emits light (luminesces) when excited by ionizing radiation—and a sensor that converts the light into an electric signal.',
 '包含闪烁体（受电离辐射激发时发光）以及将光转换为电信号的传感器。')
z=z.replace('Radiation dosimeters','辐射剂量计')
z=z.replace(' also measure ionizing radiation and are often used to determine personal radiation exposure.',
 '同样测量电离辐射，常用于确定个人辐射暴露量。')
z=z.replace('Commonly used types are electronic, film badge, thermoluminescent, and quartz fiber dosimeters.',
 '常用类型有电子式、胶片徽章式、热释光式和石英纤维式剂量计。')
zh['fs-idm3484976']=z
F('CNX_Chem_21_06_Monitors',
 '诸如 (a) 盖革计数器、(b) 闪烁体和 (c) 剂量计等装置可用于测量辐射。（c 图来源：“osaMu”/Wikimedia Commons 作品改编）',
 '盖革计数器、闪烁探测器与个人剂量计的照片。')
z=by['fs-idp31333632']
z=z.replace('A variety of units are used to measure various aspects of radiation (','有多种单位用于衡量辐射的不同方面（')
z=z.replace('Figure 21.36','图 21.36')
z=z.replace('). The SI unit for rate of radioactive decay is the ','）。放射性衰变速率的国际单位制（SI）单位是')
z=z.replace('becquerel (Bq)','贝可勒尔（Bq）')
z=z.replace(', with 1 Bq = 1 disintegration per second.',', 1 Bq = 每秒 1 次衰变。')
z=z.replace('curie (Ci)','居里（Ci）').replace('millicurie (mCi)','毫居里（mCi）')
z=z.replace(' are much larger units and are frequently used in medicine (1 curie = 1 Ci = 3.7 ',' 是更大的单位，常用于医学（1 居里 = 1 Ci = 3.7 ')
z=z.replace(' disintegrations per second).',' 次衰变每秒）。')
z=z.replace('The SI unit for measuring radiation dose is the ','衡量辐射剂量的 SI 单位是')
z=z.replace('gray (Gy)','戈瑞（Gy）')
z=z.replace(', with 1 Gy = 1 J of energy absorbed per kilogram of tissue.',', 1 Gy = 每千克组织吸收 1 焦耳能量。')
z=z.replace('In medical applications, the ','医学应用中更常用')
z=z.replace('radiation absorbed dose (rad)','辐射吸收剂量（rad）')
z=z.replace(' is more often used (1 rad = 0.01 Gy; 1 rad results in the absorption of 0.01 J/kg of tissue).',
 '：1 rad = 0.01 Gy，即每千克组织吸收 0.01 J。')
z=z.replace('The SI unit measuring tissue damage caused by radiation is the ','衡量辐射所致组织损伤的 SI 单位是')
z=z.replace('sievert (Sv)','希沃特（Sv）')
z=z.replace('. This takes into account both the energy and the biological effects of the type of radiation involved in the radiation dose.',
 '，它同时考虑辐射剂量中所涉辐射的能量及其生物效应。')
z=z.replace('The ','')
z=z.replace('roentgen equivalent for man (rem)','人体伦琴当量（rem）')
z=z.replace(' is the unit for radiation damage that is used most frequently in medicine (100 rem = 1 Sv).',
 '是医学中最常用的辐射损伤单位：100 rem = 1 Sv。')
z=z.replace('Note that the tissue damage units (rem or Sv) includes the energy of the radiation dose (rad or Gy) along with a biological factor referred to as the ',
 '注意，组织损伤单位（rem 或 Sv）包含辐射剂量能量（rad 或 Gy）以及称为')
z=z.replace('relative biological effectiveness','相对生物效应')
z=z.replace(' (RBE) that is an approximate measure of the relative damage done by the radiation. These are related by:',
 '（RBE）的生物因子，它近似衡量辐射造成的相对损伤。二者关系为：')
zh['fs-idp31333632']=z
D('fs-idp192182752',[
 ('with RBE approximately 10 for α radiation, 2(+) for protons and neutrons, and 1 for β and γ radiation.',
  '其中 α 辐射的 RBE 约为 10，质子和中子约为 2（或更高），β 和 γ 辐射为 1。'),
])
F('CNX_Chem_21_06_Exposure1',
 '不同单位分别用于衡量放射源的发射速率、从源吸收的能量以及被吸收辐射造成的损伤程度。',
 '展示活度、吸收剂量和等效剂量三类辐射单位及其关系的示意图。')
zh['blk-00009']='<h4 data-type="title">辐射测量单位</h4>'
zh['fs-idp36142832']=by['fs-idp36142832'].replace('>Table 21.4<','>表 21.4<').replace(' summarizes the units used for measuring radiation.',' 汇总了用于测量辐射的单位。')
D('fs-idp3417984',[
 ('>Measurement Purpose<','>测量目的<'),('>Unit<','>单位<'),('>Quantity Measured<','>测量量<'),('>Description<','>说明<'),
 ('>activity of source<','>源活度<'),
 ('>becquerel (Bq)<','>贝可勒尔（Bq）<'),
 ('>radioactive decays or emissions<','>放射性衰变或发射<'),
 ('>amount of sample that undergoes 1 decay/second<','>每秒发生 1 次衰变的样品量<'),
 ('>curie (Ci)<','>居里（Ci）<'),
 ('>amount of sample that undergoes 3.7 ','>每秒发生 3.7 '),
 ('> decays/second<','> 次衰变的样品量<'),
 ('>absorbed dose<','>吸收剂量<'),
 ('>gray (Gy)<','>戈瑞（Gy）<'),
 ('>energy absorbed per kg of tissue<','>每千克组织吸收的能量<'),
 ('>1 Gy = 1 J/kg tissue<','>1 Gy = 1 J/kg 组织<'),
 ('>radiation absorbed dose (rad)<','>辐射吸收剂量（rad）<'),
 ('>1 rad = 0.01 J/kg tissue<','>1 rad = 0.01 J/kg 组织<'),
 ('>biologically effective dose<','>生物有效剂量<'),
 ('>sievert (Sv)<','>希沃特（Sv）<'),
 ('>tissue damage<','>组织损伤<'),
 ('>Sv = RBE ','>Sv = RBE '),
 ('>roentgen equivalent for man (rem)<','>人体伦琴当量（rem）<'),
 ('>Rem = RBE ','>Rem = RBE '),
])
zh['blk-00011']='<h4 data-type="title">辐射量</h4>'
D('fs-idp3193824',[('(b) What is its activity in Ci?','(b) 以 Ci 表示的活度是多少？')])
zh['blk-00013']='<h4 data-type="title">解答</h4>'
D('fs-idm5761440',[('And to convert this to decays per second:','再将其换算为每秒衰变数：')])
zh['fs-idm27725120']=by['fs-idm27725120'].replace('(a) Since 1 Bq = ','(a) 由于 1 Bq = ').replace(' the activity in Becquerel (Bq) is:','，以贝可勒尔（Bq）表示的活度为：')
zh['fs-idm4470064']=by['fs-idm4470064'].replace('(b) Since 1 Ci = ','(b) 由于 1 Ci = ').replace(' the activity in curie (Ci) is:','，以居里（Ci）表示的活度为：')
zh['blk-00015']='<h4 data-type="title">检验你的学习</h4>'
zh['blk-00017']='<h3 data-type="title">长期辐射暴露对人体健康的影响</h3>'
z=by['fs-idp3766208']
z=z.replace('As shown in ','如图').replace('Figure 21.37','21.37').replace(', the average person is exposed to background radiation','所示，普通人会受到本底辐射照射')
z=z.replace('including cosmic rays from the sun and radon from uranium in the ground (see the Chemistry in Everyday Life feature on Radon Exposure); radiation from medical exposure, including CAT scans, radioisotope tests, X-rays, and so on; and small amounts of radiation from other human activities, such as airplane flights (which are bombarded by increased numbers of cosmic rays in the upper atmosphere), radioactivity from consumer products, and a variety of radionuclides that enter our bodies when we breathe (for example, carbon-14) or through the food chain (for example, potassium-40, strontium-90, and iodine-131).',
 '，包括来自太阳的宇宙射线和地下铀产生的氡（见关于氡暴露的“生活中的化学”专栏）；来自医疗照射的辐射，包括 CT 扫描、放射性同位素检查、X 射线等；以及来自其他人类活动的少量辐射，如乘飞机（高层大气中宇宙射线增多）、消费品的放射性，以及通过呼吸（如碳-14）或食物链（如钾-40、锶-90 和碘-131）进入体内的多种放射性核素。')
zh['fs-idp3766208']=z
F('CNX_Chem_21_06_Exposure2',
 '美国人均年辐射暴露总量约 620 mrem。图中条形图显示各种来源及其相对份额。（来源：美国核管理委员会）',
 '显示美国人均年辐射暴露各来源占比的柱状图。')
D('fs-idp111220720',[
 ('A short-term, sudden dose of a large amount of radiation can cause a wide range of health effects, from changes in blood chemistry to death.',
  '短期内突然受到大剂量辐射可引起从血液化学成分变化到死亡等一系列健康效应。'),
 ('Short-term exposure to tens of rems of radiation will likely cause very noticeable symptoms or illness; a dose of about 500 rems is estimated to have a 50% probability of causing the death of the victim within 30 days of exposure.',
  '短期暴露于数十雷姆辐射很可能引起明显症状或疾病；约 500 雷姆的剂量估计有 50% 概率导致受照者在 30 天内死亡。'),
 ('Exposure to radioactive emissions has a cumulative effect on the body during a person’s lifetime, which is another reason why it is important to avoid any unnecessary exposure to radiation.',
  '放射性发射对人体的影响在一生中具有累积效应，这也是避免任何不必要辐射暴露的另一重要原因。'),
 ('Health effects of short-term exposure to radiation are shown in ','短期辐射暴露的健康效应列于'),
 ('Table 21.5','表 21.5'),
 ('.</p>','。<\/p>'),
])
D('fs-idp167827232',[
 ('>Exposure (rem)<','>暴露量（rem）<'),('>Health Effect<','>健康效应<'),('>Time to Onset (without treatment)<','>发作时间（未治疗）<'),
 ('>changes in blood chemistry<','>血液化学成分变化<'),('>nausea<','>恶心<'),('>fatigue<','>疲劳<'),
 ('>vomiting<','>呕吐<'),('>hair loss<','>脱发<'),('>diarrhea<','>腹泻<'),('>hemorrhage<','>出血<'),
 ('>possible death<','>可能死亡<'),('>within 2 months<','>2 个月内<'),
 ('>destruction of intestinal lining<','>肠黏膜破坏<'),('>internal bleeding<','>内出血<'),
 ('>damage to central nervous system<','>中枢神经系统损伤<'),('>loss of consciousness;<','>意识丧失；<'),
 ('>minutes<','>数分钟<'),('>hours to days<','>数小时至数天<'),
])
zh['blk-00019']='<h3 data-type="title">脚注</h3>'
zh['blk-00021']='<ul data-list-type="bulleted" data-bullet-style="none"><li id="fs-idp14871472" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref2">2</a><span data-type="footnote-ref-content">来源：美国环境保护署</span></li></ul>'
finish(slug,'辐射的生物效应',zh)
