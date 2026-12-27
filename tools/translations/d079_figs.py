# -*- coding: utf-8 -*-
"""D36-079 图题与图注中文映射。"""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from d079_patch import P, fig, p

B = lambda s: {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{s}.json'))['blocks']}

# (slug, block_id, 图题, 图注, alt)
FIGS = [
 ('9-thinking-ahead','OSC_Astro_09_00_Astronaut','阿波罗 11 号宇航员巴兹·奥尔德林在月球表面。',
  '阿波罗 11 号宇航员埃德温·“巴兹”·奥尔德林站在月面，身穿宇航服、面罩映出登月舱与摄影者。由于月球没有大气、海洋或地质活动，照片中的脚印很可能将保存数百万年。（来源：NASA）',
  '阿波罗 11 号宇航员奥尔德林站在月球表面，面罩中映出登月舱。'),
 ('10-thinking-ahead','OSC_Astro_10_00_SpiritRov','火星上的勇气号巡视器。',
  '这张 2004 年图像显示火星探测巡视器勇气号在红色行星表面留下的车辙。勇气号在火星上工作于 2004 至 2010 年，运行时间约为设计寿命的二十倍，行驶超过 7 千米。（来源：NASA/JPL/Cornell）',
  '勇气号巡视器在火星表面留下的车辙与岩石。'),
 ('11-thinking-ahead','OSC_Astro_11_00_GiantPlan','巨行星。',
  '太阳系四颗巨行星都拥有氢大气，但较温暖的木星与土星呈现棕、米、红、白色云带，被认为由氨冰颗粒组成；更遥远的天王星与海王星因大气含甲烷而呈蓝色。（来源：NASA/JPL）',
  '木星、土星、天王星与海王星四颗巨行星的对比图。'),
 ('10-1-the-nearest-planets-an-overview','OSC_Astro_10_01_Venus','先驱者金星号轨道器拍摄的金星。',
  '这张紫外图像显示金星上层大气的云结构，在可见光波段不可见；注意完全看不到行星表面。（来源：NASA/JPL）',
  '先驱者金星号拍摄的金星紫外云带图像。'),
 ('10-1-the-nearest-planets-an-overview','OSC_Astro_10_01_Mars','从地球表面看到的火星。',
  '地面望远镜拍摄的火星，可见暗色斑块与白色极冠。（来源：NASA/JPL）',
  '地面望远镜拍摄的火星圆盘与极冠。'),
 ('10-1-the-nearest-planets-an-overview','OSC_Astro_10_01_MarsGlobe','洛厄尔的火星仪。',
  '珀西瓦尔·洛厄尔根据自己观测绘制的火星表面 globe，上面标出他想象的“运河”。（来源：洛厄尔天文台）',
  '刻有火星暗斑与“运河”的早期火星仪。'),
 ('10-1-the-nearest-planets-an-overview','OSC_Astro_10_01_Lowell','珀西瓦尔·洛厄尔（1855—1916）。',
  '美国天文学家珀西瓦尔·洛厄尔，洛厄尔天文台创建者，以火星“运河”观测及冥王星发现相关倡议闻名。（来源：洛厄尔天文台）',
  '珀西瓦尔·洛厄尔的肖像。'),
 ('10-2-the-geology-of-venus','OSC_Astro_10_02_RadarMap','金星雷达地图。',
  '这幅拼接图像分辨率约 3 千米；颜色为人工合成，用以表示高程：蓝色代表低地，棕色与白色代表高地。绵延赤道附近的大陆阿芙罗狄蒂高地表面较亮（较粗糙）。（来源：NASA/JPL/MIT/斯坦福）',
  '金星的彩色雷达成像全球地图，显示高地与低地。'),
 ('10-2-the-geology-of-venus','OSC_Astro_10_02_Craters','金星上的撞击坑。',
  '麦哲伦号雷达图像中的金星撞击坑，周围有明亮的溅射物与隆起坑缘。（来源：NASA/JPL）',
  '金星表面雷达影像中的撞击坑。'),
 ('10-2-the-geology-of-venus','OSC_Astro_10_02_Pancake','金星上的煎饼状火山。',
  '麦哲伦号雷达拍摄的扁平圆顶“煎饼状”火山，由高黏度熔岩缓慢挤出形成。（来源：NASA/JPL）',
  '金星表面多个圆而扁平的煎饼状火山穹丘。'),
 ('10-2-the-geology-of-venus','OSC_Astro_10_02_MissPiggy','“小猪小姐”冕状构造。',
  '金星表面直径约 100 千米的冕状构造，由地幔物质上涌拉裂地壳形成。（来源：NASA/JPL）',
  '金星表面椭圆形的冕状构造雷达图。'),
 ('10-2-the-geology-of-venus','OSC_Astro_10_02_Ridges','山脊与裂隙。',
  '麦哲伦号雷达图显示金星地壳受挤压与拉伸形成的平行山脊和断裂带。（来源：NASA/JPL）',
  '金星表面平行延伸的构造山脊与裂缝。'),
 ('10-2-the-geology-of-venus','OSC_Astro_10_02_VenusSurfa','金星表面。',
  '金星 13 号着陆器拍摄的地表：平坦的玄武岩板与碎砾，天空呈昏暗橙黄色。（来源：苏联金星号任务 / NASA 存档）',
  '金星着陆器拍摄的岩石地表与橙黄色天空。'),
 ('10-5-water-and-life-on-mars','OSC_Astro_10_05_Evidence','火星液态水的证据。',
  '轨道器在不同区域探测到黏土、硫酸盐等含水矿物与层状沉积，指示远古液态水环境。（来源：NASA/JPL/University of Arizona）',
  '火星表面含水矿物沉积的彩色增强图像。'),
 ('10-6-divergent-planetary-evolution','fig-00001','火星上的新一代探测器。',
  '艺术想象图展示在火星表面工作的新一代巡视器与采样装备。（来源：NASA/JPL 绘图）',
  '火星表面新一代探测巡视器的艺术想象图。'),
]
# fig() 的 alt 会覆盖所有 data-alt/alt/aria-label；title/caption 自动保留 HTML 结构
for slug, bid, title, caption, alt in FIGS:
    P(slug, {bid: fig(B(slug)[bid], title, caption, alt)})
