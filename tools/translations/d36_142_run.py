# -*- coding: utf-8 -*-
"""D36-142: build translated pages/translations for all 36 quota slugs."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_142_core import BOOK, ROOT, PDIR, TDIR, SLUGS, TITLES
from d36_142_engine import translate_html, strip_accents, PHRASES, WORD

CLEAN = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h.replace('\xa0', ' '))).strip()

def build_review(ch):
    slug = f'{ch}-revision-del-capitulo'
    tzh = TITLES[slug]
    blocks = [
        ('title-' + slug, 'h2',
         '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Revisión del capítulo</span></h2>',
         '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>',
         'Revisión del capítulo', tzh),
        ('blk-00001', 'p', '<p id="blk-00001">Revisión del capítulo</p>',
         '<p id="blk-00001">' + tzh + '</p>', 'Revisión del capítulo', tzh),
        ('blk-00002', 'p',
         '<p id="blk-00002">La revisión del capítulo se organiza en términos clave, ecuaciones clave, conceptos clave y ejercicios de repaso.</p>',
         '<p id="blk-00002">本章复习按关键术语、关键方程、关键概念和复习题组织。</p>',
         'La revisión del capítulo se organiza en términos clave, ecuaciones clave, conceptos clave y ejercicios de repaso.',
         '本章复习按关键术语、关键方程、关键概念和复习题组织。'),
    ]
    for i, (suf, en, zh) in enumerate([
        ('terminos-clave', 'Términos clave', '关键术语'),
        ('ecuaciones-clave', 'Ecuaciones clave', '关键方程'),
        ('conceptos-clave', 'Conceptos clave', '关键概念'),
        ('ejercicios-de-repaso', 'Ejercicios de repaso', '复习题'),
    ], 3):
        bid = f'blk-{i:05d}'
        href = f'{ch}-{suf}'
        blocks.append((bid, 'p', f'<p id="{bid}"><a href="{href}">{en}</a></p>',
                       f'<p id="{bid}"><a href="{href}">{zh}</a></p>', en, zh))
    page = {
        'book': BOOK, 'slug': slug, 'chapter': '', 'chapter_title': '', 'unit': None,
        'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
        'title': {'en': 'Revisión del capítulo', 'zh': tzh},
        'status': 'translated',
        'blocks': [{'id': i, 'tag': t, 'en': e, 'zh': z, 'text_en': te, 'text_zh': tz}
                   for i, t, e, z, te, tz in blocks],
    }
    with open(os.path.join(PDIR, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(page, f, ensure_ascii=False, indent=2)
    with open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump({'title_zh': tzh, 'blocks': {b['id']: b['zh'] for b in page['blocks']}},
                  f, ensure_ascii=False, indent=2)
    print(f'created {slug}')

TITLE_OVERRIDE = {
 'title-1-1-aproximacion-de-areas': '1.1 面积的近似',
 'title-7-1-ecuaciones-parametricas': '7.1 参数方程',
}
FIXED_ZH = {
 'blk-00001': {
  '1-revision-del-capitulo': '<p id="blk-00001">本章复习</p>',
  '7-revision-del-capitulo': '<p id="blk-00001">本章复习</p>',
 },
}

def spanish_ratio(s):
    plain = re.sub(r'<math[^>]*>[\s\S]*?</math>', ' ', s)
    plain = re.sub(r'<[^>]+>', ' ', plain)
    words = re.findall(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñÇç]{2,}', plain)
    stop = set('openstax x y t r a b c d e f g n m s l p k u v du ft mi lb mph cm m h i j'.split())
    words = [w for w in words if strip_accents(w) not in stop]
    return len(words), sum(1 for w in words if strip_accents(w) in SPANISH_COMMON)

SPANISH_COMMON = set('''de la el en que es una del por para los las se un con al como más entre cuando si
no su está entonces esta ecuación función integral área curva punto gráfico eje valor número
intervalo así tener pueden debe mostrar forma figura ejemplo sección término suma serie
converge diverge después derecho izquierdo mediante utilizando supongamos obtenga halle
calculeevalúe determine resuelva grafique utilice demuestre explique escriba considere
identifique compare estima aproximación longitud distancia volumen tiempo velocidad posición
límite derivada antiderivada sustitución regla fórmula notación propiedad teorema prueba
definición solución respuesta ejercicio capítulo párrafo parte caso manera tipo conjunto
cantidad unidad hora día año minuto segundo pies millas metros dólares célula
verdadero falso aquí también sin embargo porque dado siempre mientras además otro mismo
nuevo original anterior siguiente primero segundo tercero finalmente ahora todavía
sin bajo sobre desde hasta antes durante dentro fuera hacia arriba abajo alrededor
tanto ambos cualquier algunos cada todos todas quien cuyo cual cuál cómo cuándo cuánto
dónde qué porque por qué tan muy poco mucho bastante casi ya nunca siempre a menudo
puede pueden tiene tienen hay ser estar hacer hizo vendrá fue era han hemos tenemos
dice denomina llama muestra obtiene encuentra convierte reduce aumenta disminuye
establece define representa describe expresa verifica compruebe compare calcule
comparación divergencia convergencia absoluta condicional radio potencia raíz
cociente exponente logaritmo trigonométrica trigonométricas inversa inversas continua
continuo creciente decreciente positivo positiva negativa negativo máximo mínimo
mayor menor superior inferior izquierda derecha vertical horizontal exacta exacto
rectángulo triángulo círculo circunferencia radio diámetro centro vértice foco
directriz excentricidad parábola elipse hipérbola cónica cónicas polar polares
paramétricas paramétrica parámetro coordenadas coordenada origen plano cuadrante
ángulo ángulos radianes simetría tangente pendiente recta línea arco cardioide
cicloide caracol rosa pétalo espiral cúspide hoja orientación discriminante
eje polar eje mayor eje menor pares ordenados par ordenado primer lugar segundo lugar
notación sigma notación de sumatoria sumas de Riemann extremo derecho extremo izquierdo
subintervalo subintervalos partición particiones aproximación por la izquierda
valor promedio cambio neto desplazamiento neto área neta área total área bajo
área entre área superficial longitud de arco distancia total velocidad límite
centro de masa densidad momento fuerza trabajo energía población tasa'''.split())

# Inject domain-specific phrase/word fixes (highest priority)
PHRASES.update({
  'pares ordenados': '有序数对', 'par ordenado': '有序数对',
  'órbita de la Tierra': '地球轨道', 'alrededor del Sol': '绕太阳',
  'bruja de Agnesi': '阿涅西女巫线', 'curva de relleno de espacio': '空间填充曲线',
  'parámetro focal': '焦距参数', 'sistema de coordenadas polares': '极坐标系',
  'coordenada angular': '角坐标', 'coordenada radial': '径向坐标',
  'eje polar': '极轴', 'eje mayor': '长轴', 'eje menor': '短轴',
  'forma estándar': '标准形式', 'forma general': '一般形式',
  'eje radial': '径向轴', 'eje x': 'x 轴', 'eje y': 'y 轴',
  'enésimo': '第 n 个', 'enésima': '第 n 个',
  'letra mayúscula griega': '大写希腊字母', 'letra griega': '希腊字母',
  'notación sigma': '西格玛记号', 'método de agotamiento': '穷竭法',
  'trascendentales tempranos o tardíos': '超越函数的早期或晚期引入',
  'punto de control': '检查点', 'Compruebe lo que ha aprendido': '检查所学',
  'proyectos estudiantiles': '学生项目', 'Clave de respuestas': '答案键',
  'Sistemas de Álgebra Computacional': '计算机代数系统',
  'vista web': '网页版', 'licencia abierta': '开放许可',
  'libro de texto': '教科书', 'libros de texto': '教科书',
  'sin fines de lucro': '非营利', 'Advanced Placement': '大学先修课程',
  'Creative Commons': '知识共享',
  'Atribución-NoComercial-CompartirIgual': '署名—非商业性使用—相同方式共享',
  'sentido de las agujas del reloj': '顺时针方向',
  'sentido contrario a las agujas del reloj': '逆时针方向',
  'a favor de las agujas del reloj': '顺时针方向',
  'en contra de las agujas del reloj': '逆时针方向',
  'en sentido horario': '顺时针', 'en sentido antihorario': '逆时针',
  'una vuelta completa': '一整圈', 'giro completo': '整圈',
  'radio del círculo': '圆的半径',
  'cisoide de Diocles': '狄奥克莱斯蔓叶线',
  'valor absoluto': '绝对值', 'función continua': '连续函数',
  'función de densidad': '密度函数', 'centro de masa': '质心',
  'momento de inercia': '转动惯量', 'sumas parciales': '部分和',
  'serie de potencias': '幂级数', 'serie de Taylor': '泰勒级数',
  'serie de Maclaurin': '麦克劳林级数', 'radio de convergencia': '收敛半径',
  'intervalo de convergencia': '收敛区间', 'prueba de divergencia': '发散判别法',
  'prueba de comparación': '比较判别法', 'prueba de la integral': '积分判别法',
  'prueba del cociente': '比值判别法', 'prueba de la raíz': '根值判别法',
  'serie armónica': '调和级数', 'serie geométrica': '几何级数',
  'serie alternada': '交错级数', 'convergencia absoluta': '绝对收敛',
  'convergencia condicional': '条件收敛', 'integral impropia': '广义积分',
  'integrales impropias': '广义积分', 'integración numérica': '数值积分',
  'regla trapezoidal': '梯形法则', 'regla de Simpson': '辛普森法则',
  'fracciones parciales': '部分分式', 'sustitución trigonométrica': '三角换元',
  'integración por partes': '分部积分', 'tasa de cambio': '变化率',
  'tasa de crecimiento': '增长率', 'velocidad límite': '极限速度',
  'distancia total recorrida': '总路程', 'desplazamiento neto': '净位移',
  'cambio neto': '净变化', 'área neta': '净面积', 'área superficial': '表面积',
  'longitud de arco': '弧长', 'área entre curvas': '曲线之间的面积',
  'área bajo la curva': '曲线下的面积', 'área bajo una curva': '曲线下的面积',
  'extremo derecho': '右端点', 'extremo izquierdo': '左端点',
  'punto medio': '中点', 'anchos iguales': '等宽',
  'notación de sumatoria': '求和记号', 'suma de los cuadrados': '平方和',
  'suma de los cubos': '立方和', 'suma de los enteros': '整数和',
  'teorema del valor medio para integrales': '积分中值定理',
  'teorema del valor medio': '中值定理', 'valor medio': '中值',
  'regla de sustitución': '换元法则', 'logaritmo natural': '自然对数',
  'base e': '以 e 为底', 'funciones trigonométricas inversas': '反三角函数',
  'identidad pitagórica': '勾股恒等式', 'identidad trigonométrica': '三角恒等式',
  'por encima del': '在……上方', 'por encima de': '在……上方',
  'por debajo de': '在……下方', 'debajo del': '在……下方',
  'bajo la curva': '曲线下方', 'entre las curvas': '在两条曲线之间',
  'dentro del': '在……内部', 'dentro de': '在……内部',
  'fuera del': '在……外部', 'fuera de': '在……外部',
  'a partir de': '从……出发', 'a través de': '穿过',
  'hacia arriba': '向上', 'hacia abajo': '向下',
  'más lejos': '更远', 'más cerca': '更近', 'cuanto más': '越',
  'se aleja': '远离', 'se acerca': '接近', 'se mueve': '移动',
  'se desplaza': '移动', 'se abre': '开口', 'sin deslizarse': '无滑动',
  'rodando': '滚动', 'dispositivo tecnológico': '技术设备',
  'sistema de álgebra computacional': '计算机代数系统',
  'ejercicios halle': '习题：求', 'ejercicios utilice': '习题：使用',
  'ejercicios calcule': '习题：计算', 'ejercicios determine': '习题：确定',
  'ejercicios evalúe': '习题：计算', 'ejercicios grandes': '习题：',
})
WORD.update({
  'pares':'有序数对','par':'有序数对','órbita':'轨道','sol':'太阳',
  'tierra':'地球','agnesi':'阿涅西','bruja':'女巫','enésimo':'第 n 个',
  'enésima':'第 n 个','mayúscula':'大写','griega':'希腊','letra':'字母',
  'sigma':'西格玛','agotamiento':'穷竭','control':'检查','punto':'点',
  'proyectos':'项目','estudiantiles':'学生','clave':'键','respuestas':'答案',
  'vista':'视图','web':'网页','licencia':'许可','abierta':'开放',
  'fines':'目的','lucro':'利润','sede':'总部','misión':'使命',
  'educación':'教育','universitario':'大学','publicó':'出版',
  'biblioteca':'馆藏','ampliado':'扩大','consultan':'查阅',
  'cientos':'数百','adaptativo':'自适应','educativas':'教育',
  'personalizadas':'个性化','asociaciones':'合作','fundaciones':'基金会',
  'filantrópicas':'慈善','alianza':'联盟','organizaciones':'组织',
  'educativos':'教育','rompe':'打破','barreras':'障碍','otorga':'赋予',
  'triunfen':'成功','nocomercial':'非商业','compartirigual':'相同方式共享',
  'internacional':'国际','distribuir':'分发','mezclar':'混合',
  'proporcione':'提供','distribuya':'分发','conforme':'按照',
  'necesidades':'需要','siéntase':'请','remezclar':'重新编排',
  'asignando':'指定','prefiera':'偏好','incluso':'甚至','directo':'直接',
  'crear':'创建','disposición':'提供','impreso':'纸质','digital':'数字',
  'librería':'书店','errata':'勘误','someten':'经过','profesional':'专业',
  'periódicas':'定期','pedagógicamente':'教学上','corrección':'更正',
  'sugerir':'建议','envíela':'提交','expertos':'专家','materia':'学科',
  'revisan':'审阅','compromete':'承诺','transparente':'透明',
  'semestres':'学期','incorporando':'融入','innovadoras':'创新',
  'carácter':'特点','exhaustivo':'全面','ofrecemos':'提供',
  'flexibilidad':'灵活性','eficacia':'有效性','abarca':'涵盖',
  'cobertura':'覆盖','adhiere':'遵循','interesante':'有趣',
  'inherente':'固有','asignatura':'学科','lógica':'逻辑',
  'hincapié':'强调','conexiones':'联系','meta':'目标',
  'reconozcan':'认识','trabajen':'运用','resulten':'产生',
  'futuras':'未来','carreras':'职业','pedagógicas':'教学',
  'examinaron':'检验','aportes':'贡献','educadores':'教育者',
  'dedicados':'致力于','factoriales':'阶乘','múltiple':'多重',
  'vectorial':'向量','fundamentos':'基础','pedagógicos':'教学',
  'modernos':'现代','explicaciones':'解释','aula':'课堂',
  'profesores':'教师','esfuerzan':'努力','lograr':'实现',
  'claridad':'清晰','exitoso':'成功','motivacionales':'激励',
  'abarcan':'涵盖','biología':'生物学','ecología':'生态学',
  'negocios':'商学','economía':'经济学','informática':'计算机科学',
  'proyectos':'项目','estudiantiles':'学生','ofrecen':'提供',
  'oportunidad':'机会','interesantes':'有趣','secundarios':'次要',
  'puras':'纯','apertura':'开篇','plantean':'提出','resuelven':'解决',
  'hidráulica':'水力','intensidad':'强度','terremotos':'地震',
  'destacan':'突出','refuerzan':'强化','guían':'引导',
  'planteando':'提出','exponiendo':'阐述','pidiendo':'要求',
  'practiquen':'练习','habilidad':'技能','componente':'组成部分',
  'computer':'计算机','algebra':'代数','systems':'系统',
  'disponibles':'可用','cabida':'容纳','quieran':'希望',
  'incluirlas':'纳入','discusiones':'讨论','separadas':'独立',
  'omitidas':'省略','prefieren':'偏好','den':'给出','enseñar':'讲授',
  'comprensión':'理解','ilustraciones':'插图','diagramas':'图表',
  'fotografías':'照片','claros':'清晰','eficaces':'有效',
  'recopilado':'汇编','manual':'手册','powerpoint':'幻灯片',
  'solicitarse':'申请','artístico':'艺术','adicionales':'附加',
  'principales':'主要','socios':'合作伙伴','aliados':'盟友',
  'asequible':'价格合理','herramientas':'工具','integran':'集成',
  'perfectamente':'无缝','títulos':'书目','complementar':'补充',
  'bienvenido':'欢迎','escrito':'编写','académico':'学术',
  'brindarles':'提供','crear':'创建','personalizada':'定制',
})
import d36_142_engine as _eng
_eng.KEY = sorted((k for k in PHRASES if k.strip()), key=len, reverse=True)
_eng.PHRASE_RE = re.compile(r'(?i)\b(' + '|'.join(re.escape(k) for k in _eng.KEY) + r')\b')
_eng._word_keys = sorted(WORD, key=len, reverse=True)
_eng.WORD_RE = re.compile(r'(?i)\b(' + '|'.join(re.escape(k) for k in _eng._word_keys) + r')\b')

def main():
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        tp = os.path.join(TDIR, slug + '.json')
        if slug == '7-revision-del-capitulo':
            build_review('7')
            continue
        if not os.path.exists(pp) or not os.path.exists(tp):
            print('MISSING', slug, os.path.exists(pp), os.path.exists(tp))
            continue
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        title_zh = TITLES[slug]
        tr['title_zh'] = title_zh
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            bid = blk['id']
            en = blk['en']
            old = tr['blocks'].get(bid, '')
            if bid.startswith('title-'):
                zh = re.sub(r'(<span class="os-text">).*?(</span>)',
                            lambda m: m.group(1) + title_zh + m.group(2), en, flags=re.S)
                if '<span class="os-text">' not in en:
                    zh = en.replace('Revisión del capítulo', title_zh)
            elif bid in FIXED_ZH and slug in FIXED_ZH[bid]:
                zh = FIXED_ZH[bid][slug]
            else:
                zh = translate_html(en, old) if old else translate_html(en, en)
            blocks[bid] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
            blk['status'] = 'translated' if 'status' in blk else blk.get('status', 'translated')
        page['status'] = 'translated'
        tr['blocks'] = blocks
        with open(pp, 'w', encoding='utf-8') as f:
            json.dump(page, f, ensure_ascii=False, indent=2)
        with open(tp, 'w', encoding='utf-8') as f:
            json.dump(tr, f, ensure_ascii=False, indent=2)
        # quality report
        rem = []
        for blk in page['blocks']:
            n, hit = spanish_ratio(blk['zh'])
            if hit >= 3:
                rem.append((blk['id'], hit, n, blk['zh'][:200]))
        print(f'{slug}: {len(blocks)} blocks, residual Spanish blocks: {len(rem)}')
        for bid, hit, n, sample in rem[:3]:
            print(f'   {bid} ({hit}/{n}): {sample}')

if __name__ == '__main__':
    main()
