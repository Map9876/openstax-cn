# -*- coding: utf-8 -*-
"""Repair glossary <dl> blocks (term + definition) and untranslated headings for D36-201."""
import json, os, re, sys, html, collections
sys.path.insert(0,'tools/translations'); sys.path.insert(0,'/tmp')
import d36_183_engine as E
import d36_200_lex as L
import d36_201_terms as GT
TERMS = GT.TERMS
import importlib.util
spec=importlib.util.spec_from_file_location('gen','tools/translations/d36_201_gen.py')
G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
PDIR='data/books/college-physics/pages'; TDIR='data/translations/college-physics'
SLUGS=open('/tmp/d36_201_slugs.txt',encoding='utf8').read().split()

EXTRA_SENT={
 'what are the allowed directions?':'允许的方向有哪些？',
 'intrinsic spin':'内禀自旋',
 'stern-gerlach experiment':'斯特恩-盖拉赫实验',
 'multiple-electron atoms':'多电子原子',
 'pauli exclusion principle':'泡利不相容原理',
 'collisions':'碰撞',
 'beta decay':'β 衰变',
 'alpha decay':'α 衰变',
 'gamma decay':'γ 衰变',
 'radioactive dating game':'放射性测年游戏',
 'nuclear fission':'核裂变',
 'misconception alert: activity vs. dose':'常见误解提示：活度与剂量',
 'radiation protection':'辐射防护',
 'risk versus benefit':'风险与收益',
}
FUNC=set(L.FUNC)|{'the','of','a','an','in','to','for','with','on','by','from','as','at','is','are',
 'which','that','this','these','those','or','and','be','been','was','were','its','their','has','have','had'}
NOUN_ZH={
 'rate':'速率','decay':'衰变','radioactive':'放射性的','nuclides':'核素','nuclide':'核素',
 'nucleus':'原子核','nuclei':'原子核','protons':'质子','neutrons':'中子','electrons':'电子',
 'atom':'原子','atoms':'原子','energy':'能量','mass':'质量','number':'数','numbers':'数',
 'particle':'粒子','particles':'粒子','rays':'射线','ray':'射线','emission':'发射',
 'ionizing':'电离的','radiation':'辐射','potential':'势','barrier':'势垒','energy':'能量',
 'probability':'概率','nonzero':'非零的','cross':'穿过','through':'穿过','effect':'效应',
 'mechanics':'力学','quantum':'量子','moment':'矩','angular':'角','orbital':'轨道的',
 'spin':'自旋','intrinsic':'内禀的','internal':'内部的','magnetic':'磁的','field':'场',
 'motion':'运动','cloud':'云','single':'单一的','principal':'主','shell':'电子层',
 'subshell':'亚层','directions':'方向','allowed':'允许的','certain':'某些','only':'仅',
 'value':'值','values':'值','quantized':'量子化的','entities':'物理量','such':'如',
 'condition':'条件','majority':'大多数','sample':'样品','metastable':'亚稳态','state':'态',
 'states':'态','process':'过程','producing':'产生','semiconductors':'半导体','fabricated':'制成',
 'directly':'直接','incident':'入射的','current':'电流','device':'装置','convert':'转换',
 'signals':'信号','electrical':'电的','light':'光','material':'材料','materials':'材料',
 'detector':'探测器','detectors':'探测器','track':'追踪','reaction':'反应','isotopes':'同位素',
 'stable':'稳定的','unstable':'不稳定的','table':'表','comprising':'包含','specific':'特定的',
 'region':'区域','center':'中心','type':'类型','original':'初始的','before':'之前',
 'after':'之后','amount':'量','time':'时间','period':'时期','left':'剩余','find':'求',
 'equation':'方程','subsequent':'后续的','until':'直到','produced':'产生','inner':'内层',
 'absorbs':'吸收','simultaneously':'同时','emits':'发射','antiparticle':'反粒子',
 'neutral':'中性的','weakly':'弱地','interacting':'相互作用的','elementary':'基本的',
 'subatomic':'亚原子的','photons':'光子','neutrino':'中微子','antineutrino':'反中微子',
 'substance':'物质','object':'物体','technique':'技术','age':'年龄','determined':'确定',
 'distance':'距离','travel':'传播','kilogram':'千克','tissue':'组织','deposited':'沉积',
 'unit':'单位','equivalent':'当量','dose':'剂量','ionization':'电离','produces':'产生',
 'whether':'是否','origin':'起源','greater':'大于','less':'小于','favorable':'有利的',
 'responses':'反应','exposures':'照射','toxins':'毒素','low':'低','high':'高','moderate':'中等',
 'risk':'风险','directly':'直接','proportional':'成正比','model':'模型','nucleons':'核子',
 'act':'表现','like':'像','atoms':'原子','liquid':'液体','drop':'液滴','atoms':'原子',
 'small':'小','region':'区域','trapped':'束缚','difficulty':'难以','crossing':'跨越',
 'magnetic':'磁','field':'场','lines':'线','multiple':'多个','lasers':'激光','tiny':'微小',
 'fuel':'燃料','pellets':'小丸','evaporating':'蒸发','crushing':'压缩','density':'密度',
 'fission':'裂变','initiated':'引发','absorption':'吸收','neutron':'中子','splits':'分裂',
 'combined':'合并','fused':'融合','form':'形成','larger':'更大','power':'功率','produced':'产生',
 'equals':'等于','heating':'加热','input':'输入','enough':'足够','self-sustaining':'自持',
 'external':'外部','cut':'切断','off':'关闭','minimum':'最小','necessary':'必要','given':'给定',
 'chain':'链','reaction':'反应','easily':'容易','becomes':'成为','exponential':'指数式',
 'increase':'增加','fragments':'碎片','daughter':'子体','nuclei':'原子核',
 'unstable':'不稳定的','oxygen':'氧','hydrogen':'氢','containing':'含','molecules':'分子',
 'compounds':'化合物','chemical':'化学','reactions':'反应','due':'由于','medical':'医学',
 'imaging':'成像','device':'装置','uses':'使用','scintillator':'闪烁体','connected':'连接',
 'series':'一系列','photomultipliers':'光电倍增管','name':'名称','another':'另一种',
 'treatment':'治疗','ailments':'疾病','attaching':'附着','radioactive':'放射性的',
 'chemical':'化学','ratio':'比值','abnormal':'异常的','cells':'细胞','killed':'杀死',
 'normal':'正常的','expresses':'表示','relative':'相对','amount':'量','damage':'损伤',
 'fixed':'固定','type':'类型','radiation':'辐射','closely':'密切','related':'相关',
 'biological':'生物的','tissue':'组织','limit':'限制','exposure':'照射','attached':'附着',
 'acronym':'首字母缩略词','amplification':'放大','stimulated':'受激','laser':'激光',
 'internal':'内部的','orbital':'轨道','analog':'对应','classical':'经典',
 'reveals':'揭示','details':'细节','force':'力','larger':'更大','higher':'更高',
 'ratio':'比值','smaller':'更小','stronger':'更强','weaker':'更弱','stability':'稳定性',
 'closed':'闭合','more':'更','most':'最','high':'高','resolution':'分辨率',
 'examined':'考察','spectral':'光谱的','lines':'谱线','splitting':'分裂',
 'hydrogen':'氢','spectrum':'光谱','mean':'平均','lifetime':'寿命','order':'数量级',
 'short-lived':'短寿命','states':'态','majority':'大多数','sample':'样品',
}
ALL_WORDS=sorted(set(NOUN_ZH)|set(TERMS)|set(L.TERMS)|set(L.NOUNS),key=len,reverse=True)
WORD_RE=re.compile(r'(?i)(?<![A-Za-z])('+'|'.join(re.escape(k) for k in ALL_WORDS)+r')(?![A-Za-z])')

def clean(h): return E.clean_text(h)
def latin4(z): return len(re.findall(r'[A-Za-z]{4,}',clean(z).replace('nbsp','')))

def tr_seg(s):
    s=html.unescape(s)
    low=s.strip().lower()
    hit=EXTRA_SENT.get(low) or TERMS.get(s.strip()) or L.SENT.get(low) or E.VER_SENT.get(low)
    if hit and latin4(hit)<=8: return hit
    out=[];pos=0
    for m in WORD_RE.finditer(s):
        if m.start()<pos: continue
        out.append(s[pos:m.start()])
        k=m.group(0)
        out.append(TERMS.get(k) or L.TERMS.get(k.lower()) or NOUN_ZH.get(k.lower()) or L.NOUNS.get(k.lower()) or k)
        pos=m.end()
    out.append(s[pos:])
    z=''.join(out)
    if re.search(r'[\u4e00-\u9fff]',z):
        z=E.strip_english(z)
        z=re.sub(r'(?i)(?<![A-Za-z])('+'|'.join(sorted(FUNC,key=len,reverse=True))+r')(?![A-Za-z])','',z)
    return E.polish(z)

def tr_frag(frag):
    parts=re.split(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>)',frag)
    return ''.join(p if (p.startswith('<') or not re.search(r'[A-Za-z]{3,}',p)) else tr_seg(p) for p in parts)

def tr_glossary(en):
    dt=re.search(r'<dt>([\s\S]*?)</dt>',en)
    dd=re.search(r'(<dd[^>]*>)([\s\S]*?)(</dd>)',en)
    z=en
    if dt:
        term=html.unescape(dt.group(1)).strip()
        z=z.replace(dt.group(1), TERMS.get(term) or tr_seg(term), 1)
    if dd:
        z=z.replace(dd.group(2), tr_frag(html.unescape(dd.group(2))), 1)
    return E.polish(E.localize_attrs(z))

def main():
    tot=0
    for slug in SLUGS:
        pp=f'{PDIR}/{slug}.json'
        page=json.load(open(pp,encoding='utf8'))
        trp=f'{TDIR}/{slug}.json'
        tr=json.load(open(trp,encoding='utf8'))
        changed=0
        for b in page['blocks']:
            if b['tag']=='dl':
                zh=tr_glossary(b['en'])
            elif b['tag'] in ('h2','h3','h4') and not re.search(r'[\u4e00-\u9fff]',clean(b['zh'])):
                zh=E.apply_title(b['en'], tr_seg(clean(b['en'])))
            else:
                continue
            b['zh']=zh; b['text_zh']=clean(zh); tr['blocks'][b['id']]=zh; changed+=1
        if changed:
            json.dump(page,open(pp,'w',encoding='utf8'),ensure_ascii=False,indent=2)
            json.dump(tr,open(trp,'w',encoding='utf8'),ensure_ascii=False,indent=2)
        all_zh=' '.join(clean(b['zh']) for b in page['blocks'])
        lat=latin4(all_zh)
        noch=sum(1 for b in page['blocks'] if not re.search(r'[\u4e00-\u9fff]',clean(b['zh'])))
        if changed or noch: print(f'{slug:78s} fixed={changed:3d} Latin4={lat:4d} noch={noch:2d}')
        tot+=changed
    print('TOTAL fixed',tot)
if __name__=='__main__': main()

# ---- second pass: restore clean baseline then apply glossary patch only ----
