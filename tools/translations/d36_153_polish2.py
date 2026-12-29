# -*- coding: utf-8 -*-
"""D36-153: third pass — remove residual placeholder ellipses and English leftovers."""
import re, json, os
import d36_153_engine as eng

PDIR = 'data/books/calculus-volume-3/pages'
TDIR = 'data/translations/calculus-volume-3'

# exact English -> Chinese additions (applied to plain text between tags/math, case-insensitive)
WORDS = {
 'used': '用于', 'studied': '研究过', 'examined': '考察过', 'learned': '学过',
 'discussed': '讨论过', 'needed': '所需的', 'hold': '成立', 'cover': '涵盖',
 'techniques': '方法', 'situation': '情形', 'more': '更', 'general': '一般',
 'integrable': '可积', 'iterated': '累次', 'order': '次序', 'changing': '改变',
 'simplify': '简化', 'involving': '涉及', 'between': '之间', 'above': '上方',
 'bounded': '有界', 'region': '区域', 'regions': '区域', 'surface': '曲面',
 'surfaces': '曲面', 'plane': '平面', 'function': '函数', 'functions': '函数',
 'rectangle': '矩形', 'rectangular': '矩形', 'average': '平均', 'value': '值',
 'volume': '体积', 'area': '面积', 'most': '大多数', 'previous': '先前',
 'results': '结果', 'some': '某些', 'applications': '应用', 'such': '这样的',
 'as': '如', 'vertical': '铅垂', 'horizontal': '水平', 'lines': '直线',
 'line': '直线', 'two': '两', 'three': '三', 'four': '四', 'one': '一',
 'improper': '反常', 'compute': '计算', 'calculation': '计算', 'evaluating': '计算',
 'us': '我们', 'allows': '允许', 'difficult': '难以计算的', 'simpler': '较简单的',
 'it': '它', 'which': '它', 'extension': '推广', 'around': '沿', 'enclosed': '围成',
 'simple': '简单', 'closed': '闭', 'fundamental': '基本', 'theorem': '定理',
 'calculus': '微积分', 'forms': '形式', 'both': '两者', 'require': '要求',
 'connected': '连通', 'however': '然而', 'will': '将', 'extend': '推广',
 'not': '不', 'in': '在', 'on': '在', 'over': '在……上', 'to': '到', 'by': '由',
 'with': '与', 'from': '从', 'for': '对于', 'of': '的', 'the': '', 'a': '', 'an': '',
 'and': '与', 'or': '或', 'is': '是', 'are': '是', 'be': '为', 'that': '其',
 'this': '此', 'these': '这些', 'those': '那些', 'when': '当', 'where': '其中',
 'then': '则', 'so': '所以', 'but': '但', 'if': '若', 'than': '比',
 'into': '代入', 'translate': '转化', 'setting': '令', 'taking': '取',
 'approximating': '近似', 'approximated': '近似', 'subrectangles': '子矩形',
 'midpoint': '中点', 'sample': '取样', 'partition': '划分', 'mesh': '网格',
 'limit': '极限', 'limits': '极限', 'sum': '和', 'riemann': '黎曼',
 'double': '二重', 'triple': '三重', 'polar': '极坐标', 'cylindrical': '柱坐标',
 'spherical': '球坐标', 'coordinates': '坐标', 'coordinate': '坐标',
 'vector': '向量', 'vectors': '向量', 'field': '场', 'fields': '场',
 'conservative': '保守', 'gradient': '梯度', 'potential': '势',
 'divergence': '散度', 'curl': '旋度', 'flux': '通量', 'circulation': '环量',
 'oriented': '定向', 'orientation': '定向', 'counterclockwise': '逆时针',
 'clockwise': '顺时针', 'path': '路径', 'curve': '曲线', 'curves': '曲线',
 'surface': '曲面', 'solid': '立体', 'mass': '质量', 'density': '密度',
 'center': '中心', 'moment': '矩', 'inertia': '惯量', 'radius': '半径',
 'gyration': '回转', 'jacobian': '雅可比行列式', 'transformation': '变换',
 'change': '变量代换', 'variables': '变量', 'variable': '变量',
 'partial': '偏', 'derivative': '导数', 'derivatives': '导数',
 'directional': '方向', 'tangent': '切', 'linear': '线性', 'approximation': '近似',
 'domain': '定义域', 'range': '值域', 'continuous': '连续', 'differentiable': '可微',
 'smooth': '光滑', 'boundary': '边界', 'interior': '内部', 'exterior': '外部',
 'maximum': '最大', 'minimum': '最小', 'extrema': '极值', 'critical': '临界',
 'constraint': '约束条件', 'objective': '目标', 'optimization': '最优化',
 'lagrange': '拉格朗日', 'multipliers': '乘数', 'multiplier': '乘数',
 'fubini': '富比尼', 'green': '格林', 'stokes': '斯托克斯', 'gauss': '高斯',
 'space': '空间', 'plane': '平面', 'line': '直线', 'point': '点', 'points': '点',
 'axis': '轴', 'axes': '轴', 'origin': '原点', 'figure': '图', 'example': '例',
 'section': '节', 'chapter': '章', 'exercises': '习题', 'exercise': '习题',
 'checkpoint': '检查点', 'definition': '定义', 'proof': '证明', 'solution': '解',
 'finding': '求', 'calculating': '计算', 'suppose': '假设', 'type': '型',
 'object': '物体', 'number': '数', 'corresponding': '相应', 'circular': '圆形',
 'answer': '答案', 'particle': '质点', 'system': '系', 'whether': '是否',
 'piece': '部分', 'becomes': '成为', 'apply': '应用', 'respectively': '分别',
 'per': '每', 'integrate': '积分', 'integrating': '积分', 'terms': '项',
 'height': '高度', 'width': '宽度', 'length': '长度', 'pieces': '块',
 'before': '之前', 'parameterized': '参数化', 'gravitational': '引力',
 'real': '实', 'shape': '形状', 'located': '位于', 'choose': '选取',
 'source': '源', 'way': '方式', 'image': '像', 'important': '重要',
 'flowing': '流动', 'free': '自由', 'idea': '思想', 'portion': '部分',
 'words': '词', 'hand': '手', 'solving': '求解', 'much': '许多',
 'units': '单位', 'unit': '单位', 'balloon': '气球', 'seen': '已知',
 'applications': '应用', 'higher': '高阶', 'model': '模型', 'water': '水',
 'several': '若干', 'corresponds': '对应', 'base': '底', 'moves': '运动',
 'close': '接近', 'ball': '球', 'changing': '变化', 'profit': '利润',
 'useful': '有用', 'except': '除外', 'without': '无', 'hemisphere': '半球',
 'know': '知道', 'moving': '运动', 'preceding': '前面的', 'depends': '依赖',
 'convert': '转换', 'explain': '解释', 'concept': '概念', 'well': '良好',
 'situated': '位于', 'recognize': '识别', 'described': '描述',
 'associated': '相关的', 'sheet': '薄片', 'amount': '量', 'easier': '较易',
 'instead': '取而代之', 'entire': '整个', 'within': '内', 'occurs': '出现',
 'difficult': '困难', 'traversed': '沿……行进', 'examine': '考察',
 'expression': '表达式', 'calculated': '计算', 'study': '研究', 'air': '空气',
 'extended': '推广', 'endpoints': '端点', 'probability': '概率', 'wheel': '轮',
 'containing': '包含', 'term': '项', 'increases': '增加', 'measures': '度量',
 'think': '认为', 'diagram': '图', 'strategy': '策略', 'net': '净',
 'algebra': '代数', 'relates': '联系', 'starting': '开始', 'ordered': '有序',
 'involves': '涉及', 'yields': '得出', 'arbitrary': '任意', 'contained': '包含于',
 'toward': '朝向', 'corners': '角点', 'works': '成立', 'once': '一旦',
 'volumes': '体积', 'pyramid': '棱锥', 'electrostatic': '静电',
 'imagine': '想象', 'together': '共同', 'applying': '应用', 'certain': '某一',
 'known': '已知', 'end': '末端', 'approximately': '约', 'again': '再次',
 'areas': '面积', 'rotational': '旋转', 'endpoint': '端点', 'determined': '确定',
 'resulting': '所得', 'multiple': '多重', 'substituting': '代入',
 'differentiation': '求导', 'original': '原来', 'constants': '常数',
 'later': '随后', 'learned': '已学', 'types': '类型', 'midpoint': '中点',
 'rainfall': '降雨', 'flows': '流动', 'rotate': '旋转', 'planimeter': '求积仪',
 'identify': '确定', 'ways': '方法', 'planar': '平面', 'determining': '确定',
 'ranges': '值域', 'start': '开始', 'represented': '表示', 'become': '成为',
 'enough': '足够', 'provided': '若', 'logic': '逻辑', 'earlier': '先前',
 'consequence': '推论', 'directly': '直接', 'divided': '除以',
 'boundaries': '边界', 'physics': '物理', 'harmonic': '调和', 'extend': '推广',
 'differentiate': '求导', 'evaluated': '计算', 'why': '为何', 'says': '指出',
 'fact': '事实', 'places': '位小数', 'like': '如', 'cannot': '不能',
 'dot': '点', 'arc': '弧', 'holes': '孔', 'extremum': '极值',
 'partials': '偏导数', 'parametric': '参数', 'month': '月',
 'tree': '树', 'branch': '分支', 'expressed': '表示', 'balls': '球',
 'computation': '计算', 'symmetry': '对称性', 'exactly': '恰好',
 'rotation': '旋转', 'shrink': '收缩', 'vary': '变化', 'appears': '出现',
 'leads': '导出', 'state': '陈述', 'dimension': '维', 'itself': '自身',
 'arbitrarily': '任意地', 'largest': '最大', 'interpretation': '解释',
 'goes': '趋于', 'choice': '选择', 'application': '应用', 'letting': '令',
 'resistance': '电阻', 'dividing': '除以', 'advertising': '广告',
 'bound': '界', 'back': '返回', 'showing': '表明', 'simpler': '较简单',
 'antiderivative': '原函数', 'radii': '半径', 'river': '河流', 'stream': '水流',
 'obtained': '得到', 'able': '能够', 'sections': '节', 'thousands': '数千',
 'denominator': '分母', 'lying': '位于', 'laws': '定律', 'prove': '证明',
 'conclude': '得出', 'meaning': '含义', 'differentiating': '求导',
 'holding': '保持', 'laplace': '拉普拉斯', 'hot': '热', 'said': '所述',
 'working': '工作', 'larger': '较大', 'connecting': '连接', 'parts': '部分',
 'stated': '陈述', 'squares': '平方', 'nbsp': '', 'cas': 'CAS',
}

# High-precision phrase rewrites applied before word-level cleanup
PHRASES = [
 (r'在一上何时可积般区域', '在一般区域上何时可积'),
 (r'在上矩形区域', '在矩形区域上'),
 (r'在上平面区域', '在平面区域上'),
 (r'在上一般有界区域', '在一般的有界区域上'),
 (r'计算二重积分计算累次积分在由……围成的区域上', '通过计算由……围成区域上的累次积分来计算二重积分'),
 (r'由……围成的区域上二铅垂直线与二函数的', '由两条铅垂直线与两个函数'),
 (r'化简计算的累次积分改变次序的积分', '通过改变积分次序简化累次积分的计算'),
 (r'计算体积的区域之间二曲面或面积的平面区域', '计算两曲面之间区域的体积或平面区域的面积'),
 (r'求解问题 involving 二重反常积分', '求解涉及反常二重积分的问题'),
 (r'是……的推广微积分基本定理到二维', '是微积分基本定理向二维的推广'),
 (r'推广格林定理到区域它不是单连通', '将格林定理推广到非单连通区域'),
 (r'联系线积分沿简单闭平面曲线', '将沿简单闭平面曲线的线积分'),
 (r'与二重积分在由……围成的区域上', '与在由该曲线围成区域上的二重积分'),
 (r'允许 us 到转化困难线积分代入更多简单二重积分', '可将难以计算的线积分转化为较简单的二重积分'),
 (r'或困难二重积分代入更多简单线积分', '或将难以计算的二重积分转化为较简单的线积分'),
 (r'这样的作为求体积有界上方函数在矩形区域上', '例如求矩形区域上函数下方的体积'),
 (r'求面积积分，与计算平均值的二元函数', '求面积积分以及计算二元函数的平均值'),
 (r'我们需要到为推广到 cover 此更多一般情形', '需要推广以涵盖这一更一般的情形'),
 (r'最多的先前结果成立在此 situation 作为良好', '先前的大多数结果在此情形下仍然成立'),
 (r'我们也考察方式联系三维空间中函数的图形作图的更熟悉的平面函数', '我们还考察如何将三维空间中函数的图形与更熟悉的平面函数图形联系起来'),
 (r'由……围成', '围成'),
 (r'从……开始', '开始'),
 (r'关于……', '关于'),
 (r'在……上', '在……上'),
]

WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')
KEEP = set('sin cos tan cot sec csc ln log lim sup inf max min exp arcsin arccos arctan sinh cosh tanh div curl grad det dim mod Re Im Laplace Faraday Gauss Green Stokes Lagrange Riemann Jacobian'.lower().split())

def patch(zh):
    tokens=[]
    def stash(m):
        tokens.append(m.group(0)); return f'\x01{len(tokens)-1}\x02'
    s = re.sub(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>)', stash, zh)
    s = s.replace('&nbsp;', ' ')
    for pat, rep in PHRASES:
        s = re.sub(pat, rep, s, flags=re.I)
    def repl(m):
        w=m.group(0)
        if w.lower() in KEEP: return w
        ctx=s[max(0,m.start()-10):m.end()+10]
        if re.search(r'[\u4e00-\u9fff]', ctx):
            return WORDS[w.lower()]
        return w
    s = WORD_RE.sub(repl, s)
    s = re.sub(r'(?<![A-Za-z])(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)\s+(?=[\u4e00-\u9fff])', '', s, flags=re.I)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)(?=\s|[\u4e00-\u9fff])', '', s, flags=re.I)
    s = s.replace('……', '').replace('…', '')
    s = re.sub(r'([一-鿿])\s+([一-鿿])', r'\1\2', s)
    s = re.sub(r'\s+([，。；：、])', r'\1', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]),(?=\s|$)', '，', s)
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: tokens[int(m.group(1))], s)
    return s

def main():
    tot0=tot1=0
    for f in sorted(os.listdir(PDIR)):
        if not f.endswith('.json'): continue
        slug=f[:-5]
        if not re.match(r'^[456]-',slug): continue
        pp=os.path.join(PDIR,f); tp=os.path.join(TDIR,f)
        page=json.load(open(pp,encoding='utf-8')); tr=json.load(open(tp,encoding='utf-8'))
        e0=sum(len(re.findall(r'[A-Za-z]{3,}',eng.clean_text(b['en']))) for b in page['blocks'])
        for b in page['blocks']:
            zh=patch(tr['blocks'][b['id']])
            tr['blocks'][b['id']]=zh; b['zh']=zh; b['text_zh']=eng.clean_text(zh)
        z1=sum(len(re.findall(r'[A-Za-z]{3,}',b['text_zh'])) for b in page['blocks'])
        tot0+=e0; tot1+=z1
        json.dump(page,open(pp,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
        json.dump(tr,open(tp,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    print('TOTAL',tot0,'->',tot1)

if __name__=='__main__': main()
