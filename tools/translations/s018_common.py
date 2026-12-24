# -*- coding: utf-8 -*-
"""S018 shared translation helpers for contemporary-mathematics chapter 10."""
import re, json, sys
sys.path.insert(0, 'tools/translations')
from s015_core import (BOOK, clean, load, save, prose_nodes, strip_empty_markup,
                       head, h2, h3, a_link, P, LI, O, N, PGM, PM, T, F, Q)
from s015_core import N_all, P_all, Q_all, LI_flat, LI_nodes, LI_anchors, H, TAB
from s012_core import pt, qt, li, tab, fig, trans, qa, ptq, litq, li_pgm, text_nodes_math

def title3(slug, zh):
    return f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{zh}</span></h2>'

def H2(en, zh):
    return re.sub(r'(<span[^>]*class="os-text"[^>]*>)[\s\S]*?(</span>)', lambda m: m.group(1) + zh + m.group(2), en, count=1)

def H34(en, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + zh + m.group(3), en, count=1)

def Hx(en, zh):
    return H2(en, zh) if '<span class="os-text">' in en else H34(en, zh)

GLOSS = [
    ('depicts a figure representing Euclid illustrating to students how to use a compass on a small chalkboard', '描绘了欧几里得向学生示范如何在小黑板上使用圆规的形象'),
    ('This modern architectural design emphasizes sharp reflective angles as part of the aesthetic through the use of glass walls', '这座现代建筑通过玻璃墙突出锐利的反射角，将其作为美学的一部分'),
    ('Protractor', '量角器'),
    ('The appearance of triangles in buildings is part of modern-day architectural design', '建筑物中三角形的外观是现代建筑设计的一部分'),
    ('Geometric patterns are often used in fabrics due to the interest the shapes create', '几何图案因其形状带来的趣味而常用于织物'),
    ('Penrose tiling represents one type of tessellation', '彭罗斯镶嵌是一种镶嵌图案'),
    ('The area of a regulation baseball diamond must adhere to specific measurements to be legal', '标准棒球内场的面积必须符合规定尺寸才合乎规则'),
    ('Volume is illustrated in this 3-dimensional view of an interior space', '这张室内空间的三维视图展示了体积'),
    ('This gives a buyer a more realistic interpretation of space', '这让买家对空间有更直观的认识'),
    ('“Archimedes” Engraving from the book Les vrais pourtraits et vies des hommes illustres grecz, latins et payens (1586)/Wikimedia Commons, Public Domain', '《阿基米德》雕版，出自《希腊、拉丁与异教名人真实肖像与生平》（1586）/维基共享资源，公有领域'),
    ('“Société Générale @ La Défense @ Paris” by Images Guilhem Vellut/Flickr, CC BY 2.0', '“Société Générale @ La Défense @ Paris”，作者 Images Guilhem Vellut/Flickr，CC BY 2.0'),
    ('“Inside Hallgrímskirkja church, Reykjavik, Iceland” by O Palsson/Flickr, CC BY 2.0', '“冰岛雷克雅未克哈尔格林姆教堂内部”，作者 O Palsson/Flickr，CC BY 2.0'),
    ('“Triangles” by Brett Jordan/Flickr, CC BY 2.0', '“Triangles”，作者 Brett Jordan/Flickr，CC BY 2.0'),
    ('“Penrose Tiling” by Inductiveload/Wikimedia Commons, Public Domain', '“Penrose Tiling”，作者 Inductiveload/维基共享资源，公有领域'),
    ('“Diagram of Regulation Diamond” by Erica Fischer from "Baseball" The World Book, 1920/Flickr, Public Domain, CC BY 2.0', '“Diagram of Regulation Diamond”，作者 Erica Fischer，出自 1920 年《The World Book》之“Baseball”，Flickr，公有领域，CC BY 2.0'),
    ('“beam render 10 with sun and cat tree” by monkeywing/Flickr, CC BY 2.0', '“beam render 10 with sun and cat tree”，作者 monkeywing/Flickr，CC BY 2.0'),
    ('“Heron of Alexandria” from 1688 German translation of Hero\'s Pneumatics/Wikimedia Commons, Public Domain', '“亚历山大的希罗”，出自 1688 年德文版《希罗气动力学》/维基共享资源，公有领域'),
    ('“School drawing tools” by Marco Verch/Flickr, CC BY 2.0', '“School drawing tools”，作者 Marco Verch/Flickr，CC BY 2.0'),
    ('“School of Athens” by Raphael', '拉斐尔的《雅典学院》'),
    ('Click to enlarge image of ', '放大查看图片：'),
    ('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>'),
    ('Figure ', '图 '),
    ('The School of Athens', '《雅典学院》'),
    ('Vatican Museums/Wikimedia, Public Domain', '梵蒂冈博物馆/维基共享资源，公有领域'),
    ('Flickr, CC BY 2.0', 'Flickr，CC BY 2.0'),
    ('Wikimedia Commons, Public Domain', '维基共享资源，公有领域'),
    ('Public Domain, CC BY 2.0', '公有领域，CC BY 2.0'),
    ('Credit: ', '来源：'),
    ('credit: ', '来源：'),
    ('modification of work ', '改编自作品 '),
    ('The distance between parallel lines', '平行线之间的距离'),
    ('Two parallel lines', '两条平行线'),
    ('Two perpendicular lines', '两条互相垂直的直线'),
    ('A line with three points', '一条标有三个点的直线'),
    ('A plane P with a horizontal axis', '带水平轴和竖直轴的平面 P'),

    ('A point and a line segment are graphed on an x y coordinate grid', '在 x y 坐标网格上绘制的一个点和一条线段'),
    ('Two parallel horizontal planes and two perpendicular planes', '两个平行的水平平面和两个垂直平面'),
    ('A ray and a line segment are graphed on an x y coordinate plane', '在 x y 坐标平面上绘制的一条射线和一条线段'),
    ('An illustration shows three planes', '图示为三个平面'),
    ('A diagram shows the airline routes', '图示为航线图'),
    ('An illustration shows line segments representing streets', '图示为表示街道的线段'),
    ('A table with three columns titled, Symbol, Definition, and Picture', '一张包含符号、定义和图示三列的表格'),
    ('A detail of the School of Athens by Raphael', '拉斐尔《雅典学院》的局部'),
    ('A line with four points', '一条标有四个点的直线'),
    ('A square grid', '方格'),
    ('Four lines are graphed on a square grid', '在方格上绘制的四条直线'),
    ('The x-axis ranges from', 'x 轴范围为'),
    ('The y-axis ranges from', 'y 轴范围为'),
    ('in increments of', '步长为'),
    ('Two angles', '两个角'),
    ('Three angles', '三个角'),
    ('Four angles', '四个角'),
    ('A protractor', '量角器'),
    ('A circle', '一个圆'),
    ('A triangle', '一个三角形'),
    ('A rectangle', '一个矩形'),
    ('A square', '一个正方形'),
    ('A parallelogram', '一个平行四边形'),
    ('A trapezoid', '一个梯形'),
    ('A rhombus', '一个菱形'),
    ('A hexagon', '一个六边形'),
    ('A pentagon', '一个五边形'),
    ('A prism', '一个棱柱'),
    ('A cylinder', '一个圆柱'),
    ('A right triangle', '一个直角三角形'),
    ('a line segment', '一条线段'),
    ('a ray', '一条射线'),
    ('a point', '一个点'),
    ('a plane', '一个平面'),
    ('the vertex', '顶点'),
    ('the angle', '角'),
    ('The horizontal line segments are', '水平线段为'),
    ('The vertical line segments are', '竖直线段为'),
    ('Two slant line segments are', '两条斜线段为'),
    ('Grocery is located near', '杂货店位于'),
    ('Post office is located near', '邮局位于'),
    ('Dry cleaners is located near', '干洗店位于'),
    ('Home and library are located near', '家与图书馆位于'),
    ('The regions included in the diagram are', '图中包含的区域有'),
    ('is located at', '位于'),
    ('are colinear', '共线'),
    ('on the same line', '在同一条直线上'),
    ('not on the line', '不在这条直线上'),
    ('not on that line', '不在该直线上'),
    ('An illustration shows', '图示为'),
    ('A diagram shows', '图示为'),
    ('A drawing shows', '图示为'),
    ('The figure shows', '图中显示'),
    ('The image shows', '图中显示'),
    ('The diagram shows', '图示为'),
    ('This figure shows', '此图显示'),
    ('This image shows', '此图显示'),
    ('Two shapes', '两个图形'),
    ('The first row', '第一行'),
    ('The second row', '第二行'),
    ('The third row', '第三行'),
    ('Source: ', '来源：'),
    ('source: ', '来源：'),
]
CAPMAP = {
    'Basic Geometric Symbols for Points and Lines': '点与直线的基本几何符号',
    'Air Line Routes': '航线',
    'Street Map': '街道地图',
    'Parallel Lines': '平行线',
    'Perpendicular Lines': '垂直线',
    'Plane': '平面',
    'Cartesian Coordinate Plane': '笛卡尔坐标平面',
    'Parallel and Intersecting Planes': '平行平面与相交平面',
    'Vertex and Sides of an Angle': '角的顶点与边',
    'Classifying and Naming Angles': '角的分类与命名',
    'Protractor': '量角器',
    'Naming an Angle': '角的命名',
    'Adjacent Angles': '邻角',
    'Supplementary Angles': '补角',
    'Complementary Angles': '余角',
    'Vertical Angles': '对顶角',
    'Transversal': '截线',
    'Alternate Interior Angles': '内错角',
    'Alternate Exterior Angles': '外错角',
    'Corresponding Angles': '同位角',
    'Triangle': '三角形',
    'Types of Triangles': '三角形的类型',
    'Sum of Interior Angles': '内角和',
    'Side-Side-Side (SSS)': '边边边（SSS）',
    'Side-Angle-Side (SAS)': '边角边（SAS）',
    'Angle-Side-Angle (ASA)': '角边角（ASA）',
    'Angle-Angle-Side (AAS)': '角角边（AAS）',
    'Similarity': '相似',
    'Thales and Similarity': '泰勒斯与相似',
    'Thales and Similar Triangles': '泰勒斯与相似三角形',
    'Types of Polygons': '多边形的类型',
    'Polygons': '多边形',
    'Types of Quadrilaterals': '四边形的类型',
    'Interior Angles': '内角',
    'Exterior Angles': '外角',
    'Circle Diameter and Radius': '圆的直径与半径',
    'Archimedes': '阿基米德',
    'Platonic Solids': '柏拉图立体',
    'Tessellation – Squares': '镶嵌——正方形',
    'Tessellation – Hexagons': '镶嵌——六边形',
    'Translation': '平移',
    'Rotation': '旋转',
    'Reflection': '反射',
    'Glide Reflection': '滑移反射',
    'Interior Angles at the Vertex of Triangles': '三角形顶点处的内角',
    'Interior Angles at the Vertex of Trapezoids': '梯形顶点处的内角',
    'Translation Horizontally and Vertically': '水平与竖直平移',
    'Translation Horizontally and Slide Diagonally': '水平平移与斜向滑动',
    'Reflection and Glide Translation': '反射与滑移平移',
    'Tessellation of Pentagons': '五边形镶嵌',
    'Tessellating with Obtuse Irregular Triangles': '用钝角不等边三角形镶嵌',
    'Triangle 1': '三角形 1',
    'Triangle 2': '三角形 2',
    'Area of a Square': '正方形的面积',
    'Area of a Rectangle': '矩形的面积',
    'Area of a Parallelogram': '平行四边形的面积',
    'Area of a Trapezoid': '梯形的面积',
    'Area of a Rhombus': '菱形的面积',
    'Apothem and Radius of a Polygon': '多边形的边心距与半径',
    'Area of a Hexagon': '六边形的面积',
    'Circle with Radius 3': '半径为 3 的圆',
    'Heron of Alexandria': '亚历山大的希罗',
    'Three-Dimensional Space': '三维空间',
    'Going from Two Dimensions to Three Dimensions': '从二维到三维',
    'Pentagonal Prism': '五棱柱',
    'Right Hexagonal Prism': '直六棱柱',
    'Right Cylinder': '直圆柱',
    'Pythagorean Right Triangle': '勾股直角三角形',
    'Distance': '距离',
    'Triangles': '三角形',
    'Angle': '角',
    'Solving for Missing Sides': '求未知边长',
}

CAP_EXACT = {
 'Plane ': '平面 ',
}

def zcap(cap):
    """Translate a figure caption while keeping math markup intact."""
    parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', cap)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    for i in idx:
        t = parts[i].strip()
        if not t or '<math' in t: continue
        # exact caption phrase or glossary replacements
        z = CAP_EXACT.get(t, CAPMAP.get(t, t))
        for a, b in GLOSS:
            z = z.replace(a, b)
        parts[i] = z
    return ''.join(parts)

CAP_OVERRIDE = {
 '10-1-points-lines-and-planes': {
   'fig-00001': '《雅典学院》右下角描绘了欧几里得向学生示范如何在小黑板上使用圆规的形象。（来源：改编自拉斐尔（1483–1520）的《雅典学院》，梵蒂冈博物馆/维基共享资源，公有领域）',
 },
 '10-8-right-triangle-trigonometry': {
   'fig-00001': '在拉斐尔壁画《雅典学院》的左下角，身穿白衣、在书上书写的形象代表毕达哥拉斯；他右侧留着浅棕色长发的形象被认为是阿基米德。（来源：改编自拉斐尔（1483–1520）的《雅典学院》，梵蒂冈博物馆/维基共享资源，公有领域）',
 },
}

def fig_auto(en, slug=None, bid=None):
    ov = CAP_OVERRIDE.get(slug, {}).get(bid) if slug else None
    if ov:
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="Click to enlarge image of ', 'aria-label="放大查看图片：', z)
        m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        if m: z = z[:m.start(2)] + ov + z[m.end(2):]
        def tr_attr2(mm):
            return mm.group(1) + zcap(mm.group(2)).replace('"', '&quot;') + mm.group(3)
        z = re.sub(r'((?:data-alt|alt|aria-label)=")([^"]*)(")', tr_attr2, z)
        return z
    """Localize figure label, caption and alt/aria-label, preserving all markup."""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="Click to enlarge image of ', 'aria-label="放大查看图片：', z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    if m:
        z = z[:m.start(2)] + zcap(m.group(2)) + z[m.end(2):]
    def tr_attr(mm):
        val = mm.group(2)
        z2 = val
        for a, b in GLOSS:
            z2 = z2.replace(a, b)
        return mm.group(1) + z2.replace('"', '&quot;') + mm.group(3)
    z = re.sub(r'((?:data-alt|alt|aria-label)=")([^"]*)(")', tr_attr, z)
    return z

def apply(slug, title_zh, mapping, auto_figs=True):
    # second pass on figure captions/alt now that insertion-order glossary is complete
    if auto_figs:
        for b in load(slug)['blocks']:
            if b['id'].startswith('fig-'):
                mapping[b['id']] = fig_auto(b['en'], slug, b['id'])

    d = load(slug)
    ids = {b['id']: b for b in d['blocks']}
    if auto_figs:
        for b in d['blocks']:
            if b['id'].startswith('fig-') and b['id'] not in mapping:
                mapping[b['id']] = fig_auto(b['en'], slug, b['id'])
    # pure-math question stems keep their English math untouched
    for b in d['blocks']:
        if b['id'] not in mapping and (b['tag'] == 'div' and 'question-stem' in b['en'] or b['tag'] in ('ul','ol','table') and not prose_nodes(b['en'])[1]):
            parts, idx = prose_nodes(b['en'])
            if not idx or all(len(p_.strip()) <= 2 or (p_.strip().islower() and len(p_.strip()) < 15 and ' ' not in p_.strip()) for p_ in (parts[i].strip() for i in idx)) or '<math' in b['en'] and 'question-stem' in b['en'] and not idx:
                mapping[b['id']] = b['en']
    out = {}
    for b in d['blocks']:
        assert b['id'] in mapping, (slug, 'missing', b['id'], b['tag'], b['en'][:200])
        out[b['id']] = mapping[b['id']]
    save(slug, title_zh, out)
    return d
