import re
SRC = r'D:/Users/Raildo/Documents/Claude/Projects/SiteCSA/fontes/texto/2021.txt'
_t = open(SRC, encoding='utf-8').read()
_parts = re.split(r'===== PAGINA (\d+) =====', _t)
P = {int(_parts[i]): _parts[i+1] for i in range(1, len(_parts), 2)}
GL = dict(zip('0123456789', 'ϬϭϮϯϰϱϲϳϴϵ'))
def glyph(s): return ''.join(GL.get(c, c) for c in s)
ERR = []
def tr(p, needle, nth=0):
    txt = P[p]
    for nd in (needle, glyph(needle)):
        lines = [l for l in txt.split('\n') if nd in l]
        if len(lines) > nth:
            l = lines[nth].rstrip()
            if len(l) <= 160:
                return l.strip()
            i = l.index(nd)
            a = max(0, i - (160 - len(nd)) // 2)
            seg = l[a:a+160]
            if nd not in seg: seg = l[i:i+160]
            return seg.strip()
    ERR.append((p, needle))
    return None
