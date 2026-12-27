# -*- coding: utf-8 -*-
"""D078: Chapter 6 key terms, summary, further exploration, activities & QA."""
import sys, re
sys.path.insert(0, 'tools/translations')
from d078_common import *

# ---------- 6-key-terms ----------
s = '6-key-terms'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '关键术语'),
 'blk-00001': h2_cookbook_zh('关键术语'),
}
GL = [
 ('adaptive optics', '自适应光学', '与望远镜配合使用的系统，可补偿大气造成的图像畸变，从而获得更清晰的像'),
 ('aperture', '口径', '望远镜主透镜或主镜的直径'),
 ('charge-coupled device (CCD)', '电荷耦合器件（CCD）', '高灵敏度电磁辐射电子探测器阵列，置于望远镜（或相机镜头）焦点处记录图像或光谱'),
 ('chromatic aberration', '色差', '当进入透明材料的各波长聚焦在不同位置时，使像显得模糊的畸变'),
 ('detector', '探测器', '对电磁辐射敏感、用于记录天文观测结果的装置'),
 ('eyepiece', '目镜', '用于观察望远镜物镜或主镜所成像的放大透镜'),
 ('focus', '焦点', '（望远镜的）镜面或透镜使光线会聚的点'),
 ('interference', '干涉', '多列波混合时波峰与波谷交替相互加强或抵消的过程'),
 ('interferometer', '干涉仪', '把一台或多台望远镜的电磁辐射组合起来，以获得相当于口径等于各望远镜间基线长度的单一望远镜之分辨率的仪器'),
 ('interferometer array', '干涉仪阵列', '多面射电天线的组合，实际上相当于大量双天线干涉仪共同工作'),
 ('prime focus', '主焦点', '望远镜中物镜或主镜将光聚焦的位置'),
 ('radar', '雷达', '向目标发射无线电波并探测其反射回波的技术；用于测定目标的距离与运动或对其成像'),
 ('reflecting telescope', '反射望远镜', '以凹面镜为主要集光元件的望远镜'),
 ('refracting telescope', '折射望远镜', '以透镜或透镜组为主要集光元件的望远镜'),
 ('resolution', '分辨率', '图像中的细节程度；具体指能够分辨的最小角（或线）尺度特征'),
 ('seeing', '视宁度', '地球大气的不稳定使望远镜图像模糊；视宁度好意味着大气稳定'),
 ('telescope', '望远镜', '用于收集可见光或其他电磁辐射的仪器'),
]
for bid, blk in b.items():
    if blk['tag'] == 'dl' if isinstance(blk, dict) else False: pass
for bid, blk in b.items():
    if isinstance(blk, dict): continue
    mt = re.search(r'<dt>([\s\S]*?)</dt>', blk)
    if not mt: continue
    term = mt.group(1)
    for en_t, zh_t, zh_d in GL:
        if term == en_t:
            z[bid] = dl_zh(blk, zh_t, zh_d)
            break
    else:
        raise AssertionError('unmapped term: ' + term)
save(s, '关键术语', z)

# ---------- 6-summary ----------
s = '6-summary'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '本章小结'),
 'blk-00001': h2_cookbook_zh('本章小结'),
 'fs-id1167469579898': p('fs-id1167469579898', '望远镜收集来自天文光源的微弱光并使其聚焦，由仪器按波长分选，随后导向探测器形成永久记录。望远镜的集光能力由口径（即开口）决定，也就是其最大或主透镜、主镜的面积。望远镜的主光学元件要么是凸透镜（折射望远镜），要么是凹面镜（反射望远镜），负责把光聚焦。大多数大型望远镜是反射式，因为光不必穿过玻璃，大镜面更易制造和支撑。'),
 'fs-id1167470606131': p('fs-id1167470606131', '制造与支撑轻质镜面的新技术促成了 1990 年以来多架大型望远镜的建成。天文台址必须精心挑选，要求天气晴朗、天空黑暗、水汽少且大气视宁度优良（湍动弱）。可见光与红外望远镜的分辨率会因地球大气湍动而下降；不过自适应光学技术可实时校正这种湍动，获得极为精细的图像。'),
 'fs-id1167469718296': p('fs-id1167469718296', '可见光探测器包括人眼、照相胶片和电荷耦合器件（CCD）。对红外辐射敏感的探测器必须冷却到极低温度，因为望远镜内外一切物体都在发出红外波。光谱仪把光色散成光谱加以记录，供详细分析。'),
 'fs-id1167470732320': R(b['fs-id1167470732320'], [
   ('In the 1930s, radio astronomy was pioneered by Karl G. Jansky and Grote Reber.',
    '20 世纪 30 年代，卡尔·G·央斯基与格罗特·雷伯开创了射电天文学。'),
   ('A radio telescope is basically a radio antenna (often a large, curved dish) connected to a receiver.',
    '射电望远镜本质上是连接接收机的射电天线（常为大型曲面碟形天线）。'),
   ('Significantly enhanced resolution can be obtained with interferometers, including interferometer arrays like the 27-element VLA and the 66-element ALMA.',
    '借助干涉仪，包括由 27 面天线组成的 VLA 与 66 面天线组成的 ALMA 等干涉仪阵列，可显著提高分辨率。'),
   ('Expanding to very long baseline interferometers, radio astronomers can achieve resolutions as precise as 0.0001 arcsecond.',
    '扩展到甚长基线干涉仪后，射电天文学家可获得精密至 0.0001 角秒的分辨率。'),
   ('Radar astronomy involves transmitting as well as receiving.',
    '雷达天文学既包括发射也包括接收。'),
   ('The largest radio telescope dish currently in operation is the 500-meter FAST bowl in China."',
    '目前运行中的最大射电望远镜碟面是中国的 500 米 FAST 球面天线。"'),
 ]),
 'fs-id1167469456395': p('fs-id1167469456395', '红外观测既可在干燥山峰的地面设施进行，也可由飞机和空间望远镜完成。紫外、X 射线与伽马射线观测必须在大气层之上进行。近几十年来，已发射多颗绕地天文台在这些波段开展观测。口径最大的空间望远镜是 2022 年投入运行、观测红外天空的詹姆斯·韦布空间望远镜；钱德拉与费米分别是顶尖的 X 射线与伽马射线天文台。'),
 'fs-id1167470625677': R(b['fs-id1167470625677'], [
   ('The largest space telescope yet, the 6.5-meter <span data-type="term" class="no-emphasis" id="term-00002" group-by="J">James Webb Space Telescope</span>, was launched in December 2021 and is sending back a flood of useful information about the infrared universe.',
    '迄今最大的空间望远镜——6.5 米<span data-type="term" class="no-emphasis" id="term-00002" group-by="J">詹姆斯·韦布空间望远镜</span>于 2021 年 12 月发射，正源源不断发回关于红外宇宙的宝贵信息。'),
   ('New and even larger telescopes are on the drawing boards.',
    '更新、更大的望远镜正在设计之中。'),
   ('Gamma-ray astronomers are planning to build the CTA to measure very energetic gamma rays.',
    '伽马射线天文学家计划建造 CTA，以测量能量极高的伽马射线。'),
   ('Astronomers built the Vera Rubin Observatory to observe with a field of view that is unprecedented in size, and are planning a new generation of visible-light/infrared telescopes with apertures of 24.5 to 39 meters in diameter.',
    '天文学家已建成薇拉·鲁宾天文台，拥有空前宽阔的视场；并正规划口径 24.5～39 米的新一代可见光/红外望远镜。'),
 ]),
}
save(s, '本章小结', z)

# ---------- 6-for-further-exploration ----------
s = '6-for-further-exploration'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '延伸阅读'),
 'blk-00001': h2_cookbook_zh('延伸阅读'),
 'blk-00003': '<h3 data-type="title"> articles </h3>'.replace(' articles ', '文章'),
 'para-00001': local(R(b['para-00001'], [
   ('Review of an electronically enhanced amateur telescope that lets you see deep-sky objects even with city lights.',
    '评述一款电子增强型业余望远镜，即便在城市灯光下也能观测深空天体。'),
 ])),
 'para-00002': local(R(b['para-00002'], [
   ('On the discoveries and discontinuation of the flying infrared observatory.',
    '介绍这架机载红外天文台的发现与停飞。'),
 ])),
 'para-00003': local(R(b['para-00003'], [
   ('Survey of major radio instruments and projects.', '综述主要射电仪器与项目。'),
 ])),
 'para-00004': local(R(b['para-00004'], [
   ('A primer on how to choose a first amateur telescope.', '入门指南：如何挑选第一架业余望远镜。'),
 ])),
 'para-00005': local(R(b['para-00005'], [
   ('On Nancy Roman and Vera Rubin, their work, and the telescopes named after them.',
    '介绍南希·罗曼与薇拉·鲁宾、她们的工作及以她们命名的望远镜。'),
 ])),
 'para-00006': local(R(b['para-00006'], [
   ('On how time is allotted on the major research telescopes.', '介绍大型研究望远镜的机时分配方式。'),
   ('About ALMA and the Square Kilometer Array.', '关于 ALMA 与平方公里阵列。'),
 ])),
 'para-00007': local(R(b['para-00007'], [('On the Hale 200-inch telescope.', '关于海尔 200 英寸望远镜。')])),
 'para-00008': local(R(b['para-00008'], [
   ('On the giant ground-based telescopes that are being planned for the future (in two parts).',
    '分两部分介绍未来规划中的地面巨型望远镜。'),
 ])),
 'para-00009': local(R(b['para-00009'], [
   ('Brief historical introduction, focusing on Hans Lippershey.', '以汉斯·利伯希为重点的简明历史介绍。'),
 ])),
 'para-00010': local(R(b['para-00010'], [('12-page album with explanations.', '12 页图集并附解说。')])),
 'para-00011': local(R(b['para-00011'], [
   ('Review of the operations of the Spitzer Space Telescope; mostly an album of its images.',
    '评述斯皮策空间望远镜的运行情况，主要为其图像图集。'),
 ])),
 'para-00012': local(R(b['para-00012'], [
   ('A history of the giant radio telescope that was destroyed by a storm in 2020.',
    '回顾这架在 2020 年毁于风暴的巨型射电望远镜的历史。'),
 ])),
 'para-00013': local(R(b['para-00013'], [
   ('A good discussion of the danger that huge numbers of new reflective satellites (to provide Wi-Fi) pose to the darkness of the night sky for astronomers.',
    '深入探讨大量新型反射卫星（用于提供无线网络）对天文学家所依赖的暗夜天空构成的威胁。'),
 ])),
 'para-00014': local(R(b['para-00014'], [
   ('A history of X-ray Astronomy, focusing on the early space telescopes and their discoveries.',
    'X 射线天文学史，聚焦早期空间望远镜及其发现。'),
 ])),
 'jameswebbpara': p('jameswebbpara', '<em data-effect="italics">詹姆斯·韦布空间望远镜</em>'),
 'para-00015': local(R(b['para-00015'], [('The instruments and engineering challenges.', '介绍其仪器与工程挑战。')])),
 'para-00016': local(R(b['para-00016'], [
   ('The senior project scientist previews the giant infrared telescope NASA is launching.',
    '首席项目科学家预告 NASA 即将发射的巨型红外望远镜。'),
 ])),
 'para-00017': local(R(b['para-00017'], [
   ('On the work of the Webb in its first year and some of the first images.',
    '介绍韦布首年的工作与部分首批图像。'),
 ])),
 'para-00018': local(R(b['para-00018'], [('A quick overview of the first images released.', '简要概览首批发布的图像。')])),
 'blk-00005': '<h4 data-type="title">网站</h4>',
 'fs-id1167470704622': local(R(b['fs-id1167470704622'], [
   ('Websites for major telescopes are given in', '主要望远镜的网址见'),
 ])),
 'newline23': p('newline23', '关于近地轨道卫星群的信息<span data-type="newline"><br></span>'),
 'satleo': local(sub_items(b['satleo'], [
   '美国天文学会关于该议题的页面（含最新动态与链接）：<a href="https://aas.org/posts/advocacy/2020/12/impacts-large-satellite-constellations-astronomy-live-updates" target="_blank" rel="noopener nofollow" aria-label="转到 https://aas.org/posts/advocacy/2020/12/impacts-large-satellite-constellations-astronomy-live-updates" data-bare-link="true">https://aas.org/posts/advocacy/2020/12/impacts-large-satellite-constellations-astronomy-live-updates</a>',
   'Lawler, S. “Space-X’s Starlink Satellites are About to Ruin Stargazing Forever”，刊于<em data-effect="italics">《天文学》</em>杂志网站（2020 年 11 月 25 日）：<a href="https://astronomy.com/news/2020/11/spacexs-starlink-satellites-are-about-to-ruin-stargazing-for-everyone" target="_blank" rel="noopener nofollow" aria-label="转到文章" data-bare-link="true">https://astronomy.com/news/2020/11/spacexs-starlink-satellites-are-about-to-ruin-stargazing-for-everyone</a>',
   'Patel, N. “Satellite Mega-constellations Risk Ruining Astronomy Forever”，刊于<em data-effect="italics">《技术评论》</em>，2020 年 9 月 2 日：<a href="https://www.technologyreview.com/2020/09/02/1007938/satellite-mega-constellations-risk-ruining-astronomy-forever/" target="_blank" rel="noopener nofollow" aria-label="转到文章" data-bare-link="true">https://www.technologyreview.com/2020/09/02/1007938/satellite-mega-constellations-risk-ruining-astronomy-forever/</a>',
 ])),
 'blk-00007': '<h4 data-type="title">视频</h4>',
}
VID = [
 ('para-00019', '捕捉光：', 'ESOCast #46：为欧洲南方天文台 50 周年制作，生动介绍现代望远镜的探测器与摄谱仪（10:56）。另见：'),
 ('para-00020', '一位 ESO 天文学家的一天：', 'ESOCast #4：现代如何用大型望远镜观测；带您走进甚大望远镜天文台幕后（6:00）。'),
 ('para-00021', '詹姆斯·韦布空间望远镜首批成果：', '伯克利分校亚历克斯·菲利彭科博士从内部视角精彩介绍该望远镜的预期任务与头几个月实际成果；出自硅谷天文学讲座（1:29:44）。'),
 ('para-00022', '从银到硅：', 'Hubblecast #21：天文探测器从手绘到 CCD 的发展史（7:42）。'),
 ('para-00023', '从紫外到红外：哈勃与韦布望远镜对比：', 'Hubblecast #126：比较二者在电磁波不同波段的能力（4:47）。'),
 ('para-00024', '全波段所见星系：', '斯皮策天文台的科学家展示同一星系在不同波长下的不同面貌（6:23）。'),
 ('para-00025', '如何让恒星不再闪烁：', 'ESOCast #34：介绍获得更高分辨率的自适应光学技术，重点讲解激光导星仪器（8:50）。'),
 ('para-00026', '哈勃科学家讲述哈勃史：', 'Hubblecast #42：访谈关键人物，还原哈勃的规划、制造与维修历程（9:41）。'),
 ('para-00027', '詹姆斯·韦布空间望远镜任务导论：', '面向公众介绍这台新型空间红外望远镜（3:44）。'),
 ('para-00028', '凯克望远镜：', '一部带字幕的无声影片，介绍凯克望远镜及其开展的工作，含精美画面（6:49）。'),
 ('para-00029', '让宇宙鲜活起来：哈勃图像背后：', 'Hubblecast #10：讲解哈勃原始数据如何变成教材中精美的哈勃图像（6:28）。'),
 ('para-00030', '南希·罗曼：哈勃之母：', '讲述这位 NASA 女天文学家的生平与事业，她的工作催生了哈勃空间望远镜（5:25）。'),
 ('para-00031', '看见不可见：', '介绍电磁波不可见波段、探测它们的望远镜以及哪些天体在此最为突出（9:12）。'),
 ('para-00032', 'SOFIA：机载天文台：', '介绍装在改装 747 飞机内飞行的红外望远镜（11:25）。'),
 ('para-00033', '技术来救场：', 'Hubblecast #20：探讨近年技术如何使天文学家得以建造更大、更高效的望远镜（9:23）。'),
 ('para-00034', '阿塔卡马大型毫米波阵列（ALMA）：', '一段富有戏剧性的配乐字幕短片，介绍南美洲这座巨型射电望远镜阵列（3:19）。'),
]
for bid, lead, desc in VID:
    zh = local(R(b[bid], [(tag_text(b[bid], 'p').split(':')[0] + ':', lead)])) if False else None
    # replace only the leading English title up to first colon/period and append Chinese description
    txt = b[bid]
    m = re.match(r'(<p id="[^"]+">)([^:<]*?)(:|<)([\s\S]*)', txt)
    if m and m.group(2).strip() and 'http' not in m.group(2):
        # Keep URL and append description after final </a> or at end
        head = m.group(2)
        assert head in txt
        # Replace title text inside <p> leading portion
        zh = txt.replace('>' + head + m.group(3), '>' + lead + m.group(3), 1)
        # append Chinese description before </p>
        idx = zh.rfind('</p>')
        zh = zh[:idx] + ' ' + desc + zh[idx:]
    else:
        # e.g. "Catching Light: <a ...>url</a>. ESOCast..."
        m2 = re.match(r'(<p id="[^"]+">)([^:]*?)(:\s*<a\b[\s\S]*?</a>)(\.)?([\s\S]*)', txt)
        assert m2, (bid, txt[:200])
        zh = m2.group(1) + lead + m2.group(3) + (m2.group(4) or '') + ' ' + desc
        # if there is trailing English description, remove it
    z[bid] = local(zh)
# special: para-00019 has second URL reference
z['para-00019'] = local(R(b['para-00019'], [
  ('Catching Light:', '捕捉光：'),
  ('ESOCast #46: A dramatic introduction to detectors and spectrographs for modern telescopes, made on the occasion of the 50th anniversary of ESO (10:56). See also:',
   'ESOCast #46：为欧洲南方天文台 50 周年制作，生动介绍现代望远镜的探测器与摄谱仪（10:56）。另见：'),
]))
z['para-00035'] = local(R(b['para-00035'], [
  ('The History of Telescopes: New Views of the Skies:', '《望远镜史：天空的新视野》：'),
  ('and Bigger is Better:', '与《越大越好》：'),
  ('In these two episodes of the Hubblecast from ESA, host Dr. Joe Liske takes viewers on a good-natured tour of telescopes, how they work, and how they evolved over the years.',
   '在这两集 ESA《哈勃播报》中，主持人乔·利斯克博士以轻松友好的方式带观众游览望远镜、其工作原理及历年演变。'),
]))
save(s, '延伸阅读', z)

# ---------- 6-collaborative-group-activities ----------
s = '6-collaborative-group-activities'
b = {k: v['en'] for k, v in by(s).items()}
items_zh = [
 '大多数大型望远镜收到的观测项目申请远多于一年中可用的夜间观测时间。假设你的小组是向天文台台长汇报的望远镜时间分配委员会。你会用什么标准决定如何分配望远镜机时？可以采取哪些步骤，确保所有同事都认为过程公平、且在今后的天文学会议上仍愿意与你交流？',
 '你的小组是一个由紧张不安的天文学家组成的委员会，准备向你们这个欧洲小国的政府部长提议，与其他国家共同出资，在智利安第斯山脉高而干燥的沙漠中建造世界最大的望远镜。你预计部长们会对支持该项目持强烈怀疑态度。你会提出哪些论据说服他们参与？',
 '上一活动中的那几位政府部长请你列出一份清单，比较把世界最大望远镜建在智利山区（而非欧洲某座山上）的利弊。你的小组会在两栏各列些什么？',
 '你的小组应讨论并列出大型可见光望远镜与大型射电望远镜一次观测Session可能存在的全部差异。（提示：注意由于太阳在许多射电波长下并不特别明亮，射电望远镜的观测常可在白天进行。）',
 '除光污染外，天文学还面临另一种“环境威胁”：地面通信溢出到此前保留给射电天文学的“频道”（波长与频率）。例如手机需求意味着更多射电频道将用于此用途。来自宇宙射电源的微弱信号可能被淹没在地球人交谈（转换并作为无线电波发射）的海洋中。假设你的小组是一个国会委员会，同时受到想保留清晰频道做天文学研究的射电天文学家、以及因扩大手机使用而获利丰厚的公司的游说。双方的哪些论据会打动你？',
 '当夏威夷冒纳凯阿的新三十米望远镜台址举行奠基仪式时，一群夏威夷原住民宣布反对该项目，因为天文学家在一座原住民视为圣地的山上建造了过多望远镜。你可以在 <a href="http://www.nytimes.com/2015/12/04/science/space/hawaii-court-rescinds-permit-to-build-thirty-meter-telescope.html?_r=0" aria-label="Go to http://www.nytimes.com/2015/12/04/science/space/hawaii-court-rescinds-permit-to-build-thirty-meter-telescope.html?_r=0" data-bare-link="true">纽约时报相关报道</a> 与 <a href="http://www.nature.com/news/the-mountain-top-battle-over-the-thirty-meter-telescope-1.18446" aria-label="Go to http://www.nature.com/news/the-mountain-top-battle-over-the-thirty-meter-telescope-1.18446" data-bare-link="true">《自然》相关报道</a> 阅读更多争议。小组掌握事实后，讨论双方主张。你认为该如何解决？',
 '如果可以申请使用一台大型现代望远镜，你最想弄清什么？你会选用哪台望远镜，为什么？',
 '光污染（溢出到夜空中的光线使行星和恒星难以看清）过去主要是天文学家关心的问题。如今溢散的夜间灯光也引起环保人士和担忧全球变暖者的关注。你的小组能想出哪些非天文学理由来反对光污染？',
]
z = {
 f'title-{s}': title_block(s, '小组协作活动'),
 'blk-00001': h2_cookbook_zh('小组协作活动'),
 'fs-id1167470696667': local(sub_items(b['fs-id1167470696667'], items_zh)),
}
z['fs-id1167470696667'] = z['fs-id1167470696667'].replace('一次观测Session可能', '一次观测时段可能')
save(s, '小组协作活动', z)

# ---------- chapter 6 QA ----------
QA6 = {
 '6-review-questions': ('复习问题', {
  'fs-id1167470603990': '现代天文仪器的三个基本组成部分是什么？各用一到两句话描述。',
  'fs-id1167470659658': '说出电磁辐射容易到达地球表面的两个光谱窗口，并分别描述目前每个窗口中口径最大的望远镜。',
  'fs-id1167470664299': '列出电磁波谱下列波段中目前在役口径最大的单台望远镜：射电、X 射线、伽马射线。',
  'fs-id1167470764620': '天文学家讨论望远镜口径时总说越大越好。请解释原因。',
  'fs-id1167470595020': '帕洛玛天文台海尔望远镜口径 5 米，凯克 I 望远镜口径 10 米。在相同时间内，凯克望远镜比海尔望远镜多收集多少光？',
  'fs-id1167470606868': '“反射”望远镜与“折射”望远镜分别指什么？',
  'fs-id1167470675673': '为什么世界上最大的可见光望远镜都用镜面而非透镜制造？',
  'fs-id1167470607851': '比较人眼、照相胶片和 CCD 作为光探测器的优劣。各自有哪些优缺点？',
  'fs-id1167470707122': '什么是电荷耦合器件（CCD），它在天文学中如何应用？',
  'fs-id1167470684800': '为什么在红外波段观测很困难？天文学家如何应对这一困难？',
  'fs-id1167470665415': '射电观测与雷达观测常使用同一天线，但两者是很不同的技术。请从所需设备、所用方法和所得结果三方面比较并对照射电天文学与雷达天文学。',
  'fs-id1167470568319': '回看<a href="6-4-radio-telescopes" class="autogenerated-content" aria-label="查看图 6.18" data-page-slug="6-4-radio-telescopes" data-page-uuid="99df183c-aa08-41b0-b02e-bb641d304cb9" data-page-fragment="OSC_Astro_06_04_RadioImage">图 6.18</a> 中的天鹅座 A，重读图注。图像边缘巨大射电瓣中的物质，<em data-effect="italics">至少</em>是多少年前从中心抛出的？',
  'fs-id1167470809352': '天文学家为何把望远镜送入地球轨道？对光谱不同区域有哪些优势？',
  'fs-id1167470764009': '哈勃空间望远镜曾存在什么问题，又是如何解决的？',
  'fs-id1167470696074': '描述射电天文学家为获得与可见光天文学家相当的分辨率所使用的技术。',
  'fs-id1167470596484': '天文学家未来计划建造怎样的地面可见光与红外望远镜？为何建在地面而非太空？',
  'fs-id1167471065047': '描述一台天文学家计划未来发射入太空的可见光或红外望远镜。',
 }),
 '6-thought-questions': ('思考问题', {
  'fs-id1167470705557': '如果用虹膜光阑（遮住透镜边缘、缩小孔径从而减少通光量）把透镜“收小”，它所成的像会发生什么变化？',
  'fs-id1167470706725': '理想天文探测器应具备哪些性质？实际 CCD 的性质与这一理想有多接近？',
  'fs-id1167470612999': '几十年前，威尔逊山与帕洛玛天文台的天文学家每年每人约有 60 个观测夜；如今一位天文学家能分到大型望远镜每年 10 个夜晚就算幸运。你能提出这一变化的一些原因吗？',
  'fs-id1167470675507': '世界上最大的天文台群位于地球最高的山冒纳凯阿。天文学家选择台址时会考虑哪些因素？别忘了实际因素。例如，天文学家是否应考虑在迪纳利山（麦金利山）或珠穆朗玛峰建天文台？',
  'fs-id1167470697562': '假设你要为可见光天文台、红外天文台和射电天文台选址。各自最主要的优良标准是什么？当今公认最佳台址分别在哪里？',
  'fs-id1167470681522': '射电天文学涉及的波长远长于可见光，而许多绕地天文台已在探测极短波长的辐射。你预期极长波长与极短波段的辐射分别会与哪类天体和物理条件相关？',
  'fs-id1167470683034': '一所临海大学的院长（大学时并非理科生）提议就在校园里建一台红外望远镜，并放在舒适的 heated 圆顶中，好让天文学家在寒冷冬夜也能舒适工作。请批评该提议并给出理由。',
 }),
 '6-figuring-for-yourself': ('为自己计算', {
  'fs-id1167470681501': '一架 10 米望远镜的面积是多少平方米？',
  'fs-id1167470554846': '整个天空中肉眼可见的恒星约有 9000 颗（设想你能看到全球、包括南北两半球），天空总面积约 41200 平方度。每平方度可见多少颗星？每平方角秒呢？',
  'fs-id1167470679742': '理论上（即不考虑视宁度限制），望远镜分辨率与其直径成反比。ALMA 以最长基线工作时的分辨率比阿雷西博望远镜好多少？',
  'fs-id1167470660106': '白昼瞳孔直径通常约 3 毫米，暗处则扩张至约 7 毫米。暗处集光量多多少？',
  'fs-id1167470704033': '一架直径 8 米的望远镜比完全暗适应的 7 毫米人眼多收集多少光？',
  'fs-id1167470663551': '凯克望远镜（10 米口径主镜）比主镜直径 25 厘米（0.25 米）的业余望远镜多收集多少光？',
  'fs-id1167470747111': '人们常对反射望远镜中央装有副镜以把光引出到便于安装大型仪器的焦点感到不安，问：“这不是损失了光吗？”确实会损失一些，但没有更好的替代方案。你可以估算损失比例：双子北望远镜的主镜（<a href="6-1-telescopes" class="autogenerated-content" aria-label="查看图 6.6" data-page-slug="6-1-telescopes" data-page-uuid="7c547388-eced-47de-80c9-4826b072356e" data-page-fragment="OSC_Astro_06_01_Focusarran">图 6.6</a> 底部那面）直径 8 米，顶部副镜直径约 1 米。用圆面积公式估算副镜遮挡的光所占比例。',
  'fs-id1167470632642': '如今望远镜可在温暖的房间里远程操控，但约 25 年前，天文学家必须在望远镜旁引导它，使其精确对准目标。在帕洛玛 200 英寸这样的大望远镜上，天文学家坐在望远镜顶部副镜所在的吊篮里，如<a href="6-1-telescopes" class="autogenerated-content" aria-label="查看图 6.6" data-page-slug="6-1-telescopes" data-page-uuid="7c547388-eced-47de-80c9-4826b072356e" data-page-fragment="OSC_Astro_06_01_Focusarran">图 6.6</a> 所示。为便于计算，假设吊篮直径 40 英寸，求被遮挡光的比例。',
  'fs-id1167470606169': '哈勃空间望远镜建造耗资约 17 亿美元，航天飞机发射耗资 3 亿美元，每年运行费 2.5 亿美元。若望远镜寿命 20 年，总费用折合每年多少？每天多少？若只有 30% 的时间可用于实际观测，天文学家在该仪器上的每观测小时和每观测分钟成本是多少？折合美国每人多少？你对哈勃空间望远镜的投资划算吗？',
  'fs-id1167470603070': '詹姆斯·韦布空间望远镜（6 米口径主镜）比哈勃空间望远镜（2.4 米口径）多收集多少光？',
  'fs-id1167470772591': '帕洛玛望远镜 5 米主镜重 14.5 吨。若造一面厚度与帕洛玛相同、仅尺寸更大的 10 米镜面，会有多重？',
 }),
}
for s, (title_zh, stems) in QA6.items():
    b = {k: v['en'] for k, v in by(s).items()}
    z = {f'title-{s}': title_block(s, title_zh)}
    # find heading
    for bid, h in b.items():
        if bid.startswith('blk-'):
            z[bid] = h3_title_zh(title_zh) if h.startswith('<h3') else h2_cookbook_zh(title_zh)
    by_stem = {}
    for bid, blk in b.items():
        m = re.search(r'<div class="os-problem-container">\s*<p[^>]*>([\s\S]*?)</p>', blk)
        if m: by_stem[re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(1))).strip()] = bid
    assert len(by_stem) == len(stems), (s, len(by_stem), len(stems))
    for i, (bid, stem) in enumerate(stems.items()):
        parent = list(by_stem.values())[i]
        z[parent] = prob_zh(b[parent], stem)
    save(s, title_zh, z)
