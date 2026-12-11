"""Confere dados/relatorios/<ano>.json contra o texto extraído do PDF.

Para cada item com `pagina` e `trecho` (origem texto), procura o trecho na página
indicada (tolerando espaços/quebras) e confere se os números do item aparecem no
trecho. Também checa vocabulários controlados, travessões e campos obrigatórios.

Uso: python scripts/verificar.py [ano ...]   (sem argumentos: todos)
Sai com código 1 se houver erro.
"""
import json, re, sys, pathlib, unicodedata

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TEMAS = set("""salas_aula laboratorios biblioteca internet_wifi equipamentos_ti alimentacao transporte
espacos_esportivos convivencia_lazer acessibilidade_inclusao seguranca limpeza_conservacao banheiros
estacionamento infraestrutura_geral comunicacao atendimento_administrativo assistencia_estudantil
saude_apoio_psicologico ensino_docentes curriculo_ppc coordenacao_curso gestao_direcao pesquisa extensao
estagio pos_graduacao internacionalizacao egressos eventos_cultura capacitacao_servidores condicoes_trabalho
autoavaliacao_participacao imagem_instituicao evasao_permanencia sustentabilidade""".split())
PUBLICOS = set("estudantes docentes tecnicos coordenadores direcao egressos comunidade_externa todos".split())
STATUS = set("concluida em_andamento nao_iniciada proposta cancelada sem_informacao".split())
OBRIG = ["ano", "fonte", "adesao", "indicadores", "potencialidades", "fragilidades", "jovem"]


def norm(s):
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace(" ", " ")
    return re.sub(r"\s+", "", s).lower()


def paginas(ano):
    txt = (RAIZ / "fontes" / "texto" / f"{ano}.txt").read_text(encoding="utf-8")
    partes = re.split(r"===== PAGINA (\d+) =====", txt)
    return {int(partes[i]): partes[i + 1] for i in range(1, len(partes), 2)}


def fmt_variantes(v):
    """Formas em que um número pode aparecer impresso."""
    if v is None or isinstance(v, bool):
        return []
    out = set()
    if isinstance(v, int) or (isinstance(v, float) and v.is_integer()):
        n = int(v)
        out |= {str(n), f"{n:,}".replace(",", "."), f"{n},0", f"{n},00"}
        extenso = "zero um uma dois duas três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze".split()
        idx = {0: [0], 1: [1, 2], 2: [3, 4], 3: [5], 4: [6], 5: [7], 6: [8], 7: [9], 8: [10], 9: [11], 10: [12],
               11: [13], 12: [14], 13: [15], 14: [16], 15: [17]}
        for i in idx.get(n, []):
            out.add(" " + extenso[i] + " ")
    if isinstance(v, float):
        for d in (1, 2, 3):
            s = f"{v:.{d}f}"
            out |= {s, s.replace(".", ",")}
        s = repr(v)
        out |= {s, s.replace(".", ",")}
    return out


def percorrer(obj, caminho=""):
    if isinstance(obj, dict):
        yield caminho, obj
        for k, v in obj.items():
            yield from percorrer(v, f"{caminho}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from percorrer(v, f"{caminho}[{i}]")


CAMPOS_NUM = ["media", "pct_positivo", "pct_negativo", "respondentes", "populacao", "pct", "valor"]


def verificar(ano):
    arq = RAIZ / "dados" / "relatorios" / f"{ano}.json"
    d = json.loads(arq.read_text(encoding="utf-8"))
    pg = paginas(ano)
    pgn = {k: norm(v) for k, v in pg.items()}
    erros, avisos = [], []
    stats = {"trechos": 0, "trecho_ok": 0, "numeros": 0, "numero_ok": 0, "grafico": 0}

    for c in OBRIG:
        if c not in d:
            erros.append(f"campo obrigatório ausente: {c}")

    bruto = arq.read_text(encoding="utf-8")
    if "—" in bruto or "–" in bruto:
        avisos.append("contém travessão/meia-risca")

    for cam, o in percorrer(d):
        if "tema" in o and o["tema"] and o["tema"] not in TEMAS and not str(o["tema"]).startswith("outro:"):
            erros.append(f"{cam}: tema inválido {o['tema']!r}")
        if "publico" in o and o["publico"] and o["publico"] not in PUBLICOS:
            erros.append(f"{cam}: publico inválido {o['publico']!r}")
        if "status" in o and o["status"] and o["status"] not in STATUS:
            erros.append(f"{cam}: status inválido {o['status']!r}")
        if "trecho" not in o or "pagina" not in o:
            continue
        p = o.get("pagina")
        if o.get("origem") == "grafico":
            stats["grafico"] += 1
            continue
        tr = o.get("trecho")
        if not tr or not isinstance(p, int):
            continue
        stats["trechos"] += 1
        alvo = pgn.get(p, "")
        achou = norm(tr) in alvo
        pag_real = p
        if not achou:
            for q in (p - 1, p + 1, p - 2, p + 2):
                if norm(tr) in pgn.get(q, ""):
                    achou, pag_real = True, q
                    break
        if achou:
            stats["trecho_ok"] += 1
            if pag_real != p:
                avisos.append(f"{cam}: trecho achado na p.{pag_real}, não na p.{p}")
        else:
            erros.append(f"{cam}: trecho não encontrado (p.{p}): {tr[:70]!r}")
        # números do item presentes no trecho ou na página?
        for k in CAMPOS_NUM:
            v = o.get(k)
            if v is None or isinstance(v, (dict, list, str)):
                continue
            if k == "pct" and o.get("pct_calculado"):
                continue
            stats["numeros"] += 1
            variantes = fmt_variantes(v)
            ntr = norm(tr)
            if any(norm(x) in ntr for x in variantes):
                stats["numero_ok"] += 1
            elif any(norm(x) in pgn.get(pag_real, "") for x in variantes):
                stats["numero_ok"] += 1
                avisos.append(f"{cam}.{k}={v}: está na página mas fora do trecho")
            elif isinstance(o.get(f"fonte_{k}"), dict) and any(
                    norm(x) in norm(o[f"fonte_{k}"].get("trecho") or "") for x in variantes) and norm(
                    o[f"fonte_{k}"].get("trecho") or "") in pgn.get(o[f"fonte_{k}"].get("pagina"), ""):
                stats["numero_ok"] += 1
            elif o.get("conferido_no_pdf"):
                stats["numero_ok"] += 1
                avisos.append(f"{cam}.{k}={v}: texto extraído ilegível; conferido no PDF")
            elif any(norm(x) in pgn.get(q, "") for q in (pag_real - 1, pag_real + 1) for x in variantes):
                stats["numero_ok"] += 1
                avisos.append(f"{cam}.{k}={v}: achado só na página vizinha de p.{pag_real}")
            else:
                erros.append(f"{cam}.{k}={v}: número não aparece na p.{pag_real}")
    return d, erros, avisos, stats


def main():
    anos = [a for a in sys.argv[1:] if not a.startswith("-")] or sorted(p.stem for p in (RAIZ / "dados" / "relatorios").glob("*.json"))
    falhou = False
    for ano in anos:
        try:
            d, erros, avisos, s = verificar(ano)
        except Exception as e:  # noqa
            print(f"## {ano}: ERRO ao ler: {e}")
            falhou = True
            continue
        n = lambda k: len(d.get(k) or [])
        print(f"## {ano}: indicadores={n('indicadores')} fragil={n('fragilidades')} potenc={n('potencialidades')} "
              f"acoes={n('acoes_planejadas')} acomp={n('acoes_acompanhadas')} cursos={n('cursos')} | "
              f"trechos {s['trecho_ok']}/{s['trechos']} numeros {s['numero_ok']}/{s['numeros']} grafico={s['grafico']} | "
              f"erros={len(erros)} avisos={len(avisos)}")
        for e in erros[:25]:
            print("   ERRO", e)
        if len(erros) > 25:
            print(f"   ... +{len(erros)-25} erros")
        if "-v" in sys.argv:
            for a in avisos:
                print("   aviso", a)
        falhou |= bool(erros)
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main()
