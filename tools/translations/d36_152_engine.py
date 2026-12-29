# -*- coding: utf-8 -*-
"""D36-152: structure-preserving English -> Chinese HTML translator for Calculus Volume 3."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
from d36_152_lex import PHRASES, WORD, DT_TERM, TITLES

# Protected inline elements whose contents must never be modified
PROTECT = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>)')
ATTR = re.compile(r'(\b(?:src|href|data-original-src|id|data-id|data-media-type|class|width|height|loading|type|data-type|data-rex-keep|itemprop|aria-label|alt|data-alt|data-label|data-page-slug|data-uid|colspan|rowspan|style|display|Encoding|xmlns|annotation-xml)\s*=\s*"[^"]*")')
# Tokens: HTML tag, entity, "protected" placeholder, Latin word (+ trailing punctuation), whitespace, other
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x01\d+\x02|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')

PHRASE_KEYS = sorted((k for k in PHRASES if k.strip() and not any(c in k for c in '{}')), key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
WORD_KEYS = sorted(WORD, key=len, reverse=True)
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in WORD_KEYS) + r')(?![A-Za-z])')

# Variables and conventional symbols must survive untouched
KEEP = set('''x y z t r s u v w a b c d e f g h i j k l m n p q A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
dx dy dz dt dr ds dA dV du dv df dθ dφ ρ σ ω π θ φ λ μ α β γ Δ ∇ ∝ ∞
ft mi lb mph AU GC BW kWh MW GW kJ kcal cm m s h CAS PDF OER TNB AAA OPQ EF OA OP
T N S A B C F G H L M P R U V W D E I K'''.split())
KEEP_LOWER = {k.lower() for k in KEEP}
# Proper nouns that should stay Latin (people, institutions, brands, places)
KEEP_PROPER = set('''OpenStax Rice MIT UCLA ISKME CC BY NC SA OER Commons Flickr Wikimedia DVIDSHUB CGP NASCAR
Massachusetts Wisconsin Stevens Point Harvey Mudd Keuka Fayetteville Rollins Winona Palm Beach
Florida State Virginia Maryland Franklin Marshall Amherst Colorado Ohio Oregon Pennsylvania
Potsdam SUNY Bristol Worthington Jacksonville Tuskegee San Francisco Washington DC Rio Janeiro
Sydney Melbourne Oxford Cambridge Berlin Potsdam Cape Town Halley-Bopp Titan Saturn Jupiter Mars
Pluto Newton Kepler Fermat Archimedes Descartes Agnesi Cauchy Riemann Taylor Maclaurin Frenet Serret
Lagrange Brahe Menaechmus Apollonius Strang Herman Abbott Bila Boyd Debnath Falduto Grandi
Witch Agnesi Curtate Prolate Cycloid'''.split())
KEEP_PROPER_LOWER = {k.lower() for k in KEEP_PROPER}

def clean_text(h):
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()

def translate_plain(text):
    """Phrase-first translation of a plain-text run."""
    out = []
    pos = 0
    for m in PHRASE_RE.finditer(text):
        if m.start() < pos:
            continue
        out.append(text[pos:m.start()])
        key = m.group(0)
        val = PHRASES.get(key.lower()) or PHRASES.get(key)
        if val is None:
            out.append(key); pos = m.end(); continue
        if key[0].isupper() and val and not re.search(r'[\u4e00-\u9fff]', val):
            val = val[0].upper() + val[1:]
        out.append(val)
        pos = m.end()
    out.append(text[pos:])
    s = ''.join(out)
    def word_repl(m):
        w = m.group(0)
        core = w.rstrip('.,;:!?')
        low = core.lower()
        if low in KEEP_LOWER or low in KEEP_PROPER_LOWER or low.isdigit():
            return w
        val = WORD.get(low)
        if val is None:
            return w
        tail = w[len(core):]
        return val + tail
    return WORD_RE.sub(word_repl, s)

def translate_html(en, title_zh=None):
    """Translate visible text in HTML while preserving tags, attributes, math and URLs."""
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s = PROTECT.sub(stash, en)
    # protect attribute values entirely
    parts = []
    pos = 0
    for m in ATTR.finditer(s):
        parts.append(stash(m) if False else None)
    # simpler: process token-by-token, skipping anything inside <...>
    def tag_stash(m):
        tag = m.group(0)
        # keep attributes verbatim; translate only plain text outside tags
        return '\x03' + str(len(protected) + 100000) + '\x04' if False else tag
    out = []
    for m in TOKEN.finditer(s):
        tok = m.group(0)
        if tok.startswith('<') or tok.startswith('&') or (tok.startswith('\x01') and tok.endswith('\x02')):
            out.append(tok)
        elif tok.strip() and re.search(r'[A-Za-z]', tok):
            # preserve leading/trailing spaces and trailing punctuation
            lead = len(tok) - len(tok.lstrip())
            trail = len(tok) - len(tok.rstrip())
            core = tok.strip()
            tail = ''
            if core and core[-1] in '.,;:!?':
                tail = core[-1]; core = core[:-1]
            tr = translate_plain(core)
            out.append(' ' * lead + tr + tail + ' ' * trail)
        else:
            out.append(tok)
    s = ''.join(out)
    # structural label normalization
    s = s.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    s = s.replace('<span class="os-title-label">Figure</span>', '<span class="os-title-label">图 </span>')
    s = s.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'的{2,}', '的', s)
    s = re.sub(r'是{2,}', '是', s)
    s = re.sub(r'与{2,}', '与', s)
    s = re.sub(r'在{2,}', '在', s)
    s = re.sub(r'了{2,}', '了', s)
    s = re.sub(r'([，。；：])\s+', r'\1', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    # restore protected blocks
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    return s

def apply_title(zh, title_zh):
    if not title_zh:
        return zh
    if '<span class="os-text">' in zh:
        return re.sub(r'(<span class="os-text">).*?(</span>)',
                      lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)',
                  lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)

def translate_dt(en):
    plain = clean_text(en).strip().lower()
    return DT_TERM.get(plain)
