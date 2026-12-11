from base import tr
IND = []
_ids = set()
def _slug(s):
    import unicodedata, re
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def add(dim, tema, perg, pub, curso, media, pag, needle=None, *, q='', etapa='2021/2', tabela=None,
        dist=None, pp=None, pn=None, graf=None, classif=None, nth=0):
    base = f"2021-{_slug(dim)[:20]}-{(q or _slug(perg)[:20]).lower()}-{pub}-{curso or 'cpar'}-{etapa.replace('/','-')}"
    i, k = base, 2
    while i in _ids:
        i = f"{base}-{k}"; k += 1
    _ids.add(i)
    if graf:
        trecho, origem = graf, 'grafico'
    else:
        trecho, origem = tr(pag, needle, nth), 'texto'
    d = {"id": i, "dimensao": dim, "tema": tema, "pergunta": (f"({q}) " if q else '') + perg + f" [{etapa}]",
         "publico": pub, "curso": curso, "media": media, "escala_max": 5,
         "pct_positivo": pp, "pct_negativo": pn, "distribuicao": dist,
         "classificacao_relatorio": classif, "tabela": tabela, "pagina": pag, "trecho": trecho, "origem": origem}
    IND.append(d)
    return d

def G(fig, q, v, label=''):
    return f"Figura {fig}, barra '{q} - Média: {v:.2f}'" + (f" ({label})" if label else '')

def D(**kw):
    return {k.replace('n', 'nsa') if k == 'n' else k.lstrip('_'): v for k, v in kw.items()}
