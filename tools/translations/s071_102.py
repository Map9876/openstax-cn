# -*- coding: utf-8 -*-
"""S071: 10.2 The Executive in Presidential Regimes"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-2-the-executive-in-presidential-regimes'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + '10.2 总统制下的行政机关' + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Learning Outcomes', '学习成果')
    elif b['id'] == 'para-00001':
        b['zh'] = '<p id="para-00001"><em data-effect="italics">这将永远被视作民主最妙的笑话之一：它把摧毁自己的手段交给了自己最致命的敌人。</em></p>'
    elif b['id'] == 'para-00003':
        b['zh'] = b['en'].replace('By the end of this section, you will be able to:', '学完本节后，你将能够：')
    elif b['id'] == 'list-00001':
        b['zh'] = ul_localize(b['en'], {
            'Define populism and analyze why presidential regimes may be more vulnerable to populist leaders gaining power.': '界定民粹主义，并分析总统制为何可能更易让民粹主义领导人上台。',
            'Distinguish between formal powers and informal powers.': '区分正式权力与非正式权力。',
            'Describe the term “bully pulpit” and illustrate why it is a significant power that presidents have.': '描述“扩音讲台”一词，并说明它为何是总统的一项重要权力。',
            'Explain why a president’s public approval rating is important as well as its connection to a president’s power to persuade.': '解释总统公众支持率为何重要，以及它与总统说服力的关联。'})
    elif b['tag'] == 'h3':
        b['zh'] = sub_text(b['en'], {
            'Presidential Regimes and Elections': '总统制与选举',
            'Presidential Regimes and Populism': '总统制与民粹主义',
            'Executive Power in Presidential Regimes: Formal and Informal Powers': '总统制下的行政权：正式权力与非正式权力'})
    elif b['tag'] == 'h4':
        b['zh'] = sub_text(b['en'], {
            'Presidential Regimes as Incubators for Populism': '总统制作为民粹主义的温床',
            'Safeguards against Populism': '防范民粹主义的保障机制',
            'What Makes a Populist?': '什么样的人算民粹主义者？',
            'Empirical Analysis and Executives': '实证分析与行政首脑'})

B['para-00004']['zh'] = (
'<p id="para-00004">在某些方面，总统制易于理解：选民选出一位可以追究责任的个人。由于选举定期举行，这一制度也呈现出稳定感。'
'<a href="references" data-type="cite" id="cite-00002" aria-label="Go to 16" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000249"><sup class="os-citation-number">16</sup></a> '
'除美国<span data-type="term" class="no-emphasis" id="term-00002" group-by="E">选举人团</span>这类独特设计外，总统直选通常被认为比议会间接推选首相更民主。'
'<a href="references" data-type="cite" id="cite-00003" aria-label="Go to 17" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000349"><sup class="os-citation-number">17</sup></a> '
'然而，正如 21 世纪民粹主义的兴起所显示的，民选总统亦有弊端。</p>'
)

B['para-00006']['zh'] = (
'<p id="para-00006"><span data-type="term" id="term-00004" group-by="p">民粹主义</span>以情绪动员面向大众，承诺在一个被认为由精英统治的体制中赋予普通人政治发言权。'
'21 世纪初，民粹主义以及近乎煽动家的领导人崛起，构成日益严峻的威胁，一些学者甚至认为民主正处于危机之中。'
'<a href="references" data-type="cite" id="cite-00006" aria-label="Go to 20" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000649"><sup class="os-citation-number">20</sup></a> '
'的确，民主为煽动家与民粹主义提供了机会。正如芝加哥大学教授威廉·G·豪厄尔与斯坦福大学教授特里·M·莫所指出的：“在古雅典，那个时代的思想家已经认识到，这种新颖的民主自治制度始终身处险境——因为就其本性而言，允许大众自由选择自己的领袖，就已埋下自我毁灭的种子。”'
'<a href="references" data-type="cite" id="cite-00007" aria-label="Go to 21" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000749"><sup class="os-citation-number">21</sup></a> '
'本节开头引述的戈培尔的话也暗含同一层意思。民粹主义的本质是“对精英、主流政治与既有制度抱有怀疑和敌意”。'
'<a href="references" data-type="cite" id="cite-00008" aria-label="Go to 22" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000849"><sup class="os-citation-number">22</sup></a> '
'民主制度（无论是总统制还是议会制）在多大程度上助长民粹运动的兴起并让民粹主义者持续执政？总统制是否比议会制给民粹领袖提供更多上位机会？哪种政体更能防范煽动家上台后可能造成的危害？</p>'
)

alt1 = 'Four European prime ministers stand in a circle. The one on the right speaks while the other three look on and listen.'
alt1z = '四位欧洲首相站成一圈，右侧一人在发言，其余三人旁观聆听。'
cap1 = '（从左至右）斯洛伐克前总理米库拉什·祖林达、斯洛文尼亚总理亚内兹·扬沙、阿尔巴尼亚前总理萨利·贝里沙与匈牙利总理维克托·欧尔班在 2010 年欧洲人民党峰会上交谈。（图片来源：“EPP Summit 25 March 2010 (125)”，欧洲人民党／Flickr，CC BY 2.0）'
B['fig-00001']['zh'] = fig_localize(B['fig-00001']['en'], cap1, {alt1: alt1z, 'Click to enlarge image of ' + alt1: '点击放大图片：' + alt1z})

B['para-00007']['zh'] = (
'<p id="para-00007">美国与巴西的经历为总统制提供了两个例证。美国的民粹主义传统悠久，可追溯至 19 世纪末的威廉·詹宁斯·<span data-type="term" class="no-emphasis" id="term-00006" group-by="B">布莱恩</span>；'
'<span data-type="term" class="no-emphasis" id="term-00007" group-by="T">特朗普</span>总统不过是美国民粹主义者中最新的一例。参选之初，特朗普便以民粹姿态示人，自称对抗那些不顾普通人利益的精英；他在<em data-effect="italics">《华尔街日报》</em>专栏中问道：“这个‘体制’对你和你的家人究竟怎么样？”'
'<a href="references" data-type="cite" id="cite-00009" aria-label="Go to 23" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000949"><sup class="os-citation-number">23</sup></a> '
'执政期间，特朗普诉诸选民中的特定群体，突出民粹主义的核心主题：政府低效无能，而他将开启一个回应民意、高效运转的新时代。'
'<a href="references" data-type="cite" id="cite-00010" aria-label="Go to 24" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001049"><sup class="os-citation-number">24</sup></a> '
'同样，2018 年当选的巴西总统雅伊尔·<span data-type="term" class="no-emphasis" id="term-00008" group-by="B">博索纳罗</span>被称为“热带特朗普”，呼应了民粹主义者推崇的反建制话语。'
'<a href="references" data-type="cite" id="cite-00011" aria-label="Go to 25" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001149"><sup class="os-citation-number">25</sup></a> '
'尽管如此，议会制国家同样出现过民粹领袖，例如捷克（安德烈·<span data-type="term" class="no-emphasis" id="term-00009" group-by="B">巴比什</span>）、希腊（阿莱克西斯·<span data-type="term" class="no-emphasis" id="term-00010" group-by="T">齐普拉斯</span>）与匈牙利（维克托·<span data-type="term" class="no-emphasis" id="term-00011" group-by="O">欧尔班</span>）。'
'<a href="references" data-type="cite" id="cite-00012" aria-label="Go to 26" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001249"><sup class="os-citation-number">26</sup></a> '
'此外，近 20 年来，一些半总统制国家也有民粹主义者登上领导岗位（如波兰的雅罗斯瓦夫·<span data-type="term" class="no-emphasis" id="term-00012" group-by="K">卡钦斯基</span>与斯洛文尼亚的亚内兹·<span data-type="term" class="no-emphasis" id="term-00013" group-by="J">扬沙</span>）。</p>'
)

B['para-00009']['zh'] = (
'<p id="para-00009">一些学者认为，相较于总统制，议会制更有能力回应催生民粹运动的条件。'
'<a href="references" data-type="cite" id="cite-00014" aria-label="Go to 28" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001449"><sup class="os-citation-number">28</sup></a> '
'议会民主制不仅往往拥有更完善的福利体系，也更能通过政策应对系统性不平等与政府低效等深层问题。有趣的是，东欧民粹政党的领导人人气似乎正在下滑。'
'<a href="references" data-type="cite" id="cite-00015" aria-label="Go to 29" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001549"><sup class="os-citation-number">29</sup></a></p>'
)

B['para-00010']['zh'] = sub_text(B['para-00010']['en'], {
 'This does not mean, however, that presidential regimes do not also possess safeguards.': '不过，这并不意味着总统制不具备防范机制。',
 'Presidential regimes possessing strong institutions and a consolidated democracy have the ability to address the problems demagogues cause even if they do not prevent their emergence.': '拥有强健制度与巩固民主的总统制，即便无法阻止煽动家出现，也有能力处理其造成的问题。',
 'Though the United States has a long history of populist movements, the influence of individual populists in the United States has thus far proven to be rather short lived.': '尽管美国的民粹运动历史悠久，但个别民粹主义者在美国的影响力迄今证明相当短暂。',
})

B['para-00011']['zh'] = (
'<p id="para-00011">尽管如此，民粹主义确实具有吸引力。回想一下，唐纳德·特朗普并非近年美国选举周期中唯一可被称为民粹主义者的候选人。'
'在 2016 年与 2020 年两届大选中，参议员伯尼·<span data-type="term" class="no-emphasis" id="term-00017" group-by="S">桑德斯</span>都从左翼提供了民粹主义选项。'
'虽然桑德斯最终两次都未赢得民主党提名，但他的存在表明民粹主义在整个政治光谱中都具有潜在吸引力，即便不同民粹主义流派的目标可能各异。'
'催生特朗普以及欧洲民粹运动的条件依然存在，这意味着左翼与右翼的民粹运动都可能再度兴起。'
'<a href="references" data-type="cite" id="cite-00016" aria-label="Go to 30" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001649"><sup class="os-citation-number">30</sup></a></p>'
)

B['para-00014']['zh'] = (
'<p id="para-00014">总统既拥有<span data-type="term" id="term-00014" group-by="f">正式权力</span>，也拥有非正式权力。否决权、提名最高法院大法官的权力（如美国），或召集国民议会并指定议会议题的权力（如厄瓜多尔），都是<span data-type="term" id="term-00014" group-by="f">正式权力</span>的例子；各国正式权力差异极大。'
'总统还拥有<span data-type="term" id="term-00021" group-by="i">非正式权力</span>，即经由传统、惯例或职位本身所固有的权力。人们常说总统拥有“<span data-type="term" id="term-00022" group-by="b">扩音讲台</span>”，意思是凭借职位，总统有机会就议题发声，并确保其声音被听见。'
'借此，总统可以直接向公民呼吁，说服公民（以及立法机关）相信行政首脑的方案是正确的。'
'与此相呼应，总统研究学者理查德·<span data-type="term" class="no-emphasis" id="term-00023" group-by="N">诺伊施塔特</span>指出，总统最伟大的权力或许正是<span data-type="term" class="no-emphasis" id="term-00024" group-by="p">说服的权力</span>。'
'<a href="references" data-type="cite" id="cite-00018" aria-label="Go to 32" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001849"><sup class="os-citation-number">32</sup></a></p>'
)
# fix duplicated term span in first sentence
B['para-00014']['zh'] = B['para-00014']['zh'].replace(
 '总统既拥有<span data-type="term" id="term-00014" group-by="f">正式权力</span>，也拥有非正式权力。否决权',
 '总统既拥有正式权力，也拥有非正式权力。否决权')

alt2 = 'Former President Donald Trump shakes the hand of Canadian Prime Minister Justin Trudeau. Former Prime Minister Theresa May and Prime Minister Narendra Modi stand at Trudeau’s side.'
alt2z = '美国前总统唐纳德·特朗普与加拿大总理贾斯廷·特鲁多握手，英国前首相特雷莎·梅与印度总理纳伦德拉·莫迪站在特鲁多身侧。'
cap2 = '2017 年二十国集团峰会上，美国前总统唐纳德·特朗普、加拿大总理贾斯廷·特鲁多、英国前首相特雷莎·梅与印度总理纳伦德拉·莫迪相互致意。（图片来源：“President Trump’s Trip to Germany and the G20 Summit”，Shealah Craighead／特朗普白宫档案馆／Flickr，公有领域）'
B['fig-00002']['zh'] = fig_localize(B['fig-00002']['en'], cap2, {alt2: alt2z, 'Click to enlarge image of ' + alt2: '点击放大图片：' + alt2z})

B['para-00015']['zh'] = sub_text(B['para-00015']['en'], {
 '<span data-type="term" class="no-emphasis" id="term-00025" group-by="p">public approval rating</span>': '<span data-type="term" class="no-emphasis" id="term-00025" group-by="p">公众支持率</span>',
 'A key component of a president’s power to persuade is the president’s ': '总统说服力的一个关键组成部分是其',
 '. In today’s political environment, a great deal of attention is given to this number.': '。在当今政治环境中，这一数字备受关注。',
 'In the United States, Gallup conducts multiday surveys to compute a president’s ongoing job approval rating.': '在美国，盖洛普公司通过多日民调计算总统持续性的执政支持率。',
 'The importance of the public approval rating has even shown up in popular movies such as the 1995 film ': '公众支持率的重要性甚至出现在流行电影中，例如 1995 年的',
 ' In the film, fictional President Alan Shepherd and his Chief of Staff A. J. MacInerney discuss the prospect of the president dating.': '。片中，虚构的艾伦·谢泼德总统与其幕僚长 A·J·麦金纳尼谈论总统谈恋爱的可能性。',
})
B['para-00016']['zh'] = '<p id="para-00016">谢泼德：我不想去查看民调样本，看这样行不行，就好像我要请求批准晚回家一个小时一样。这不是美国人民该管的事。</p>'
B['para-00018']['zh'] = '<p id="para-00018">虽然这部电影是虚构的，却说明了一个重要道理——民调下滑会对总统的立法议程产生怎样的影响。</p>'

save(slug, d)
