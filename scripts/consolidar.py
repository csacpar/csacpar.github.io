"""Gera docs/data/ a partir de dados/relatorios/*.json.

- docs/data/anos/<ano>.json : cópia fiel de cada relatório estruturado
- docs/data/indice.json      : resumo leve para a página inicial, temas e cursos

Nenhum número é recalculado: o índice só reorganiza valores impressos.
Uso: python scripts/consolidar.py
"""
import json, pathlib, datetime, shutil

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SRC = RAIZ / "dados" / "relatorios"
OUT = RAIZ / "docs" / "data"
URLS = json.loads((RAIZ / "dados" / "fontes_urls.json").read_text(encoding="utf-8"))

TEMAS = {
    "salas_aula": "Salas de aula", "laboratorios": "Laboratórios", "biblioteca": "Biblioteca",
    "internet_wifi": "Internet e Wi-Fi", "equipamentos_ti": "Computadores e equipamentos",
    "alimentacao": "Alimentação (RU e cantina)", "transporte": "Transporte",
    "espacos_esportivos": "Espaços esportivos", "convivencia_lazer": "Convivência e lazer",
    "acessibilidade_inclusao": "Acessibilidade e inclusão", "seguranca": "Segurança",
    "limpeza_conservacao": "Limpeza e conservação", "banheiros": "Banheiros",
    "estacionamento": "Estacionamento", "infraestrutura_geral": "Infraestrutura em geral",
    "comunicacao": "Comunicação", "atendimento_administrativo": "Atendimento e secretarias",
    "assistencia_estudantil": "Bolsas e auxílios", "saude_apoio_psicologico": "Saúde e apoio psicológico",
    "ensino_docentes": "Aulas e professores", "curriculo_ppc": "Currículo do curso",
    "coordenacao_curso": "Coordenação de curso", "gestao_direcao": "Gestão do câmpus",
    "pesquisa": "Pesquisa", "extensao": "Extensão", "estagio": "Estágio",
    "pos_graduacao": "Pós-graduação", "internacionalizacao": "Internacionalização",
    "egressos": "Egressos", "eventos_cultura": "Eventos e cultura",
    "capacitacao_servidores": "Capacitação de servidores", "condicoes_trabalho": "Condições de trabalho",
    "autoavaliacao_participacao": "Autoavaliação e participação", "imagem_instituicao": "Imagem da UFMS",
    "evasao_permanencia": "Evasão e permanência", "sustentabilidade": "Sustentabilidade",
}
CURSOS = {
    "administracao": "Administração", "matematica": "Matemática", "psicologia": "Psicologia",
    "medicina_veterinaria": "Medicina Veterinária", "direito": "Direito", "historia": "História",
    "pedagogia": "Pedagogia", "letras": "Letras", "ciencias_sociais": "Ciências Sociais",
    "sistemas_informacao": "Sistemas de Informação",
}


# temas "outro:*" criados na leitura, agrupados em rótulos estáveis (a base em dados/ não muda)
ALIAS = {
    "desempenho_estudantil": "desempenho_estudantes", "desempenho_discente": "desempenho_estudantes",
    "autoavaliacao_discente": "desempenho_estudantes", "reprovacao": "desempenho_estudantes",
    "desempenho_servidor": "desempenho_servidores",
    "representacao_estudantil": "participacao_estudantil", "movimento_estudantil": "participacao_estudantil",
    "participacao_estudantil": "participacao_estudantil", "empresa_junior": "participacao_estudantil",
    "orcamento": "orcamento", "gestao_orcamentaria": "orcamento", "sustentabilidade_financeira": "orcamento",
    "conhecimento_documentos": "documentos_sistemas", "documentos_institucionais": "documentos_sistemas",
    "sistema_academico": "documentos_sistemas",
    "planejamento_pdi": "planejamento", "desenvolvimento_institucional": "planejamento",
    "iniciacao_docencia": "programas_academicos", "programas_academicos": "programas_academicos",
    "avaliacao_externa": "planejamento", "comissoes": "planejamento", "missao_pdi": "planejamento",
    "auditorio": "infraestrutura_geral", "empreendedorismo": "empreendedorismo",
    "inovacao_empreendedorismo": "empreendedorismo", "oferta_academica": "oferta_cursos",
    "novos_cursos": "oferta_cursos", "oferta_cursos": "oferta_cursos", "quadro_docente": "oferta_cursos",
}
TEMAS.update({
    "desempenho_estudantes": "Desempenho dos estudantes", "desempenho_servidores": "Desempenho dos servidores",
    "participacao_estudantil": "Participação estudantil", "orcamento": "Orçamento",
    "documentos_sistemas": "Documentos e sistemas", "planejamento": "Planejamento institucional",
    "oferta_cursos": "Cursos e quadro docente", "administracao_central": "Administração central da UFMS",
    "responsabilidade_social": "Responsabilidade social",
    "programas_academicos": "Programas acadêmicos (PIBID, monitoria e outros)",
    "empreendedorismo": "Empreendedorismo e inovação",
})


def canon(t):
    if t and t.startswith("outro:"):
        s = t.split(":", 1)[1]
        return ALIAS.get(s, s if s in TEMAS else t)
    return t


def canonizar(obj):
    if isinstance(obj, dict):
        if "tema" in obj:
            obj["tema"] = canon(obj["tema"])
        # rótulos exibidos no site sem travessão (o trecho literal fica como está)
        for k in ("tabela", "pergunta", "dimensao"):
            if isinstance(obj.get(k), str):
                obj[k] = obj[k].replace("—", "-").replace("–", "-")
        for v in obj.values():
            canonizar(v)
    elif isinstance(obj, list):
        for v in obj:
            canonizar(v)


def nome_tema(t):
    if not t:
        return "Outros"
    if t.startswith("outro:"):
        return t.split(":", 1)[1].replace("_", " ").capitalize()
    return TEMAS.get(t, t)


def main():
    rels = {}
    for p in sorted(SRC.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        canonizar(d)
        rels[int(d["ano"])] = d
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "anos").mkdir(parents=True)

    anos, temas, cursos = [], {}, {}
    for ano in sorted(rels):
        d = rels[ano]
        d.setdefault("fonte", {})["url"] = d["fonte"].get("url") or URLS.get(str(ano))
        (OUT / "anos" / f"{ano}.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
        ad = (d.get("adesao") or {}).get("total") or {}
        aco = d.get("acoes_acompanhadas") or []
        st = {}
        for a in aco:
            st[a.get("status") or "sem_informacao"] = st.get(a.get("status") or "sem_informacao", 0) + 1
        anos.append({
            "ano": ano,
            "jovem": d.get("jovem"),
            "adesao_total": ad,
            "adesao_por_publico": [x for x in (d.get("adesao") or {}).get("por_publico") or [] if not x.get("curso")],
            "n": {k: len(d.get(k) or []) for k in ["indicadores", "fragilidades", "potencialidades",
                                                    "acoes_planejadas", "acoes_acompanhadas", "realizacoes", "cursos"]},
            "status_acoes": st,
            "fragilidades": [{"tema": f.get("tema"), "curso": f.get("curso"), "texto": f.get("texto")} for f in d.get("fragilidades") or []],
            "potencialidades": [{"tema": f.get("tema"), "curso": f.get("curso"), "texto": f.get("texto")} for f in d.get("potencialidades") or []],
            "cursos": [c.get("curso") for c in d.get("cursos") or []],
            "fonte": d.get("fonte"),
        })
        # séries por tema (sem agregar médias: cada indicador vai como ponto)
        def tema_de(t):
            t = t or "outro:outros"
            return temas.setdefault(t, {"nome": nome_tema(t), "anos": {}})
        for chave, tipo in [("fragilidades", "f"), ("potencialidades", "p"), ("acoes_planejadas", "a"),
                            ("acoes_acompanhadas", "c"), ("realizacoes", "r"), ("falas_comunidade", "v")]:
            for it in d.get(chave) or []:
                reg = tema_de(it.get("tema"))["anos"].setdefault(str(ano), {"f": 0, "p": 0, "a": 0, "c": 0, "r": 0, "v": 0, "ind": []})
                reg[tipo] += 1
        for it in d.get("indicadores") or []:
            if it.get("media") is None and it.get("pct_positivo") is None:
                continue
            reg = tema_de(it.get("tema"))["anos"].setdefault(str(ano), {"f": 0, "p": 0, "a": 0, "c": 0, "r": 0, "v": 0, "ind": []})
            reg["ind"].append({k: it.get(k) for k in ["pergunta", "publico", "curso", "media", "escala_max",
                                                      "pct_positivo", "classificacao_relatorio", "pagina"]})
        for c in d.get("cursos") or []:
            slug = c.get("curso")
            cursos.setdefault(slug, {"nome": CURSOS.get(slug, c.get("nome_exibicao") or slug), "anos": []})["anos"].append(ano)
        for coll in ["indicadores", "fragilidades", "potencialidades", "acoes_planejadas", "falas_comunidade"]:
            for it in d.get(coll) or []:
                slug = it.get("curso")
                if slug:
                    cc = cursos.setdefault(slug, {"nome": CURSOS.get(slug, slug), "anos": []})
                    if ano not in cc["anos"]:
                        cc["anos"].append(ano)
    for c in cursos.values():
        c["anos"].sort()

    indice = {
        "_meta": {"gerado_em": datetime.datetime.now().isoformat(timespec="seconds"),
                  "origem": "dados/relatorios/*.json", "aviso": "derivado; não editar à mão"},
        "anos": anos, "temas": temas, "cursos": cursos,
        "nomes_temas": TEMAS, "nomes_cursos": CURSOS,
    }
    (OUT / "indice.json").write_text(json.dumps(indice, ensure_ascii=False), encoding="utf-8")
    print(f"ok: {len(anos)} anos, {len(temas)} temas, {len(cursos)} cursos -> {OUT}")


if __name__ == "__main__":
    main()
