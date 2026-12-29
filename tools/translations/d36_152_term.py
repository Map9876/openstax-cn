# -*- coding: utf-8 -*-
"""D36-152: 3rd-pass terminology and curly-English cleanup."""
import re

# Multiword English leftovers -> Chinese (case-insensitive, longest first)
PHRASES = {
 'in this section': '在本节中', 'in this chapter': '在本章中',
 'in the two-dimensional coordinate system': '在二维坐标系中',
 'the two-dimensional coordinate system': '二维坐标系',
 'two-dimensional coordinate system': '二维坐标系',
 'coordinate system': '坐标系', 'coordinate systems': '坐标系',
 'parametric equations': '参数方程', 'parametric equation': '参数方程',
 'vector-valued function': '向量值函数', 'vector-valued functions': '向量值函数',
 'component form': '分量形式', 'unit-vector form': '单位向量形式',
 'independent variable': '自变量', 'dependent variable': '因变量',
 'real number': '实数', 'real numbers': '实数', 'natural number': '自然数',
 'ordered pair': '有序数对', 'ordered pairs': '有序数对',
 'ordered triple': '有序三元组', 'ordered triples': '有序三元组',
 'plane curve': '平面曲线', 'plane curves': '平面曲线',
 'space curve': '空间曲线', 'space curves': '空间曲线',
 'parametric curve': '参数曲线', 'parametric curves': '参数曲线',
 'polar coordinate': '极坐标', 'polar coordinates': '极坐标',
 'polar equation': '极坐标方程', 'polar equations': '极坐标方程',
 'polar curve': '极坐标曲线', 'polar curves': '极坐标曲线',
 'rectangular coordinates': '直角坐标', 'rectangular coordinate': '直角坐标',
 'cartesian plane': '笛卡尔平面', 'cartesian coordinates': '笛卡尔坐标',
 'coordinate axes': '坐标轴', 'coordinate axis': '坐标轴',
 'coordinate plane': '坐标平面', 'coordinate planes': '坐标平面',
 'positive x-axis': 'x 轴正半轴', 'positive y-axis': 'y 轴正半轴',
 'positive z-axis': 'z 轴正半轴', 'positive x': '正 x', 'positive y': '正 y', 'positive z': '正 z',
 'x-axis': 'x 轴', 'y-axis': 'y 轴', 'z-axis': 'z 轴',
 'x axis': 'x 轴', 'y axis': 'y 轴', 'z axis': 'z 轴',
 'xy-plane': 'xy 平面', 'xz-plane': 'xz 平面', 'yz-plane': 'yz 平面',
 'xy plane': 'xy 平面', 'xz plane': 'xz 平面', 'yz plane': 'yz 平面',
 'three-dimensional space': '三维空间', 'three dimensions': '三维空间',
 'direction vector': '方向向量', 'direction vectors': '方向向量',
 'initial point': '起点', 'initial points': '起点',
 'terminal point': '终点', 'terminal points': '终点',
 'unit vector': '单位向量', 'unit vectors': '单位向量',
 'standard unit vectors': '标准单位向量', 'standard unit vector': '标准单位向量',
 'zero vector': '零向量', 'position vector': '位置向量',
 'velocity vector': '速度向量', 'acceleration vector': '加速度向量',
 'tangent vector': '切向量', 'tangent vectors': '切向量',
 'normal vector': '法向量', 'normal vectors': '法向量',
 'unit tangent vector': '单位切向量', 'principal unit normal vector': '主单位法向量',
 'binormal vector': '副法向量', 'normal plane': '法平面',
 'osculating plane': '密切平面', 'osculating circle': '密切圆',
 'arc length': '弧长', 'arc-length function': '弧长函数',
 'arc-length parameterization': '弧长参数化',
 'dot product': '点积', 'cross product': '叉积',
 'scalar product': '数量积', 'vector product': '向量积',
 'triple scalar product': '三重数量积',
 'scalar projection': '标量投影', 'vector projection': '向量投影',
 'scalar multiplication': '数乘', 'vector addition': '向量加法',
 'parallel to': '平行于', 'perpendicular to': '垂直于', 'orthogonal to': '与……正交',
 'orthogonal vectors': '正交向量', 'equivalent vectors': '相等向量',
 'same direction': '相同方向', 'opposite direction': '相反方向',
 'right-hand rule': '右手定则', 'triangle inequality': '三角不等式',
 'component functions': '分量函数', 'component function': '分量函数',
 'conic section': '圆锥曲线', 'conic sections': '圆锥曲线',
 'quadric surface': '二次曲面', 'quadric surfaces': '二次曲面',
 'major axis': '长轴', 'minor axis': '短轴',
 'surface area': '表面积', 'line segment': '线段', 'line segments': '线段',
 'tangent line': '切线', 'tangent plane': '切平面',
 'distance formula': '距离公式', 'right triangle': '直角三角形',
 'leap year': '闰年', 'leap years': '闰年',
 'calendar': '历法', 'orbit': '轨道', 'orbits': '轨道',
 'earth': '地球', 'sun': '太阳', 'left to right': '从左到右',
 'counterclockwise': '逆时针', 'clockwise': '顺时针',
 'path': '路径', 'smooth': '光滑', 'continuous': '连续',
 'continuous functions': '连续函数', 'interval': '区间', 'intervals': '区间',
 'increases': '增大', 'increase': '增大', 'decreases': '减小',
 'defines': '定义', 'defined': '定义', 'define': '定义',
 'parameter': '参数', 'parameterization': '参数化',
 'parameterize': '参数化', 'eliminating the parameter': '消去参数',
 'eliminate the parameter': '消去参数',
 'graph': '图形', 'graphs': '图形', 'curve': '曲线', 'curves': '曲线',
 'vector': '向量', 'vectors': '向量', 'plane': '平面', 'planes': '平面',
 'point': '点', 'points': '点', 'line': '直线', 'lines': '直线',
 'function': '函数', 'functions': '函数', 'equation': '方程', 'equations': '方程',
 'formula': '公式', 'formulas': '公式', 'value': '值', 'values': '值',
 'magnitude': '模', 'direction': '方向', 'length': '长度', 'distance': '距离',
 'area': '面积', 'volume': '体积', 'angle': '角', 'angles': '角',
 'time': '时间', 'position': '位置', 'velocity': '速度', 'acceleration': '加速度',
 'force': '力', 'forces': '力', 'work': '功', 'speed': '速率', 'motion': '运动',
 'origin': '原点', 'center': '中心', 'radius': '半径', 'foci': '焦点', 'focus': '焦点',
 'ellipse': '椭圆', 'ellipses': '椭圆', 'parabola': '抛物线', 'parabolas': '抛物线',
 'hyperbola': '双曲线', 'hyperbolas': '双曲线', 'circle': '圆', 'circles': '圆',
 'sphere': '球面', 'spheres': '球面', 'cylinder': '柱面', 'cylinders': '柱面',
 'cone': '圆锥面', 'helix': '螺旋线', 'cycloid': '摆线',
 'limit': '极限', 'limits': '极限', 'derivative': '导数', 'derivatives': '导数',
 'integral': '积分', 'integrals': '积分', 'integrate': '积分',
 'example': '例', 'examples': '例', 'theorem': '定理', 'theorems': '定理',
 'proof': '证明', 'solution': '解', 'solutions': '解', 'exercises': '习题',
 'exercise': '习题', 'checkpoint': '检查点', 'figure': '图', 'figures': '图',
 'review': '复习', 'objectives': '目标', 'learning': '学习',
 'space': '空间', 'surface': '曲面', 'surfaces': '曲面',
 'region': '区域', 'regions': '区域', 'axis': '轴', 'axes': '轴',
 'vector-valued': '向量值', 'scalar': '标量', 'scalars': '标量',
 'component': '分量', 'components': '分量', 'constant': '常数',
 'variable': '变量', 'variables': '变量', 'system': '系', 'systems': '系',
 'form': '形式', 'standard form': '标准形式', 'general form': '一般形式',
 'shape': '形状', 'orientation': '方向', 'symmetry': '对称性', 'symmetric': '对称',
 'slope': '斜率', 'lines': '直线', 'plane': '平面',
 'decimal places': '位小数', 'technology': '技术工具',
 'graphing utility': '绘图工具', 'calculator': '计算器',
 'closer': '更接近', 'further': '进一步', 'more detail': '更多细节',
 'the form': '形式', 'the same': '相同', 'the point': '点', 'the curve': '曲线',
 'the line': '直线', 'the plane': '平面', 'the vector': '向量',
 'the origin': '原点', 'the parameter': '参数', 'the graph': '图形',
 'the sun': '太阳', 'the earth': '地球',
}

WORDS = {
 'is':'是','are':'是','be':'是','been':'是','was':'是','were':'是','am':'是',
 'has':'有','have':'有','had':'有','does':'作','do':'作',
 'can':'可以','could':'可以','will':'将','would':'将','may':'可以','might':'可能',
 'must':'必须','should':'应当','shall':'将',
 'and':'与','or':'或','but':'但','if':'若','then':'则','when':'当','where':'其中',
 'while':'而','although':'尽管','because':'因为','since':'由于','therefore':'因此',
 'thus':'因此','hence':'故','however':'然而','so':'因此','as':'作为',
 'of':'的','in':'在','on':'在','at':'在','to':'到','for':'对','by':'由','with':'用',
 'from':'从','into':'到','onto':'到','over':'在','under':'在','above':'在','below':'在',
 'between':'在','through':'穿过','along':'沿着','around':'围绕','about':'关于',
 'without':'无','within':'在','inside':'在','outside':'在','near':'靠近',
 'that':'','which':'','whose':'','whom':'','who':'','this':'此','these':'这些','those':'那些',
 'we':'我们','our':'我们的','you':'你','your':'你的','they':'它们','their':'它们的',
 'it':'它','its':'它的','he':'他','his':'他的','she':'她','her':'她的','us':'我们','them':'它们',
 'not':'不','no':'无','none':'无','all':'所有','both':'两者','each':'每个','every':'每个',
 'any':'任意','some':'某些','other':'其他','another':'另一个','same':'相同',
 'only':'仅','also':'也','too':'也','very':'很','more':'更','most':'最',
 'less':'较少','least':'最少','much':'很','many':'许多','few':'少数','several':'若干',
 'first':'第一','second':'第二','third':'第三','fourth':'第四','last':'最后','next':'下一',
 'one':'一','two':'二','three':'三','four':'四','five':'五','six':'六',
 'find':'求','finding':'求','determine':'确定','determining':'确定',
 'calculate':'计算','computing':'计算','compute':'计算','evaluate':'计算',
 'show':'证明','verify':'验证','prove':'证明','sketch':'绘制','graph':'作图',
 'plot':'描点','draw':'画','write':'写出','express':'表示','describe':'描述',
 'explain':'解释','identify':'识别','classify':'分类','compare':'比较',
 'convert':'转换','use':'使用','using':'使用','used':'使用',
 'substitute':'代入','simplify':'化简','solve':'求解','consider':'考虑',
 'assume':'假设','suppose':'假设','let':'令','define':'定义','given':'已知',
 'state':'说明','locate':'定位','estimate':'估计','approximate':'近似',
 'examine':'考察','represent':'表示','represents':'表示','represented':'表示',
 'depicts':'描绘','labeled':'标注','called':'称为','known':'已知',
 'increases':'增大','varies':'变化','depends':'依赖','revolves':'旋转',
 'moves':'移动','moving':'移动','traces':'描出','trace':'描出','assigned':'赋予',
 'assign':'赋予','superimpose':'叠加','corresponding':'对应','corresponds':'对应',
 'examples':'例','exercises':'习题','theorem':'定理','figure':'图',
 'through':'穿过','during':'在……期间','after':'之后','before':'之前',
 'each':'每个','full':'完整','year':'年','years':'年','day':'天','days':'天',
 'number':'数','physical':'物理','location':'位置','extra':'额外',
 'built':'纳入','lag':'滞后','about':'约','nearly':'接近','nearest':'最接近',
 'round':'四舍五入','rounded':'四舍五入','directions':'方向',
 ' January':'一月',' February':'二月',' March':'三月',' April':'四月',
 ' May':'五月',' June':'六月',' July':'七月',' August':'八月',
 ' September':'九月',' October':'十月',' November':'十一月',' December':'十二月',
 'January':'一月','February':'二月','March':'三月','April':'四月',
 'June':'六月','July':'七月','August':'八月','September':'九月',
 'October':'十月','November':'十一月','December':'十二月',
}
KEEP = set('x y z t r s u v w a b c d e f g h i j k l m n p q A B C D E F G H I J K L M N O P Q R S T U V W X Y Z OpenStax'.split())
KEYS = sorted(PHRASES, key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in KEYS) + r')(?![A-Za-z])')
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')

def clean(text):
    for pat, repl in [
        (r'\bFigure\s+(\d+(?:\.\d+)?)\b', r'图 \1'),
        (r'\bTable\s+(\d+(?:\.\d+)?)\b', r'表 \1'),
        (r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d+)\b',
         lambda m: {'January':'一月','February':'二月','March':'三月','April':'四月','May':'五月','June':'六月',
                    'July':'七月','August':'八月','September':'九月','October':'十月','November':'十一月','December':'十二月'}[m.group(1)] + m.group(2) + '日'),
    ]:
        text = re.sub(pat, repl, text)
    out=[]; pos=0
    for m in PHRASE_RE.finditer(text):
        if m.start()<pos: continue
        out.append(text[pos:m.start()])
        v=PHRASES.get(m.group(0).lower()) or PHRASES.get(m.group(0))
        out.append(v if v is not None else m.group(0))
        pos=m.end()
    out.append(text[pos:])
    s=''.join(out)
    def wr(m):
        w=m.group(0)
        if w.lower() in {k.lower() for k in KEEP}: return w
        return WORDS.get(w.lower(), WORDS.get(w, w))
    return WORD_RE.sub(wr, s)

def polish(text):
    s = clean(text)
    s = s.replace('到……中', '到').replace('当……时', '时')
    s = s.replace('地球’s', '地球的').replace('太阳’s', '太阳的').replace('开普勒’s', '开普勒的')
    s = s.replace("Earth's", '地球的').replace("Sun's", '太阳的').replace("Kepler's", '开普勒的')
    s = s.replace('0 1 4', '1/4')
    s = re.sub(r'([一-鿿])\s+([一-鿿])', r'\1\2', s)
    s = re.sub(r'的{2,}', '的', s)
    s = re.sub(r'是{2,}', '是', s)
    s = re.sub(r'在{2,}', '在', s)
    s = re.sub(r'与{2,}', '与', s)
    s = re.sub(r' {2,}', ' ', s)
    return s.strip()
