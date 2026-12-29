# -*- coding: utf-8 -*-
"""D36-153: second cleanup pass over Chinese translations (outside tags/math)."""
import re, json, os, sys
sys.path.insert(0, 'tools/translations')
import d36_153_engine as eng

BOOK = 'calculus-volume-3'
PDIR = 'data/books/' + BOOK + '/pages'
TDIR = 'data/translations/' + BOOK

# (regex, replacement) applied to raw translated HTML with tags/math stashed
RULES = [
 # English function words adjacent to Chinese
 (r'(?<![A-Za-z])(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)\s+(?=[\u4e00-\u9fff])', ''),
 (r'(?<=[\u4e00-\u9fff])\s+(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|that|which|this|its|their|our|we|it|than|then)(?=\s|[\u4e00-\u9fff])', ''),
 # structural labels & entities
 (r'(?<![\w])Figure\s+(\d+\.\d+)', r'图 \1'),
 (r'(?<![\w])Table\s+(\d+\.\d+)', r'表 \1'),
 (r'&nbsp;', ' '),
 (r'Let’s', '令我们'), (r"Let's", '令我们'),
 (r'\bGreen’s\b', '格林'), (r"\bGreen's\b", '格林'),
 (r'\bStokes’\b', '斯托克斯'), (r"\bStokes's\b", '斯托克斯'),
 (r'\bFubini’s\b', '富比尼'), (r"\bFubini's\b", '富比尼'),
 (r'\bLagrange’s\b', '拉格朗日'),
 # phrase-order repairs for common Chinese patterns
 (r'定义的二元函数', '二元函数的定义'),
 (r'定义的 (\S+?) 为', r'\1 的定义为'),
 (r'确定的定义域(\S+)', r'\1的定义域'),
 (r'值域的 (\S+)', r'\1的值域'),
 (r'定义域的 (\S+)', r'\1的定义域'),
 (r'的的函数', '的函数'), (r'的的定义域', '的定义域'), (r'的的值域', '的值域'),
 (r'是称为', '称为'), (r'是给出为', '给出为'), (r'是定义为', '定义为'),
 (r'是位于', '位于'), (r'是这样的', '满足'),
 (r'称为 定义域 的函数', '称为函数的定义域'),
 (r'由组成', '由……组成'),
 (r'取代入 ', '取代'),
 (r'到解释', '解释'), (r'到联系', '联系'), (r'到作图', '作图'), (r'到求', '求'),
 (r'从……开始与', '从'), (r'在……上的', '上的'), (r'关于……的', '……的'),
 (r'其 ，', '，'), (r'其(?=[，。；：])', ''),
 # numeric / symbolic separators near Chinese
 (r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。'),
 (r'(?<=[\u4e00-\u9fff]),(?=\s|$)', '，'),
 (r'([\u4e00-\u9fff])\.\s*(?=[\u4e00-\u9fff])', r'\1。'),
 (r'([\u4e00-\u9fff]),\s*(?=[\u4e00-\u9fff])', r'\1，'),
 (r'\s+([，。；：、])', r'\1'),
 (r'([，。；：、])\s+', r'\1'),
 (r'([一-鿿])\s+([一-鿿])', r'\1\2'),
 (r' {2,}', ' '),
]

# Additional single-word translations (only applied inside Chinese-dominant lines)
WORDS = {
 'and': '与', 'over': '在', 'plane': '平面', 'figure': '图', 'axis': '轴', 'space': '空间',
 'integration': '积分', 'respect': '关于', 'them': '它们', 'out': '外', 'base': '底',
 'says': '指出', 'preceding': '前面的', 'fact': '事实', 'places': '位小数', 'like': '如',
 'calculation': '计算', 'described': '描述', 'cannot': '不能', 'dot': '点', 'setting': '令',
 'occurs': '出现', 'arc': '弧', 'holes': '洞', 'expression': '表达式', 'why': '为什么',
 'works': '成立', 'tracer': '描迹点', 'analogous': '类似', 'indicated': '所示',
 'differentiability': '可微性', 'extremum': '极值', 'rotational': '旋转', 'later': '以后',
 'partials': '偏导数', 'parametric': '参数', 'planimeter': '求积仪', 'ways': '方法',
 'ranges': '值域', 'say': '设', 'earlier': '先前', 'consequence': '推论', 'sinh': '双曲正弦',
 'month': '月', 'instead': '而是', 'fixed': '固定', 'place': '位置', 'information': '信息',
 'tree': '树', 'branch': '分支', 'expressed': '表示', 'balls': '球', 'discussed': '讨论',
 'computation': '计算', 'symmetry': '对称性', 'exactly': '恰好', 'rotation': '旋转',
 'shrink': '收缩', 'vary': '变化', 'faraday': '法拉第', 'appears': '出现', 'leads': '导出',
 'state': '陈述', 'dimension': '维', 'itself': '自身', 'arbitrarily': '任意',
 'largest': '最大', 'interpretation': '解释', 'goes': '趋于', 'choice': '选择',
 'application': '应用', 'where': '其中', 'letting': '令', 'resistance': '电阻',
 'dividing': '除以', 'advertising': '广告', 'bound': '界', 'back': '返回',
 'showing': '表明', 'simpler': '更简单', 'antiderivative': '原函数', 'radii': '半径',
 'river': '河流', 'stream': '水流', 'obtained': '得到', 'able': '能够', 'sections': '节',
 'thousands': '数千', 'denominator': '分母', 'lying': '位于', 'laws': '定律',
 'prove': '证明', 'conclude': '得出', 'meaning': '含义', 'differentiating': '求导',
 'holding': '保持', 'laplace': '拉普拉斯', 'hot': '热', 'said': '所述', 'working': '工作',
 'larger': '较大', 'connecting': '连接', 'parts': '部分', 'stated': '陈述', 'squares': '平方',
 'direction': '方向', 'finding': '求', 'calculating': '计算', 'suppose': '假设',
 'type': '型', 'object': '物体', 'number': '数', 'corresponding': '相应', 'circular': '圆形',
 'answer': '答案', 'particle': '质点', 'system': '系', 'whether': '是否', 'piece': '片',
 'becomes': '成为', 'apply': '应用', 'simple': '简单', 'respectively': '分别', 'per': '每',
 'directional': '方向', 'integrate': '积分', 'terms': '项', 'height': '高度', 'pieces': '块',
 'before': '之前', 'parameterized': '参数化', 'gravitational': '引力', 'real': '实',
 'shape': '形状', 'located': '位于', 'choose': '选取', 'source': '源', 'way': '方式',
 'evaluating': '计算', 'image': '像', 'important': '重要', 'flowing': '流动',
 'integrating': '积分', 'free': '自由', 'idea': '思想', 'portion': '部分', 'sample': '取样',
 'words': '词', 'hand': '手', 'solving': '求解', 'consists': '组成', 'much': '许多',
 'units': '单位', 'balloon': '气球', 'linear': '线性', 'seen': '已知', 'applications': '应用',
 'higher': '高阶', 'model': '模型', 'water': '水', 'several': '若干', 'corresponds': '对应',
 'base': '底', 'moves': '运动', 'close': '接近', 'ball': '球', 'changing': '变化',
 'improper': '反常', 'profit': '利润', 'useful': '有用', 'except': '除外', 'without': '无',
 'hemisphere': '半球', 'know': '知道', 'moving': '运动', 'preceding': '前面', 'depends': '依赖',
 'convert': '转换', 'explain': '解释', 'concept': '概念', 'well': '良好', 'calculation': '计算',
 'situated': '位于', 'recognize': '识别', 'described': '描述', 'associated': '相关',
 'sheet': '薄片', 'amount': '量', 'easier': '较易', 'instead': '取而代之', 'setting': '设',
 'entire': '整个', 'within': '内', 'occurs': '发生', 'allows': '允许', 'difficult': '困难',
 'traversed': '沿……行进', 'examine': '考察', 'taking': '取', 'expression': '表达式',
 'calculated': '计算', 'study': '研究', 'air': '空气', 'extended': '推广', 'endpoints': '端点',
 'approximated': '近似', 'probability': '概率', 'wheel': '轮', 'containing': '包含',
 'term': '项', 'increases': '增加', 'measures': '度量', 'think': '认为', 'diagram': '图',
 'strategy': '策略', 'subrectangles': '子矩形', 'net': '净', 'approximating': '近似',
 'algebra': '代数', 'relates': '联系', 'starting': '开始', 'ordered': '有序', 'involves': '涉及',
 'yields': '得出', 'arbitrary': '任意', 'contained': '包含', 'toward': '朝向', 'corners': '角点',
 'works': '成立', 'once': '一旦', 'volumes': '体积', 'pyramid': '棱锥', 'electrostatic': '静电',
 'imagine': '想象', 'together': '共同', 'applying': '应用', 'certain': '某一', 'known': '已知',
 'end': '末端', 'approximately': '约', 'again': '再次', 'width': '宽度', 'areas': '面积',
 'rotational': '旋转', 'endpoint': '端点', 'determined': '确定', 'resulting': '所得',
 'multiple': '多重', 'substituting': '代入', 'differentiation': '求导', 'original': '原来',
 'constants': '常数', 'later': '随后', 'learned': '已学', 'types': '类型', 'midpoint': '中点',
 'rainfall': '降雨', 'flows': '流动', 'rotate': '旋转', 'planimeter': '求积仪',
 'identify': '确定', 'ways': '方式', 'planar': '平面', 'determining': '确定', 'ranges': '值域',
 'start': '开始', 'represented': '表示', 'become': '成为', 'enough': '足够', 'provided': '若',
 'logic': '逻辑', 'earlier': '早先', 'consequence': '结果', 'directly': '直接', 'divided': '除以',
 'boundaries': '边界', 'physics': '物理', 'harmonic': '调和', 'extend': '推广', 'differentiate': '求导',
 'evaluated': '计算', 'why': '为何',
}
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')
KEEP = set('sin cos tan cot sec csc ln log lim sup inf max min exp arcsin arccos arctan sinh cosh tanh div curl grad det dim mod Re Im limsup liminf'.split())

def patch(zh):
    tokens = []
    def stash(m):
        tokens.append(m.group(0))
        return f'\x01{len(tokens)-1}\x02'
    s = re.sub(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>)', stash, zh)
    for pat, rep in RULES:
        s = re.sub(pat, rep, s, flags=re.I)
    # translate residual common words only when surrounded by Chinese or punctuation
    def repl(m):
        w = m.group(0)
        if w.lower() in KEEP: return w
        if re.search(r'[\u4e00-\u9fff]', s[max(0,m.start()-6):m.end()+6]):
            return WORDS[w.lower()]
        return w
    s = WORD_RE.sub(repl, s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: tokens[int(m.group(1))], s)
    return s

def main():
    tot0=tot1=0
    for f in sorted(os.listdir(PDIR)):
        if not f.endswith('.json'): continue
        slug = f[:-5]
        if not re.match(r'^[456]-', slug): continue
        pp = os.path.join(PDIR, f)
        tp = os.path.join(TDIR, f)
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        e0 = sum(len(re.findall(r'[A-Za-z]{3,}', eng.clean_text(b['en']))) for b in page['blocks'])
        z0 = sum(len(re.findall(r'[A-Za-z]{3,}', eng.clean_text(b['zh']))) for b in page['blocks'])
        for b in page['blocks']:
            zh = patch(tr['blocks'][b['id']])
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = eng.clean_text(zh)
        z1 = sum(len(re.findall(r'[A-Za-z]{3,}', b['text_zh'])) for b in page['blocks'])
        tot0+=e0; tot1+=z1
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(f'{slug}: {e0} -> {z1}')
    print('TOTAL', tot0, '->', tot1)

if __name__ == '__main__':
    main()
