# -*- coding: utf-8 -*-
"""D36-153: final polish — Chinese word-order cleanup for translated blocks."""
import re, json, os, sys
sys.path.insert(0, 'tools/translations')
import d36_153_engine as eng

BOOK = 'calculus-volume-3'
PDIR = 'data/books/' + BOOK + '/pages'
TDIR = 'data/translations/' + BOOK

# Clause-level phrase rewrites (applied on plain text between tags/math)
PHRASE = [
 (r'识别当([\s\S]{1,80}?)为可积在上([\s\S]{1,80}?)', r'识别\1在\2上何时可积'),
 (r'为可积在上', '在上可积'),
 (r'在上矩形区域', '在矩形区域上'),
 (r'在上平面区域', '在平面区域上'),
 (r'在下方曲面', '在曲面下方'),
 (r'计算面积的区域', '求区域的面积'),
 (r'体积在下曲面', '曲面下方的体积'),
 (r'平均值的函数在上平面区域', '函数在平面区域上的平均值'),
 (r'平均值的函数', '函数的平均值'),
 (r'某些的性质的', '……的某些性质'),
 (r'writing 它作为累次积分', '将其写成累次积分'),
 (r'有一些性质', '有一些性质'),
 (r'在此节|在此章|在本节|在本章', '在本节'),
 (r'证明如何我们可以使用', '说明如何使用'),
 (r'类似到那些我们有已经讨论对于单个积分', '与我们已经讨论过的单积分性质类似'),
 (r'我们开始 considering', '我们首先考虑'),
 (r'已定义在', '定义于'),
 (r'它由……组成矩形', '它由矩形'),
 (r'这样的其', '满足'),
 (r'是 extension 的', '是……的推广'),
 (r'基本定理的微积分', '微积分基本定理'),
 (r'有二构成', '有两种形式'),
 (r'两者的其要求', '两者都要求'),
 (r'在二重积分到为单连通', '在二重积分意义下为单连通'),
 (r'到为单连通', '为单连通'),
 (r'是不单连通', '不是单连通'),
 (r'Put 单', '简单地说'),
 (r'直线积分', '线积分'),
 (r'周围单闭平面曲线', '沿简单闭平面曲线'),
 (r'在上区域围成', '在由……围成的区域上'),
 (r'允许 us 到 translate 困难直线积分代入更多简单二重积分', '可将难以计算的线积分转化为较简单的二重积分'),
 (r'或困难二重积分代入更多简单直线积分', '或将难以计算的二重积分转化为较简单的线积分'),
 (r'其是', '它是'),
 (r'其要求', '要求'),
 (r'其允许', '它允许'),
 (r'其不', '它不'),
 (r'其有', '它有'),
 (r'其依赖', '它依赖'),
 (r'其代表', '它表示'),
 (r'其给出', '它给出'),
 (r'其满足', '它满足'),
 (r'其必须', '它必须'),
 (r'其可以', '它可以'),
 (r'其不能', '它不能'),
 (r'其就是', '它就是'),
 (r'其称为', '它称为'),
 (r'回顾其', '回顾，'),
 (r'指出 其', '指出'),
 (r'什么多于一个变量的函数为', '什么是多于一个变量的函数'),
 (r'我们的第一步骤是', '我们的第一步是'),
 (r'从两个独立变量的函数', '从两个独立变量的函数开始'),
 (r'此步骤包括 identifying 定义域与的值域这样的函数与 learning 如何作图 它们', '这一步包括确定这类函数的定义域和值域，并学习如何绘制它们的图形'),
 (r'我们也考察方式联系函数的图形在三维作图的更多 familiar 平面函数', '我们还考察如何将三维空间中函数的图形与更熟悉的平面函数图形联系起来'),
 (r'定义的二元函数为很类似到定义对于一元函数', '二元函数的定义与一元函数的定义非常相似'),
 (r'main 差是', '主要区别在于'),
 (r'取代映射值的一变量到值的另一个变量', '不是将一个变量的值映射到另一个变量的值'),
 (r'我们映射有序数对的变量到另一个变量', '而是将有序数对映射到另一个变量'),
 (r'的的定义域', '的定义域'),
 (r'的的值域', '的值域'),
 (r'的的函数', '的函数'),
 (r'函数的图形在三维', '三维空间中函数的图形'),
 (r'更多 familiar', '更熟悉的'),
 (r'到解释', '解释'), (r'到联系', '联系'), (r'到证明', '证明'),
 (r'到计算', '计算'), (r'到求', '求'), (r'到作图', '作图'),
 (r'由组成', '由……组成'), (r'由……组成有序数对', '由有序数对组成'),
 (r'定义域二元函数由……组成有序数对', '二元函数的定义域由有序数对组成'),
 (r'确定的定义域', '确定其定义域'),
 (r'草绘图形的二元函数', '绘制二元函数的图形'),
 (r'草绘若干截痕或等值曲线的二元函数', '绘制二元函数的若干截痕或等高线'),
 (r'识别二元函数与确定它的定义域与值域', '识别二元函数并确定其定义域与值域'),
 (r'识别三元及更多元函数与确定它的等值曲面', '识别三元及更多元函数并确定其等值面'),
 (r'等值曲线', '等高线'), (r'等值曲面', '等值面'),
 (r'有序数对 \(', '有序数对（'),
 (r'取代入', '取'), (r'从……开始与', '从'),
]
# Word-level backstop on Chinese-dominant runs
WORDS = {
 'investigate': '研究', 'identifying': '确定', 'learning': '学习', 'considering': '考虑',
 'denotes': '表示', 'cartesian': '笛卡尔', 'pairs': '数对', 'consists': '由……组成',
 'translate': '转化', 'translate': '转化', 'extension': '推广', 'fundamental': '基本',
 'theorem': '定理', 'calculus': '微积分', 'single': '单', 'properties': '性质',
 'integrals': '积分', 'integral': '积分', 'region': '区域', 'regions': '区域',
 'rectangular': '矩形', 'surface': '曲面', 'surfaces': '曲面', 'plane': '平面',
 'space': '空间', 'figure': '图', 'axis': '轴', 'integration': '积分',
 'direction': '方向', 'curl': '旋度', 'div': '散度', 'finding': '求',
 'calculating': '计算', 'suppose': '假设', 'type': '型', 'object': '物体',
 'number': '数', 'corresponding': '相应', 'circular': '圆形', 'answer': '答案',
 'particle': '质点', 'system': '系', 'whether': '是否', 'piece': '部分',
 'becomes': '成为', 'apply': '应用', 'simple': '简单', 'respectively': '分别',
 'per': '每', 'directional': '方向', 'integrate': '积分', 'terms': '项',
 'height': '高度', 'pieces': '块', 'before': '之前', 'parameterized': '参数化',
 'gravitational': '引力', 'real': '实', 'shape': '形状', 'located': '位于',
 'choose': '选取', 'source': '源', 'way': '方式', 'evaluating': '计算',
 'image': '像', 'important': '重要', 'flowing': '流动', 'integrating': '积分',
 'free': '自由', 'idea': '思想', 'portion': '部分', 'sample': '取样',
 'words': '词', 'hand': '手', 'solving': '求解', 'consists': '组成', 'much': '许多',
 'units': '单位', 'balloon': '气球', 'linear': '线性', 'seen': '已知',
 'applications': '应用', 'higher': '高阶', 'model': '模型', 'water': '水',
 'several': '若干', 'corresponds': '对应', 'base': '底', 'moves': '运动',
 'close': '接近', 'ball': '球', 'changing': '变化', 'improper': '反常',
 'profit': '利润', 'useful': '有用', 'except': '除……外', 'without': '无',
 'hemisphere': '半球', 'know': '知道', 'moving': '运动', 'preceding': '前面的',
 'depends': '依赖', 'convert': '转换', 'explain': '解释', 'concept': '概念',
 'well': '良好', 'calculation': '计算', 'situated': '位于', 'recognize': '识别',
 'described': '描述', 'associated': '相关的', 'sheet': '薄片', 'amount': '量',
 'easier': '较易', 'instead': '取而代之', 'setting': '设', 'entire': '整个',
 'within': '内', 'occurs': '出现', 'allows': '允许', 'difficult': '困难',
 'traversed': '沿……行进', 'examine': '考察', 'taking': '取', 'expression': '表达式',
 'calculated': '计算', 'study': '研究', 'air': '空气', 'extended': '推广',
 'endpoints': '端点', 'approximated': '近似', 'probability': '概率', 'wheel': '轮',
 'containing': '包含', 'term': '项', 'increases': '增加', 'measures': '度量',
 'think': '认为', 'diagram': '图', 'strategy': '策略', 'subrectangles': '子矩形',
 'net': '净', 'approximating': '近似', 'algebra': '代数', 'relates': '联系',
 'starting': '开始', 'ordered': '有序', 'involves': '涉及', 'yields': '得出',
 'arbitrary': '任意', 'contained': '包含于', 'toward': '朝向', 'corners': '角点',
 'works': '成立', 'once': '一旦', 'volumes': '体积', 'pyramid': '棱锥',
 'electrostatic': '静电', 'imagine': '想象', 'together': '共同', 'applying': '应用',
 'certain': '某一', 'known': '已知', 'end': '末端', 'approximately': '约',
 'again': '再次', 'width': '宽度', 'areas': '面积', 'rotational': '旋转',
 'endpoint': '端点', 'determined': '确定', 'resulting': '所得', 'multiple': '多重',
 'substituting': '代入', 'differentiation': '求导', 'original': '原来',
 'constants': '常数', 'later': '随后', 'learned': '已学', 'types': '类型',
 'midpoint': '中点', 'rainfall': '降雨', 'flows': '流动', 'rotate': '旋转',
 'planimeter': '求积仪', 'identify': '确定', 'ways': '方法', 'planar': '平面',
 'determining': '确定', 'ranges': '值域', 'start': '开始', 'represented': '表示',
 'become': '成为', 'enough': '足够', 'provided': '若', 'logic': '逻辑',
 'earlier': '先前', 'consequence': '推论', 'directly': '直接', 'divided': '除以',
 'boundaries': '边界', 'physics': '物理', 'harmonic': '调和', 'extend': '推广',
 'differentiate': '求导', 'evaluated': '计算', 'why': '为何', 'and': '与',
 'over': '在……上', 'respect': '关于', 'them': '它们', 'out': '外', 'base': '底',
 'says': '指出', 'fact': '事实', 'places': '位小数', 'like': '如', 'cannot': '不能',
 'dot': '点', 'setting': '令', 'arc': '弧', 'holes': '孔',
 'extremum': '极值', 'partials': '偏导数', 'parametric': '参数', 'month': '月',
 'tree': '树', 'branch': '分支', 'expressed': '表示', 'balls': '球',
 'discussed': '讨论', 'computation': '计算', 'symmetry': '对称性',
 'exactly': '恰好', 'rotation': '旋转', 'shrink': '收缩', 'vary': '变化',
 'appears': '出现', 'leads': '导出', 'state': '陈述', 'dimension': '维',
 'itself': '自身', 'arbitrarily': '任意地', 'largest': '最大',
 'interpretation': '解释', 'goes': '趋于', 'choice': '选择', 'application': '应用',
 'where': '其中', 'letting': '令', 'resistance': '电阻', 'dividing': '除以',
 'advertising': '广告', 'bound': '界', 'back': '返回', 'showing': '表明',
 'simpler': '更简单', 'antiderivative': '原函数', 'radii': '半径', 'river': '河流',
 'stream': '水流', 'obtained': '得到', 'able': '能够', 'sections': '节',
 'thousands': '数千', 'denominator': '分母', 'lying': '位于', 'laws': '定律',
 'prove': '证明', 'conclude': '得出', 'meaning': '含义', 'differentiating': '求导',
 'holding': '保持', 'laplace': '拉普拉斯', 'hot': '热', 'said': '所述',
 'working': '工作', 'larger': '较大', 'connecting': '连接', 'parts': '部分',
 'stated': '陈述', 'squares': '平方',
}
KEEP = set('sin cos tan cot sec csc ln log lim sup inf max min exp arcsin arccos arctan sinh cosh tanh div curl grad det dim mod Re Im Laplace Faraday Gauss Green Stokes Lagrange Riemann Jacobian'.lower().split())
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')

def patch(zh):
    tokens=[]
    def stash(m):
        tokens.append(m.group(0)); return f'\x01{len(tokens)-1}\x02'
    s = re.sub(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>)', stash, zh)
    for pat, rep in PHRASE:
        s = re.sub(pat, rep, s, flags=re.I)
    def repl(m):
        w=m.group(0)
        if w.lower() in KEEP: return w
        ctx=s[max(0,m.start()-8):m.end()+8]
        if re.search(r'[\u4e00-\u9fff]', ctx):
            return WORDS[w.lower()]
        return w
    s = WORD_RE.sub(repl, s)
    s = re.sub(r'(?<![A-Za-z])(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)\s+(?=[\u4e00-\u9fff])', '', s, flags=re.I)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)(?=\s|[\u4e00-\u9fff])', '', s, flags=re.I)
    s = s.replace('&nbsp;', ' ')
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
        print(f'{slug}: {e0} -> {z1}')
    print('TOTAL',tot0,'->',tot1)

if __name__=='__main__': main()
