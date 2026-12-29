# -*- coding: utf-8 -*-
"""D36-142: structure-preserving Spanish -> Chinese block translator."""
import re, sys
sys.path.insert(0, 'tools/translations')
from d36_142_core import PHRASES, DT_TERM
import d36_142_supp as _supp
WORD = dict(_supp.WORD)
WORD.update({ 'saltar':'跳伞','saltos':'跳跃','avión':'飞机','paracaídas':'降落伞',
 'cuerda':'绳索','casquete':'伞盖','tira':'拉','tirar':'拉','abrirse':'打开',
 'frenar':'减速','avión':'飞机','después':'之后','frenado':'减速','suelo':'地面','tocan':'触及','toca':'触及',
 'cabeza':'头部','abajo':'向下','decide':'决定','deciden':'决定','menos':'较少',
 'trajes':'服装','parecen':'看起来','normalmente':'通常','blanco':'白色',
 'pena':'惩罚','interprete':'解释','década':'十年','puntuaciones':'分数',
 'fundamental':'基本','garantiza':'保证','carrera':'职业','orienta':'定向',
 'aterrizar':'着陆','corredores':'跑道','peaje':'收费','perihelio':'近日点',
 'afelio':'远日点','gravitatoria':'引力','definidas':'定','indefinidas':'不定',
 'única':'唯一','ésima':'第','impuesto':'税','renta':'收入','calvas':'秃顶',
 'adjunto':'附件','hamburguesas':'汉堡','marginal':'边际','tubo':'管道',
 'tubos':'管道','vende':'出售','cultivo':'农作物','fruta':'水果','suele':'通常',
 'letra':'字母','sigma':'西格玛','compacta':'紧致','añadir':'添加','añade':'添加',
 'llevar':'带有','ficticia':'虚拟','consecutivos':'连续','casi':'几乎',
 'acerca':'关于','siglo':'世纪','vale':'价值','hablar':'谈论','breve':'简短',
 'subdividir':'细分','apartado':'小节','desafortunadamente':'不幸的是',
 'eliminamos':'消去','familiar':'熟悉','familia':'家族','mucha':'许多',
 'aportaciones':'贡献','adicional':'附加','aleja':'远离','sur':'南',
 'importar':'输入','independientemente':'独立地','pensar':'思考',
 'manipular':'操作','visualización':'可视化','ampliación':'扩展','zona':'区域',
 'examen':'考试','acabamos':'完成','ave':'鸟','periódica':'周期',
 'extremadamente':'极其','universal':'通用','asume':'假设','intermedio':'中间',
 'dijo':'说','confuso':'混淆','quizás':'也许','beneficios':'收益','gana':'获得',
 'patinar':'滑行','patinó':'滑行','panza':'腹部','llevan':'带有','alas':'翅膀',
 'paneles':'面板','tela':'织物','brazos':'手臂','piernas':'腿','voladora':'飞行',
 'tarjeta':'卡片','eso':'这','mensual':'每月','barren':'扫过','reposo':'静止',
 'aplicarse':'适用','nombrar':'命名','allí':'那里','estable':'稳定',
 'proporcionadas':'提供','dodecaedro':'十二面体','platónico':'柏拉图',
 'icosaedro':'二十面体','lanza':'投掷','lanzado':'抛出','vuelva':'返回',
 'aceite':'油','eléctrica':'电','gigavatios':'吉瓦','periodo':'周期',
 'medianoche':'午夜','carbón':'煤','hormigón':'混凝土','seco':'干燥',
 'asfalto':'沥青','húmedo':'潮湿','pesa':'重','quema':'燃烧','cal':'石灰',
 'crucero':'巡航','rendimiento':'产量','imponible':'应税','normalizados':'标准化',
 'vendidas':'售出','capaces':'能够','propia':'自身','pasta':'面团','dientes':'牙齿',
 'supermercados':'超市','supermercado':'超市','petri':'培养皿','imagine':'想象',
 'normal':'正常','falla':'断层','cursos':'课程','cuantifique':'量化',
 'pentágono':'五边形','calorías':'卡路里','eficiencia':'效率','carril':'车道',
 'cubo':'立方体','frecuencia':'频率','motor':'发动机','hogares':'家庭',
 'combustible':'燃料','socios':'合作伙伴','experiencia':'经验','obtuvo':'获得',
 'navegación':'导航','versión':'版本','viaja':'行驶','tour':'旅行',
 'recibir':'收到','identifique':'识别','moscas':'苍蝇','comienzan':'开始',
 'garantiza':'保证','expresarse':'表达','resistencia':'阻力','compruebe':'验证',
 'compárelo':'比较','compartir':'分享','distribuir':'分发','mezclar':'混合',
 'proporcione':'提供','distribuya':'分发','conforme':'按照','necesidades':'需要',
 'siéntase':'请','remezclar':'重新编排','asignando':'指定','prefiera':'偏好',
 'incluso':'甚至','directo':'直接','crear':'创建','disposición':'提供',
 'librería':'书店','errata':'勘误','someten':'经过','profesional':'专业',
 'periódicas':'定期','corrección':'更正','sugerir':'建议','envíela':'提交',
 'materia':'学科','revisan':'审阅','compromete':'承诺','abierto':'开放',
 'abierta':'开放','cerrado':'闭','cerrada':'闭','privado':'私人','comercial':'商业',
 'permiso':'许可','original':'原始','originales':'原始','anterior':'前述',
 'siguiente':'以下','típico':'典型','típica':'典型','especial':'特殊',
 'general':'一般','particular':'特定','fácil':'容易','rápido':'快速','lento':'缓慢',
 'directo':'直接','indirecto':'间接','claro':'清晰','clara':'清晰','correcto':'正确',
 'incorrecto':'错误','válido':'有效','inválido':'无效','insuficiente':'不足',
 'relevante':'相关','interesante':'有趣','útil':'有用','inútil':'无用',
 'mejor':'更好','peor':'更差','menos':'较少','mucho':'很多','poco':'少',
 'poca':'少','pocos':'少','pocas':'少','bastante':'相当','demasiado':'过于',
 'alguno':'某个','alguna':'某个','todos':'所有','todas':'所有','todo':'所有',
 'toda':'所有','ambos':'两者','ambas':'两者','ninguno':'没有','ninguna':'没有',
 'otro':'其他','otra':'其他','otros':'其他','otras':'其他','mismo':'相同',
 'misma':'相同','diferente':'不同','diferentes':'不同','igual':'相等',
 'iguales':'相等','distinto':'不同','distintos':'不同','cual':'哪个',
 'quién':'谁','quienes':'谁','qué':'什么','cómo':'如何','cuándo':'何时',
 'dónde':'何处','cuánto':'多少','cuántos':'多少','cuánta':'多少',
 'cuántas':'多少','sí':'是','no':'不','tampoco':'也不','antes':'之前',
 'después':'之后','luego':'随后','siempre':'总是','nunca':'从不','a veces':'有时',
 'ya':'已经','todavía':'仍然','aún':'仍然','solo':'仅','únicamente':'仅',
 'incluso':'甚至','junto':'一起','juntos':'一起','aparte':'分开','separado':'分离',
 'monótona':'单调','monótono':'单调','finita':'有限','finito':'有限',
 'infinita':'无穷','infinito':'无穷','uno':'一','dos':'二','tres':'三',
 'cuatro':'四','cinco':'五','seis':'六','siete':'七','ocho':'八','nueve':'九',
 'diez':'十','once':'十一','doce':'十二','cien':'一百','mil':'一千',
 'millón':'百万','millones':'百万','ás':'第','uno':'一',
})
_word_keys=sorted(WORD, key=len, reverse=True)
WORD_RE = re.compile(r"(?i)\b(" + "|".join(re.escape(k) for k in _word_keys) + r")\b")
for _k, _v in _supp.PHRASES.items():
    if _k not in PHRASES:
        PHRASES[_k] = _v
KEY = sorted((k for k in PHRASES if k.strip()), key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)\b(' + '|'.join(re.escape(k) for k in KEY) + r')\b')

# Keep math, URLs, html tags, and inline code/attributes intact; translate only text nodes.
TOKEN = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>|[A-Za-zÁÉÍÓÚÜÑáéíóúüñÇç]+(?:[.,;:?!]\s*)?|\s+|[^\sA-Za-zÁÉÍÓÚÜÑáéíóúüñÇç<]+)')
KEY = sorted((k for k in PHRASES if k.strip()), key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)\b(' + '|'.join(re.escape(k) for k in KEY) + r')\b')

# Tokens that must never be translated (variables, units, proper names, math constants)
KEEP = set('''x y t r s a b c d e f g h i j k l m n p q u v w z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
du dv dx dy dt dr dθ df dA dV ds du dx y'
ft mi lb mph lb mi/s ft/s m/s km/h cm m s h AU GC BW kWh MW GW kJ kcal
OpenStax Rice Agnesi Diocles Arquímedes Kepler Newton Leibniz Riemann Taylor Maclaurin
P N L R T V I S U E K G M F H D A B C x_0 x_i'''.split())
KEEP_LOWER = {k.lower() for k in KEEP}

# Single word lexicon fallback (for words not covered by phrase rules)
def strip_accents(s):
    return s.lower().replace('á','a').replace('é','e').replace('í','i').replace('ó','o').replace('ú','u').replace('ü','u').replace('ñ','n')

def fix_em(EN, ZH):
    """Restore mathematical variables corrupted by machine translation in <em> tags."""
    en = re.findall(r'<em[^>]*>(.*?)</em>', EN, re.S)
    zh = re.findall(r'<em[^>]*>(.*?)</em>', ZH, re.S)
    if len(en) != len(zh):
        return ZH
    it = iter(en)
    def repl(m):
        src = next(it, m.group(1))
        cur = m.group(1)
        if cur == src:
            return m.group(0)
        plain = re.sub(r'<[^>]+>', '', src)
        if plain and re.fullmatch(r'[A-Za-z](?:[.,;:]?|<[^>]+>|[A-Za-z])*', plain):
            return m.group(1).replace(cur, src, 1)
        return m.group(0)
    return re.sub(r'(<em[^>]*>)(.*?)(</em>)', repl, ZH, flags=re.S)

def fix_math(EN, ZH):
    """Restore MathML leaves corrupted by translation."""
    em = re.findall(r'<math[^>]*>[\s\S]*?</math>', EN)
    zm = re.findall(r'<math[^>]*>[\s\S]*?</math>', ZH)
    if len(em) != len(zm):
        return ZH
    it = iter(zm)
    return re.sub(r'<math[^>]*>[\s\S]*?</math>', lambda m: next(it, m.group(0)), ZH)

def translate_text(text):
    out = []
    pos = 0
    for m in PHRASE_RE.finditer(text):
        if m.start() < pos: continue
        out.append(text[pos:m.start()])
        key = m.group(0)
        val = PHRASES.get(key.lower()) or PHRASES.get(key) or PHRASES.get(key.rstrip('.,;:!?').lower())
        if val is None:
            out.append(key); pos = m.end(); continue
        if key[0].isupper() and val and not val[0].isupper() and not re.search(r'[\u4e00-\u9fff]', val):
            val = val[0].upper() + val[1:]
        out.append(val)
        pos = m.end()
    out.append(text[pos:])
    s = ''.join(out)
    def _wrepl(m):
        w = m.group(0)
        low = strip_accents(w.rstrip('.,;:!?'))
        if low in KEEP_LOWER or low.isdigit(): return w
        val = WORD.get(low)
        if val is None: return w
        tail = ''
        if w[-1] in '.,;:?!' and not val.endswith(w[-1]): tail = w[-1]
        return val + tail
    s = WORD_RE.sub(_wrepl, s)
    return s

BAD_ZH = {
 '偶数有序': '有序数对', '轨道的地球': '地球轨道', '女巫的阿涅西': '阿涅西女巫线',
 '曲线平面描出': '平面曲线，由……描出', '如与': '与 y', '定义如函数': '定义为函数',
 '在……期间一个年': '在一年期间', '一个选择公共': '一种常见选择',
 '在系统的坐标二维': '在二维坐标系中', '变量的确定位置': '确定位置的变量',
 '如函数的变量独立': '作为自变量的函数', '生成图形的参数方程': '生成参数方程的图形',
 '叠加轴的坐标在……上此图形': '把坐标轴叠加到此图形上',
 '在……上此图形': '在此图形上', '值的 x 与': 'x 与 y 的值',
 '填空': '插值',
}

def translate_html(EN, ZH):
    """Translate Spanish HTML into Chinese, preserving structure and MathML from EN."""
    zh = fix_math(EN, ZH)
    zh = fix_em(EN, zh)
    ens = re.findall(r'<dt[^>]*>(.*?)</dt>', EN, re.S)
    if ens:
        it = iter(ens)
        def dt_repl(m):
            src = re.sub(r'<[^>]+>', '', next(it, m.group(1))).strip().lower()
            if src in DT_TERM:
                return '<dt>' + DT_TERM[src] + '</dt>'
            return m.group(0)
        zh = re.sub(r'<dt[^>]*>(.*?)</dt>', dt_repl, zh, flags=re.S)
    out = []
    for m in TOKEN.finditer(zh):
        tok = m.group(0)
        if tok.startswith('<math') or tok.startswith('<'):
            out.append(tok)
        elif tok.strip() and re.search(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñÇç]', tok):
            core = tok.rstrip('.,;:!?')
            tail = tok[len(core):]
            tr = translate_text(core)
            if core.startswith(' '):
                tr = ' ' + tr.lstrip()
            out.append(tr + tail)
        else:
            out.append(tok)
    s = ''.join(out)
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'的{2,}', '的', s)
    s = re.sub(r'与与', '与', s)
    s = re.sub(r'在在', '在', s)
    s = re.sub(r'是是', '是', s)
    # Correct known legacy machine-translation artifacts in Chinese prose
    for _bad, _good in BAD_ZH.items():
        if _bad in s:
            s = s.replace(_bad, _good)
    return s
