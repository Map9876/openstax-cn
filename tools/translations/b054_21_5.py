# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0,'tools/translations')
from b054_core import tr, fig, common, finish, load_page

slug='21-5-uses-of-radioisotopes'
d=load_page(slug); by={b['id']:b['en'] for b in d['blocks']}
zh=common(slug,'21.5','放射性同位素的用途',['列举放射性同位素的常见应用'],
 '15be4435-4470-4cb9-b6ce-fdb871aba9f1')
zh['title-'+slug]='<h2 data-type="document-title"><span class="os-number">21</span> <span class="os-text">21.5 放射性同位素的用途</span></h2>'

def P(bid,pairs): zh[bid]=tr(by[bid],pairs)
def F(bid,cap,alt=None): zh[bid]=fig(by[bid],cap,alt)

P('fs-idp54341648',[
 ('Radioactive isotopes have the same chemical properties as stable isotopes of the same element, but they emit radiation, which can be detected.',
  '放射性同位素与同一元素的稳定同位素化学性质相同，但会放出可探测的辐射。'),
 ('If we replace one (or more) atom(s) with radioisotope(s) in a compound, we can track them by monitoring their radioactive emissions.',
  '若将化合物中的一个（或多个）原子替换为放射性同位素，就可通过监测其放射性发射来追踪它们。'),
 ('This type of compound is called a ','这类化合物称为'),
 ('radioactive tracer','放射性示踪剂'),
 (' (or ','（或'),
 ('radioactive label','放射性标记物'),
 (' ). Radioisotopes are used to follow the paths of biochemical reactions or to determine how a substance is distributed within an organism.',
  '）。放射性同位素用于追踪生化反应的途径，或确定某种物质在生物体内的分布。'),
 ('Radioactive tracers are also used in many medical applications, including both diagnosis and treatment.',
  '放射性示踪剂还广泛用于诊断和治疗等医学应用。'),
 ('They are used to measure engine wear, analyze the geological formation around oil wells, and much more.',
  '它们还可用于测量发动机磨损、分析油井周围地质构造等许多方面。'),
])
P('eip-608',[
 ('Radioimmunossays (RIA), for example, rely on radioisotopes to detect the presence and/or concentration of certain antigens.',
  '例如，放射免疫分析（RIA）依靠放射性同位素检测特定抗原的存在和/或浓度。'),
 ('Developed by Rosalyn Sussman Yalow and Solomon Berson in the 1950s, the technique is known for extreme sensitivity, meaning that it can detect and measure very small quantities of a substance.',
  '该技术由罗莎琳·萨斯曼·耶洛和所罗门·伯森于 20 世纪 50 年代开发，以极高灵敏度著称，能够检测并测定极微量的物质。'),
 ('Prior to its discovery, most similar detection relied on large enough quantities to produce visible outcomes.',
  '在它出现之前，大多数类似检测都依赖足够大的量以产生可见结果。'),
 ('RIA revolutionized and expanded entire fields of study, most notably endocrinology, and is commonly used in narcotics detection, blood bank screening, early cancer screening, hormone measurement, and allergy diagnosis.',
  'RIA 彻底革新并拓展了多个研究领域，尤其是内分泌学，现常用于毒品检测、血库筛查、癌症早期筛查、激素测定和过敏诊断。'),
 ('Based on her significant contribution to medicine, Yalow received a Nobel Prize, making her the second woman to be awarded the prize for medicine.',
  '由于对医学的杰出贡献，耶洛获得诺贝尔奖，成为第二位获诺贝尔生理学或医学奖的女性。'),
])
P('fs-idp247341312',[
 ('Radioisotopes have revolutionized medical practice (see ','放射性同位素彻底革新了医疗实践（见'),
 ('Appendix M','附录 M'),
 (' ), where they are used extensively. Over 10 million nuclear medicine procedures and more than 100 million nuclear medicine tests are performed annually in the United States.',
  '），在医学中应用广泛。美国每年实施超过 1000 万例核医学诊疗程序和 1 亿多次核医学检验。'),
 ('Four typical examples of radioactive tracers used in medicine are technetium-99 (','医学中常用的四种放射性示踪剂实例为锝-99（'),
 (' ), thallium-201 (','）、铊-201（'),
 (' ), iodine-131 (','）、碘-131（'),
 (' ), and sodium-24 (','）和钠-24（'),
 (' ). Damaged tissues in the heart, liver, and lungs absorb certain compounds of technetium-99 preferentially.',
  '）。心脏、肝脏和肺部的受损组织会优先吸收某些锝-99 化合物。'),
 ('After it is injected, the location of the technetium compound, and hence the damaged tissue, can be determined by detecting the γ rays emitted by the Tc-99 isotope.',
  '注射后，通过探测 Tc-99 同位素放出的 γ 射线即可确定锝化合物的位置，从而定位受损组织。'),
 ('Thallium-201 (','铊-201（'),
 (' ) becomes concentrated in healthy heart tissue, so the two isotopes, Tc-99 and Tl-201, are used together to study heart tissue.',
  '）集中在健康心肌组织中，因此 Tc-99 与 Tl-201 两种同位素常联合用于研究心脏组织。'),
 ('Iodine-131 concentrates in the thyroid gland, the liver, and some parts of the brain.',
  '碘-131 富集于甲状腺、肝脏及脑的某些部位。'),
 ('It can therefore be used to monitor goiter and treat thyroid conditions, such as Grave’s disease, as well as liver and brain tumors.',
  '因此可用于监测甲状腺肿、治疗格雷夫斯病等甲状腺疾病以及肝、脑肿瘤。'),
 ('Salt solutions containing compounds of sodium-24 are injected into the bloodstream to help locate obstructions to the flow of blood.',
  '将含钠-24 化合物的盐溶液注入血流，可帮助定位血流阻塞部位。'),
])
F('CNX_Chem_21_05_Thallium',
 '给患者注射铊-201 后再进行负荷试验，使医务人员能够直观分析心脏功能与血流。（来源：“Blue0ctane”/Wikimedia Commons 作品改编）',
 '接受铊-201 注射并进行心脏负荷试验的患者及心肌灌注显像。')
P('fs-idp117263328',[
 ('Radioisotopes used in medicine typically have short half-lives—for example, the ubiquitous Tc-99m has a half-life of 6.01 hours.',
  '医学所用放射性同位素通常半衰期较短——例如广泛使用的 Tc-99m 半衰期仅 6.01 小时。'),
 ('This makes Tc-99m essentially impossible to store and prohibitively expensive to transport, so it is made on-site instead.',
  '这使 Tc-99m 几乎无法储存、运输成本高昂，因此只能在现场制备。'),
 ('Hospitals and other medical facilities use Mo-99 (which is primarily extracted from U-235 fission products) to generate Tc-99.',
  '医院和其他医疗机构使用 Mo-99（主要从 U-235 裂变产物中提取）来产生 Tc-99。'),
 ('Mo-99 undergoes β decay with a half-life of 66 hours, and the Tc-99 is then chemically extracted (',
  'Mo-99 经 β 衰变（半衰期 66 小时）生成 Tc-99，随后用化学方法提取（'),
 ('Figure 21.25','图 21.25'),
 (' ). The parent nuclide Mo-99 is part of a molybdate ion, ','）。母核素 Mo-99 是钼酸根离子 '),
 (' ; when it decays, it forms the pertechnetate ion, ',' 的一部分；衰变后生成高锝酸根离子 '),
 (' . These two water-soluble ions are separated by column chromatography, with the higher charge molybdate ion adsorbing onto the alumina in the column, and the lower charge pertechnetate ion passing through the column in the solution.',
  '。这两种水溶性离子通过柱色谱分离：电荷较高的钼酸根吸附在柱内氧化铝上，电荷较低的高锝酸根则随溶液流出色谱柱。'),
 ('A few micrograms of Mo-99 can produce enough Tc-99 to perform as many as 10,000 tests.',
  '几微克 Mo-99 即可产生足够进行多达 10,000 次检查的 Tc-99。'),
])
F('CNX_Chem_21_05_Tc-99',
 '(a) 首台 Tc-99m 发生器（约 1958 年）用于将 Tc-99 与 Mo-99 分离。',
 'Tc-99m 发生器及格雷夫斯病患者颈部 Tc-99 扫描图。')
# 单独处理含 MathML 的图注（保留数学标记）
cap=re.search(r'<span class="os-caption">([\s\S]*?)</span>',by['CNX_Chem_21_05_Tc-99']).group(1)
cap_zh='(a) 首台 Tc-99m 发生器（约 1958 年）用于将 Tc-99 从 Mo-99 中分离。钼酸根被柱内基质截留，而高锝酸根流经色谱柱并被收集。(b) 该颈部扫描使用 Tc-99 检查格雷夫斯病患者，显示 Tc-99 高浓度聚集的位置。（a 图来源：美国能源部；b 图来源：“MBq”/Wikimedia Commons 作品改编）'
zh['CNX_Chem_21_05_Tc-99']=by['CNX_Chem_21_05_Tc-99'].replace(cap,cap_zh,1).replace('<span class="os-title-label">Figure </span>','<span class="os-title-label">图 </span>')
P('fs-idp240963344',[
 ('Radioisotopes can also be used, typically in higher doses than as a tracer, as treatment.',
  '放射性同位素也可用于治疗，通常剂量高于示踪剂用量。'),
 ('Radiation therapy is the use of high-energy radiation to damage the DNA of cancer cells, which kills them or keeps them from dividing (',
  '放射治疗是利用高能辐射损伤癌细胞 DNA，从而杀死癌细胞或阻止其分裂（'),
 ('Figure 21.26','图 21.26'),
 (' ). A cancer patient may receive external beam radiation therapy delivered by a machine outside the body, or internal radiation therapy (brachytherapy) from a radioactive substance that has been introduced into the body.',
  '）。癌症患者可接受由体外设备给予的外照射放疗，或将放射性物质引入体内进行内照射放疗（近距离治疗）。'),
 ('Note that chemotherapy is similar to internal radiation therapy in that the cancer treatment is injected into the body, but differs in that chemotherapy uses chemical rather than radioactive substances to kill the cancer cells.',
  '注意，化学疗法与内照射放疗相似之处在于都将治疗物质注入体内，但区别在于化疗使用化学物质而非放射性物质来杀死癌细胞。'),
])
F('CNX_Chem_21_05_RadTherapy',
 '(a) 漫画展示用于癌症治疗的钴-60 治疗机。(b) 示意图显示 Co-60 治疗机的机架如何沿弧线旋转，将辐射聚焦于目标区域（肿瘤），同时尽量减少穿过邻近区域的辐射。',
 '钴-60 癌症治疗机及机架旋转聚焦肿瘤的示意图。')
P('fs-idp202530192',[
 ('Cobalt-60 is a synthetic radioisotope produced by the neutron activation of Co-59, which then undergoes β decay to form Ni-60, along with the emission of γ radiation. The overall process is:',
  '钴-60 是由 Co-59 经中子活化制得的人造放射性同位素，随后经 β 衰变生成 Ni-60 并放出 γ 辐射。总过程为：'),
])
P('fs-idp130664688',[
 ('The overall decay scheme for this is shown graphically in ','其总衰变方案如图'),
 ('Figure 21.27','21.27'),
 (' .',' 所示。'),
])
F('CNX_Chem_21_05_Co60Decay','Co-60 经历一系列放射性衰变，放出的 γ 辐射用于放射治疗。','Co-60 经 β 衰变至 Ni-60 激发态再放出 γ 射线的衰变纲图。')
P('fs-idp115972800',[
 ('Radioisotopes are used in diverse ways to study the mechanisms of chemical reactions in plants and animals.',
  '放射性同位素以多种方式用于研究动植物体内化学反应的机理。'),
 ('These include labeling fertilizers in studies of nutrient uptake by plants and crop growth, investigations of digestive and milk-producing processes in cows, and studies on the growth and metabolism of animals and plants.',
  '包括在植物养分吸收与作物生长研究中标记肥料、研究奶牛的消化与产乳过程，以及研究动植物的生长与代谢。'),
])
P('fs-idm4363456',[
 ('For example, the radioisotope C-14 was used to elucidate the details of how photosynthesis occurs. The overall reaction is:',
  '例如，放射性同位素 C-14 曾用于阐明光合作用的具体过程。总反应为：'),
])
P('fs-idp103955008',[
 ('but the process is much more complex, proceeding through a series of steps in which various organic compounds are produced.',
  '但实际过程复杂得多，需经过一系列步骤并生成多种有机化合物。'),
 ('In studies of the pathway of this reaction, plants were exposed to CO','为研究该反应途径，将植物置于含高浓度 '),
 (' containing a high concentration of ',' 的 CO'),
 (' . At regular intervals, the plants were analyzed to determine which organic compounds contained carbon-14 and how much of each compound was present.',
  ' 环境中，定期分析植物，确定哪些有机化合物含有碳-14 及各自含量。'),
 ('From the time sequence in which the compounds appeared and the amount of each present at given time intervals, scientists learned more about the pathway of the reaction.',
  '根据各化合物出现的时间顺序及特定时间间隔的含量，科学家进一步认识了这一反应途径。'),
])
# 精确重建 fs-idp103955008（跨 MathML）
z=by['fs-idp103955008']
z=z.replace('but the process is much more complex, proceeding through a series of steps in which various organic compounds are produced.',
 '但实际过程复杂得多，需经过一系列步骤并生成多种有机化合物。')
z=z.replace('In studies of the pathway of this reaction, plants were exposed to CO',
 '为研究该反应途径，将植物置于含高浓度 ')
z=z.replace(' containing a high concentration of ',' 的 CO')
z=z.replace(' . At regular intervals, the plants were analyzed to determine which organic compounds contained carbon-14 and how much of each compound was present.',
 ' 环境中，定期分析植物，确定哪些有机化合物含有碳-14 及各自含量。')
z=z.replace('From the time sequence in which the compounds appeared and the amount of each present at given time intervals, scientists learned more about the pathway of the reaction.',
 '根据各化合物出现的时间顺序及特定时间间隔的含量，科学家进一步认识了这一反应途径。')
zh['fs-idp103955008']=z
P('fs-idp7560688',[
 ('Commercial applications of radioactive materials are equally diverse (','放射性材料的商业应用同样多种多样（'),
 ('Figure 21.28','图 21.28'),
 (' ). They include determining the thickness of films and thin metal sheets by exploiting the penetration power of various types of radiation.',
  '）。包括利用不同类型辐射的穿透能力测定薄膜和薄金属板的厚度。'),
 ('Flaws in metals used for structural purposes can be detected using high-energy gamma rays from cobalt-60 in a fashion similar to the way X-rays are used to examine the human body.',
  '可用钴-60 放出的高能 γ 射线探测结构用金属中的缺陷，方式类似于用 X 射线检查人体。'),
 ('In one form of pest control, flies are controlled by sterilizing male flies with γ radiation so that females breeding with them do not produce offspring.',
  '一种害虫防治方法是利用 γ 辐射使雄性苍蝇绝育，使其与雌蝇交配后不产生后代。'),
 ('Many foods are preserved by radiation that kills microorganisms that cause the foods to spoil.',
  '许多食品可通过辐照保存，辐射杀死导致食品腐败的微生物。'),
])
F('CNX_Chem_21_05_UsesOfRad',
 '辐射的常见商业用途包括 (a) 机场行李 X 射线检查和 (b) 食品保鲜。（a 图来源：美国海军部作品改编；b 图来源：美国农业部）',
 '机场行李 X 射线检查与食品辐照保鲜照片。')
P('fs-idp105479248',[
 ('Americium-241, an α emitter with a half-life of 458 years, is used in tiny amounts in ionization-type smoke detectors (',
  '镅-241 是半衰期 458 年的 α 放射源，以极微量用于离子式烟雾报警器（'),
 ('Figure 21.29','图 21.29'),
 (' ). The α emissions from Am-241 ionize the air between two electrode plates in the ionizing chamber.',
  '）。Am-241 放出的 α 粒子使电离室中两块电极板之间的空气电离。'),
 ('A battery supplies a potential that causes movement of the ions, thus creating a small electric current.',
  '电池提供电势使离子定向移动，从而形成微小电流。'),
 ('When smoke enters the chamber, the movement of the ions is impeded, reducing the conductivity of the air.',
  '当烟雾进入电离室时，离子运动受阻，空气导电性下降。'),
 ('This causes a marked drop in the current, triggering an alarm.',
  '电流显著下降，从而触发警报。'),
])
F('CNX_Chem_21_05_SmokeAlarm',
 '烟雾报警器内部，Am-241 放出 α 粒子使空气电离，产生微小电流。发生火灾时，烟雾颗粒阻碍离子流动，使电流减小并触发警报。（a 图来源：“Muffet”/Wikimedia Commons 作品改编）',
 '离子式烟雾报警器内部结构及烟雾阻碍离子流的示意图。')
finish(slug,'放射性同位素的用途',zh)
