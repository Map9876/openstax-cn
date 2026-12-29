# -*- coding: utf-8 -*-
"""D36-152: build Chinese page/translation layers for 36 quota slugs of calculus-volume-3."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_152_lex import TITLES, PHRASES, WORD, DT_TERM
import d36_152_fill as fill
import d36_152_polish as polish_mod
import d36_152_term as term_mod
import d36_152_final as final_mod
import d36_152_engine as eng

# merge supplementary lexicon (higher priority)
PHRASES.update(fill.PHRASES)
WORD.update(fill.WORD)
eng.PHRASE_KEYS = sorted((k for k in PHRASES if k.strip() and not any(c in k for c in "{}")), key=len, reverse=True)
eng.PHRASE_RE = re.compile(r"(?i)(?<![A-Za-z])(" + "|".join(re.escape(k) for k in eng.PHRASE_KEYS) + r")(?![A-Za-z])")
eng.WORD_KEYS = sorted(WORD, key=len, reverse=True)
eng.WORD_RE = re.compile(r"(?i)(?<![A-Za-z])(" + "|".join(re.escape(k) for k in eng.WORD_KEYS) + r")(?![A-Za-z])")

BOOK = 'calculus-volume-3'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(TITLES.keys())
CLEAN = eng.clean_text

# Add heading/title-specific phrase coverage for common section headings
HEADING_ZH = {
 'Learning Objectives': '学习目标',
 'Chapter Outline': '章节大纲',
 'Chapter Review': '章节复习',
 'Key Terms': '关键术语',
 'Key Equations': '关键方程',
 'Key Concepts': '关键概念',
 'Review Exercises': '复习题',
 'Introduction': '引言',
 'Preface': '前言',
 'Definition': '定义',
 'Theorem': '定理',
 'Proof': '证明',
 'Rule': '法则',
 'Solution': '解',
 'Analysis': '分析',
 'Hint': '提示',
 'Note': '注',
 'Media': '媒体',
 'Student Project': '学生项目',
 'Problem-Solving Strategy': '解题策略',
 'Checkpoint': '检查点',
 'Example': '例',
 'Ellipses': '椭圆',
 'Parabolas': '抛物线',
 'Hyperbolas': '双曲线',
 'Polar Curves': '极坐标曲线',
 'Cylindrical Coordinates': '柱坐标',
 'Spherical Coordinates': '球坐标',
 'Quadric Surfaces': '二次曲面',
 'Cylinders': '柱面',
 'Projections': '投影',
 'Work': '功',
 'Curvature': '曲率',
 'Kepler’s Laws': '开普勒定律',
 'Kepler’s Laws of Planetary Motion': '开普勒行星运动定律',
 'The Witch of Agnesi': '阿涅西女巫线',
 'Travels with My Ant: The Curtate and Prolate Cycloids': '与我的蚂蚁同行：短幅摆线与长幅摆线',
 'The Cross Product and Its Properties': '叉积及其性质',
 'The Dot Product and Its Properties': '点积及其性质',
 'The Normal and Binormal Vectors': '法向量与副法向量',
 'The Triple Scalar Product': '三重数量积',
 'The Distance between Two Points in Space': '空间中两点之间的距离',
 'The Distance between a Plane and a Point': '平面与点之间的距离',
 'The Plane of the Acceleration Vector': '加速度向量所在平面',
 'Properties of Vector Operations': '向量运算的性质',
 'Properties of the Cross Product': '叉积的性质',
 'Properties of the Dot Product': '点积的性质',
 'Properties of the Derivative of Vector-Valued Functions': '向量值函数导数的性质',
 'Applications of the Cross Product': '叉积的应用',
 'Applications of Vectors': '向量的应用',
 'Vector Operations in Three Dimensions': '三维空间中的向量运算',
 'Vector Components': '向量的分量',
 'Vector Representation': '向量的表示',
 'Vector Representations': '向量的表示',
 'Unit Vectors': '单位向量',
 'Three-Dimensional Coordinate Systems': '三维坐标系',
 'Distance in Space': '空间中的距离',
 'Equations for a Line in Space': '空间中直线的方程',
 'Equations of Lines and Planes in Space': '空间中直线与平面的方程',
 'Relationships between Lines': '直线之间的关系',
 'Distance between a Point and a Line': '点与直线之间的距离',
 'Distance between a Point and a Plane': '点与平面之间的距离',
 'Distance between Two Skew Lines': '两条异面直线之间的距离',
 'Distance from a Point to a Line': '点到直线的距离',
 'Distance from a Point to a Plane': '点到平面的距离',
 'Parallel and Intersecting Planes': '平行平面与相交平面',
 'Writing Equations of Planes Parallel to Coordinate Planes': '写出平行于坐标平面的平面方程',
 'Writing an Equation for a Plane Given a Point and a Line': '由一点和一条直线写出平面方程',
 'Writing an Equation of a Plane Given Three Points in the Plane': '由平面内三点写出平面方程',
 'Finding the Angle between Two Planes': '求两个平面之间的夹角',
 'Finding the Line of Intersection for Two Planes': '求两个平面的交线',
 'Finding the Distance between Parallel Planes': '求平行平面之间的距离',
 'Finding an Equation of a Sphere': '求球面的方程',
 'Finding the Equation of a Sphere': '求球面的方程',
 'Locating Points in Space': '定位空间中的点',
 'Identifying Cylinders': '识别柱面',
 'Graphing Cylindrical Surfaces': '绘制柱面图形',
 'Identifying Traces of Quadric Surfaces': '识别二次曲面的截痕',
 'Identifying Equations of Quadric Surfaces': '识别二次曲面的方程',
 'Sketching an Ellipsoid': '绘制椭球面',
 'Conversion between Cylindrical and Cartesian Coordinates': '柱坐标与直角坐标之间的转换',
 'Converting from Cylindrical to Rectangular Coordinates': '由柱坐标转换为直角坐标',
 'Converting from Rectangular to Cylindrical Coordinates': '由直角坐标转换为柱坐标',
 'Converting from Rectangular Coordinates': '由直角坐标转换',
 'Converting from Spherical Coordinates': '由球坐标转换',
 'Converting Latitude and Longitude to Spherical Coordinates': '将经纬度转换为球坐标',
 'Converting among Spherical, Cylindrical, and Rectangular Coordinates': '球坐标、柱坐标与直角坐标之间的转换',
 'Choosing the Best Coordinate System': '选择最合适的坐标系',
 'Identifying Surfaces in the Cylindrical Coordinate System': '识别柱坐标系中的曲面',
 'Identifying Surfaces in the Spherical Coordinate System': '识别球坐标系中的曲面',
 'Graphing Other Equations in Three Dimensions': '绘制三维空间中的其他方程',
 'Working with Vectors in ℝ 3': '在 ℝ 3 中使用向量',
 'Writing Equations in ℝ 3': '在 ℝ 3 中写出方程',
 'Rule: Component Form of a Vector': '法则：向量的分量形式',
 'Rule: Cross Product Calculated by a Determinant': '法则：用行列式计算叉积',
 'Rule: Equation of a Sphere': '法则：球面的方程',
 'Rule: Equations of Planes Parallel to Coordinate Planes': '法则：平行于坐标平面的平面方程',
 'Rule: Properties of Vectors in Space': '法则：空间中向量的性质',
 'Arc Length for Vector Functions': '向量函数的弧长',
 'Arc Length of a Parametric Curve': '参数曲线的弧长',
 'Arc Length in Polar Curves': '极坐标曲线的弧长',
 'Arc Length of a Curve Defined by a Polar Function': '极坐标函数所定义曲线的弧长',
 'Arc-Length Formulas': '弧长公式',
 'Arc-Length Function': '弧长函数',
 'Arc-Length Parameterization': '弧长参数化',
 'Area under a Parametric Curve': '参数曲线下的面积',
 'Area of a Region Bounded by a Polar Curve': '极坐标曲线围成区域的面积',
 'Areas of Regions Bounded by Polar Curves': '极坐标曲线围成区域的面积',
 'Surface Area Generated by a Parametric Curve': '参数曲线旋转生成的表面积',
 'Finding the Area under a Parametric Curve': '求参数曲线下的面积',
 'Finding the Arc Length of a Parametric Curve': '求参数曲线的弧长',
 'Finding an Arc-Length Parameterization': '求弧长参数化',
 'Integrals Involving Parametric Equations': '含参数方程的积分',
 'Integrals of Vector-Valued Functions': '向量值函数的积分',
 'Integrating Vector-Valued Functions': '向量值函数的积分',
 'Derivatives of Parametric Equations': '参数方程的导数',
 'Derivative of Parametric Equations': '参数方程的导数',
 'Derivatives of Vector-Valued Functions': '向量值函数的导数',
 'Differentiation of Vector-Valued Functions': '向量值函数的求导',
 'Calculating the Derivative of Vector-Valued Functions': '计算向量值函数的导数',
 'Finding the Derivative of a Parametric Curve': '求参数曲线的导数',
 'Finding the Derivative of a Vector-Valued Function': '求向量值函数的导数',
 'Finding a Second Derivative': '求二阶导数',
 'Second-Order Derivatives': '二阶导数',
 'Graphing Vector-Valued Functions': '绘制向量值函数的图形',
 'Graphing a Vector-Valued Function': '绘制向量值函数的图形',
 'Definition of a Vector-Valued Function': '向量值函数的定义',
 'Limit of a Vector-Valued Function': '向量值函数的极限',
 'Limits and Continuity of a Vector-Valued Function': '向量值函数的极限与连续性',
 'Tangent Vectors and Unit Tangent Vectors': '切向量与单位切向量',
 'Finding a Unit Tangent Vector': '求单位切向量',
 'Finding the Principal Unit Normal Vector and Binormal Vector': '求主单位法向量与副法向量',
 'Magnitude of the Cross Product': '叉积的模',
 'Area of a Parallelogram': '平行四边形的面积',
 'Volume of a Parallelepiped': '平行六面体的体积',
 'Calculating the Volume of a Parallelepiped': '计算平行六面体的体积',
 'Calculating a Triple Scalar Product': '计算三重数量积',
 'Calculating the Triple Scalar Product': '计算三重数量积',
 'Using the Triple Scalar Product': '使用三重数量积',
 'Anticommutativity of the Cross Product': '叉积的反交换性',
 'Cross Product of Standard Unit Vectors': '标准单位向量的叉积',
 'Using Determinant Notation to find p × q p × q': '用行列式记号求 p × q',
 'Using Expansion Along the First Row to Compute a 3 × 3 3 × 3 Determinant': '用第一行展开计算 3 × 3 行列式',
 'Determinants and the Cross Product': '行列式与叉积',
 'Finding a Cross Product': '求叉积',
 'Calculating the Cross Product': '计算叉积',
 'Using the Cross Product': '使用叉积',
 'Using the Properties of the Cross Product': '使用叉积的性质',
 'Calculating Dot Products': '计算点积',
 'Finding the Angle between Two Vectors': '求两个向量之间的夹角',
 'Using the Dot Product to Find the Angle between Two Vectors': '用点积求两个向量之间的夹角',
 'Using Properties of the Dot Product': '使用点积的性质',
 'Scalar Projection of Velocity': '速度的标量投影',
 'Calculating Work': '计算功',
 'Finding Projections': '求投影',
 'Orthogonal Vectors': '正交向量',
 'Finding an Orthogonal Vector': '求正交向量',
 'Finding a Unit Vector': '求单位向量',
 'Finding a Unit Vector Orthogonal to Two Given Vectors': '求与两个给定向量正交的单位向量',
 'Using Standard Unit Vectors': '使用标准单位向量',
 'Expressing Vectors in Component Form': '用分量形式表示向量',
 'Performing Operations in Component Form': '以分量形式进行运算',
 'Combining Vectors': '向量的合成',
 'Comparing Vectors': '比较向量',
 'Properties of Vector Operations': '向量运算的性质',
 'Sketching Vectors': '绘制向量',
 'Resolving Vectors into Components': '将向量分解为分量',
 'Finding the Component Form of a Vector Using Trigonometry': '用三角函数求向量的分量形式',
 'Measuring the Angle Formed by Two Vectors': '度量两个向量形成的角',
 'Vector Addition': '向量加法',
 'Applications of Vectors': '向量的应用',
 'Finding Components of Acceleration': '求加速度的分量',
 'Components of the Acceleration Vector': '加速度向量的分量',
 'Tangential and Normal Components of Acceleration': '加速度的切向与法向分量',
 'Finding Curvature': '求曲率',
 'Alternative Formulas for Curvature': '曲率的替代公式',
 'Finding the Equation of an Osculating Circle': '求密切圆的方程',
 'Motion Vectors in the Plane and in Space': '平面与空间中的运动向量',
 'Motion of a Cannonball': '炮弹的运动',
 'Projectile Motion': '抛体运动',
 'Navigating a Banked Turn': '倾斜弯道上的导航',
 'Throwing a Forward Pass': '向前传球',
 'Finding Resultant Force': '求合力',
 'Finding Resultant Velocity': '求合速度',
 'Using Vectors in an Economic Context': '在经济情境中使用向量',
 'Studying Motion Along a Parabola': '研究沿抛物线的运动',
 'Chapter Opener: Halley’s Comet': '章首引例：哈雷彗星',
 'Chapter Opener: Finding the Focus of a Parabolic Reflector': '章首引例：求抛物面反射镜的焦点',
 'Chapter Opener: Describing a Spiral': '章首引例：描述螺线',
 'Polar Equation of Conic Sections': '圆锥曲线的极坐标方程',
 'Polar Equations of Conic Sections': '圆锥曲线的极坐标方程',
 'Graphing a Conic Section in Polar Coordinates': '在极坐标中绘制圆锥曲线',
 'Determining Eccentricity of a Conic Section': '确定圆锥曲线的离心率',
 'Eccentricity and Directrix': '离心率与准线',
 'General Equations of Degree Two': '一般的二次方程',
 'Identifying a Rotated Conic': '识别旋转的圆锥曲线',
 'Converting the Equation of a Parabola from General into Standard Form': '将抛物线方程由一般形式化为标准形式',
 'Equation of a Hyperbola in Standard Form': '双曲线的标准方程',
 'Equation of an Ellipse in Standard Form': '椭圆的标准方程',
 'Finding the Standard Form of a Hyperbola': '求双曲线的标准形式',
 'Finding the Standard Form of an Ellipse': '求椭圆的标准形式',
 'Eliminating the Parameter': '消去参数',
 'Parameterizing a Curve': '曲线的参数化',
 'Parametric Equations and Their Graphs': '参数方程及其图形',
 'Cycloids and Other Parametric Curves': '摆线与其他参数曲线',
 'Transforming Polar Equations to Rectangular Coordinates': '将极坐标方程化为直角坐标方程',
 'Defining Polar Coordinates': '极坐标的定义',
 'Plotting Points in the Polar Plane': '在极平面中描点',
 'Plotting a Curve in Polar Coordinates': '在极坐标中绘制曲线',
 'Converting between Rectangular and Polar Coordinates': '直角坐标与极坐标之间的转换',
 'Graphing a Function in Polar Coordinates': '绘制极坐标函数图形',
 'Symmetry in Polar Coordinates': '极坐标中的对称性',
 'Symmetry in Polar Curves and Equations': '极坐标曲线与方程的对称性',
 'Using Symmetry to Graph a Polar Equation': '利用对称性绘制极坐标方程',
 'Finding an Area of a Polar Region': '求极坐标区域的面积',
 'Finding the Area between Two Polar Curves': '求两条极坐标曲线之间的面积',
 'Finding the Arc Length of a Polar Curve': '求极坐标曲线的弧长',
 'Parametric Equations of a Line Segment': '线段的参数方程',
 'Parametric and Symmetric Equations of a Line': '直线的参数方程与对称方程',
 'Finding Surface Area': '求表面积',
 'Finding the Area of a Triangle': '求三角形的面积',
 'Finding the Distance from a Point to a Line': '求点到直线的距离',
 'Alternative Formulas for Curvature': '曲率的替代公式',
 'Using Kepler’s Third Law for Nonheliocentric Orbits': '对非日心轨道使用开普勒第三定律',
 'Kepler’s Laws of Planetary Motion': '开普勒行星运动定律',
 'Expressing Vectors in Component Form': '用分量形式表示向量',
 'Format': '版本',
 'Pedagogical foundation': '教学基础',
 'Coverage and scope': '内容与范围',
 'Assessments that reinforce key concepts': '巩固关键概念的测评',
 'Early or late transcendentals': '超越函数的较早或较晚引入',
 'Comprehensive art program': '完整的配图体系',
 'Answers to Questions in the Book': '书中问题的答案',
 'Student and instructor resources': '学生与教师资源',
 'Community Hubs': '社区中心',
 'Partner resources': '合作伙伴资源',
 'About OpenStax': '关于 OpenStax',
 "About OpenStax's resources": '关于 OpenStax 资源',
 'About Calculus Volume 3': '关于《微积分 第 3 卷》',
 'About the authors': '关于作者',
 'Senior contributing authors': '资深撰稿作者',
 'Contributing authors': '撰稿作者',
 'Reviewers': '审阅者',
 'Customization': '个性化',
 'Errata': '勘误',
 'Additional resources': '附加资源',
}

def translate_block(b, slug):
    en = b['en']
    bid = b['id']
    title_zh = TITLES[slug]
    # title blocks
    if bid.startswith('title-') or b['tag'] == 'h2' and 'data-type="document-title"' in en:
        zh = eng.apply_title(en, title_zh)
        return zh
    # headings with known exact translations
    plain = CLEAN(en)
    if b['tag'] in ('h2', 'h3', 'h4') and plain in HEADING_ZH:
        return eng.apply_title(en, HEADING_ZH[plain])
    # regex heading patterns: Checkpoint / Example / Theorem / Section N.M Exercises
    m = re.fullmatch(r'Checkpoint\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '检查点 ' + m.group(1))
    m = re.fullmatch(r'Example\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '例 ' + m.group(1))
    m = re.fullmatch(r'Theorem\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '定理 ' + m.group(1))
    m = re.fullmatch(r'Section\s+(\d+\.\d+)\s+Exercises', plain)
    if m: return eng.apply_title(en, f'第 {m.group(1)} 节 习题')
    m = re.fullmatch(r'Figure\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '图 ' + m.group(1))
    # definition terms
    if b['tag'] == 'dt':
        dt = eng.translate_dt(en)
        if dt: return re.sub(r'(<dt[^>]*>).*?(</dt>)', lambda m: m.group(1) + dt + m.group(2), en, flags=re.S)
    # figure / caption / media alt
    if b['tag'] == 'div' and 'os-figure' in en:
        zh = en
        for cap in re.findall(r'<span class="os-caption">([\s\S]*?)</span>', en):
            zcap = final_mod.polish_html(polish_mod.polish(eng.translate_html(cap)))
            zh = zh.replace('<span class="os-caption">' + cap + '</span>',
                            '<span class="os-caption">' + zcap + '</span>', 1)
        for attr in ('data-alt', 'alt', 'aria-label'):
            def repl_attr(m):
                val = m.group(2)
                if val.startswith('Click to enlarge image of '):
                    return m.group(1) + '点击放大图像：' + final_mod.polish_html(polish_mod.polish(eng.translate_html(val[len('Click to enlarge image of '):]))) + '"'
                return m.group(1) + final_mod.polish_html(polish_mod.polish(eng.translate_html(val))) + '"'
            zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', repl_attr, zh)
        return zh
    return final_mod.polish_html(polish_mod.polish(eng.translate_html(en)))

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        en_words = 0
        for blk in page['blocks']:
            zh = translate_block(blk, slug)
            zh = final_mod.polish_html(zh)
            zh = zh.replace('”', '。').replace('”', '。').replace('""', '。').replace('”', '。')
            zh = re.sub(r'\.(?=[\u4e00-\u9fff]|$)', '。', zh)
            zh = re.sub(r',(?=[\u4e00-\u9fff]|$)', '，', zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
            en_words += len(re.findall(r'[A-Za-z]{3,}', CLEAN(blk['en'])))
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        zh_words = sum(len(re.findall(r'[A-Za-z]{3,}', CLEAN(zh))) for zh in blocks.values())
        report.append((slug, len(blocks), en_words, zh_words))
    # update registry / toc counts
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = len(SLUGS)
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(PDIR, '..', 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = len(SLUGS)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, ew, zw in report:
        print(f'{slug}: {n} blocks, residual Latin words {ew} -> {zw}')
    print('TOTAL', sum(r[1] for r in report), 'blocks', sum(r[2] for r in report), '->', sum(r[3] for r in report))

if __name__ == '__main__':
    main()
