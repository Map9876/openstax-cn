# -*- coding: utf-8 -*-
"""S027 introduction-behavioral-neuroscience translation helpers."""
import json, re, sys, html as H

BOOK = 'introduction-behavioral-neuroscience'
sys.path.insert(0, 'tools/translations')
from fig_helpers import localize_fig

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def save(slug, title_zh, blocks_zh):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh)
    extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    if title_zh:
        d['title']['zh'] = title_zh
    for b in d['blocks']:
        z = blocks_zh[b['id']]
        assert isinstance(z, str) and z.strip(), (slug, b['id'])
        b['zh'] = z
        b['text_zh'] = clean(z)
    d['status'] = 'translated'
    with open(p, 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(f'data/translations/{BOOK}/{slug}.json', 'w') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def tr(en, pairs):
    """仅替换标签之间的文本节点，保留全部 HTML/MathML 标记。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            if a in p:
                p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def fig_caps(en, caps, alts=None):
    """按 os-caption 逐段替换，保留 <span>/<em> 等标签结构。"""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    m = re.search(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)', z)
    if not m:
        m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    if m:
        cap = m.group(2)
        for a, b in caps:
            if a in cap:
                cap = cap.replace(a, b)
        z = z[:m.start(2)] + cap + z[m.end(2):]
    if alts:
        e = H.escape(alts, quote=True)
        z = re.sub(r'(data-alt=")[^"]*(")', lambda mm: mm.group(1) + e + mm.group(2), z, count=1)
        z = re.sub(r'(alt=")[^"]*(")', lambda mm: mm.group(1) + e + mm.group(2), z, count=1)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda mm: mm.group(1) + e + mm.group(2), z, count=1)
    return z

def generic_fig(en):
    """Translate Figure label and common accessibility phrases; keep caption/alt text."""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
    z = re.sub(r'aria-label="Go to ([^"]+)"', r'aria-label="前往 \1"', z)
    return z

G = [
    ('Neurotransmitters', '神经递质'), ('neurotransmitters', '神经递质'),
    ('neurotransmitter', '神经递质'), ('Neurotransmitter', '神经递质'),
    ('synaptic vesicles', '突触囊泡'), ('synaptic vesicle', '突触囊泡'),
    ('vesicles', '囊泡'), ('vesicle', '囊泡'),
    ('synaptic cleft', '突触间隙'), ('synapse', '突触'), ('synapses', '突触'),
    ('receptors', '受体'), ('receptor', '受体'),
    ('blood-brain barrier', '血脑屏障'), ('astrocytes', '星形胶质细胞'), ('astrocyte', '星形胶质细胞'),
    ('enzymes', '酶'), ('enzyme', '酶'),
    ('calcium channels', '钙通道'), ('calcium ions', '钙离子'),
    ('action potential', '动作电位'), ('action potentials', '动作电位'),
    ('reuptake', '重摄取'), ('second messenger', '第二信使'), ('secondary messenger', '第二信使'),
    ('G-protein', 'G 蛋白'), ('G-protein coupled receptors', 'G 蛋白偶联受体'),
    ('Ionotropic receptors', '离子型受体'), ('ionotropic receptors', '离子型受体'),
    ('Metabotropic receptors', '代谢型受体'), ('metabotropic receptors', '代谢型受体'),
    ('ligand-gated', '配体门控'), ('ligand', '配体'),
    ('dopamine', '多巴胺'), ('Dopamine', '多巴胺'),
    ('norepinephrine', '去甲肾上腺素'), ('Norepinephrine', '去甲肾上腺素'),
    ('epinephrine', '肾上腺素'), ('Epinephrine', '肾上腺素'),
    ('serotonin', '5-羟色胺'), ('Serotonin', '5-羟色胺'),
    ('histamine', '组胺'), ('Histamine', '组胺'),
    ('glutamate', '谷氨酸'), ('Glutamate', '谷氨酸'),
    ('GABA', 'GABA（γ-氨基丁酸）'),
    ('acetylcholine', '乙酰胆碱'), ('Acetylcholine', '乙酰胆碱'),
    ('endocannabinoids', '内源性大麻素'), ('endocannabinoid', '内源性大麻素'),
    ('prostaglandins', '前列腺素'), ('prostaglandin', '前列腺素'),
    ('neuropeptides', '神经肽'), ('neuropeptide', '神经肽'),
    ('endorphins', '内啡肽'), ('endorphin', '内啡肽'),
    ('oxytocin', '催产素'), ('Oxytocin', '催产素'),
    ('neurosteroids', '神经类固醇'), ('neurosteroid', '神经类固醇'),
    ('tyrosine', '酪氨酸'), ('Tyrosine', '酪氨酸'),
    ('tryptophan', '色氨酸'), ('Tryptophan', '色氨酸'),
    ('histidine', '组氨酸'), ('Histidine', '组氨酸'),
    ('choline', '胆碱'), ('acetate', '乙酸根'), ('acetic acid', '乙酸'),
    ('anandamide', '花生四烯酸乙醇胺（anandamide）'), ('2-AG', '2-AG（2-花生四烯酸甘油）'),
    ('substantia nigra', '黑质'), ('locus coeruleus', '蓝斑'), ('Raphe nuclei', '中缝核'),
    ('basal ganglia', '基底神经节'), ('hippocampus', '海马'), ('hypothalamus', '下丘脑'),
    ('amygdala', '杏仁核'), ('cerebral cortex', '大脑皮层'), ('cortex', '皮层'),
    ('brainstem', '脑干'), ('pituitary', '垂体'), ('thalamus', '丘脑'),
    ('prefrontal', '前额叶'), ('frontal lobes', '额叶'), ('limbic system', '边缘系统'),
    ('neuromelanin', '神经黑色素'), ('tyrosine hydroxylase', '酪氨酸羟化酶'),
    ('vesicular monoamine transporter', '囊泡单胺转运体'),
    ('aromatic amino acid decarboxylase', '芳香族氨基酸脱羧酶'),
    ('dopamine-beta-hydroxylase', '多巴胺 β-羟化酶'),
    ('phenylethanolamine N-methyltransferase', '苯乙醇胺 N-甲基转移酶'),
    ('monoamine oxidase', '单胺氧化酶'), ('catechol-O-methyltransferase', '儿茶酚-O-甲基转移酶'),
    ('acetylcholinesterase', '乙酰胆碱酯酶'),
    ('excitatory postsynaptic potentials', '兴奋性突触后电位'),
    ('inhibitory postsynaptic potentials', '抑制性突触后电位'),
    ('long-term potentiation', '长时程增强'), ('LTP', 'LTP（长时程增强）'),
    ('NMDA', 'NMDA'), ('AMPA', 'AMPA'), ('GABA-A', 'GABA-A'), ('GABA-B', 'GABA-B'),
    ('endogenous opioids', '内源性阿片类物质'), ('enkephalins', '脑啡肽'), ('dynorphins', '强啡肽'),
    ('endomorphins', '内吗啡肽'), ('pro-opiomelanocortin', '阿片促黑素细胞皮质素原'),
    ('homology', '同源性'), ('homologous', '同源的'),
    ('allometry', '异速生长'), ('allometrically', '异速生长地'), ('allometric', '异速生长的'),
    ('grade shifts', '等级偏移'), ('grade shift', '等级偏移'),
    ('model system', '模式系统'), ('model organism', '模式生物'),
    ('comparative neuroscience', '比较神经科学'),
    ('telencephalon', '端脑'), ('diencephalon', '间脑'), ('forebrain', '前脑'),
    ('midbrain', '中脑'), ('hindbrain', '后脑'), ('pallium', ' pallium（ pallium）'),
    ('striatum', '纹状体'), ('corpus callosum', '胼胝体'),
    ('褐', '褐'),
]

def tx(en, pairs=None):
    """Translate English text nodes with shared glossary + extra pairs, preserving markup."""
    ps = (pairs or []) + G
    return tr(en, ps)

TERM_MAP = [
    ('blood-brain barrier', '血脑屏障'), ('astrocytes', '星形胶质细胞'),
    ('receptor', '受体'), ('Ionotropic receptors', '离子型受体'),
    ('secondary messenger', '第二信使'), ('G-protein coupled receptors', 'G 蛋白偶联受体'),
    ('enzymes', '酶'), ('calcium channels', '钙通道'),
    ('synaptic cleft', '突触间隙'), ('synapse', '突触'),
    ('reuptake', '重摄取'),
    ('dopamine', '多巴胺'), ('norepinephrine', '去甲肾上腺素'), ('epinephrine', '肾上腺素'),
    ('serotonin', '5-羟色胺'), ('histamine', '组胺'), ('glutamate', '谷氨酸'),
    ('GABA', 'GABA（γ-氨基丁酸）'), ('acetylcholine', '乙酰胆碱'),
    ('anandamide', '花生四烯酸乙醇胺（anandamide）'), ('2-AG', '2-AG（2-花生四烯酸甘油）'),
    ('endocannabinoids', '内源性大麻素'), ('endocannabinoid', '内源性大麻素'),
    ('prostaglandins', '前列腺素'), ('neuropeptides', '神经肽'), ('neuropeptide', '神经肽'),
    ('endorphins', '内啡肽'), ('oxytocin', '催产素'), ('neurosteroids', '神经类固醇'),
    ('tyrosine', '酪氨酸'), ('tryptophan', '色氨酸'), ('histidine', '组氨酸'),
    ('synaptic vesicles', '突触囊泡'), ('synaptic vesicle', '突触囊泡'),
    ('vesicles', '囊泡'), ('vesicle', '囊泡'),
    ('substantia nigra', '黑质'), ('locus coeruleus', '蓝斑'),
    ('Raphe nuclei', '中缝核'), ('basal ganglia', '基底神经节'),
    ('hippocampus', '海马'), ('hypothalamus', '下丘脑'), ('amygdala', '杏仁核'),
    ('cerebral cortex', '大脑皮层'), ('cortex', '皮层'), ('brainstem', '脑干'),
    ('homology', '同源性'), ('homologous', '同源的'),
    ('allometry', '异速生长'), ('allometrically', '异速生长地'), ('allometric', '异速生长的'),
    ('grade shifts', '等级偏移'), ('grade shift', '等级偏移'),
    ('model system', '模式系统'), ('model organism', '模式生物'),
    ('comparative neuroscience', '比较神经科学'),
    ('telencephalon', '端脑'), ('diencephalon', '间脑'), ('forebrain', '前脑'),
    ('midbrain', '中脑'), ('hindbrain', '后脑'), ('striatum', '纹状体'),
    ('corpus callosum', '胼胝体'), ('action potential', '动作电位'),
    ('action potentials', '动作电位'), ('ligand-gated', '配体门控'), ('ligand', '配体'),
    ('G-protein', 'G 蛋白'), ('long-term potentiation', '长时程增强'), ('LTP', 'LTP（长时程增强）'),
    ('NMDA', 'NMDA'), ('AMPA', 'AMPA'), ('GABA-A', 'GABA-A'), ('GABA-B', 'GABA-B'),
    ('tyrosine hydroxylase', '酪氨酸羟化酶'), ('aromatic amino acid decarboxylase', '芳香族氨基酸脱羧酶'),
    ('dopamine-beta-hydroxylase', '多巴胺 β-羟化酶'),
    ('phenylethanolamine N-methyltransferase', '苯乙醇胺 N-甲基转移酶'),
    ('monoamine oxidase', '单胺氧化酶'), ('catechol-O-methyltransferase', '儿茶酚-O-甲基转移酶'),
    ('acetylcholinesterase', '乙酰胆碱酯酶'),
    ('vesicular monoamine transporter', '囊泡单胺转运体'),
    ('neuromelanin', '神经黑色素'), ('endogenous opioids', '内源性阿片类物质'),
    ('enkephalins', '脑啡肽'), ('dynorphins', '强啡肽'), ('endomorphins', '内吗啡肽'),
    ('pro-opiomelanocortin', '阿片促黑素细胞皮质素原'),
    ('excitatory postsynaptic potentials', '兴奋性突触后电位'),
    ('inhibitory postsynaptic potentials', '抑制性突触后电位'),
    ('anemia', '贫血'), ('copper', '铜'), ('iron', '铁'), ('zinc', '锌'), ('cobalt', '钴'),
    ('excitatory amino acid transporters', '兴奋性氨基酸转运体'), ('Histamine', '组胺'),
    ('How Do We Choose A Model System?', '如何选择模式系统？'),
    ('How Do We Compare Brains?', '如何比较不同动物的大脑？'),
    ('How Do Brains Vary in Size?', '大脑大小如何变化？'),
    ('How Do Connections Differ Across Species?', '不同物种的神经连接有何差异？'),
    ('How Can Diverse Species Help Us Make Inferences about Human Neurobiology?', '多样化物种如何帮助我们推断人类神经生物学？'),
    ('How Can Brain Organoids Help Us Make Inferences about Brain Evolution?', '脑类器官如何帮助我们推断脑的演化？'),
    ('pituitary', '垂体'), ('thalamus', '丘脑'), ('prefrontal', '前额叶'),
    ('frontal lobes', '额叶'), ('limbic system', '边缘系统'),
    ('cholinergic', '胆碱能'), ('muscarinic', '毒蕈碱型'), ('nicotinic', '烟碱型'),
    ('cerebellum', '小脑'), ('spinal cord', '脊髓'), ('blood vessel', '血管'),
    ('posterior', '后部'), ('paraventricular', '室旁核'), ('supraoptic', '视上核'),
]
TERM_DICT = dict(TERM_MAP)
TERM_MAP_DICT = dict(TERM_MAP)

def polish(z, d):
    out = {}
    # Translate text nodes of table cells (th/td) while preserving tags
    for b in d['blocks']:
        if b['tag'] == 'table':
            s = z[b['id']]
            s = re.sub(r'(?<=[>])([^<]+)(?=<)', lambda m: TERM_DICT.get(m.group(1).strip().strip(' ,.'), m.group(1)) if m.group(1).strip().strip(' ,.') in TERM_DICT else m.group(1), s)
            z[b['id']] = s
    for b in d['blocks']:
        s = z[b['id']]
        s = re.sub(r'(<span data-type="term"[^>]*>)([^<]*)(</span>)', lambda m: m.group(1) + TERM_DICT.get(m.group(2).strip(), m.group(2)) + m.group(3), s)
        s = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([^<]*)(</span>)', lambda m: m.group(1) + TERM_MAP_DICT.get(m.group(2).strip(), m.group(2)) + m.group(3), s)
        # Translate inline term-like spans inside figure alt attributes
        s = re.sub(r'(aria-label="(?:前往|查看图|点击放大图片：))([^"]+)', lambda m: m.group(1) + re.sub(r'Go to ', '前往 ', re.sub(r'View ', '查看 ', m.group(2))), s)
        s = s.replace('>Ionotropic receptors</span> are transmembrane molecules that can “open” or “close” a channel that would allow smaller particles to travel in and out of the cell.', '>离子型受体</span>是跨膜分子，能够“打开”或“关闭”允许较小粒子进出细胞的通道。')
        s = s.replace('>Chapter 1 Structure and Function of the Nervous System: Cells and Anatomy<', '>第 1 章 神经系统的结构与功能：细胞与解剖<')
        s = s.replace('>Chapter 2 Neurophysiology<', '>第 2 章 神经生理学<')
        s = s.replace('>Figure 3.3<', '>图 3.3<').replace('>Figure 3.4<', '>图 3.4<').replace('>Figure 3.5<', '>图 3.5<')
        s = s.replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
        s = s.replace('aria-label="View Figure ', 'aria-label="查看图 ')
        s = s.replace('aria-label="Go to ', 'aria-label="前往 ')
        s = s.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        parts = re.split(r'(<[^>]+>)', s)
        for i, p in enumerate(parts):
            if p.startswith('<'):
                continue
            p = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*', '，', p)
            p = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=$|[\s"<])', '。', p)
            parts[i] = p
        s = ''.join(parts)
        s = re.sub(r'(</(?:a|span|em|strong)>)\s*\.\s*(?=[\u4e00-\u9fff（<])', r'\1。', s)
        s = re.sub(r'(</(?:a|span|em|strong)>)\s*,\s*(?=[\u4e00-\u9fff（<])', r'\1，', s)
        s = re.sub(r'(data-alt="|alt=")([^"]+)(")', lambda m: m.group(1) + TERM_DICT.get(m.group(2).strip(), m.group(2)) + m.group(3), s)
        out[b['id']] = re.sub(r' +', ' ', s).strip()
    return out

def fix_punct(s):
    parts = re.split(r'(<[^>]+>)', s)
    for i, p in enumerate(parts):
        if p.startswith('<'):
            continue
        p = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*', '，', p)
        p = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=$|[\s"<])', '。', p)
        parts[i] = p
    s = ''.join(parts)
    s = re.sub(r'(</(?:a|span|em|strong)>)\s*\.\s*(?=[\u4e00-\u9fff（<])', r'\1。', s)
    s = re.sub(r'(</(?:a|span|em|strong)>)\s*,\s*(?=[\u4e00-\u9fff（<])', r'\1，', s)
    return s

def audit(slug, min_words=4):
    """Report blocks whose Chinese text still contains long English runs."""
    import json as _j
    d = _j.load(open(f'data/translations/{BOOK}/{slug}.json'))
    bad = []
    for k, v in d['blocks'].items():
        txt = re.sub(r'<[^>]+>', ' ', v)
        words = re.findall(r'[A-Za-z]{4,}', txt)
        if len(words) >= min_words:
            bad.append((k, words[:12]))
    print(f'AUDIT {slug}: {len(bad)} block(s) with English')
    for k, w in bad:
        print('  ', k, w)

def finish(z, d, overrides=None, table_map=None):
    """Apply polish, then fix link labels, punctuation, and table cells."""
    zz = polish({k: fix_punct(v) for k, v in z.items()}, d)
    # translate link display text like ">Figure 3.6<" -> ">图 3.6<"
    for k, v in zz.items():
        v = re.sub(r'(>)(Figure |Table |Chapter )([0-9.]+)([^<]*)(<)', lambda m: '>' + {'Figure ':'图 ', 'Table ':'表 ', 'Chapter ':'第 '}[m.group(2)] + m.group(3) + (' 章' if m.group(2)=='Chapter ' else '') + m.group(4) + '<', v)
        v = v.replace('aria-label="查看图 ', 'aria-label="查看图 ')
        v = v.replace('</a>).', '</a>）。').replace('</a>),', '</a>），').replace('</a>);', '</a>）；')
        v = v.replace('</span>.', '</span>。').replace('</span>,', '</span>，')
        v = v.replace('</em>,', '</em>，').replace('</em>.', '</em>。')
        v = v.replace('</strong>,', '</strong>，').replace('</strong>.', '</strong>。')
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*(?=or |and )', '，', v)
        v = re.sub(r'\s+or\s+(?=<span)', ' 或 ', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff]), or ', '，或 ', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=<)', '。', v)
        v = re.sub(r'\s*,\s*(?=<(?:span|a|em|strong))', '，', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*(?=[\u4e00-\u9fff])', '，', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=[\u4e00-\u9fff<（])', '。', v)
        v = re.sub(r' +', ' ', v).strip()
        zz[k] = v
    if overrides:
        for k, ps in overrides.items():
            for a, b in ps:
                zz[k] = zz[k].replace(a, b)
    if table_map:
        for k, pairs in table_map.items():
            v = zz[k]
            for a, b in pairs:
                v = v.replace('>' + a + '<', '>' + b + '<')
            zz[k] = v
    return zz
