import re, html as H

def localize_fig(en, caption_zh=None, alt_zh=None):
    """Translate figure caption and alt/aria-label attributes; preserve all other markup."""
    z = en
    if caption_zh:
        def cap(m):
            return m.group(1) + caption_zh + m.group(3)
        z, n = re.subn(r'(<span class="os-caption">)([\s\S]*?)(</span>)', cap, z, count=1)
        assert n == 1, 'no figcaption'
        z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    if alt_zh:
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1)+H.escape(alt_zh, quote=True)+m.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1)+H.escape(alt_zh, quote=True)+m.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1)+H.escape(alt_zh, quote=True)+m.group(2), z)
    return z
