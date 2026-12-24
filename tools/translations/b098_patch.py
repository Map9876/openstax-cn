# -*- coding: utf-8 -*-
"""本地化图注、图片 alt/aria-label 与少量字词修正，并同步 books/translations。"""
import json, re, glob, sys
sys.path.insert(0, 'tools/translations')
from b098_core import *

# 1) 去掉重复图号，统一图注中的 "Figure" 链接文字
for f in sorted(glob.glob(f'data/books/{BOOK}/pages/*.json')):
    d = json.load(open(f))
    changed = False
    for b in d['blocks']:
        z = b['zh']
        z2 = re.sub(r'(<span class="os-caption">)\s*图 (\d+\.\d+)\s*图 \2\s*', r'\1图 \2 ', z)
        z2 = re.sub(r'(<span class="os-caption">)\s*访问我们的学术诚信互动条。\s*Click and drag icons along the continuum to align these practices with your institution and course policies\. You may then include the graphic on your syllabus, present it in your first course meeting, or create a handout for students\. \(attribution: Copyright Rice University, OpenStax, under CC BY-NC-SA 4\.0 license\)',
                    r'\1点击并沿连续谱拖动图标，使这些行为与所在院校和课程政策一致。随后可将该图纳入教学大纲、在首次课堂展示，或印发给学生。（署名：赖斯大学 OpenStax，CC BY-NC-SA 4.0 许可）', z2)
        z2 = z2.replace('>Figure ', '>图 ')
        if z2 != z:
            b['zh'] = z2
            b['text_zh'] = clean(z2)
            changed = True
    if changed:
        json.dump(d, open(f, 'w'), ensure_ascii=False, indent=2)
        tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
        json.dump(tr, open(f'data/translations/{BOOK}/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=2)
        print('patched captions', d['slug'])

# 2) alt/aria-label 本地化
ALT = {
'1-introduction': {'fig-ch01_00_01': '从太空拍摄的地球照片。'},
'1-1-themes-and-concepts-of-biology': {
 'fig-ch01_01_01': '一只浅色并带有鲜绿色斑点的蟾蜍照片。',
 'fig-ch01_01_02': '含羞草植株的照片，长有许多细小叶片。',
 'fig-ch01_01_03': '四只小猫的照片：一只为橙白相间的虎斑，一只全黑，另外两只是带黑、白、橙虎斑但花纹各异。',
 'fig-ch01_01_04': '一只白色毛茸茸的北极熊照片。',
 'fig-ch01_01_05': '一只飞行中的加州神鹫，翅上带有标记。',
 'fig-ch01_01_06': '显示双螺旋结构的 DNA 分子模型。',
 'fig-ch01_01_07': '展示生物体组织层级的流程图：由小到大依次为原子、分子（如磷脂）、细胞器（如高尔基体和细胞核）、细胞（如红细胞）、组织（如人体皮肤组织）、器官（如胃和肠）、器官系统、生物体、种群、群落、生态系统和生物圈。',
 'fig-ch01_01_08': '犬（Canis lupus）的八级分类层级图。',
 'fig-ch01_01_09': '照片依次为：A 细菌细胞；B 天然热泉喷口；C 向日葵；D 狮子。',
 'fig-ch01_01_10': '系统发育树显示生命的三个域（细菌域、古菌域和真核域）均源自共同祖先。',
 'fig-ch01_01_11': '科学家从泥土中挖掘化石的照片。',
 'fig-ch01_01_12': '一位在实验室工作的科学家照片。',
},
'1-2-the-process-of-science': {
 'fig-ch01_02_01ab': '照片 A 为蓝绿藻的圆形菌落；照片 B 为水岸边称为叠层石的圆形化石构造。',
 'fig-ch01_02_02': '扫描电子显微镜下聚集在一起的大肠杆菌。',
 'fig-ch01_02_03': '代表天文学、生物学、计算机科学、地质学、逻辑学、物理学、化学和数学等科学领域的图像。',
 'fig-ch01_02_04': '身披长袍的弗朗西斯·培根爵士肖像画。',
 'fig-ch01_02_05': '科学方法步骤流程图：观察、提出问题、提出假说、作出预测、实验检验预测、分析结果判断假说是否得到支持，若不支持则提出新假说。',
 'fig-ch01_02_06': '人类基因组计划标识：DNA 双螺旋中呈现人体轮廓，周围环绕化学、生物学、物理学、伦理学、信息学与工程学字样。',
},
'2-introduction': {'fig-ch02_00_01': '托盘上摆放着多种奶酪、水果和面包的照片。'},
'2-1-the-building-blocks-of-molecules': {
 'fig-ch02_01_01': '原子示意图：中心为含 2 个中子和 2 个质子的原子核，核外圆形轨道上有 2 个电子。',
 'fig-ch02_01_02': '元素周期表。',
 'fig-ch02_01_03': '科学家从地下挖掘侏儒猛犸象骨骼化石的照片。',
 'fig-ch02_01_04': '元素间电子转移示意图。',
 'fig-ch02_01_05': '极性共价键与非极性共价键示意图。',
 'fig-ch02_01_06': '相邻水分子间形成氢键的示意图。',
},
'2-2-water': {
 'fig-ch02_02_01': '油浮在水面上的照片。',
 'fig-ch02_02_02': '图 A 为冰的晶格状分子结构；图 B 为冰浮于水面的照片。',
 'fig-ch02_02_03': '钠离子与氯离子周围水合球的示意图。',
 'fig-ch02_02_04': '因内聚力和表面张力而浮在水面上的钢针照片。',
 'fig-ch02_02_05': '带代表性物质及其 pH 值的 pH 标度：漂白剂 13、肥皂水 12、氨水 11、氢氧化镁乳剂 10、小苏打 9、海水 8、蒸馏水 7、尿液 6、黑咖啡 5、番茄汁 4、橙汁 3、柠檬汁 2、胃液 1。',
},
'preface': {'fig-00001': '一张图将十项行为分为三类：「自己的原创作品」和「引用并注明他人作品」属于「允许」类；「在网上核对答案」「小组作业」「重复使用以前的原创作品」「分享答案」以及「人工智能、聊天机器人应用」属于「询问教师」类；「发布问题与答案」「剽窃他人作品」和「让他人代做」属于「不允许」类。'},
}
unescape = lambda s: s.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"').replace('&#39;', "'")
for slug, mapping in ALT.items():
    f = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(f))
    for b in d['blocks']:
        if b['id'] not in mapping:
            continue
        zh = b['zh']
        alts = set(re.findall(r'\b(?:data-alt|alt)="([^"]*)"', b['en']))
        assert len(alts) <= 1, (slug, b['id'], alts)
        if alts:
            orig = unescape(next(iter(alts)))
            v = mapping[b['id']].replace('"', '&quot;')
            zh = re.sub(r'(\b(?:data-alt|alt)=")[^"]*(")', lambda m: m.group(1) + v + m.group(2), zh)
            zh = re.sub(r'(\baria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1) + v + m.group(2), zh)
        b['zh'] = zh
        b['text_zh'] = clean(zh)
    json.dump(d, open(f, 'w'), ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('patched alt', slug)

# 3) 字词修正
FIX = {
 '1-1-themes-and-concepts-of-biology': {'fs-idm22855200': ('协调整内部功能', '协调内部功能'),
   'fs-idm25429264': ('种归人属', '种归入属')},
 '1-2-the-process-of-science': {'fig-ch01_02_02': ('正常 resident', '正常栖居菌')},
}
for slug, fixes in FIX.items():
    f = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(f))
    for b in d['blocks']:
        if b['id'] in fixes:
            a, c = fixes[b['id']]
            if a in b['zh']:
                b['zh'] = b['zh'].replace(a, c)
            b['text_zh'] = clean(b['zh'])
    json.dump(d, open(f, 'w'), ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('patched text', slug)

# 4) 链接 aria-label 本地化
for f in sorted(glob.glob(f'data/books/{BOOK}/pages/*.json')):
    d = json.load(open(f))
    changed = False
    for b in d['blocks']:
        z = b['zh']
        z2 = re.sub(r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"', z)
        z2 = re.sub(r'aria-label="Go to Section 1\.1 Themes and Concepts of Biology"', r'aria-label="前往 1.1 生物学的主题与概念"', z2)
        z2 = re.sub(r'aria-label="Go to Section 2\.1 The Building Blocks of Molecules"', r'aria-label="前往 2.1 分子的构建模块"', z2)
        if z2 != z:
            b['zh'] = z2
            b['text_zh'] = clean(z2)
            changed = True
    if changed:
        json.dump(d, open(f, 'w'), ensure_ascii=False, indent=2)
        tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
        json.dump(tr, open(f'data/translations/{BOOK}/{d["slug"]}.json', 'w'), ensure_ascii=False, indent=2)
        print('patched link aria', d['slug'])
