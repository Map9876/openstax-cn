# -*- coding: utf-8 -*-
"""D36-137: cálculo-volumen-1 batch localization & MathML repair."""
import json, os, re

BOOK = 'cálculo-volumen-1'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)

SLUGS = """prefacio 1-introduccion 1-1-repaso-de-las-funciones 1-2-clases-basicas-de-funciones
1-3-funciones-trigonometricas 1-4-funciones-inversas 1-5-funciones-exponenciales-y-logaritmicas
1-revision-del-capitulo 1-terminos-clave 1-ecuaciones-clave 1-conceptos-clave 1-ejercicios-de-repaso
2-introduccion 2-1-un-repaso-previo-del-calculo 2-2-el-limite-de-una-funcion 2-3-las-leyes-de-los-limites
2-4-continuidad 2-5-la-definicion-precisa-de-un-limite 2-revision-del-capitulo 2-terminos-clave
2-ecuaciones-clave 2-conceptos-clave 2-ejercicios-de-repaso 3-introduccion 3-1-definir-la-derivada
3-2-la-derivada-como-funcion 3-3-reglas-de-diferenciacion 3-4-las-derivadas-como-tasas-de-cambio
3-5-derivadas-de-funciones-trigonometricas 3-6-la-regla-de-la-cadena 3-7-derivadas-de-funciones-inversas
3-8-diferenciacion-implicita 3-9-derivadas-de-funciones-exponenciales-y-logaritmicas
3-revision-del-capitulo 3-terminos-clave 3-ecuaciones-clave""".split()

CLEAN = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h.replace('\xa0', ' '))).strip()

# MathML <mi> variables that were machine-translated into Chinese words
MI_RESTORE = {'和': 'y', '秒': 's', '或': 'o'}

# MathML <mtext> annotation / operator localization
MTEXT = {
    'si': '若', 'y': '和', 'o': '或', 's': '秒', 'rad': '弧度', 'rad,': '弧度,',
    'para': '对于', 'Para': '对于', 'donde': '其中', 'dado que': '由于',
    'para todo': '对所有', 'reescriba': '重写', 'racional': '有理数', 'irracional': '无理数',
    'es irracional': '是无理数', 'es racional': '是有理数',
    'si y solo si': '当且仅当', 'No existe (DNE).': '不存在（DNE）。',
    'propiedad del valor absoluto': '绝对值的性质',
    'Aplique la ley de la suma.': '应用和法则。',
    'Aplique la ley del múltiplo constante.': '应用常数倍法则。',
    'Aplique la ley del cociente, asegurándose de que': '应用商法则，并确保',
    'Aplique la ley de la potencia.': '应用幂法则。',
    'Aplique los resultados del límite básico y simplifique.': '应用基本极限结果并化简。',
    'Aplique la ley de la suma y la ley del múltiplo constante.': '应用和法则与常数倍法则。',
    'Aplique las leyes básicas de los límites y simplifique.': '应用极限的基本法则并化简。',
    'aplique la identidad del coseno a través de la suma de dos ángulos': '应用两角和的余弦恒等式',
    'evalúe cos(0) y sen(0) y simplifique': '计算 cos(0) 与 sen(0) 并化简',
    'aquí es donde usamos la suposición de que': '此处使用如下假设：',
    'aquí es donde usamos nuestra elección de': '此处使用我们选取的',
    'por lo que los ingresos': '因此收入',
    'ft/s': 'ft/s', 'm/s': 'm/s',
    'La función': '函数',
    'intersección en x': 'x 轴截距', 'intersección y': 'y 轴截距',
    'intersección x': 'x 轴截距', 'intersección en y': 'y 轴截距',
    'grandes.': '', ' siempre que': '，只要', 'siempre que': '只要',
}

# Curated glossary / heading fixes (Spanish source -> standard Chinese math term)
DT_TERM = {
    'base': '底数', 'ceros de una función': '函数的零点',
    'creciente en el intervalo I': '在区间 I 上递增',
    'que disminuye en el intervalo I': '在区间 I 上递减',
    'dominio': '定义域', 'dominio restringido': '受限定义域',
    'ecuación punto-pendiente': '点斜式方程',
    'forma pendiente-intersección': '斜截式',
    'función': '函数', 'función algebraica': '代数函数',
    'función biunívoca': '一一函数（双射函数）',
    'función definida a trozos': '分段函数',
    'función impar': '奇函数', 'función par': '偶函数',
    'función periódica': '周期函数',
    'función polinómica': '多项式函数',
    'función potencia': '幂函数', 'función raíz': '根式函数',
    'grado': '次数', 'pendiente': '斜率', 'rango': '值域',
    'simetría en torno al eje y': '关于 y 轴的对称性',
    'cálculo multivariable': '多元微积分',
    'continuidad en un intervalo': '区间上的连续性',
    'continuidad en un punto': '一点处的连续性',
    'continuidad por la derecha': '右连续',
    'continuidad por la izquierda': '左连续',
    'definición epsilon-delta del límite': '极限的 ε-δ 定义',
    'definición intuitiva del límite': '极限的直观定义',
    'discontinuidad removible': '可去间断点',
    'salto finito': '有限跳跃间断点',
    'salto infinito': '无限跳跃间断点',
    'teorema del valor intermedio': '介值定理',
    'secante': '割线', 'tangente': '切线',
    'cociente de diferencias': '差商',
    'derivada': '导数', 'diferenciación': '求导',
    'regla de la cadena': '链式法则',
    'diferenciación implícita': '隐函数求导',
    'derivación logarítmica': '对数求导法',
    'función inversa': '反函数',
    'intersección y': 'y 轴截距',
    'intersección x': 'x 轴截距',
    'asíntota vertical': '垂直渐近线',
    'asíntota horizontal': '水平渐近线',
}

# Spanish phrases still left in the machine translation -> Chinese
PHRASES = [
    (r'\bEn el Ejemplo\b', '在例'), (r'\ben el Ejemplo\b', '在例'),
    (r'\ben la Figura\b', '在图'), (r'\bEn la Figura\b', '在图'),
    (r'\ben la Tabla\b', '在表'), (r'\bEn la Tabla\b', '在表'),
    (r'\ben la Ecuación\b', '在公式'), (r'\bEn la Ecuación\b', '在公式'),
    (r'\bFigura (\d+\.\d+)\b', r'图\1'),
    (r'\bTabla (\d+\.\d+)\b', r'表\1'),
    (r'\bEjemplo (\d+\.\d+)\b', r'例\1'),
    (r'\bEcuación (\d+\.\d+)\b', r'公式\1'),
    (r'\bsegregado\b', '分段'),
    (r'\bintervalo\b', '区间'),
    (r'\blímite\b', '极限'),
    (r'\blímites\b', '极限'),
    (r'\bderivada\b', '导数'),
    (r'\bderivadas\b', '导数'),
    (r'\bfunción\b', '函数'),
    (r'\bfunciones\b', '函数'),
    (r'\bpendiente\b', '斜率'),
    (r'\bdominio\b', '定义域'),
    (r'\brango\b', '值域'),
    (r'\bcontinuidad\b', '连续性'),
    (r'\bcontinuo\b', '连续'),
    (r'\bdiscontinuidad\b', '间断点'),
    (r'\basíntota\b', '渐近线'),
    (r'\btangente\b', '切线'),
    (r'\bsecante\b', '割线'),
    (r'\bcociente\b', '商'),
    (r'\bNumerador\b', '分子'), (r'\bdenominador\b', '分母'),
    (r'\bpara todo\b', '对所有'), (r'\bpara todos\b', '对所有'),
    (r'\bdado que\b', '由于'), (r'\bsiempre que\b', '只要'),
    (r'\bpor lo que\b', '因此'), (r'\bpor ejemplo\b', '例如'),
    (r'\bse dice que\b', '称为'), (r'\bsean\b', '设'),
    (r'\bsea\b', '设'), (r'\btenemos\b', '我们有'),
    (r'\bdebe\b', '必须'), (r'\bentonces\b', '则'),
    (r'\bpor la derecha\b', '从右侧'), (r'\bpor la izquierda\b', '从左侧'),
    (r'\ben torno a\b', '关于'), (r'\brespecto a\b', '关于'),
    (r'\bentre\b', '介于'), (r'\bcon\b', '与'),
    (r'\bde\b', '的'), (r'\bla\b', ''), (r'\bel\b', ''),
    (r'\blos\b', ''), (r'\blas\b', ''), (r'\buna\b', '一个'), (r'\bun\b', '一个'),
    (r'\bque\b', '的'), (r'\ben\b', '在'), (r'\bpara\b', '对于'),
    (r'\bes\b', '是'), (r'\bson\b', '是'), (r'\bsi\b', '若'),
    (r'\bse\b', ''), (r'\bcomo\b', '如同'), (r'\bmás\b', '加'),
    (r'\bmenos\b', '减'), (r'\ba lo largo de\b', '沿着'),
    (r'\bpor unidad de\b', '每单位'),
]
# Compile after longer phrases first
PHRASES = [(re.compile(p, re.I), r) for p, r in PHRASES]

# Fixed titles for 36 quota pages
TITLES = {
 'prefacio': '前言', '1-introduccion': '第 1 章 引言',
 '1-1-repaso-de-las-funciones': '1.1 函数复习',
 '1-2-clases-basicas-de-funciones': '1.2 基本函数类',
 '1-3-funciones-trigonometricas': '1.3 三角函数',
 '1-4-funciones-inversas': '1.4 反函数',
 '1-5-funciones-exponenciales-y-logaritmicas': '1.5 指数函数与对数函数',
 '1-revision-del-capitulo': '本章复习',
 '1-terminos-clave': '关键术语', '1-ecuaciones-clave': '关键方程',
 '1-conceptos-clave': '关键概念', '1-ejercicios-de-repaso': '复习题',
 '2-introduccion': '第 2 章 引言',
 '2-1-un-repaso-previo-del-calculo': '2.1 微积分预备知识',
 '2-2-el-limite-de-una-funcion': '2.2 函数的极限',
 '2-3-las-leyes-de-los-limites': '2.3 极限法则',
 '2-4-continuidad': '2.4 连续性',
 '2-5-la-definicion-precisa-de-un-limite': '2.5 极限的精确定义',
 '2-revision-del-capitulo': '本章复习',
 '2-terminos-clave': '关键术语', '2-ecuaciones-clave': '关键方程',
 '2-conceptos-clave': '关键概念', '2-ejercicios-de-repaso': '复习题',
 '3-introduccion': '第 3 章 引言',
 '3-1-definir-la-derivada': '3.1 导数的定义',
 '3-2-la-derivada-como-funcion': '3.2 作为函数的导数',
 '3-3-reglas-de-diferenciacion': '3.3 求导法则',
 '3-4-las-derivadas-como-tasas-de-cambio': '3.4 导数作为变化率',
 '3-5-derivadas-de-funciones-trigonometricas': '3.5 三角函数的导数',
 '3-6-la-regla-de-la-cadena': '3.6 链式法则',
 '3-7-derivadas-de-funciones-inversas': '3.7 反函数的导数',
 '3-8-diferenciacion-implicita': '3.8 隐函数求导',
 '3-9-derivadas-de-funciones-exponenciales-y-logaritmicas': '3.9 指数函数与对数函数的导数',
 '3-revision-del-capitulo': '本章复习',
 '3-terminos-clave': '关键术语', '3-ecuaciones-clave': '关键方程',
}

def fix_math(h, en):
    """Restore corrupted MathML leaves and localize mtext annotations."""
    en_math = re.findall(r'<math[^>]*>[\s\S]*?</math>', en)
    zh_math = re.findall(r'<math[^>]*>[\s\S]*?</math>', h)
    if len(en_math) != len(zh_math):
        return h
    def fix_one(a, b):
        return a
        emi = re.findall(r'<mi[^>]*>(.*?)</mi>', a, re.S)
        zmi = re.findall(r'<mi[^>]*>(.*?)</mi>', b, re.S)
        if len(emi) == len(zmi):
            it = iter(emi)
            b = re.sub(r'(<mi[^>]*>)(.*?)(</mi>)',
                       lambda m: m.group(1) + (next(it, m.group(2)) if m.group(2) in MI_RESTORE else m.group(2)) + m.group(3),
                       b, flags=re.S)
        emt = re.findall(r'<mtext[^>]*>(.*?)</mtext>', a, re.S)
        zmt = re.findall(r'<mtext[^>]*>(.*?)</mtext>', b, re.S)
        if len(emt) == len(zmt):
            it2 = iter(emt)
            def mtext_repl(m):
                src = next(it2, m.group(2))
                cur = m.group(2)
                if src in MTEXT: return m.group(1) + MTEXT[src] + m.group(3)
                if cur != src: return m.group(1) + src + m.group(3)
                return m.group(0)
            b = re.sub(r'(<mtext[^>]*>)(.*?)(</mtext>)', mtext_repl, b, flags=re.S)
        return a
    mi_i = iter(zh_math)
    return re.sub(r'<math[^>]*>[\s\S]*?</math>', lambda m: fix_one(next(mi_i, m.group(0)), m.group(0)), h)
