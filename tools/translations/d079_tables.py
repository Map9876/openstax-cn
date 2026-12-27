# -*- coding: utf-8 -*-
"""D36-079 表格单元格中文映射（保留 HTML 结构与数值）。"""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from d079_patch import P, C
B = lambda slug: {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{slug}.json'))['blocks']}

CELLS = {
 'Property':'性质','Moon':'月球','Mercury':'水星','Earth':'地球','Venus':'金星','Mars':'火星',
 'Mass (Earth = 1)':'质量（地球 = 1）','Diameter (km)':'直径（千米）','Density (g/cm':'密度（克/立方厘米）',
 'Surface gravity (Earth = 1)':'表面重力（地球 = 1）','Escape velocity (km/s)':'逃逸速度（千米/秒）',
 'Rotation period (days)':'自转周期（天）','Surface area (Earth = 1)':'表面积（地球 = 1）',
 'Flight':'飞行任务','Date':'日期','Landing Site':'着陆点','Main Accomplishment':'主要成就',
 'Dec.':'12 月','May':'5 月','July':'7 月','Apr.':'4 月','Jan.':'1 月','Nov.':'11 月','Aug.':'8 月','Oct.':'10 月','Feb.':'2 月',
 'Mare Tranquillitatis':'静海','Oceanus Procellarum':'风暴洋','Mare Nubium':'云海','Mare Imbrium/Hadley':'雨海/哈德利',
 'Descartes':'笛卡尔高地','Tycho':'第谷','Mare Fecunditatis':'丰富海',
 'First humans to fly around the Moon':'首次载人绕月飞行',
 'First spacecraft rendezvous in lunar orbit':'首次在月球轨道实现航天器交会',
 'First human landing on the Moon; 22 kilograms of samples returned':'首次人类登月；带回 22 千克样品',
 'First Apollo Lunar Surface Experiment Package (ALSEP); visit to Surveyor 3 lander':'首次布设阿波罗月面实验包（ALSEP）；勘察勘测者 3 号着陆器',
 'Landing aborted due to explosion in service module':'因服务舱爆炸中止登月',
 'First “rickshaw” on the Moon':'首次在月球使用手推车',
 'First “rover;” visit to Hadley Rille; astronauts traveled 24 kilometers':'首次使用月球车；考察哈德利月溪；宇航员行驶 24 千米',
 'First landing in highlands; 95 kilograms of samples returned':'首次着陆月球高地；带回 95 千克样品',
 'Launch Year':'发射年份','Spacecraft':'航天器','Type of Mission':'任务类型','Agency':'机构',
 'Clementine':'克莱门汀号','Lunar Prospector':'月球探勘者号','SMART-1':'SMART-1','SELENE 1':'辉夜姬 1 号',
 'Chang’e 1':'嫦娥 1 号','Chandrayaan-1':'月船 1 号','LRO':'月球勘测轨道探测器','LCROSS':'LCROSS',
 'Chang’e 2':'嫦娥 2 号','GRAIL':'GRAIL','LADEE':'LADEE','Chang’e 3':'嫦娥 3 号',
 'Chang-e 4':'嫦娥 4 号','Chandrayaan-2':'月船 2 号','Chang-e 5':'嫦娥 5 号',
 'Orbiter':'轨道器','Impactor':'撞击器','Twin orbiters':'双轨道器','Lander/Rover':'着陆器/巡视器',
 'Lander/Rover (far side)':'着陆器/巡视器（背面）','Sample return':'采样返回',
 'US (USAF/NASA)':'美国（空军/NASA）','US (NASA)':'美国（NASA）','Europe (ESA)':'欧洲（ESA）',
 'Japan (JAXA)':'日本（JAXA）','China (CNSA)':'中国（CNSA）','India (ISRO)':'印度（ISRO）',
 'Semimajor axis (AU)':'半长轴（天文单位）','Period (year)':'公转周期（年）',
 'Surface gravity (Earth = 1)':'表面重力（地球 = 1）','Rotation period (hours or days)':'自转周期（小时或天）',
 'Atmospheric pressure (bar)':'大气压强（巴）','h':'小时','d':'天',
 'Gas':'气体','Carbon dioxide (CO':'二氧化碳（CO','Nitrogen (N':'氮（N','Argon (Ar)':'氩（Ar）',
 'Oxygen (O':'氧（O','Neon (Ne)':'氖（Ne）',
 'Type of Material':'物质类型','Name':'名称','Approximate % (by Mass)':'约占总质量百分比',
 'Gas':'气体','Ice':'冰','Rock':'岩石',
 'Hydrogen (H':'氢（H','Helium (He)':'氦（He）','Water (H':'水（H','Methane (CH':'甲烷（CH',
 'Ammonia (NH':'氨（NH','Magnesium (Mg), iron (Fe), silicon (Si)':'镁（Mg）、铁（Fe）、硅（Si）',
 'Planet':'行星','Spacecraft':'航天器','Encounter Date':'造访日期','Type':'类型',
 'Jupiter':'木星','Saturn':'土星','Uranus':'天王星','Neptune':'海王星',
 'Pioneer 10':'先驱者 10 号','Pioneer 11':'先驱者 11 号','Voyager 1':'旅行者 1 号','Voyager 2':'旅行者 2 号',
 'Ulysses':'尤利西斯号','Galileo':'伽利略号','Cassini':'卡西尼号','New Horizons':'新视野号','Juno':'朱诺号',
 'Flyby':'飞掠','Flyby during gravity assist':'借引力助推飞掠','Orbiter and probe':'轨道器与大气探测器',
 'December':'12 月','January':'1 月','March':'3 月','July':'7 月','February':'2 月',
 'April':'4 月','August':'8 月','September':'9 月','November':'11 月','June':'6 月',
 'Flight':'飞行任务','Main Accomplishment':'主要成就',
 'Taurus-Littrow 高地':'陶拉斯-利特罗谷',
 'Geologist 在……之中 crew; 111 kilograms 的 样品 返回':'机组中包括地质学家；带回 111 千克样品',
 '22 kilograms 的 样品 返回':'带回 22 千克样品',
 'First “rover;” visit to Hadley Rille; astronauts traveled 24 kilometers':'首次使用月球车；考察哈德利月溪；宇航员行驶 24 千米',
 'Density (g/cm3)':'密度（克/立方厘米）','23.9 h':'23.9 小时','243 d':'243 天',
 'Dec. 1968':'1968 年 12 月','May 1969':'1969 年 5 月','July 1969':'1969 年 7 月',
 'Nov. 1969':'1969 年 11 月','Apr. 1970':'1970 年 4 月','Jan. 1971':'1971 年 1 月',
 'July 1971':'1971 年 7 月','Apr. 1972':'1972 年 4 月','Dec. 1972':'1972 年 12 月',
}

def tb(slug, bid):
    en = B(slug)[bid]
    def repl(m):
        inner = m.group(2)
        plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner)).strip()
        zh = CELLS.get(plain)
        if zh is None:
            # handle subscript-split chemical formulas like CO<sub>2</sub>
            zh = C.gloss_text(plain) if re.search(r'[A-Za-z]{3}', plain) else plain
        for a, b in CELLS.items():
            if a in zh: zh = zh.replace(a, b)
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'(<t[hd][^>]*>)([\s\S]*?)(</t[hd]>)', repl, en)
    z = re.sub(r'\bdata-summary="([^"]*)"', lambda m: m.group(0), z)  # keep summary attr
    return C.local(z)

TABLES = [
 ('9-1-general-properties-of-the-moon','fs-id1170324252656'),
 ('9-1-general-properties-of-the-moon','fs-id1170326114334'),
 ('9-1-general-properties-of-the-moon','fs-id1170326243317'),
 ('10-1-the-nearest-planets-an-overview','fs-id1168048335165'),
 ('10-3-the-massive-atmosphere-of-venus','fs-id1168047663440'),
 ('11-1-exploring-the-outer-planets','fs-id1168466145735'),
 ('11-1-exploring-the-outer-planets','fs-id1168466163447'),
]
for slug, bid in TABLES:
    P(slug, {bid: tb(slug, bid)})
