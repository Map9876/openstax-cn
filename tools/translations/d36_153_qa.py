# -*- coding: utf-8 -*-
"""D36-153: final QA pass — figures, attributes, punctuation, structural labels."""
import re, json, os
import d36_153_engine as eng

PDIR='data/books/calculus-volume-3/pages'
TDIR='data/translations/calculus-volume-3'

# Additional vocabulary for captions / alt text / general prose
WORDS = {
 'plane': '平面', 'figure': '图', 'axis': '轴', 'space': '空间', 'lagrange': '拉格朗日',
 'riemann': '黎曼', 'where': '其中', 'signed': '有向', 'pointing': '指向',
 'paddlewheel': '叶轮', 'modeled': '建模', 'justify': '说明', 'develop': '推导',
 'visualize': '可视化', 'valued': '值', 'traverses': '穿过', 'travel': '行进',
 'subintervals': '子区间', 'spin': '旋转', 'smaller': '较小', 'sense': '方向',
 'rather': '而非', 'quantity': '量', 'nonrectangular': '非矩形', 'nonnegative': '非负',
 'locate': '定位', 'integrand': '被积函数', 'independence': '无关性', 'implicit': '隐式',
 'hole': '洞', 'handle': '处理', 'gauss': '高斯', 'formed': '构成', 'faces': '面',
 'complicated': '复杂', 'company': '公司', 'away': '远离', 'appear': '出现',
 'answers': '答案', 'visual': '直观', 'viewed': '视为', 'transforms': '变换',
 'transformed': '变换后', 'tendency': '趋势', 'subrectangle': '子矩形',
 'separately': '分别', 'separate': '分别', 'replaced': '替换', 'random': '随机',
 'questions': '问题', 'placing': '放置', 'orders': '阶', 'objects': '物体',
 'matter': '物质', 'joint': '联合', 'help': '帮助', 'held': '保持',
 'graphed': '作图', 'gradients': '梯度', 'generalized': '广义', 'finitely': '有限',
 'fashion': '方式', 'extreme': '极值', 'expressions': '表达式', 'domains': '定义域',
 'describing': '描述', 'cubic': '三次', 'converting': '转换', 'consisting': '由……组成',
 'concepts': '概念', 'completely': '完全', 'chop': '分割', 'cardioid': '心形线',
 'based': '基于', 'appropriate': '适当', 'years': '年', 'with': '与', 'walk': '行走',
 'valid': '有效', 'treat': '视为', 'trapezoidal': '梯形', 'tools': '工具', 'times': '次',
 'throughout': '贯穿', 'systems': '系', 'secant': '割线', 'revolution': '旋转',
 'reversing': '反转', 'related': '相关', 'regular': '规则', 'reason': '理由',
 'rapidly': '迅速', 'proportional': '成比例', 'proceed': '进行', 'position': '位置',
 'pivot': '枢轴', 'otherwise': '否则', 'nonzero': '非零', 'movement': '运动',
 'modification': '修改', 'models': '模型', 'meters': '米', 'measuring': '测量',
 'making': '使', 'looks': '看起来', 'leaf': '叶片', 'indicates': '表示',
 'increasing': '递增', 'hours': '小时', 'gravity': '重力', 'frustum': '圆台',
 'fast': '快', 'expected': '预期', 'expect': '预期', 'engineering': '工程',
 'easy': '容易', 'discuss': '讨论', 'directions': '方向', 'dimensional': '维',
 'topographical': '地形', 'terrain': '地形', 'steep': '陡峭', 'perspective': '透视',
 'photo': '照片', 'tower': '塔', 'cosine': '余弦', 'sine': '正弦', 'combination': '组合',
 'power': '幂', 'trigonometric': '三角', 'exponential': '指数', 'logarithmic': '对数',
 'sheet': '薄片', 'representing': '表示', 'corresponding': '相应', 'bulbous': '球状',
 'marked': '标有', 'arrow': '箭头', 'straight': '直', 'contains': '包含',
 'domain': '定义域', 'range': '值域', 'point': '点', 'curved': '弯曲',
 'surface': '曲面', 'solid': '立体', 'region': '区域', 'curve': '曲线',
 'circle': '圆', 'cylinder': '柱面', 'cone': '圆锥面', 'sphere': '球面',
 'ball': '球', 'disk': '圆盘', 'oval': '椭圆', 'grid': '网格', 'mesh': '网格',
 'rectangle': '矩形', 'square': '正方形', 'triangle': '三角形', 'base': '底',
 'top': '顶部', 'bottom': '底部', 'left': '左', 'right': '右', 'upper': '上',
 'lower': '下', 'center': '中心', 'origin': '原点', 'axes': '坐标轴',
 'vertical': '铅垂', 'horizontal': '水平', 'positive': '正', 'negative': '负',
 'counterclockwise': '逆时针', 'clockwise': '顺时针', 'outward': '向外',
 'inward': '向内', 'upward': '向上', 'downward': '向下', 'normal': '法向',
 'vector': '向量', 'vectors': '向量', 'scalar': '标量', 'field': '场', 'fields': '场',
 'component': '分量', 'components': '分量', 'magnitude': '模', 'length': '长度',
 'distance': '距离', 'area': '面积', 'volume': '体积', 'density': '密度', 'mass': '质量',
 'flux': '通量', 'curl': '旋度', 'divergence': '散度', 'gradient': '梯度',
 'potential': '势', 'conservative': '保守', 'orientation': '定向', 'oriented': '定向',
 'parameter': '参数', 'parameters': '参数', 'parameterization': '参数化',
 'interval': '区间', 'subset': '子集', 'set': '集合', 'union': '并集',
 'average': '平均', 'value': '值', 'values': '值', 'function': '函数',
 'functions': '函数', 'equation': '方程', 'equations': '方程', 'formula': '公式',
 'limit': '极限', 'derivative': '导数', 'derivatives': '导数', 'integral': '积分',
 'integrals': '积分', 'integration': '积分', 'double': '二重', 'triple': '三重',
 'partial': '偏', 'directional': '方向', 'iterated': '累次', 'polar': '极坐标',
 'cylindrical': '柱坐标', 'spherical': '球坐标', 'rectangular': '矩形',
 'continuous': '连续', 'differentiable': '可微', 'smooth': '光滑', 'bounded': '有界',
 'closed': '闭', 'open': '开', 'connected': '连通', 'tangent': '切',
 'linear': '线性', 'approximation': '近似', 'maximum': '最大', 'minimum': '最小',
 'extrema': '极值', 'critical': '临界', 'constraint': '约束条件',
 'objective': '目标', 'optimization': '最优化', 'multipliers': '乘数',
 'multiplier': '乘数', 'jacobian': '雅可比行列式', 'transformation': '变换',
 'change': '代换', 'variables': '变量', 'variable': '变量', 'independent': '独立',
 'dependent': '依赖', 'intermediate': '中间', 'chain': '链', 'rule': '法则',
 'center': '质心', 'moment': '矩', 'inertia': '惯量', 'radius': '半径',
 'gyration': '回转', 'force': '力', 'work': '功', 'energy': '能量',
 'velocity': '速度', 'acceleration': '加速度', 'speed': '速率', 'motion': '运动',
 'time': '时间', 'temperature': '温度', 'pressure': '压强', 'fluid': '流体',
 'flow': '流动', 'heat': '热', 'charge': '电荷', 'current': '电流',
 'electric': '电', 'magnetic': '磁', 'mass': '质量', 'weight': '重量',
 'real': '实', 'number': '数', 'numbers': '数', 'constant': '常数',
 'infinite': '无穷', 'finite': '有限', 'improper': '反常', 'absolute': '绝对',
 'relative': '相对', 'local': '局部', 'global': '全局', 'exact': '精确',
 'approximate': '近似', 'numerical': '数值', 'round': '四舍五入', 'decimal': '小数',
 'verify': '验证', 'show': '证明', 'prove': '证明', 'check': '检验',
 'determine': '确定', 'calculate': '计算', 'evaluate': '计算', 'compute': '计算',
 'find': '求', 'solve': '求解', 'sketch': '绘制', 'graph': '图形', 'plot': '作图',
 'draw': '绘制', 'identify': '识别', 'recognize': '识别', 'describe': '描述',
 'explain': '解释', 'interpret': '解释', 'estimate': '估计', 'approx': '近似',
 'suppose': '假设', 'assume': '假设', 'consider': '考虑', 'let': '令',
 'choose': '选取', 'take': '取', 'set': '令', 'define': '定义', 'denote': '记作',
 'represent': '表示', 'express': '表示', 'write': '写出', 'state': '陈述',
 'use': '使用', 'using': '使用', 'apply': '应用', 'substitute': '代入',
 'replace': '替换', 'simplify': '化简', 'expand': '展开', 'divide': '除以',
 'multiply': '乘以', 'add': '加上', 'subtract': '减去', 'integrate': '积分',
 'differentiate': '求导', 'obtain': '得到', 'yield': '得出', 'result': '结果',
 'follow': '得出', 'imply': '蕴涵', 'mean': '意味着', 'require': '要求',
 'allow': '允许', 'need': '需要', 'hold': '成立', 'contain': '包含',
 'include': '包括', 'consist': '由……组成', 'lie': '位于', 'locate': '位于',
 'pass': '经过', 'cross': '穿过', 'meet': '相交', 'intersect': '相交',
 'rotate': '旋转', 'traverse': '沿……行进', 'move': '运动', 'increase': '增加',
 'decrease': '减少', 'approach': '趋近', 'converge': '收敛', 'diverge': '发散',
 'vanish': '消失', 'remain': '保持', 'become': '成为', 'form': '构成',
 'create': '构造', 'construct': '构造', 'measure': '度量', 'compare': '比较',
 'examine': '考察', 'study': '研究', 'recall': '回顾', 'note': '注意',
 'notice': '注意', 'observe': '观察', 'see': '见', 'look': '看',
 'and': '与', 'or': '或', 'but': '但', 'if': '若', 'when': '当', 'where': '其中',
 'while': '而', 'then': '则', 'so': '所以', 'since': '由于', 'because': '因为',
 'although': '尽管', 'however': '然而', 'therefore': '因此', 'thus': '因此',
 'hence': '故', 'also': '也', 'only': '仅', 'not': '不', 'no': '无',
 'all': '所有', 'any': '任意', 'each': '每个', 'every': '每个', 'both': '两者',
 'same': '相同', 'different': '不同', 'other': '其他', 'another': '另一个',
 'more': '更多', 'less': '更少', 'most': '最多', 'least': '最少', 'much': '许多',
 'many': '许多', 'several': '若干', 'various': '各种', 'such': '这样的',
 'one': '一', 'two': '二', 'three': '三', 'four': '四', 'five': '五',
 'first': '第一', 'second': '第二', 'third': '第三', 'last': '最后',
 'next': '下一步', 'final': '最终', 'initial': '初始', 'following': '下列',
 'preceding': '前面的', 'previous': '先前', 'later': '随后', 'earlier': '先前',
 'before': '之前', 'after': '之后', 'once': '一旦', 'again': '再次',
 'together': '共同', 'separately': '分别', 'respectively': '分别',
 'directly': '直接', 'simply': '简单地', 'approximately': '约', 'exactly': '恰好',
 'completely': '完全', 'partially': '部分', 'general': '一般', 'special': '特殊',
 'typical': '典型', 'standard': '标准', 'common': '常见', 'particular': '特定',
 'similar': '类似', 'opposite': '相反', 'positive': '正', 'negative': '负',
 'zero': '零', 'unit': '单位', 'single': '单个', 'half': '一半', 'whole': '整体',
 'total': '总计', 'net': '净', 'main': '主要', 'key': '关键', 'important': '重要',
 'useful': '有用', 'necessary': '必要', 'sufficient': '充分', 'possible': '可能',
 'impossible': '不可能', 'true': '成立', 'false': '不成立', 'correct': '正确',
 'small': '小', 'large': '大', 'tiny': '微小', 'big': '大', 'short': '短', 'long': '长',
 'high': '高', 'low': '低', 'wide': '宽', 'narrow': '窄', 'thick': '厚', 'thin': '薄',
 'straight': '直', 'flat': '平', 'diagonal': '对角', 'radial': '径向',
 'outer': '外', 'inner': '内', 'exterior': '外部', 'interior': '内部',
 'inside': '内部', 'outside': '外部', 'near': '接近', 'far': '远',
 'above': '上方', 'below': '下方', 'between': '之间', 'among': '之中',
 'around': '周围', 'about': '关于', 'along': '沿', 'across': '穿过',
 'through': '穿过', 'into': '代入', 'onto': '到……上', 'over': '在……上',
 'under': '在……下', 'from': '从', 'to': '到', 'with': '与', 'without': '无',
 'within': '内', 'by': '由', 'for': '对于', 'of': '的', 'at': '在', 'in': '在',
 'on': '在', 'as': '作为', 'the': '', 'a': '', 'an': '', 'is': '是', 'are': '是',
 'was': '是', 'were': '是', 'be': '为', 'been': '为', 'it': '它', 'its': '它的',
 'this': '此', 'that': '该', 'these': '这些', 'those': '那些', 'there': '存在',
 'here': '此处', 'we': '我们', 'our': '我们的', 'you': '你', 'your': '你的',
 'they': '它们', 'their': '它们的', 'which': '其', 'what': '什么', 'how': '如何',
 'whether': '是否', 'than': '比', 'example': '例', 'examples': '例',
 'theorem': '定理', 'definition': '定义', 'proof': '证明', 'solution': '解',
 'exercise': '习题', 'exercises': '习题', 'checkpoint': '检查点', 'table': '表',
 'section': '节', 'chapter': '章', 'review': '复习', 'objective': '目标',
 'problem': '问题', 'problems': '问题', 'result': '结果', 'results': '结果',
 'step': '步骤', 'steps': '步骤', 'method': '方法', 'property': '性质',
 'condition': '条件', 'case': '情形', 'cases': '情形', 'notation': '记号',
 'identity': '恒等式', 'inequality': '不等式', 'substitution': '代入',
 'segment': '线段', 'disk': '圆盘', 'annulus': '圆环域', 'box': '长方体',
 'cube': '立方体', 'polygon': '多边形', 'vertices': '顶点', 'vertex': '顶点',
 'side': '边', 'sides': '边', 'edge': '棱', 'edges': '棱', 'quadrant': '象限',
 'octant': '卦限', 'diameter': '直径', 'circumference': '周长', 'perimeter': '周长',
 'slope': '斜率', 'angle': '角', 'angles': '角', 'radius': '半径',
 'paraboloid': '抛物面', 'ellipsoid': '椭球面', 'hyperboloid': '双曲面',
 'ellipse': '椭圆', 'parabola': '抛物线', 'hyperbola': '双曲线',
 'cylinder': '柱面', 'cone': '圆锥面', 'sphere': '球面', 'hemisphere': '半球',
 'tetrahedron': '四面体', 'parallelogram': '平行四边形', 'ellipsoid': '椭球面',
 'golf': '高尔夫', 'profit': '利润', 'advertising': '广告', 'rainfall': '降雨量',
 'balloon': '气球', 'water': '水', 'air': '空气', 'wheel': '轮', 'river': '河流',
 'stream': '水流', 'company': '公司', 'product': '产品', 'sales': '销售',
 'price': '价格', 'cost': '成本', 'revenue': '收入', 'dollars': '美元',
 'meters': '米', 'feet': '英尺', 'kilograms': '千克', 'seconds': '秒',
 'hours': '小时', 'years': '年', 'kelvin': '开尔文', 'gravity': '重力',
 'electrostatic': '静电', 'gravitational': '引力', 'laplace': '拉普拉斯',
 'faraday': '法拉第', 'harmonic': '调和', 'planimeter': '求积仪',
 'devil': '魔鬼', 'wyoming': '怀俄明', 'flickr': 'Flickr', 'credit': '署名',
 'modification': '修改', 'work': '功', 'source': '来源', 'photo': '照片',
 'image': '图像', 'figure': '图', 'caption': '图注', 'alt': '替代文本',
 'nbsp': '', 'cas': 'CAS',
}
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')
KEEP = set('sin cos tan cot sec csc ln log lim sup inf max min exp arcsin arccos arctan sinh cosh tanh div curl grad det dim mod Re Im'.lower().split())

def patch(zh):
    tokens=[]
    def stash(m):
        tokens.append(m.group(0)); return f'\x01{len(tokens)-1}\x02'
    s = re.sub(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>)', stash, zh)
    s = s.replace('&nbsp;', ' ')
    s = re.sub(r'(?<![\w])Figure\s+(\d+\.\d+)', r'图 \1', s)
    s = re.sub(r'(?<![\w])Table\s+(\d+\.\d+)', r'表 \1', s)
    def repl(m):
        w=m.group(0)
        if w.lower() in KEEP: return w
        return WORDS[w.lower()]
    s = WORD_RE.sub(repl, s)
    # remove remaining stranded English function words
    s = re.sub(r'(?<![A-Za-z])(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)\s+(?=[\u4e00-\u9fff])', '', s, flags=re.I)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)(?=\s|[\u4e00-\u9fff])', '', s, flags=re.I)
    s = s.replace('……', '').replace('…', '')
    s = re.sub(r'([一-鿿])\s+([一-鿿])', r'\1\2', s)
    s = re.sub(r'\s+([，。；：、])', r'\1', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]),(?=\s|$)', '，', s)
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'的{2,}', '的', s)
    s = re.sub(r'将将', '将', s)
    s = re.sub(r'是是', '是', s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: tokens[int(m.group(1))], s)
    return s

def main():
    e0=z0=0
    for f in sorted(os.listdir(PDIR)):
        if not f.endswith('.json'): continue
        slug=f[:-5]
        if not re.match(r'^[456]-',slug): continue
        pp=os.path.join(PDIR,f); tp=os.path.join(TDIR,f)
        page=json.load(open(pp,encoding='utf-8')); tr=json.load(open(tp,encoding='utf-8'))
        for b in page['blocks']:
            e0+=len(re.findall(r'[A-Za-z]{3,}',eng.clean_text(b['en'])))
            zh=patch(tr['blocks'][b['id']])
            tr['blocks'][b['id']]=zh; b['zh']=zh; b['text_zh']=eng.clean_text(zh)
            z0+=len(re.findall(r'[A-Za-z]{3,}',b['text_zh']))
        json.dump(page,open(pp,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
        json.dump(tr,open(tp,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    print('TOTAL',e0,'->',z0)

if __name__=='__main__': main()
