# -*- coding: utf-8 -*-
"""D36-117 AP® 标准对照表逐格人工精译，缺省单元格由通用引擎回退。"""
import html as H, re
from d36_117_dict import TABLE_CELLS

LABELS = {
 'Big Idea': '大观念', 'Topic': '主题', 'Learning Objective': '学习目标',
 'Essential Knowledge': '必备知识', 'Science Practice': '科学实践',
}

# 单元格内精确文本/HTML -> 中文；键为纯文本（忽略标签）或原始 HTML
CELLS = {
 # 大观念 / 主题 / 科学实践
 '2. Energetics: Biological systems use energy and molecular building blocks to grow, reproduce, and maintain dynamic homeostasis.':
  '2. 能量学：生物系统利用能量与分子构件生长、繁殖并维持动态稳态。',
 '2.Energetics: Biological systems use energy and molecular building blocks to grow, reproduce, and maintain dynamic homeostasis.':
  '2. 能量学：生物系统利用能量与分子构件生长、繁殖并维持动态稳态。',
 '3. Information Storage and Transmission: Living systems store, retrieve, transmit, and respond to information essential to life processes.':
  '3. 信息储存与传递：生命系统储存、提取、传递并响应对生命过程至关重要的信息。',
 '1. Evolution: The process of evolution drives the diversity and unity of life.':
  '1. 演化：演化过程驱动生命的多样性与统一性。',
 '3.5 Cellular Respiration': '3.5 细胞呼吸',
 '4.4 Feedback': '4.4 反馈',
 '3.4 Photosynthesis': '3.4 光合作用',
 '4.1 Cell Communication': '4.1 细胞通讯',
 '4.2 Introduction to Signal Transduction': '4.2 信号转导导论',
 '4.3 Signal Transduction Pathways': '4.3 信号转导通路',
 '4.5 Cell Cycle': '4.5 细胞周期',
 '4.6 Regulation of Cell Cycle': '4.6 细胞周期的调控',
 '7.7 Common Ancestry': '7.7 共同祖先',
 'Cell Communication': '细胞通讯',
 '1.B Concept Explanation- Explain biological concepts and processes.':
  '1.B 概念解释——解释生物学概念与过程。',
 '1.A Concept Explanation- Describe biological concepts and processes.':
  '1.A 概念解释——描述生物学概念与过程。',
 '6.E Predict the causes of a change in, or disruption to, one or more components in a biological system.':
  '6.E 预测生物系统中一个或多个组分发生变化或受到破坏的原因。',
 '6.B Argumentation- Support a claim with evidence from biological principles, concepts, processes, and data.':
  '6.B 论证——依据生物学原理、概念、过程与数据为论断提供证据支持。',
 '6.B Argmentation- Support a claim with evidence from biological principles, concepts, processes, and data.':
  '6.B 论证——依据生物学原理、概念、过程与数据为论断提供证据支持。',
 '6.C Argumentation- Provide reasoning to justify a claim by connecting evidence to biological theories.':
  '6.C 论证——通过将证据与生物学理论相联系，为论断提供推理依据。',
 # 第 7 章
 '3.5.B Explain how cells obtain energy from biological macromolecules in order to power cellular functions.<span data-type="newline"><br></span>\n\nExclusion Statement- Memorization of the steps in glycolysis and the Krebs cycle, and of the structures of the molecules and the names of the enzymes involved, is beyond the scope of this course and the AP<sup>®</sup> Exam.':
  '3.5.B 解释细胞如何从生物大分子获取能量以驱动细胞功能。<span data-type="newline"><br></span>\n\n排除说明——记住糖酵解与克雷布斯循环的步骤、相关分子的结构及酶的名称，超出本课程与 AP<sup>®</sup> 考试的范围。',
 '3.5.B.6 Fermentation allows glycolysis to proceed in the absence of oxygen and produces organic molecules such as alcohol and lactic acid.':
  '3.5.B.6 发酵使糖酵解能够在无氧条件下继续进行，并产生醇与乳酸等有机分子。',
 '3.5.A Describe the processes and structural features of mitochondria that allow organisms to use energy stored in biological macromolecules.':
  '3.5.A 描述线粒体中使生物能够利用生物大分子所储存能量的过程与结构特征。',
 '3.5.A.1 Cellular respiration uses energy from biological macromolecules to synthesize ATP. Respiration and fermentation are characteristics of all forms of life.':
  '3.5.A.1 细胞呼吸利用生物大分子中的能量合成 ATP。呼吸与发酵是各种生命形式的共同特征。',
 '4.4.A Explain how positive and negative feedback helps maintain homeostasis':
  '4.4.A 解释正反馈与负反馈如何帮助维持稳态',
 '4.4.A.1 Organisms use feedback mechanisms to maintain their internal environments in response to internal and external changes.<span data-type="newline"><br></span>\ni. Negative feedback mechanisms maintain homeostasis by reducing the initial stimulus to regulate physiological processes. If a system is perturbed or disrupted, negative feedback mechanisms return the system back to its target setpoint. These processes operate at the molecular, cellular, and organismal levels.<span data-type="newline"><br></span>\nii. Positive feedback mechanisms amplify responses and processes in biological organisms. The variable initiating the response is moved further away from the initial set point. Amplification occurs when the stimulus is further intensified, which, in turn, initiates an additional response that produces system change.':
  '4.4.A.1 生物体利用反馈机制维持内部环境，以响应内部与外部变化。<span data-type="newline"><br></span>\ni. 负反馈机制通过减弱初始刺激来调节生理过程，从而维持稳态。若系统受到扰动或破坏，负反馈机制会使系统回到目标设定点。这些过程在分子、细胞与个体层次上发挥作用。<span data-type="newline"><br></span>\nii. 正反馈机制放大生物体的应答与过程，使引发应答的变量进一步偏离初始设定点。当刺激被进一步加强时即发生放大，进而引发额外应答并使系统发生变化。',
 # 第 8 章
 '3.4.A Describe the photosynthetic processes and structural features of the chloroplast that allow organisms to capture and store energy. Exclusion Statement- Memorization of the steps in the Calvin cycle, the structure of the molecules, and the names of the enzymes involved, with the exception of ATP synthase, is beyond the scope of this course and the AP<sup>®</sup> Exam.':
  '3.4.A 描述使生物能够捕获并储存能量的光合作用过程与叶绿体结构特征。排除说明——记住卡尔文循环的步骤、分子结构及相关酶的名称（ATP 合酶除外），超出本课程与 AP<sup>®</sup> 考试的范围。',
 '3.4.A Describe the photosynthetic processes and structural features of the chloroplast that allow organisms to capture and store energy.<span data-type="newline"><br></span>\nExclusion Statement- Memorization of the steps in the Calvin cycle, the structure of the molecules, and the names of the enzymes involved, with the exception of ATP synthase, is beyond the scope of this course and the AP<sup>®</sup> Exam.':
  '3.4.A 描述使生物能够捕获并储存能量的光合作用过程与叶绿体结构特征。<span data-type="newline"><br></span>\n排除说明——记住卡尔文循环的步骤、分子结构及相关酶的名称（ATP 合酶除外），超出本课程与 AP<sup>®</sup> 考试的范围。',
 '3.4.A.1 Photosynthesis is the series of reactions that use carbon dioxide (CO<sub>2</sub>), water (H<sub>2</sub>O), and light energy to make carbohydrates and oxygen (O<sub>2</sub>).<span data-type="newline"><br></span>\ni. Photosynthetic organisms capture energy from the sun and produce sugars that can be used in biological processes or stored.':
  '3.4.A.1 光合作用是利用二氧化碳（CO<sub>2</sub>）、水（H<sub>2</sub>O）与光能合成碳水化合物与氧气（O<sub>2</sub>）的一系列反应。<span data-type="newline"><br></span>\ni. 光合生物捕获来自太阳的能量，产生可用于生物过程或储存起来的糖。',
 '3.4.A.1 Photosynthesis is the series of reactions that use carbon dioxide (CO<sub>2</sub>), water (H<sub>2</sub>O), and light energy to make carbohydrates and oxygen (O<sub>2</sub>).<span data-type="newline"><br></span>\niii. Scientific evidence supports the claim that prokaryotic (cyanobacterial) photosynthesis was responsible for the production of an oxygenated atmosphere.':
  '3.4.A.1 光合作用是利用二氧化碳（CO<sub>2</sub>）、水（H<sub>2</sub>O）与光能合成碳水化合物与氧气（O<sub>2</sub>）的一系列反应。<span data-type="newline"><br></span>\niii. 科学证据支持如下论断：原核生物（蓝细菌）的光合作用造就了富含氧气的大气。',
 '3.4.A.2 Stroma and thylakoids are found within the chloroplast.<span data-type="newline"><br></span>\ni. The stoma is the fluid within the inner chloroplast membrane and outside the thylakoid. The carbon fixation (Calvin cycle) reactions of photosynthesis occur in the stroma.<span data-type="newline"><br></span>\nii. The thylakoid membranes contain chlorophyll pigments organized into two photosystems, as well as electron transport proteins.<span data-type="newline"><br></span>\niii. Thylakoids are organized in stacks called grana. The light reactions of photosynthesis occur in the grana.':
  '3.4.A.2 叶绿体中含有基质与类囊体。<span data-type="newline"><br></span>\ni. 基质是叶绿体内膜以内、类囊体以外的流体；光合作用的碳固定（卡尔文循环）反应在基质中进行。<span data-type="newline"><br></span>\nii. 类囊体膜含有组成两个光系统的叶绿素色素以及电子传递蛋白。<span data-type="newline"><br></span>\niii. 类囊体堆叠形成基粒，光合作用的光反应在基粒中进行。',
 '3.4.A.3 The light reactions of photosynthesis in eukaryotes involve a series of coordinated reaction pathways that capture energy present in light to yield ATP and NADPH, which power the production of organic molecules in the Calvin cycle. This provides energy for metabolic processes.':
  '3.4.A.3 真核生物光合作用的光反应由一系列协调的反应途径组成，捕获光能生成 ATP 与 NADPH，为卡尔文循环合成有机分子提供动力，并为代谢过程提供能量。',
 '3.4.B Explain how cells capture energy from light and transfer it to biological molecules for storage and use.':
  '3.4.B 解释细胞如何捕获光能并将其转移至生物分子以供储存与使用。',
 '3.4.B.1 Electron transport chain (ETC) reactions occur in chloroplast, in mitochondria, and across prokaryotic plasma membranes. In photosynthesis, electrons that pass through the thylakoid membrane are picked up and ultimately transferred to NADP+ reducing it to NADPH in photosystem I. Exclusion Statement- The full names of the specific electron carriers in the electron transport chain are beyond the scope of the AP<sup>®</sup> Exam. Exclusion Statement- Specific steps, names of enzymes and intermediates of the pathways for these processes are beyond the scope of this course and the AP<sup>®</sup> Exam.':
  '3.4.B.1 电子传递链（ETC）反应发生在叶绿体、线粒体与原核生物质膜上。在光合作用中，穿过类囊体膜的电子被接收，最终在光系统 I 中传递给 NADP<sup>+</sup>，将其还原为 NADPH。排除说明——电子传递链中特定电子载体的完整名称超出 AP<sup>®</sup> 考试范围；这些过程的具体步骤、酶与中间产物名称也超出本课程与 AP<sup>®</sup> 考试的范围。',
 '3.4.B.2 During photosynthesis, chlorophylls absorb energy from light, boosting electrons to a higher energy level in photosystems I and II. Water then splits, supplying electrons to replace those lost from photosystem II.':
  '3.4.B.2 在光合作用中，叶绿素吸收光能，使光系统 I 与 II 中的电子跃迁至更高能级；随后水裂解，提供电子以补充光系统 II 失去的电子。',
 '3.4.B.3 Photosystem I and II are embedded in the thylakoid membranes of chloroplasts and are connected by the transfer of electrons through an ETC.':
  '3.4.B.3 光系统 I 与 II 嵌入叶绿体类囊体膜中，并通过电子传递链中的电子传递相互连接。',
 '3.4.B.4 When electrons are transferred between molecules in a series of oxidation/reduction reactions as they pass through the ETC, an electrochemical gradient of protons (hydrogen ions) is established across the thylakoid membrane. The membrane separates a region of low proton concentration from a region of high proton concentration inside the thylakoid membrane.':
  '3.4.B.4 当电子经过电子传递链、在一系列氧化还原反应中于分子间传递时，类囊体膜两侧便建立起质子（氢离子）电化学梯度。该膜将低质子浓度区域与类囊体膜内的高质子浓度区域分隔开。',
 '3.4.B.5 The formation of the proton gradient is linked to the synthesis of ATP from ADP and inorganic phosphate via ATP synthase. The flow of protons back through membrane-bound ATP synthase by chemiosmosis drives the formation of ATP from ADP and inorganic phosphate; This is known as photophosphorylation.':
  '3.4.B.5 质子梯度的形成与经 ATP 合酶由 ADP 和无机磷酸合成 ATP 相偶联。质子通过化学渗透经膜结合的 ATP 合酶回流，驱动由 ADP 与无机磷酸生成 ATP；这称为光磷酸化。',
 '3.4.B.6 The energy captured in the light reactions and transferred to ATP and NADPH powers the production of carbohydrates from carbon dioxide in the Calvin cycle. This occurs in the stroma of the chloroplast.':
  '3.4.B.6 光反应捕获并转移至 ATP 与 NADPH 的能量，驱动卡尔文循环由二氧化碳合成碳水化合物。该过程发生在叶绿体基质中。',
 # 第 9 章
 '4.1.A Describe the ways that cells can communicate with one another.':
  '4.1.A 描述细胞彼此通讯的方式。',
 '4.1.A.1 Cells communicate with one another through direct contact with other cells or from a distance via chemical signaling.':
  '4.1.A.1 细胞通过与其他细胞直接接触，或通过化学信号进行远距离通讯。',
 '4.1.B Explain how cells communicate with one another over short and long distances.':
  '4.1.B 解释细胞如何进行短距离与长距离通讯。',
 '4.1.B.1 Cells communicate over short distances by using local regulators that target cells in the vicinity of the signal-emitting cell.':
  '4.1.B.1 细胞通过局部调节因子作用于信号发出细胞附近的靶细胞，实现短距离通讯。',
 '4.1.B.2 Signals released by one cell type can travel long distances to target cells of another type.':
  '4.1.B.2 一种细胞类型释放的信号可长距离传导至另一种类型的靶细胞。',
 '4.2.B Describe the role of components of a signal transduction pathway in producing a cellular response.':
  '4.2.B 描述信号转导通路各组分在产生细胞应答中的作用。',
 '4.2.B Describe the role of components of a signal transduction pathway in producing a cellular response':
  '4.2.B 描述信号转导通路各组分在产生细胞应答中的作用',
 '4.2.B. Describe the role of components of a signal transduction pathway in producing a cellular response.':
  '4.2.B. 描述信号转导通路各组分在产生细胞应答中的作用。',
 '4.2.B.1 Signaling begins with the recognition of a chemical messenger-a ligand-by a receptor protein in a target cell.<span data-type="newline"><br></span>\ni. The ligand-binding domain of a receptor recognizes a specific chemical messenger, which can be a peptide (protein) or a small molecule.<span data-type="newline"><br></span>\nii. G-protein-coupled receptors are an example of a receptor protein in eukaryotes.':
  '4.2.B.1 信号传导始于靶细胞中的受体蛋白对化学信使（配体）的识别。<span data-type="newline"><br></span>\ni. 受体的配体结合结构域识别特定的化学信使，该信使可以是肽（蛋白质）或小分子。<span data-type="newline"><br></span>\nii. G 蛋白偶联受体是真核生物中受体蛋白的一个实例。',
 '4.2.B.2 Signaling cascades relay signals from receptors to cell targets, often amplifying the incoming signals, resulting in the appropriate responses by the cell. Responses could include cell growth, secretion of molecules, or gene expression. iii. Hormones are an example of a signaling messenger that can travel long distances in the bloodstream. iv. The binding of ligands to ligand-gated channels can cause the channels to open or close.':
  '4.2.B.2 信号级联将信号由受体传递至细胞靶标，通常会放大传入信号，使细胞产生适当应答。应答可包括细胞生长、分子分泌或基因表达。iii. 激素是可通过血液长距离传导的信号信使之一。iv. 配体与配体门控通道结合可使通道开放或关闭。',
 '4.2.A Describe the components of a signal transduction pathway.':
  '4.2.A 描述信号转导通路的组分。',
 '4.2.A.1 Signal transduction pathways link signal receptions with cellular responses.':
  '4.2.A.1 信号转导通路将信号接收与细胞应答联系起来。',
 '4.2.A.2 Many signal transduction pathways include protein modifications and involve phosphorylation cascades.':
  '4.2.A.2 许多信号转导通路包含蛋白质修饰并涉及磷酸化级联反应。',
 '4.2.B.2 Signaling cascades relay signals from receptors to cell targets, often amplifying the incoming signals, resulting in the appropriate responses by the cell. Responses could include cell growth, secretion of molecules, or gene expression. i. After the ligand binds, the intracellular domain of a receptor protein changes shape, initiating transduction of the signal. ii. Enzymes and second messengers such as cyclic AMP (cAMP) relay and amplify the intracellular signal.':
  '4.2.B.2 信号级联将信号由受体传递至细胞靶标，通常会放大传入信号，使细胞产生适当应答。应答可包括细胞生长、分子分泌或基因表达。i. 配体结合后，受体蛋白的胞内结构域改变形状，启动信号转导。ii. 酶与环磷酸腺苷（cAMP）等第二信使传递并放大胞内信号。',
 '4.2.B.1 Signaling begins with the recognition of a chemical messenger-a ligand-by a receptor protein in a target cell. iii. Receptors may be located on the surface of a target cell or in the cytoplasm or nucleus of the target cell':
  '4.2.B.1 信号传导始于靶细胞中的受体蛋白对化学信使（配体）的识别。iii. 受体可位于靶细胞表面，也可位于细胞质或细胞核中',
 '4.3.A Describe the different types of cellular responses elicited by a signal transduction pathway.':
  '4.3.A 描述信号转导通路引发的不同类型的细胞应答。',
 '4.3.A.1 Signal transduction may result in changes in gene expressions and cell function which may alter phenotype or result in programmed cell death (apoptosis).':
  '4.3.A.1 信号转导可导致基因表达与细胞功能发生改变，从而改变表型或引起程序性细胞死亡（凋亡）。',
 '4.3.B Explain how a change in the structure of any signaling molecule affects the activity of the signaling pathway.':
  '4.3.B 解释任何信号分子结构的改变如何影响信号通路的活性。',
 '4.3.B.1 Changes in signal transduction pathways can alter cellular responses. Mutations in any domain of the receptor protein or in any component of the signaling pathway may affect the downstream components by altering the subsequent transduction of the signal.':
  '4.3.B.1 信号转导通路的改变可改变细胞应答。受体蛋白任何结构域或信号通路任何组分的突变，都可能通过改变后续的信号转导而影响下游组分。',
 '4.3.B.2 Chemicals that interact with any component of the signaling pathway may activate or inhibit the pathway.':
  '4.3.B.2 与信号通路任何组分相互作用的化学物质可能激活或抑制该通路。',
 # 第 10 章
 '4.5.A Describe the events that occur in the cell cycle.':
  '4.5.A 描述细胞周期中发生的事件。',
 '4.5.A.1 The cell cycle is a highly regulated series of events that controls the growth and reproduction of eukaryotic cells.':
  '4.5.A.1 细胞周期是高度受调控的一系列事件，控制真核细胞的生长与繁殖。',
 '4.5.A.1 The cell cycle is a highly regulated series of events that controls the growth and reproduction of eukaryotic cells.<span data-type="newline"><br></span>\ni. The cell cycle consists of sequential stages of interphase (G1,S, G2), mitosis, and cytokinesis.<span data-type="newline"><br></span>\nii. G1 phase: The cell is metabolically active, duplicating organelles and cytosolic components.<span data-type="newline"><br></span>\niii. S phase: DNA is in the form of chromatin and replicates to form two sister chromatids connected at a centromere.<span data-type="newline"><br></span>\niv. G2 phase: Protein synthesis occurs, ATP is produced in large quantities, and centromeres replicate.<span data-type="newline"><br></span>\nv. A cell can enter a stage (GO) in which it no longer divides, but it can reenter the cell cycle in response to appropriate cues.<span data-type="newline"><br></span>\nvi. Nondividing cells may exit the cell cycle or be held at a particular stage in the cell cycle.':
  '4.5.A.1 细胞周期是高度受调控的一系列事件，控制真核细胞的生长与繁殖。<span data-type="newline"><br></span>\ni. 细胞周期由间期（G1、S、G2）、有丝分裂与胞质分裂依次组成。<span data-type="newline"><br></span>\nii. G1 期：细胞代谢活跃，复制细胞器与细胞质组分。<span data-type="newline"><br></span>\niii. S 期：DNA 以染色质形式存在并复制，形成在着丝粒处相连的两条姐妹染色单体。<span data-type="newline"><br></span>\niv. G2 期：进行蛋白质合成，大量产生 ATP，并复制着丝粒。<span data-type="newline"><br></span>\nv. 细胞可进入不再分裂的 G0 期，但在适当信号刺激下可重新进入细胞周期。<span data-type="newline"><br></span>\nvi. 不分裂的细胞可退出细胞周期，或停滞在细胞周期的某一特定阶段。',
 '4.5.B Explain how mitosis results in the transmission of chromosomes from one generation of cells to the next.':
  '4.5.B 解释有丝分裂如何使染色体从一代细胞传递至下一代。',
 '4.5.B.1 Mitosis is a process that ensures the transfer of a complete genome from a parent cell to two genetically identical daughter cells in eukaryotes.':
  '4.5.B.1 有丝分裂是确保真核生物亲代细胞将完整基因组传递给两个遗传上相同的子代细胞的过程。',
 '4.5.B.1 Mitosis is a process that ensures the transfer of a complete genome from a parent cell to two genetically identical daughter cells in eukaryotes.<span data-type="newline"><br></span>\ni. Mitosis plays a role in growth, tissue repair, and asexual reproduction.<span data-type="newline"><br></span>\nii. Mitosis occurs in sequential steps (prophase, metaphase, anaphase, telophase) and alternates with interphase in the cell cycle.<span data-type="newline"><br></span>\niii. Prophase: Sister chromatids condense, mitotic spindle begins to form, and centrosomes move to opposite poles of the cell.<span data-type="newline"><br></span>\niv. Metaphase: Spindle fibers align chromosomes along the equator of the cell.<span data-type="newline"><br></span>\nv. Anaphase: Paired sister chromatids separate as spindle fibers pull chromatids toward poles.<span data-type="newline"><br></span>\nvi. Telophase: Mitotic spindle breaks down, a new nuclear envelope develops, and then the cytoplasm divides.<span data-type="newline"><br></span>\nvii. Cytokinesis: A cleavage furrow forms in animal cells or a cell plate forms in plants cells, resulting in two new daughter cells.':
  '4.5.B.1 有丝分裂是确保真核生物亲代细胞将完整基因组传递给两个遗传上相同的子代细胞的过程。<span data-type="newline"><br></span>\ni. 有丝分裂在生长、组织修复与无性繁殖中发挥作用。<span data-type="newline"><br></span>\nii. 有丝分裂依次经历前期、中期、后期与末期，并在细胞周期中与间期交替发生。<span data-type="newline"><br></span>\niii. 前期：姐妹染色单体凝缩，有丝分裂纺锤体开始形成，中心体移向细胞两极。<span data-type="newline"><br></span>\niv. 中期：纺锤丝使染色体排列在细胞赤道板上。<span data-type="newline"><br></span>\nv. 后期：纺锤丝将染色单体拉向两极，配对的姐妹染色单体彼此分离。<span data-type="newline"><br></span>\nvi. 末期：有丝分裂纺锤体解体，新的核膜形成，随后细胞质分裂。<span data-type="newline"><br></span>\nvii. 胞质分裂：动物细胞形成分裂沟，植物细胞形成细胞板，最终产生两个新的子细胞。',
 '4.B Representing and Describing Data- Describe data from a table or graph, including: i. identifying specific data points ii. describing trends and patterns in the data iii. describing relationships between variables':
  '4.B 数据表征与描述——描述表格或图中的数据，包括：i. 识别特定数据点；ii. 描述数据中的趋势与模式；iii. 描述变量之间的关系',
 '5.A Statistical Tests and Data Analysis- Perform mathematical calculations, including: i. mathematical equations in the curriculum ii. means iii. rates iv. ratios v. percentages and percent changes':
  '5.A 统计检验与数据分析——进行数学计算，包括：i. 课程中的数学方程；ii. 平均值；iii. 速率；iv. 比率；v. 百分数与百分比变化',
 '7.7.A. Describe structural and functional evidence on cellular and molecular levels that provide evidence for the common ancestry of all eukaryotes.':
  '7.7.A. 描述在细胞与分子层次上为所有真核生物共同祖先提供证据的结构与功能证据。',
 '7.7.A.1 Structural and functional evidence indicates common ancestry of all eukaryotes. This evidence includes: Ii. Linear chromosomes':
  '7.7.A.1 结构与功能证据表明所有真核生物具有共同祖先，这些证据包括：ii. 线性染色体',
 '4.6.A Describe the role of checkpoints in regulating the cell cycle.':
  '4.6.A 描述检查点在调控细胞周期中的作用。',
 '4.6.A.1 A number of internal controls or checkpoints regulate progression through the cell cycle.':
  '4.6.A.1 多种内部调控机制或检查点调节细胞周期的推进。',
 '4.6.A.2 Interactions between cyclins and cyclin-dependent kinases control the cell cycle. Exclusion statement- Knowledge of specific cyclin-CdK pairs or growth factors is beyond the scope of the AP® Exam.':
  '4.6.A.2 细胞周期蛋白与细胞周期蛋白依赖性激酶之间的相互作用控制细胞周期。排除说明——掌握特定细胞周期蛋白-Cdk 配对或生长因子超出 AP<sup>®</sup> 考试范围。',
 '4.6.B Describe the effects of disruptions to the cell cycle on the cell or organism.':
  '4.6.B 描述细胞周期受到破坏对细胞或生物体的影响。',
 '4.6.B.1 Disruptions to the cell cycle may result in cancer or apoptosis (programmed cell death).':
  '4.6.B.1 细胞周期受破坏可能导致癌症或凋亡（程序性细胞死亡）。',
}

# 通用科学实践 4.A（第 7 章标准表，含换行标记）
SCI4A = ('4.A 数据表征与描述——绘制图表表示数据，包括 x-y 图（柱状图、直方图、折线图、对数刻度、'
         '双 y 轴）、散点图、箱线图与饼图。图表应包含以下要素：<span data-type="newline"><br></span>\n'
         'i. 适合数据的图表类型<span data-type="newline"><br></span>\n'
         'ii. 坐标轴标注（含适当单位与图例）<span data-type="newline"><br></span>\n'
         'iii. 刻度<span data-type="newline"><br></span>\n'
         'iv. 准确绘制的数据（适当时含误差棒）<span data-type="newline"><br></span>\n'
         'v. 趋势线（适当时）')

def cell_zh(inner):
    plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', inner)).strip()
    if plain in ('Big Idea', 'Topic', 'Learning Objective', 'Essential Knowledge', 'Science Practice'):
        return LABELS[plain]
    if plain == '':
        return ''
    if inner in CELLS:
        return CELLS[inner]
    if plain in CELLS:
        return CELLS[plain]
    if plain.startswith('4.A Representing and Describing Data- Construct a graph'):
        return SCI4A
    return None

def translate_table(en):
    """逐格替换 AP® 标准表；已精译的格替换文本，其余保留原结构由调用方回退。"""
    def repl(m):
        zh = cell_zh(m.group(2))
        return m.group(1) + H.escape(zh, quote=False) + m.group(3) if zh is not None else m.group(0)
    return re.sub(r'(<t[dh][^>]*>)([\s\S]*?)(</t[dh]>)', repl, en)
