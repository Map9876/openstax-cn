# -*- coding: utf-8 -*-
"""D36-033 导言、本章小结与延伸阅读"""
import re, sys
sys.path.insert(0, 'tools/translations')
from d36_033_core import SLUGS, inline_fill, cite_aria, fig_localize, html_para, put, finish, load, setup
from d36_033_caps import CAPTIONS

SUMMARY = {
'8-summary': [
'媒体涵盖向公民传递事实或信息的一切传播形式，包括印刷、广播、电视与互联网等大众媒体。电视有地方台、电视网、有线与卫星等多种形态。历史上节目由电视网传送至地方台再经空中电波播出，而如今光纤电缆使全国性节目得以直接传输。技术进步带来点播与流媒体收看，改变了广告与排播方式。联合大企业是拥有众多电台与其他公司的大型媒体集团，因而可能形成垄断、减少流向公众的信息。媒体承担娱乐公众、监督腐败、设置全国议程与促进公共利益的职能；在每一项角色中，媒体都向公众通报正在发生的事，并提示公民何时应当行动。',
'报纸在独立战争期间至关重要。此后进入党报时代，报道受党派忠诚支配。世纪之交，调查性新闻与揭黑报道兴起，报纸开始呈现更专业、更无偏见的资讯。现代印刷媒体为保持相关性与成本效益，纷纷向线上转型。',
'到 20 世纪 30 年代，多数家庭已拥有收音机，使其成为政客尤其是总统接触公民的有效渠道。电视普及虽降低了广播的受欢迎程度，谈话广播仍继续提供政治信息。现代总统也借助电视在危机中凝聚民众，不过社交媒体与互联网如今提供了更直接的沟通方式。严肃新闻节目依然存在，但年轻观众更偏好以软新闻了解信息。',
'新闻自由虽是《权利法案》的重要内容，却并非绝对，可受美国政府规制。新闻界不得对个人或机构构成书面或口头诽谤，也不得刊印部队调动或卧底人员的信息。联邦通信委员会可通过罚款或吊销执照执行对广播电视节目的限制。播出内容不得淫秽，不雅节目只能在晚 10 时至次日晨 6 时之间播出。电台还必须给予政治候选人均等的广告与访谈时间。',
'媒体帮助政府保持透明。阳光法要求部分政府与机构公开会议文件。有些总统鼓励记者并允许提问，另一些则回避媒体。政府官员不开放，促使记者为获取重要或涉密信息而依靠匿名消息来源。最高法院并未赋予新闻界为消息来源保密的完全自由，尽管政府可自行决定起诉哪些隐匿来源者。',
'作家自 20 世纪 20 年代起正式研究媒体偏见。起初人们认为媒体能把信息植入头脑，后来研究发现媒体对受众影响甚微。较新的理论则认为媒体通过呈现塑造世界观的信息来培养我们的现实感。媒体确实能够框架化其所呈现的内容，也能启动公民以特定方式思考，从而改变他们对新信息的反应。',
'媒体对选举候选人的报道日益从报道转向分析。候选人的发言片段越来越短。媒体如今更多提供竞选的赛马式报道，而非对候选人及其立场的深入报道，迫使选民转向社交媒体等其他信息来源。当前对政府的报道更关注总统的作为而非总统的政策。相比之下，国会很少受媒体影响，媒体讨论的多数议题早已由国会议员或其委员会讨论。',
'媒体通过框架化讨论、选择图片、信息与视频来支撑报道，这可能影响人们在社交政策与选举中的投票方式。',
],
'9-summary': [
'政党对任何民主制度的运作都至关重要。美国早期政党由国家精英创立，他们在如何在全国政府与州政府之间分配权力上意见相左。如今共和党与民主党分立的体系到 1860 年已告巩固。若干少数党曾试图挑战现状，尽管偶尔影响全国政治舞台，但基本未能站稳脚跟。',
'相对多数制等选举规则助推美国形成由共和党与民主党主导的两党制。数个少数党曾试图挑战现状，但通常只扮演分散政党联盟的搅局者角色。然而这并不意味着政党体系始终稳定；过去两百年间政党联盟已数度转移。',
'政党存在的主要目的是帮助候选人当选。因此美国的政党认同体系较为松散，政党组织结构围绕选举自下而上建立。选区与县等基层层级主要承担选民登记与动员职责，州与全国层级则负责推举重要候选人与塑造政党意识形态。政府中的政党负责落实候选人竞选时所承诺的政策，但民选官员同样须顾虑连任。',
'分裂政府使民选官员难以实现政策目标。过去数十年美国政党日益极化，使这一问题愈发严重：与几十年前相比，两党既更相互争斗，内部分歧也更大。可能的原因包括阵营归类与选区划分操弄技术改进，但二者单独都不足以给出完全令人满意的解释。无论成因如何，极化都对美国政治产生短期负面影响。',
],
'10-summary': [
'有些利益集团代表广泛的利益，另一些则只聚焦单一议题。有些利益是商行、企业或政府等组织，登记游说通常是为了从立法机关获得某种利益。另一些利益集团由通常自愿加入、缴纳会费的成员组成。部分组织联合起来，组成代表本行业或领域的协会。利益集团代表公共利益或私人利益。私人利益常向政府游说以争取分配范围狭窄的特定化利益，这类利益通常流向社会中较富裕的成员；公共利益则力求代表社会广大群体乃至全体民众。',
'利益集团常须应对参与激励不足的问题，尤其当个人意识到自己的参与对团体成败并非关键时。只要能在不承担成本的情况下获益，人们往往就会搭便车。为克服这些挑战，团体领袖可能向成员或潜在成员提供激励以助动员。规模小、资金充裕和／或组织更完善的团体有时更容易克服集体行动问题。有时外部政治、社会或经济扰动也会引发利益集团动员。',
'利益集团为人们提供更深度参与公民事务的机会。社会经济地位是预测谁会加入团体的重要指标。积极游说以向政府争取利益的团体数量与类型迅速增加。许多商业与公共利益团体涌现，技术进步、行业专业化加深与利益碎片化也催生了许多新利益。游说近年更趋专业化，许多利益集团聘请游说公司代表自己。',
'部分学者认为各团体将竞相争取接触决策者，且多数团体都有机会发出声音。批评者则指出某些团体因掌握经济资源而占优势。另有学者承认这些资源优势，但认为政治环境同样决定谁能被听见。',
'利益集团支持认同其观点的候选人，以期在其上任后获得接触机会。政治行动委员会与超级政治行动委员会向捐赠者募集资金，分配给所支持的政治团体。议员依赖利益集团与游说者提供政策提案技术细节、同僚立场与选民看法等信息，作为投票线索，尤其是在面对不熟悉议题时。游说者同时以行政部门与司法部门为目标。',
'有人认为向政治候选人捐款是一种言论自由，依此观点第一条修正案保护利益集团向政客捐款的权利。但也有人主张金钱捐款不应受第一条修正案保护，企业与工会不应被视为个人，尽管最高法院持相反意见。目前游说者与利益集团受法律约束，须向联邦政府登记，并在游说与立法职位之间转换时遵守等待期。利益集团及其游说者还被禁止从事某些活动，并须披露游说活动。违法者，无论是游说者还是议员，都可能、且有时确实被判入狱。',
],
}

SUGG = {
'7-suggestions-for-further-study': [
'阿布拉哈诺（Abrajano, Marisa A.）与 R. 迈克尔·阿尔瓦雷斯（R. Michael Alvarez），2012 年：《新面孔，新声音：美国的西班牙裔选民》（New Faces, New Voices: The Hispanic Electorate in America）。新泽西州普林斯顿：普林斯顿大学出版社。',
'阿德金斯（Adkins, Randall）编，2008 年：《政党、竞选与选举的演变：1787—2007 年里程碑文献》（The Evolution of Political Parties, Campaigns, and Elections: Landmark Documents 1787–2007）。华盛顿特区：CQ 出版社。',
'博勒（Boller, Paul），2004 年：《总统竞选：从乔治·华盛顿到乔治·W·布什》（Presidential Campaigns: From George Washington to George W. Bush）。牛津：牛津大学出版社。',
'美国女性与政治中心（The Center for American Women and Politics）：cawp.rutgers.edu。',
'政治响应中心（The Center for Responsive Politics）：opensecrets.org。',
'克雷格（Craig, Stephen C.）与戴维·B·希尔（David B. Hill）编，2011 年：《选举的挑战：理论与实践》，第 2 版（The Electoral Challenge: Theory Meets Practice, 2nd ed.）。华盛顿特区：CQ 出版社。',
'菲奥里纳（Fiorina, Morris），1981 年：《美国全国选举中的回溯性投票》（Retrospective Voting in American National Elections）。纽黑文：耶鲁大学出版社。',
'弗兰克（Frank, Thomas），2004 年：《堪萨斯怎么了？保守派如何赢得美国之心》（What’s the Matter with Kansas? How Conservatives Won the Heart of America）。纽约：亨利·霍尔特出版社。',
'倡议与改革研究所（Initiative and Reform Institute）：http://www.iandrinstitute.org。',
'互动选举人团地图（Interactive Electoral College map）：270towin.com。',
'雅各布森（Jacobson, Gary C.），2012 年：《国会选举的政治》，第 8 版（The Politics of Congressional Elections, 8th ed.）。纽约：培生出版社。',
'刘易斯-贝克（Lewis-Beck, Michael S.）、威廉·G·雅各比（William G. Jacoby）、赫尔穆特·诺普特（Helmut Norpoth）与赫伯特·韦斯伯格（Herbert F. Weisberg），2008 年：《美国选民再探》（American Vote Revisited）。密歇根州安阿伯：密歇根大学出版社。',
'卢皮亚（Lupia, Arthur）与马修·麦卡宾斯（Mathew McCubbins），1998 年：《民主的困境：公民能学到所需知识吗？》（Democratic Dilemma: Can Citizens Learn What They Need to Know?）。剑桥：剑桥大学出版社。',
'帕克（Parker, David C. W.），2014 年：《争夺大天空：美国参议院竞选中的代表性与地方政治》（Battle for the Big Sky: Representation and the Politics of Place in the Race for the U.S. Senate）。华盛顿特区：CQ 出版社。',
'PolitiFact：www.politifact.com。',
'波尔斯比（Polsby, Nelson）、亚伦·怀尔德夫斯基（Aaron Wildavsky）、史蒂文·希尔（Steven Schier）与大卫·霍普金斯（David Hopkins），2011 年：《总统选举：美国政治的策略与结构》（Presidential Elections: Strategies and Structures of American Politics）。纽约：Rowman and Littlefield。',
'Project Vote Smart：votesmart.org。',
],
'8-suggestions-for-further-study': [
'鲍姆（Baum, Matthew A.），2003 年：《软新闻走向战争：新媒体时代公众舆论与美国外交政策》（Soft News Goes to War: Public Opinion and American Foreign Policy in the New Media Age）。新泽西州普林斯顿：普林斯顿大学出版社。',
'鲍姆（Baum, Matthew A.）与菲利普·B·K·波特（Philip B. K. Potter），2015 年：《战争与民主约束：公众如何影响外交政策》（War and Democratic Constraint: How the Public Influences Foreign Policy）。新泽西州普林斯顿：普林斯顿大学出版社。',
'科恩（Cohen, Jeffrey），2008 年：《24 小时新闻时代的总统制》（The Presidency in the Era of 24-Hour News）。新泽西州普林斯顿：普林斯顿大学出版社。',
'埃什博-索哈（Eshbaugh-Soha, Matthew）与杰弗里·皮克（Jeffrey Peake），2011 年：《突破喧嚣：总统领导力、公众舆论与新闻》（Breaking through the Noise: Presidential Leadership, Public Opinion, and the News）。加利福尼亚州斯坦福：斯坦福大学出版社。',
'费洛（Fellow, Anthony R.），2013 年：《美国媒体史》（American Media History）。波士顿：Cengage。',
'格拉伯（Graber, Doris A.）与约翰娜·L·邓纳韦（Johanna L. Dunaway），2014 年：《大众媒体与美国政治》（Mass Media and American Politics）。加利福尼亚州千橡市：CQ 出版社。',
'艾扬格（Iyengar, Shanto），2016 年：《媒体政治：公民指南》，第 3 版（Media Politics: A Citizen’s Guide, 3rd ed.）。纽约：W. W. Norton。',
'艾扬格（Iyengar, Shanto）与唐纳德·R·金德（Donald R. Kinder），2010 年：《要闻：电视与美国舆论》（News That Matters: Television and American Opinion）。芝加哥：芝加哥大学出版社。',
'劳莱斯（Lawless, Jennifer L.）与理查德·L·福克斯（Richard L. Fox），2010 年：《仍需要候选人：女性为何不参选公职》（It Still Takes A Candidate: Why Women Don’t Run for Office）。剑桥：剑桥大学出版社。',
'马莱查（Malecha, Gary）与丹尼尔·J·里根（Daniel J. Reagan），2011 年：《公共国会：新媒体时代的国会审议》（The Public Congress: Congressional Deliberation in a New Media Age）。纽约：Routledge。',
'Media Matters（http://mediamatters.org/）。',
'Media Research Center（http://www.mrc.org/）。',
'帕特森（Patterson, Thomas），2013 年：《为新闻辩护：对知识型新闻业的需要》（Informing the News: The Need for Knowledge-Based Journalism）。纽约：Vintage。',
'Politifact（http://www.politifact.com/）。',
'罗泽尔（Rozell, Mark）与杰里米·梅耶（Jeremy Mayer），2008 年：《媒体权力，媒体政治》（Media Power, Media Politics）。马里兰州拉纳姆：Rowman & Littlefield。',
'韦斯特（West, Darrell M.），2013 年：《空中大战》（Air Wars）。加利福尼亚州千橡市：CQ 出版社。',
],
'9-suggestions-for-further-study': [
'奥尔德里奇（Aldrich, John），1995 年：《政党为何存在？》（Why Parties?）。芝加哥：芝加哥大学出版社。',
'布鲁尔（Brewer, Mark D.）与 L. 桑迪·梅泽尔（L. Sandy Maisel），2013 年：《政党的回应：美国政党与竞选的变化》，第 5 版（The Parties Respond: Changes in American Parties and Campaigns, 5th ed.）。科罗拉多州博尔德：Westview Press。',
'布伦内尔（Brunell, Thomas L.），2008 年：《选区重划与代表性：为何竞争性选举对美国不利》（Redistricting and Representation: Why Competitive Elections are Bad for America）。纽约：Routledge Press。',
'考克斯（Cox, Gary W.）与乔纳森·卡茨（Jonathan Katz），2002 年：《埃尔布里奇·格里的蝾螈：席位重新分配革命的选举后果》（Elbridge Gerry’s Salamander: The Electoral Consequences of the Reapportionment Revolution）。英国剑桥：剑桥大学出版社。',
'菲奥里纳（Fiorina, Morris P.），2006 年：《文化战争？一个极化美国的神话》，第 2 版（Culture War? The Myth of a Polarized America, 2nd ed.）。纽约：Pearson Longman。',
'赫希（Hershey, Marjorie Randon），2014 年：《美国的政党政治》，第 16 版（Party Politics in America, 16th ed.）。纽约：Pearson Longman。',
'希宾（Hibbing, John R.）与伊丽莎白·泰斯-莫尔斯（Elizabeth Theiss-Morse），1995 年：《作为公众敌人的国会：公众对美国政治机构的态度》（Congress as Public Enemy: Public Attitudes towards American Political Institutions）。剑桥：剑桥大学出版社。',
'基思（Keith, Bruce E.）等，1992 年：《独立选民的神话》（The Myth of the Independent Voter）。加利福尼亚州伯克利：伯克利大学出版社。',
'麦卡蒂（McCarthy, Nolan）、基思·T·普尔（Keith T. Poole）与霍华德·罗森塔尔（Howard Rosenthal），2008 年：《极化的美国：意识形态与不平等的财富之舞》（Polarized America: The Dance of Ideology and Unequal Riches）。马萨诸塞州剑桥：MIT 出版社。',
'诺埃尔（Noel, Hans），2014 年：《美国的政治意识形态与政党》（Political Ideologies and Political Parties in America）。剑桥：剑桥大学出版社。',
'辛克莱（Sinclair, Barbara），2005 年：《政党战争》（Party Wars）。俄克拉何马州诺曼：俄克拉何马大学出版社。',
],
'10-suggestions-for-further-study': [
'鲍姆加特纳（Baumgartner, Frank R.）与贝丝·L·利奇（Beth L. Leech），1998 年：《基本利益：团体在政治与政治科学中的重要性》（Basic Interests: The Importance of Groups in Politics and in Political Science）。新泽西州普林斯顿：普林斯顿大学出版社。',
'鲍姆加特纳（Baumgartner, Frank R.）等，2009 年：《游说与政策变迁》（Lobbying and Policy Change）。芝加哥：芝加哥大学出版社。',
'克拉克（Clark, Peter B.）与詹姆斯·Q·威尔逊（James Q. Wilson），1961 年：《激励体系：组织理论》，《行政科学季刊》第 6 期：129—166 页。',
'达尔（Dahl, Robert A.），1956 年：《民主理论前言》（A Preface to Democratic Theory）。芝加哥：芝加哥大学出版社。',
'达尔（Dahl, Robert A.），1961 年：《谁统治？一个美国城市中的民主与权力》（Who Governs? Democracy and Power in an American City）。康涅狄格州纽黑文：耶鲁大学出版社。',
'林德布洛姆（Lindblom, Charles E.），1977 年：《政治与市场：世界政治经济体制》（Politics and Markets: The World’s Political-Economic Systems）。纽约：Basic Books。',
'奥尔森（Olson, Mancur），1965 年：《集体行动的逻辑》（The Logic of Collective Action）。马萨诸塞州剑桥：哈佛大学出版社。',
'罗森斯通（Rosenstone, Steven J.）与约翰·马克·汉森（John Mark Hansen），1993 年：《动员、参与与美国民主》（Mobilization, Participation and Democracy in America）。纽约：Macmillan。',
'索尔兹伯里（Salisbury, Robert），1969 年：《利益集团的交换理论》，《中西部政治学刊》第 13 期：1—32 页。',
'沙特施奈德（Schattschneider, E. E.），1960 年：《半主权的人民：现实主义视角下的美国民主》（The Semisovereign People: A Realist’s View of Democracy in America）。纽约：Holt, Rinehart and Winston。',
'杜鲁门（Truman, David），1951 年：《政府过程》（The Governmental Process）。纽约：Alfred A. Knopf，第 4 章。',
'赖特（Wright, John R.），1996 年：《利益集团与国会：游说、捐款与影响》（Interest Groups and Congress: Lobbying, Contributions, and Influence）。马萨诸塞州尼德姆海茨：Allyn and Bacon。',
],
}

INTRO = {
'8-introduction': {
'OSC_AmGov_08_00_SandersBLM': CAPTIONS['OSC_AmGov_08_00_SandersBLM'],
'fs-id1171473140640': '2015 年 8 月 8 日，民主党初选候选人伯尼·{{0}}抵达西雅图，准备在集会上发表竞选演说。然而集会却被{{1}}运动活动人士打断，并最终被其接管（{{2}}）。{{3}}这一团体为何不惜冒着疏远民主党选民的风险阻止桑德斯发言？因为该组织一直试图提高公众对美国黑人公民所受待遇的关注，而媒体有能力抬高这类议题的能见度。{{4}}尽管有人质疑其策略，这一行动仍凸显了媒体对于争取社会认可的重要性，以及各组织为赢得媒体关注愿意付出的代价。{{5}}',
'fs-id1171471317880': '新闻自由与独立媒体是自由社会的重要维度，也是健康民主的必要条件。托马斯·杰斐逊曾说：“任何政府都不应没有审查者，而只要新闻自由，便永远会有人充当审查者。”{{0}}拥有自由的新闻媒体意味着什么？哪些规制限制了媒体能做的事？媒体在告知公民、监督政客与政府方面如何发挥作用，我们又如何衡量其影响？本章将探讨这些以及关于媒体在美国角色中的其他问题。',
},
'9-introduction': {
'OSC_AmGov_09_00_NomConven': CAPTIONS['OSC_AmGov_09_00_NomConven'],
'fs-id1171472066506': '2012 年，巴拉克·奥巴马接受第二次提名，领导民主党参加总统选举（{{0}}）。在第一任期内，他因未能说服国会共和党人与其合作而饱受评论家抨击。尽管如此，他在本党内部极受欢迎，选民也以较大优势再度选举他。然而第二任期似乎并无起色，两党分歧导致政府停摆与债务违约威胁。可就在几十年前，时任总统德怀特·D·艾森豪威尔还因未能为共和党勾勒清晰愿景而受批评，国会也因被认为在重大议题上缺乏真正冲突而遭嘲讽。看来政党似乎永远难以讨好——不是过于极化，就是过于含糊。',
'fs-id1171474406997': '人们热衷于批评政党，但 reality 是现代政治体系离开政党便无法运转。本章将探讨为何政党制度或许是任何真正民主中最重要的组成部分。什么是政党？它们为何形成，又为何美国通常只有两个？政党为何变得高度组织化？最后，为何如今的政党似乎比以往更加极化？',
},
'10-introduction': {
'OSC_AmGov_10_00_Obamacare': CAPTIONS['OSC_AmGov_10_00_Obamacare'],
'fs-id1171471009521': '2010 年{{0}}（ACA），亦称{{1}}，对美国医疗体系作了大幅改革。{{2}}鉴于其潜在影响，保险业、医院、医疗器械制造商以及代表医生、患者与雇主的组织的利益集团代表（说客）都试图影响法律的内容与运作方式。普通民众也走上街头表达意见（{{3}}）。若干州州长提起诉讼，反对法律要求各州扩大医疗补助覆盖范围的规定。多个利益集团在法庭上挑战该法，两项最高法院判决最终使其基本得以保留。',
'fs-id1171473141020': '像支持与反对医改法案这样的利益集团，在代表个人、企业利益与公共利益面向政府发言方面发挥着根本作用。它们帮助公众与立法者了解议题、监督政府行动，并运用联邦、州与地方三级政府全部三个部门，推动有利于自身利益的政策。',
'fs-id1171471184159': '本章将回答关于利益集团的若干关键问题：它们是什么，为何又如何形成？它们如何提供政治参与渠道？为何有些集团因游说政府代表而占优势、另一些却处于劣势？最后，利益集团如何力求实现目标，又受到怎样的规制？',
},
'11-introduction': {
'OSC_AmGov_11_00_Congress': CAPTIONS['OSC_AmGov_11_00_Congress'],
'fs-id1171470264624': '当美国公民想到政府权力时，最可能想到的是总统。然而制宪者显然有意让国会成为新共和国的基石。在经历国王多年暴政之后，他们无意再建立一个由单一强人高居顶端的体制。相反，在承认需要更强大全国政府与拥有自身职权的民选行政首脑的同时，制宪会议希望设立一个强有力的全国代议机构，通过审慎考量、深思熟虑的行动与代表选民，精心起草满足新共和国需要的法律。因此宪法第一条授予国会若干关键权力，包括监督预算与全部财政事务、提出立法、批准或否决司法与行政提名，甚至宣战。',
'fs-id1171472120823': '然而今日国会却是公众批评最多、也最被误解的机构。国会山究竟如何运作（{{0}}）？众议院与参议院有哪些不同结构与权力？国会议员如何当选？他们如何就立法、预算与军事行动作出决定？本章在探讨“第一部门”时将回答这些问题及其他更多内容。',
},
}

for slug, zhs in SUMMARY.items():
    d = load(slug); setup(d, slug)
    ps = [b for b in d['blocks'] if b['tag'] == 'p']
    assert len(ps) == len(zhs), (slug, len(ps), len(zhs))
    for b, zh in zip(ps, zhs):
        put(d, b['id'], '<p id="' + b['id'] + '">' + cite_aria(zh) + '</p>')
    finish(d, slug)

for slug, zhs in SUGG.items():
    d = load(slug); setup(d, slug)
    ps = [b for b in d['blocks'] if b['tag'] == 'p']
    assert len(ps) == len(zhs), (slug, len(ps), len(zhs))
    for b, zh in zip(ps, zhs):
        put(d, b['id'], '<p id="' + b['id'] + '">' + cite_aria(zh) + '</p>')
    finish(d, slug)

for slug, P in INTRO.items():
    d = load(slug); setup(d, slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    for bid, zh in P.items():
        if bid.startswith(('OSC_', 'OSX_')):
            put(d, bid, fig_localize(B[bid], zh))
        elif '{{' in zh:
            put(d, bid, inline_fill(B[bid], zh))
        else:
            put(d, bid, html_para(bid, zh))
    finish(d, slug)
