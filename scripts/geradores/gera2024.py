import json, re, unicodedata, sys
S = "C:/Users/RAILDO~1/AppData/Local/Temp/claude/s/015925149578/scratchpad/"
OUT = "D:/Users/Raildo/Documents/Claude/Projects/SiteCSA/dados/relatorios/2024.json"
T = json.load(open(S + "tables.json", encoding="utf-8"))

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return "-".join(s.split("-")[:4])

def num(s):
    return float(s.replace(",", "."))

# ---------------- question texts ----------------
Q = {}
Q["proc"] = ["Os meios de comunicação usados incentivaram minha participação na autoavaliação.",
             "Foram divulgados os resultados e as melhorias referentes às autoavaliações anteriores no meu Câmpus.",
             "As questões foram facilmente compreendidas."]
Q["desinst"] = ["Há articulação entre missão, visão e valores da UFMS e as políticas de ensino, pesquisa e extensão.",
                "Existem programas e ações vinculadas aos 17 Objetivos do Desenvolvimento Sustentável (ODS).",
                "Existem ações afirmativas de defesa e promoção dos direitos humanos e da igualdade étnico-racial.",
                "Existem ações para incentivo da produção artística, cultural e esportiva."]
Q["capac"] = ["Existe incentivo para participação em cursos de capacitação e desenvolvimento pessoal e profissional.",
              "Existe incentivo para qualificação acadêmica em cursos de graduação e de pós-graduação."]
Q["autoserv"] = ["Busco atualização e participo de atividades (eventos, cursos e demais).",
                 "Acesso com frequência adequada meu e-mail institucional e os canais oficiais.",
                 "Tenho conhecimento dos documentos da UFMS e do curso.",
                 "Contribuo para o desenvolvimento da UFMS.",
                 "Tenho postura ética (respeito à coletividade, observância às normas).",
                 "Tenho atendido e orientado os estudantes."]
Q["ensino"] = ["As disciplinas/atividades oferecidas pelos cursos foram adequadas.",
               "As disciplinas/atividades propiciam experiências inovadoras de aprendizagem.",
               "As disciplinas contribuíram para o desenvolvimento da capacidade de pensar.",
               "Existe acesso à Biblioteca, Laboratórios, AVA e demais recursos.",
               "Os programas e editais das Ações e Projetos de Ensino, Pesquisa e Extensão são adequados.",
               "Houve melhorias na infraestrutura (construções, reformas, aquisições, manutenção) para as aulas.",
               "Houve articulação de ações da pós-graduação com a graduação.",
               "Foram oferecidas oportunidades de internacionalização e mobilidade.",
               "Existe apoio à publicação científica e/ou participação de eventos.",
               "Existe oportunidade para participação em atividades culturais e esportivas."]
TEMA_ENSINO = ["curriculo_ppc", "curriculo_ppc", "curriculo_ppc", "infraestrutura_geral", "pesquisa",
               "infraestrutura_geral", "pos_graduacao", "internacionalizacao", "pesquisa", "eventos_cultura"]
Q["at13"] = ["Existe oportunidade de participação em programas de assistência estudantil.",
             "Foram disponibilizadas ferramentas de acessibilidade aos estudantes.",
             "Existe acompanhamento de egressos."]
T_AT13 = ["assistencia_estudantil", "acessibilidade_inclusao", "egressos"]
Q["at14"] = ["Existe acompanhamento de egressos.",
             "Foram disponibilizadas ferramentas de acessibilidade aos estudantes.",
             "Existe oportunidade de participação em programas de assistência estudantil."]
T_AT14 = ["egressos", "acessibilidade_inclusao", "assistencia_estudantil"]
Q["com"] = ["Foram divulgados, pelos diversos canais de comunicação, ações, serviços e resultados da UFMS.",
            "A Ouvidoria da UFMS contribui para a melhoria da qualidade institucional."]
Q["img_e"] = ["Recomendo a UFMS como um bom lugar para se estudar.",
              "Considero que a UFMS possui prestígio junto à sociedade e contribui para o desenvolvimento do Estado e do Brasil."]
Q["img_s"] = ["Recomendo a UFMS como um bom lugar para se trabalhar.", Q["img_e"][1]]
Q["coord_self"] = ["Divulguei informações e documentos da UFMS e do Curso (PDI, PPI, PDU, regulamentos, PPC).",
                   "Divulguei oportunidades para participação dos estudantes em programas de ensino, pesquisa, extensão e assistência.",
                   "Propus melhorias no curso a partir dos resultados de avaliação institucional.",
                   "Desempenhei adequadamente as funções de gestão e estive disponível no horário de atendimento.",
                   "O Colegiado de Curso desempenhou adequadamente suas funções.",
                   "O NDE desempenhou adequadamente suas funções."]
Q["coord_est"] = ["A Coordenação divulgou informações e documentos da UFMS e do Curso.",
                  "A Coordenação divulgou oportunidades para participação dos estudantes em programas.",
                  "A Coordenação esteve disponível, no horário da UFMS, para atendimento aos estudantes.",
                  "Foram oferecidas oportunidades aos estudantes para atuarem como representantes em órgãos colegiados."]
Q["disc"] = ["Os Planos de Ensino foram apresentados no início das aulas e cumpridos adequadamente.",
             "As bibliografias indicadas estavam disponíveis na Biblioteca física e/ou virtual.",
             "Houve coerência entre os conteúdos/habilidades abordadas e as avaliações.",
             "Os prazos para divulgação de notas e frequência foram cumpridos.",
             "Os docentes apresentaram didática e competência técnica adequadas.",
             "Os docentes foram assíduos e pontuais.",
             "Os docentes estiveram disponíveis para atendimento aos estudantes.",
             "Os docentes tiveram bom relacionamento com os estudantes."]
Q["prof_self"] = ["O Plano de Ensino foi apresentado e cumprido adequadamente.",
                  "Os prazos para divulgação de notas e lançamento das frequências foram cumpridos.",
                  "Apresentei didática e competência técnica adequada.",
                  "Fui assíduo e pontual nas aulas/atividades propostas.",
                  "Tive disponibilidade suficiente para atendimento aos estudantes.",
                  "Tive bom relacionamento com os estudantes."]
Q["est_self6"] = ["Fui atento e participativo nas aulas/atividades.",
                  "Tive dedicação extraclasse aos estudos e atividades disciplinares.",
                  "Fui assíduo e pontual nas aulas/atividades.",
                  "Assimilei adequadamente os conteúdos abordados.",
                  "Tive iniciativa de contato com o(a) docente em caso de dúvidas.",
                  "Tive bom relacionamento com o(a) docente."]
Q["est_self5"] = ["Fui atento e participativo nas aulas/atividades, e me dediquei aos estudos.",
                  "Fui assíduo e pontual nas aulas/atividades.",
                  "Assimilei adequadamente os conteúdos abordados.",
                  "Tive iniciativa de contato com o docente e/ou tutor em caso de dúvidas.",
                  "Tive bom relacionamento com o docente e/ou tutor.",
                  None]
Q["est_ativ"] = ["Busco participar de atividades (eventos, projetos, oficinas e/ou grupos de estudo) da área do curso.",
                 "Tenho habilidade/conhecimento para utilizar as Tecnologias de Informação e Comunicação (TICs).",
                 "Contribuo para o desenvolvimento do curso (participação ativa, publicações, eventos).",
                 "Tenho postura ética nas aulas/atividades.",
                 "Acesso com frequência adequada meu e-mail institucional e os canais oficiais."]
Q["prof_est"] = ["Os estudantes foram atentos e participativos nas aulas/atividades.",
                 "Os estudantes foram assíduos e pontuais nas aulas/atividades.",
                 "Os estudantes tiveram iniciativa de entrar em contato comigo em caso de dúvidas.",
                 "Os estudantes mostraram postura ética.",
                 "Os estudantes assimilaram adequadamente os conteúdos abordados."]

T17TEMA = [("Salas de aula", "salas_aula"), ("Salas de Professores", "condicoes_trabalho"),
           ("Salas administrativas", "condicoes_trabalho"), ("Auditórios", "infraestrutura_geral"),
           ("Instalações sanitárias", "banheiros"), ("Laboratórios de Inform", "laboratorios"),
           ("Acesso à internet", "internet_wifi"), ("Ambiente Virtual", "equipamentos_ti"),
           ("Recursos de comunicação", "comunicacao"), ("Laboratórios, setores", "laboratorios"),
           ("Espaços de convivência", "convivencia_lazer"), ("Espaços esportivos", "espacos_esportivos"),
           ("Espaços de alimentação", "alimentacao"), ("Biblioteca", "biblioteca"), ("Acervo", "biblioteca"),
           ("Segurança", "seguranca"), ("Iluminação", "infraestrutura_geral"),
           ("Acessibilidade", "acessibilidade_inclusao"), ("Limpeza", "limpeza_conservacao"),
           ("Parada de ônibus", "transporte"), ("Estacionamento", "estacionamento"),
           ("Bicicletário", "estacionamento"), ("Condição das vias", "infraestrutura_geral"),
           ("Transporte", "transporte"), ("Telefonia", "equipamentos_ti"), ("SISCAD", "equipamentos_ti"),
           ("SIGPOS", "equipamentos_ti"), ("Atendimento da Secretaria", "atendimento_administrativo")]

def tema_label(lab):
    for pre, t in T17TEMA:
        if lab.startswith(pre):
            return t
    raise SystemExit("tema? " + lab)

# classification: (table, label-prefix) -> (classe, pagina)
CL = {}
def cl(t, labs, c, p):
    for l in labs:
        CL[(t, l)] = (c, p)
cl(17, ["Espaços esportivos", "Espaços de alimentação", "Transporte"], "fragilidade", 33)
cl(8, ["Q1"], "fragilidade", 33)
cl(42, ["Q2"], "fragilidade", 80)
cl(43, ["Laboratórios, setores"], "fragilidade", 81)
cl(49, ["Q2", "Q3"], "fragilidade", 92)
cl(2, ["Q2"], "oportunidade", 35)
cl(5, ["Q2"], "oportunidade", 36)
cl(8, ["Q2"], "oportunidade", 36)
cl(12, ["Q3"], "oportunidade", 37)
cl(12, ["Q4", "Q5", "Q6", "Q7"], "oportunidade", 38)
cl(15, ["Q1", "Q2"], "oportunidade", 39)
cl(17, ["Salas de aula", "Salas administrativas", "Auditórios", "Instalações sanitárias", "Acesso à internet",
        "Laboratórios, setores", "Espaços de convivência"], "oportunidade", 40)
cl(17, ["Segurança", "Iluminação", "Acessibilidade", "Parada de ônibus", "Estacionamento", "Bicicletário",
        "Condição das vias", "Telefonia"], "oportunidade", 41)
cl(18, ["Q1"], "oportunidade", 41)
cl(19, ["Q1"], "oportunidade", 41)
cl(20, ["Q3"], "oportunidade", 54)
cl(28, ["Q1", "Q3"], "oportunidade", 70)
cl(41, ["Q1", "Q2"], "oportunidade", 82)
cl(42, ["Q1", "Q3", "Q4", "Q5"], "oportunidade", 80)
cl(51, ["Acesso à internet"], "oportunidade", 94)
cl(9, ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"], "bem_avaliado", 21)
cl(51, ["Ambiente Virtual", "Biblioteca", "Acervo"], "bem_avaliado", 93)

def classify(t, lab):
    for (tt, pre), v in CL.items():
        if tt == t and lab.startswith(pre):
            return v
    return (None, None)

PCTPOS = {(18, "Q1"): (83.78, 29, "83,78% de avaliações positivas"),
          (18, "Q2"): (86.49, 29, "86,49% de avaliações positivas"),
          (19, "Q1"): (88.0, 30, "88,00% de avaliações positivas"),
          (19, "Q2"): (96.0, 30, "96,00% de avaliações positivas"),
          (11, "Q5"): (100.0, 23, "100% de avaliações positivas"),
          (51, "Biblioteca"): (77.77, 93, "77,77% nos escores 4 e 5")}

# table config: t -> (dimensao, publico, curso, qkey, temas, obs)
CFG = {}
CFG[2] = ("Processo de autoavaliação", "estudantes", None, "proc", ["autoavaliacao_participacao"] * 3, None)
CFG[3] = ("Processo de autoavaliação", "todos", None, "proc", ["autoavaliacao_participacao"] * 3, "Respondentes: servidores (docentes e técnicos).")
DI = ["outro:desenvolvimento_institucional", "sustentabilidade", "acessibilidade_inclusao", "eventos_cultura"]
CFG[5] = ("Políticas de desenvolvimento institucional", "estudantes", None, "desinst", DI, None)
CFG[6] = ("Políticas de desenvolvimento institucional", "todos", None, "desinst", DI, "Respondentes: servidores (docentes e técnicos).")
CFG[7] = ("Políticas de capacitação e qualificação de servidores", "docentes", None, "capac", ["capacitacao_servidores"] * 2, "Respondentes: professores, coordenadores de graduação e diretor.")
CFG[8] = ("Políticas de capacitação e qualificação de servidores", "tecnicos", None, "capac", ["capacitacao_servidores"] * 2, None)
CFG[9] = ("Autoavaliação dos servidores", "docentes", None, "autoserv", ["outro:desempenho_servidor"] * 6, "Respondentes: professores, coordenadores de graduação e diretor.")
CFG[10] = ("Autoavaliação dos servidores", "tecnicos", None, "autoserv", ["outro:desempenho_servidor"] * 5, None)
CFG[11] = ("Políticas de ensino, pesquisa, extensão e internacionalização", "docentes", None, "ensino", TEMA_ENSINO, "Respondentes: professores, coordenadores de curso e diretor.")
CFG[12] = ("Políticas de ensino, pesquisa, extensão e internacionalização", "tecnicos", None, "ensino12", TEMA_ENSINO[3:], None)
Q["ensino12"] = Q["ensino"][3:]
CFG[13] = ("Políticas de atendimento aos estudantes e egressos", "coordenadores", None, "at13", T_AT13, "Respondentes: diretor e coordenadores de curso. Valores idênticos aos da Tabela 14 (ver avisos).")
CFG[14] = ("Políticas de atendimento aos estudantes e egressos", "docentes", None, "at14", T_AT14, None)
CFG[15] = ("Políticas de atendimento aos estudantes e egressos", "tecnicos", None, "at14", T_AT14, None)
CFG[16] = ("Comunicação com a comunidade", "todos", None, "com", ["comunicacao"] * 2, "Respondentes: servidores (docentes e técnicos).")
CFG[17] = ("Infraestrutura física", "todos", None, None, None, "Respondentes: comunidade da unidade.")
CFG[18] = ("Imagem geral da UFMS", "estudantes", None, "img_e", ["imagem_instituicao"] * 2, None)
CFG[19] = ("Imagem geral da UFMS", "todos", None, "img_s", ["imagem_instituicao"] * 2, "Respondentes: servidores (docentes e técnicos).")

COURSES = [(20, "administracao", "est_self6"), (28, "matematica", "est_self5"),
           (36, "medicina_veterinaria", "est_self5"), (44, "psicologia", "est_self6")]
TYPES = [("Coordenação de curso", "coordenadores", "coord_self", ["coordenacao_curso"] * 6),
         ("Coordenação de curso", "estudantes", "coord_est", ["coordenacao_curso"] * 4),
         ("Disciplinas e docentes", "estudantes", "disc", ["ensino_docentes", "biblioteca"] + ["ensino_docentes"] * 6),
         ("Desempenho docente (autoavaliação)", "docentes", "prof_self", ["ensino_docentes"] * 6),
         ("Desempenho estudantil", "estudantes", "EST", ["outro:desempenho_estudantil"] * 6),
         ("Desempenho estudantil", "estudantes", "est_ativ", ["outro:desempenho_estudantil"] * 5),
         ("Desempenho estudantil", "docentes", "prof_est", ["outro:desempenho_estudantil"] * 5),
         ("Infraestrutura do curso", "estudantes", None, None)]
for base, curso, est in COURSES:
    for i, (dim, pub, qk, temas) in enumerate(TYPES):
        if qk == "EST":
            qk = est
        obs = None
        if pub == "coordenadores":
            obs = "Autoavaliação do coordenador do curso."
        CFG[base + i] = (dim, pub, curso, qk, temas, obs)

INFRA_TEMA = [("Laboratórios de Inform", "laboratorios"), ("Acesso à internet", "internet_wifi"),
              ("Ambiente Virtual", "equipamentos_ti"), ("Laboratórios, setores", "laboratorios"),
              ("Biblioteca", "biblioteca"), ("Acervo", "biblioteca")]

indicadores = []
ids = set()
for k in sorted(T, key=int):
    t = int(k)
    tab = T[k]
    dim, pub, curso, qk, temas, obs = CFG[t]
    for j, r in enumerate(tab["rows"]):
        lab = r["label"].strip()
        n = r["nums"]
        if re.fullmatch(r"Q\d+", lab):
            qi = int(lab[1:]) - 1
            qtext = Q[qk][qi]
            pergunta = f"{lab} - {qtext}" if qtext else f"{lab} - (sem enunciado na legenda da tabela)"
            tema = temas[qi]
            rid = f"2024-t{t:02d}-{lab.lower()}"
        else:
            pergunta = lab
            if t == 17:
                tema = tema_label(lab)
            else:
                tema = next(tt for pre, tt in INFRA_TEMA if lab.startswith(pre))
            rid = f"2024-t{t:02d}-{slug(lab)}"
        assert rid not in ids, rid
        ids.add(rid)
        c, cp = classify(t, lab)
        ind = {"id": rid, "dimensao": dim, "tema": tema, "pergunta": pergunta, "publico": pub, "curso": curso,
               "media": num(n[0]), "escala_max": 5, "pct_positivo": None, "pct_negativo": None,
               "distribuicao": {"5": num(n[1]), "4": num(n[2]), "3": num(n[3]), "2": num(n[4]), "1": num(n[5]), "NA": num(n[6])},
               "classificacao_relatorio": c, "tabela": tab["title"].rstrip(), "pagina": r["page"], "trecho": n[0], "origem": "texto"}
        if cp:
            ind["classificacao_fonte_pagina"] = cp
        key = (t, lab if re.fullmatch(r"Q\d+", lab) else None)
        for (pt, pl), (v, pp, tr) in PCTPOS.items():
            if pt == t and lab.startswith(pl):
                ind["pct_positivo"] = v
                ind["fonte_pct_positivo"] = {"pagina": pp, "trecho": tr}
        o = []
        if obs:
            o.append(obs)
        if qk in ("est_self5",) and lab == "Q6":
            o.append("A legenda da tabela só descreve Q1 a Q5, mas a tabela traz seis linhas.")
        if o:
            ind["observacao"] = " ".join(o)
        indicadores.append(ind)

# ---------------- adesao ----------------
def pp(pub, etapa, resp, popu, pct, pag, tr, obs=None, curso=None):
    d = {"publico": pub, "curso": curso, "etapa": etapa, "respondentes": resp, "populacao": popu, "pct": pct,
         "pct_calculado": False, "pagina": pag, "trecho": tr}
    if obs:
        d["observacao"] = obs
    return d

adesao = {
    "total": {"etapa": "2024-1", "respondentes": 136, "populacao": 508, "pct": 26.77, "pagina": 11, "trecho": "26,77",
              "observacao": "Total da unidade na 1ª etapa (2024-1). Na 2ª etapa (2024-2): 120 de 446 (26,91%)."},
    "por_publico": [
        pp("direcao", "2024-1", 1, 1, 100.0, 11, "Diretor", "Diretor: 01 de 01 (100%). Sem coleta em 2024-2."),
        pp("coordenadores", "2024-1", 2, 4, 50.0, 11, "Coordenadores (as) de graduação", "Coordenadores de graduação: 02 de 04 (50%). Sem coleta em 2024-2."),
        pp("docentes", "2024-1", 13, 32, 40.6, 11, "40,6"),
        pp("docentes", "2024-2", 25, 36, 64.4, 11, "64,4", "Percentual impresso 64,4; 25 de 36 corresponde a 69,4% (ver avisos)."),
        pp("estudantes", "2024-1", 111, 453, 24.5, 11, "24,5"),
        pp("estudantes", "2024-2", 95, 410, 23.2, 11, "23,2"),
        pp("tecnicos", "2024-1", 9, 18, 50.0, 11, "Técnicos-administrativos", "Técnicos-administrativos: 9 de 18 (50%). Sem coleta em 2024-2."),
        pp("todos", "2024-1", 136, 508, 26.77, 11, "26,77"),
        pp("todos", "2024-2", 120, 446, 26.91, 11, "26,91"),
    ],
    "por_curso": [],
    "observacao": "Tabela 1 (p. 11) separa as etapas 2024-1 e 2024-2; diretor, coordenadores e técnicos só responderam em 2024-1. Alguns percentuais usam ponto decimal no original (42.6, 23.4, 26.39, 5.45).",
}
for curso, e1, e2 in [("administracao", (72, 169, 42.6, "42.6"), (41, 145, 28.28, "28,28")),
                      ("matematica", (11, 47, 23.4, "23.4"), (8, 36, 22.22, "22,22")),
                      ("medicina_veterinaria", (19, 72, 26.39, "26.39"), (21, 72, 29.17, "29,17")),
                      ("psicologia", (9, 165, 5.45, "5.45"), (25, 157, 15.92, "15,92"))]:
    for et, (r, p_, pc, tr) in (("2024-1", e1), ("2024-2", e2)):
        adesao["por_curso"].append({"curso": curso, "publico": "estudantes", "etapa": et, "respondentes": r,
                                    "populacao": p_, "pct": pc, "pagina": 11, "trecho": tr})

# ---------------- contexto ----------------
numeros = [{"indicador": "cursos_graduacao_presenciais", "curso": None, "valor": 4, "unidade": "cursos", "pagina": 14,
            "trecho": "Em 2024, o Câmpus de Paranaíba ofereceu quatro cursos presenciais"},
           {"indicador": "respostas_abertas_comunidade", "curso": None, "valor": 85, "unidade": "respostas", "pagina": 44,
            "trecho": "Resumo quantitativo das demandas (85 respostas):"}]
DEM = [("quadra_espacos_esportivos", 54, "Quadra poliesportiva / espaços esportivos 54", 63.5, "63,5%"),
       ("restaurante_alimentacao", 41, "41", 48.2, "48,2%"),
       ("iluminacao", 27, "27", 31.8, "31,8%"),
       ("carteiras_mobiliario", 15, "15", 17.6, "17,6%"),
       ("espacos_convivencia", 14, "14", 16.5, "16,5%"),
       ("banheiros", 10, "10", 11.8, "11,8%"),
       ("limpeza", 10, "10", 11.8, "11,8%"),
       ("estacionamento", 10, "10", 11.8, "11,8%"),
       ("manutencao_predial", 9, "9", 10.6, "10,6%"),
       ("auditorio", 7, "7", 8.2, "8,2%"),
       ("infraestrutura_med_veterinaria", 7, "7", 8.2, "8,2%"),
       ("biblioteca_acervo", 7, "7", 8.2, "8,2%")]
for nm, c, trc, pc, trp in DEM:
    numeros.append({"indicador": "mencoes_demanda_" + nm, "curso": None, "valor": c, "unidade": "menções", "pagina": 44,
                    "trecho": trc, "observacao": "Resumo quantitativo das demandas das questões abertas (p. 44)."})
    numeros.append({"indicador": "pct_respostas_demanda_" + nm, "curso": None, "valor": pc, "unidade": "% das respostas",
                    "pagina": 44, "trecho": trp})
AUX = [("auxilio_permanencia", "Auxílio permanência", 41), ("auxilio_emergencial", "Auxílio emergencial", 8),
       ("auxilio_moradia", "Auxílio moradia", 13), ("auxilio_alimentacao", "Auxílio alimentação", 25),
       ("auxilio_creche", "Auxílio creche", 0), ("auxilio_apoiador_pcd", "Auxílio para apoiador a PCD", 2),
       ("bolsa_pibic_pibiti", "Bolsa PIBIC/PIBITI", 4), ("bolsa_extensao", "Bolsa de extensão", 6),
       ("bolsa_monitoria", "Bolsa de monitoria", 0)]
for nm, lab, v in AUX:
    numeros.append({"indicador": "estudantes_com_" + nm, "curso": None, "valor": v, "unidade": "estudantes",
                    "pagina": 14 if nm != "bolsa_monitoria" else 15, "origem": "grafico",
                    "trecho": f"Tabela 4 (valores em imagem), linha '{lab}', coluna Total",
                    "observacao": "Os valores da Tabela 4 não estão no texto extraído do PDF; foram lidos visualmente na página. Fonte do original: SISGBA/UFMS."})

contexto = {
    "cursos_ofertados": ["administracao", "matematica", "medicina_veterinaria", "psicologia"],
    "marcos": [
        {"texto": "Greve docente nacional de cerca de 70 dias (abril a junho) reduziu a participação na avaliação.", "pagina": 10,
         "trecho": "abril e encerrada em junho, que se estendeu por aproximadamente 70 dias e atingiu institutos"},
        {"texto": "A CSA usou ferramentas de Inteligência Artificial para produzir vídeos, imagens e posts de sensibilização.", "pagina": 10,
         "trecho": "o emprego de ferramentas de Inteligência Artificial (IA) na produção e disseminação de conteúdos"},
        {"texto": "A cantina do câmpus ficou fechada em 2024 por problemas licitatórios.", "pagina": 34,
         "trecho": "cantina em 2024 por problemas"},
        {"texto": "O curso de Medicina Veterinária passou de 8 para 10 docentes em 2024.", "pagina": 84,
         "trecho": "o corpo docente, que contava com 8 professores em 2023, passou para 10 docentes em"},
    ],
    "numeros": numeros,
}

# ---------------- acoes planejadas ----------------
def ap(tema, acao, resp, prazo, pag, tr, curso=None, meta=None):
    return {"tema": tema, "curso": curso, "acao": acao, "responsavel": resp, "prazo": prazo, "meta": meta,
            "prioridade": None, "pagina": pag, "trecho": tr}
D = "Direção do Câmpus"
acoes_planejadas = [
    ap("outro:oferta_academica", "Estudar a demanda e a viabilidade de novos cursos de graduação (Biotecnologia, Engenharia Civil, Educação Física) e de pós-graduação", D, "dezembro/2025", 15,
       "(Biotecnologia, Engenharia Civil e Educação Física) e pós-graduação (Residência em Medicina"),
    ap("outro:oferta_academica", "Consolidar o curso de Medicina Veterinária com infraestrutura e corpo docente adequados", D, None, 15,
       "- Consolidar o curso de Medicina Veterinária, garantindo infraestrutura adequada e corpo", curso="medicina_veterinaria"),
    ap("laboratorios", "Concluir a construção do Bloco 4, destinado aos laboratórios especializados de Medicina Veterinária", D, "2º semestre/2025", 15,
       "- Conclusão da construção do Bloco 4 (Edifício CPAR", curso="medicina_veterinaria"),
    ap("laboratorios", "Adquirir mobiliário, equipamentos laboratoriais, climatização e recursos audiovisuais para o Bloco 4", D, "2025", 15,
       "- Aquisição e instalação de mobiliário, equipamentos laboratoriais, sistemas de climatização", curso="medicina_veterinaria"),
    ap("espacos_esportivos", "Construir o Complexo Poliesportivo com quadra coberta (Etapa 01)", "Direção do Câmpus / PROADI", "2º semestre/2025", 15,
       "- Construção do Complexo Poliesportivo com quadra coberta (Etapa 01), visando ampliar as"),
    ap("laboratorios", "Equipar e reformar o Laboratório de Criatividade e Inovação (LABCRIE)", D, "dezembro/2025", 15,
       "- Equipar o Laboratório de Criatividade e Inovação (LABCRIE), incluindo reforma do espaço,"),
    ap("outro:inovacao_empreendedorismo", "Implantar o espaço do Hub Pantanal Inovação e Modelagem Empreendedora (PIME)", D, None, 15,
       "- Implantação do espaço do Hub Pantanal Inovação e Modelagem Empreendedora (PIME),"),
    ap("infraestrutura_geral", "Construir subestação elétrica dedicada ao Bloco 4", D, None, 15,
       "Construção de subestação elétrica dedicada ao Bloco 4, garantindo estabilidade energética para os"),
    ap("curriculo_ppc", "Revisar os PPCs para o módulo de 15 semanas e as diretrizes do PDI 2025-2030", D, "outubro/2025", 15,
       "- Revisar os Projetos Pedagógicos dos Cursos (PPCs) para alinhamento ao módulo de 15"),
    ap("evasao_permanencia", "Identificar estudantes com pendências mínimas para apoiar a integralização curricular", D, "ação contínua ao longo de 2025", 15,
       "- Identificar estudantes com pendências mínimas para apoiar o processo de integralização"),
    ap("evasao_permanencia", "Ampliar tutoria e monitoria em disciplinas com altas taxas de reprovação", D, "março e agosto/2025", 15,
       "- Ampliar ações de tutoria e monitoria em disciplinas com altas taxas de reprovação, como"),
    ap("autoavaliacao_participacao", "Promover orientação acadêmica sobre o papel das avaliações institucionais (SINAES, ENADE)", D, "junho e outubro/2025", 15,
       "- Promover ações de orientação acadêmica sobre o papel estratégico das avaliações"),
    ap("egressos", "Lançar a campanha \"Sou Egresso UFMS\" e enviar convites de cadastro no Portal de Egressos após as colações de grau", "SECAC e CPAR/COAC", "agosto e dezembro/2025", 16,
       "- Implementar campanha \"Sou Egresso UFMS\" e enviar convites para cadastro no Portal de"),
    ap("ensino_docentes", "Elaborar questionário padrão no Moodle para avaliar a satisfação discente em disciplinas EaD", D, "junho/2025", 16,
       "- Elaborar questionário padrão no Moodle para avaliação da satisfação discente em"),
    ap("capacitacao_servidores", "Estimular a participação de docentes e técnicos em capacitações (Capacita UFMS, PDP, Semana Pedagógica)", D, "ação contínua ao longo de 2025", 16,
       "- Estimular a participação de servidores (docentes e técnico-administrativos) em ações de"),
    ap("capacitacao_servidores", "Atualizar o banco de talentos da unidade", D, "janeiro/2025", 16,
       "- Atualizar o banco de talentos da unidade, identificando competências e necessidades de"),
    ap("gestao_direcao", "Realizar diagnóstico interno de governança do câmpus, com plano de melhoria", D, "julho/2025", 16,
       "- Realizar diagnóstico interno de governança do Câmpus de Paranaíba por meio de"),
    ap("sustentabilidade", "Implantar coleta seletiva nas instalações do câmpus", D, "agosto/2025", 16,
       "- Implementar coleta seletiva em 50% das instalações do Câmpus de Paranaíba, como parte", meta="50% das instalações"),
    ap("sustentabilidade", "Oferecer curso de extensão sobre Sustentabilidade e Responsabilidade Social aberto à comunidade", D, "junho/2025", 16,
       "- Promover curso de extensão sobre \"Sustentabilidade e Responsabilidade Social\" aberto à"),
    ap("acessibilidade_inclusao", "Executar obras prioritárias de acessibilidade (rampas, banheiros adaptados, piso tátil)", D, "dezembro/2025", 16,
       "- Executar 25% das obras de adequação de acessibilidade prioritárias (rampas, banheiros", meta="25% das obras prioritárias"),
    ap("comunicacao", "Lançar o Informativo CPAR, boletim digital mensal", D, "abril/2025", 16,
       "- Lançar o \"Informativo CPAR\", boletim digital mensal com as principais ações, conquistas e"),
    ap("imagem_instituicao", "Divulgar os cursos de graduação em escolas públicas e privadas da região", D, "setembro e outubro/2025", 16,
       "- Realizar campanhas de divulgação dos cursos de graduação nas escolas públicas e privadas"),
    ap("assistencia_estudantil", "Divulgar os meios de ingresso (Passe, Vestibular, Sisu) e os auxílios da Assistência Estudantil", D, "setembro e outubro/2025", 16,
       "- Divulgar amplamente os meios de ingresso na UFMS (Passe, Vestibular e Sisu) e os auxílios"),
    ap("egressos", "Pedir às coordenações de curso uma ferramenta de acompanhamento de egressos", D, "2025", 34,
       "esforço adicional das coordenações"),
    ap("alimentacao", "Regularizar o contrato da cantina para reabrir, pedir à SECAE estudo de viabilidade de Restaurante Universitário e avaliar ampliar a copa", "Direção do Câmpus / SECAE", "2025-2026", 34,
       "regularização do contrato da cantina"),
    ap("transporte", "Manter articulação com o poder público municipal por transporte coletivo, pedir à SECAE uma política de carona solidária e buscar transporte complementar com a Reitoria", D, "ação contínua", 35,
       "uma política de carona solidária"),
    ap("capacitacao_servidores", "Ampliar a divulgação do PDP e do Capacita UFMS aos técnicos, liberar horário quando possível e levantar necessidades de capacitação dos técnicos", D, "ação contínua ao longo de 2025", 35,
       "Pessoas (PDP) e dos programas do"),
    ap("infraestrutura_geral", "Pedir à PROADI ampliação e modernização da iluminação externa", "Direção do Câmpus / PROADI", "2025", 42,
       "PROADI providências para ampliação e"),
    ap("infraestrutura_geral", "Pedir revisão do contrato de manutenção predial e agilizar consertos com PROADI e AGETIC", D, None, 42,
       "revisão do contrato de manutenção predial"),
    ap("salas_aula", "Substituir aos poucos os aparelhos de ar-condicionado de janela por splits", D, "2025 (depende de aprovação orçamentária)", 42,
       "janela por splits. Aguarda-se aprovação"),
    ap("internet_wifi", "Pedir à AGETIC avaliação técnica e ampliação da banda de internet", "Direção do Câmpus / AGETIC", None, 42,
       "A direção solicitou à AGETIC avaliação"),
    ap("infraestrutura_geral", "Avaliar ampliação ou construção de novo auditório", D, "médio prazo", 42,
       "construção de novo auditório no"),
    ap("limpeza_conservacao", "Pedir à PROADI mais funcionários terceirizados de limpeza", "Direção do Câmpus / PROADI", None, 43,
       "solicitou à PROADI ampliação do quadro de"),
    ap("condicoes_trabalho", "Criar espaço de convivência e alimentação para servidores e espaço para a equipe de limpeza", D, None, 43,
       "espaço adequado para convivência e"),
    ap("laboratorios", "Dialogar com a PROADI para ampliar a infraestrutura específica de Medicina Veterinária", "Direção do Câmpus / PROADI", None, 43,
       "está em diálogo com PROADI para viabilizar", curso="medicina_veterinaria"),
    ap("infraestrutura_geral", "Pedir avaliação do sistema elétrico e instalação de mais tomadas nas salas", "Direção do Câmpus / PROADI", None, 43,
       "tomadas adicionais nas salas de aula."),
    ap("estacionamento", "Ampliar o bicicletário", D, "2025", 43,
       "no planejamento a ampliação do bicicletário"),
    ap("seguranca", "Pedir à PROADI estudo de câmeras de monitoramento e mais postos de vigilância", "Direção do Câmpus / PROADI", None, 43,
       "câmeras e ampliação de postos de vigilância."),
    ap("infraestrutura_geral", "Pedir manutenção dos bebedouros e possível compra de novos", "Direção do Câmpus / PROADI", None, 43,
       "A Direção solicitou à PROADI manutenção e"),
    ap("laboratorios", "Pedir à AGETIC ampliação do laboratório de informática; estudar laboratório móvel", "Direção do Câmpus / AGETIC", None, 43,
       "análise a proposta de laboratório móvel."),
    ap("assistencia_estudantil", "Encaminhar à PROAES pedido de ampliação dos auxílios estudantis no CPAR", D, None, 43,
       "A Direção encaminhará à PROAES a"),
    ap("equipamentos_ti", "Substituir projetores com mau funcionamento", D, "2025", 43,
       "aquisições para 2025 a substituição dos"),
    ap("convivencia_lazer", "Avaliar com PROAES e SECAE a criação de espaço de acolhimento infantil (brinquedoteca)", D, None, 44,
       "espaço de acolhimento infantil no campus."),
    ap("comunicacao", "Divulgar com apoio da CSA as melhorias feitas a partir da avaliação (reuniões, e-mails, redes sociais)", "Direção do Câmpus / CSA", None, 44,
       "Solicito apoio da CSA para divulgar as melhorias realizadas"),
    # Administração
    ap("outro:desempenho_estudantil", "Usar tecnologia para formar grupos de estudo e oferecer atividades aos fins de semana", "Coordenação de Administração", None, 55,
       "Utilizar a tecnologia da informação para", curso="administracao"),
    ap("equipamentos_ti", "Oferecer curso rápido de nivelamento em informática", "Coordenação de Administração", None, 56,
       "Oferecer um curso rápido de nivelamento", curso="administracao"),
    ap("pesquisa", "Incentivar alunos que publiquem artigos científicos com professores", "Coordenação de Administração", None, 56,
       "Oferecer um incentivo aos alunos que", curso="administracao"),
    ap("internet_wifi", "Melhorar a qualidade do sinal de internet para os alunos", "Coordenação de Administração", None, 56,
       "disponibilizado aos alunos", curso="administracao"),
    ap("laboratorios", "Professores agendarem espaços fora da sala de aula para atividades extraclasse", "Coordenação de Administração", None, 56,
       "Cada professor agendar, sempre que", curso="administracao"),
    ap("ensino_docentes", "Incentivar a leitura de livros desde os primeiros anos do curso", "Coordenação de Administração", None, 55,
       "1- Incentivar a leitura de livros (de acordo com as áreas)", curso="administracao"),
    ap("ensino_docentes", "Implantar ações para desenvolver competências socioemocionais", "Coordenação de Administração", None, 55,
       "2- Implantar ações que contribuam para o desenvolvimento de competências", curso="administracao"),
    ap("estagio", "Oferecer ao menos 2 visitas técnicas anuais a empresas", "Coordenação de Administração", None, 55,
       "3- Oferecer, pelo menos, 2 visitas técnicas anuais", curso="administracao", meta="2 visitas técnicas por ano"),
    # Matemática
    ap("coordenacao_curso", "Fortalecer a comunicação com os discentes por e-mail e WhatsApp e manter a página do curso atualizada", "Coordenação de Matemática", None, 70,
       "Fortalecer a comunicação com os", curso="matematica"),
    ap("coordenacao_curso", "Promover reuniões periódicas com os docentes para propor melhorias apontadas nas avaliações", "Coordenação de Matemática", None, 70,
       "Promover reuniões periódicas com", curso="matematica"),
    ap("outro:desempenho_estudantil", "Informar sobre eventos da área, incentivar iniciação científica e propor rodas de conversa", "Coordenação de Matemática", None, 70,
       "acadêmicos sobre eventos da área.", curso="matematica"),
    ap("equipamentos_ti", "Incentivar o uso das TICs com aulas dinâmicas no laboratório de informática", "Coordenação de Matemática", None, 70,
       "as TICs por meio de aulas dinâmicas,", curso="matematica"),
    ap("outro:desempenho_estudantil", "Incentivar o envolvimento dos acadêmicos em projetos, eventos e representação", "Coordenação de Matemática", None, 70,
       "acadêmicos em projetos, eventos e", curso="matematica"),
    ap("infraestrutura_geral", "Encaminhar à direção as demandas de internet e de laboratórios", "Coordenação de Matemática", None, 71,
       "Encaminhar para a direção", curso="matematica"),
    ap("equipamentos_ti", "Organizar cursos de programação e de softwares ligados ao curso", "Coordenação de Matemática", None, 67,
       "docente, poderia organizar cursos de programação em alguma linguagem e o ensino de softwares", curso="matematica"),
    # Medicina Veterinária
    ap("outro:desempenho_estudantil", "Incentivar a participação em eventos e criar grupos de WhatsApp por turma para divulgação", "Coordenação de Medicina Veterinária", None, 82,
       "Promover maior incentivo a participação dos", curso="medicina_veterinaria"),
    ap("equipamentos_ti", "Divulgar cursos de TICs e estimular atividades que exijam seu uso nas disciplinas", "Coordenação de Medicina Veterinária", None, 82,
       "Localizar, divulgar e incentivar a participação", curso="medicina_veterinaria"),
    ap("outro:desempenho_estudantil", "Pedir aos docentes controle mais rigoroso da frequência", "Coordenação de Medicina Veterinária", None, 83,
       "Solicitar aos docentes um controle mais", curso="medicina_veterinaria"),
    ap("outro:desempenho_estudantil", "Estimular os estudantes a procurar os docentes em caso de dúvidas", "Coordenação de Medicina Veterinária", None, 83,
       "Estimular e demonstrar a abertura para o", curso="medicina_veterinaria"),
    ap("evasao_permanencia", "Pedir grupos de estudo aos docentes e mais bolsas de monitoria ao câmpus", "Coordenação de Medicina Veterinária", None, 83,
       "aumento da quantidade de bolsas monitoria", curso="medicina_veterinaria"),
    ap("internet_wifi", "Pedir à direção melhoria do sinal e verificar o acesso à rede eduroam", "Coordenação de Medicina Veterinária", None, 83,
       "Solicitar à direção melhorias na qualidade do", curso="medicina_veterinaria"),
    ap("biblioteca", "Treinar os alunos no uso do acervo virtual", "Coordenação de Medicina Veterinária", None, 83,
       "necessário apenas promover treinamento dos", curso="medicina_veterinaria"),
    # Psicologia
    ap("equipamentos_ti", "Organizar oficinas sobre o uso das TICs", "Coordenação de Psicologia", None, 96,
       "Organizar oficinas, em parceria com a equipe do", curso="psicologia"),
    ap("infraestrutura_geral", "Encaminhar à direção as demandas de laboratórios, internet e acervo", "Coordenação de Psicologia", None, 97,
       "As demandas são encaminhadas à Direção e ao", curso="psicologia"),
]

# ---------------- acoes acompanhadas ----------------
def aa(tema, acao, ano, status, det, pag, tr, curso=None):
    return {"tema": tema, "curso": curso, "acao": acao, "ano_origem": ano, "status": status, "detalhe": det,
            "pagina": pag, "trecho": tr}
acoes_acompanhadas = [
    aa("egressos", "Política de acompanhamento de egressos (fragilidade de 2022)", 2022, "concluida",
       "Quadro 2 marca como Realizada; convites de cadastro e campanha Sou Egresso previstos a partir de 2025.", 33, "Na UFMS há uma política de"),
    aa("espacos_esportivos", "Complexo Poliesportivo com quadra coberta", 2023, "em_andamento",
       "Obra em execução, com previsão de conclusão no 2º semestre de 2025.", 34, "Em execução. A obra do Complexo"),
    aa("alimentacao", "Cantina, Restaurante Universitário e copa", 2023, "em_andamento",
       "Aguarda definição orçamentária para RU; direção trabalha na regularização da cantina.", 34, "Em andamento. Aguarda-se definição"),
    aa("transporte", "Transporte coletivo até o câmpus", 2023, "em_andamento",
       "Demandas reiteradas ao poder público municipal; SECAE avalia carona solidária.", 34, "Em andamento. As demandas foram"),
    aa("autoavaliacao_participacao", "Divulgar resultados da autoavaliação por e-mail e redes sociais", 2023, "em_andamento",
       "A CSA divulgou nas redes, mas não foi às salas por causa da greve.", 35, "A CSA no ano"),
    aa("eventos_cultura", "Melhorar a comunicação de editais culturais e esportivos aos servidores", 2023, "em_andamento",
       "Editais de interesse são encaminhados diariamente à comunidade.", 36, "diariamente"),
    aa("infraestrutura_geral", "Manutenções preventivas estruturais, hidráulicas e elétricas", 2023, "sem_informacao",
       "O quadro só registra a expectativa de solução em 2024.", 37, "espera que par"),
    aa("pos_graduacao", "MBA em Agronegócio em parceria entre Administração e Medicina Veterinária", 2023, "em_andamento",
       "Proposta de elaboração do MBA para 2024.", 37, "concebendo um MBA em Agronegócio."),
    aa("infraestrutura_geral", "Ampliação estrutural e compra de equipamentos", 2023, "em_andamento",
       "Equipamentos para Medicina Veterinária, camionete, aparelhos de ar-condicionado e 97 carteiras novas.", 37, "97 carteiras universitárias novas, com"),
    aa("egressos", "Ferramenta de acompanhamento de egressos pelas coordenações", 2023, "concluida",
       "Quadro 3 registra como Realizado.", 39, "uma ferramenta para acompanhamento"),
    aa("acessibilidade_inclusao", "Apoio a estudantes com deficiência (apoiadores, Libras, assistência social)", 2023, "em_andamento",
       "Prédio precisa de ajustes; apoio humano contratado por edital.", 39, "Contrata-se apoiadores por meio de"),
    aa("salas_aula", "Melhorias tecnológicas nas salas de aula", 2023, "em_andamento",
       "Demanda solicitada à pró-reitoria.", 40, "Temos salas de aulas suficientes para"),
    aa("internet_wifi", "Aumentar a velocidade da internet", 2023, "nao_iniciada",
       "Houve evolução, mas a melhoria ainda será solicitada.", 40, "Houve uma evolução na velocidade, mas"),
    aa("laboratorios", "Prédio com novos laboratórios", 2023, "em_andamento",
       "Prédio em construção.", 40, "um prédio com vários laboratórios."),
    aa("convivencia_lazer", "Espaços de convivência", 2023, "nao_iniciada",
       "Demanda a ser encaminhada à PROADI e à PROGEP.", 40, "Não temos no CPAR. Demanda a ser"),
    aa("seguranca", "Mais um vigilante no período noturno", 2023, "nao_iniciada",
       "Pedido feito em 2023 não foi atendido por questões orçamentárias; será solicitado novamente.", 41, "Precisamos de mais um vigilante no"),
    aa("infraestrutura_geral", "Melhorias na iluminação", 2023, "em_andamento",
       "Solicitado.", 41, "Precisamos de melhorias na iluminação,"),
    aa("acessibilidade_inclusao", "Avaliação técnica de acessibilidade das edificações pela PROADI", 2023, "nao_iniciada",
       "A solicitar à PROADI.", 41, "Precisa de melhorias. A PROADI precisa"),
    aa("transporte", "Política de carona amiga entre servidores e alunos", 2023, "proposta",
       "Sugestão para a SECAE.", 41, "de carona amigo."),
    aa("estacionamento", "Cobertura do estacionamento", 2023, "concluida",
       "Cobertura para veículos oficiais e vagas de pessoas com deficiência e idosos; falta ampliar.", 41, "O estacionamento recebeu cobertura"),
    aa("estacionamento", "Cobertura do bicicletário", 2023, "concluida", "Realizado.", 41, "Recebeu cobertura"),
    aa("transporte", "Pedidos de transporte público à Prefeitura e à Câmara Municipal", 2023, "concluida",
       "Pedidos feitos; ainda não há transporte público.", 41, "Prefeitura e a Câmara Municipal"),
    aa("imagem_instituicao", "Comunicação institucional da AGECOM e pesquisa de clima organizacional da PROGEP", 2023, "proposta",
       "Sugestões a encaminhar.", 41, "Sugiro que a AGECOM produza uma"),
    aa("outro:desempenho_estudantil", "Projetos de ensino, pesquisa e extensão e palestras para envolver os discentes", 2024, "concluida",
       "Projetos nos três eixos e palestras sobre empreendedorismo, marketing e gestão da produção.", 54, "palestras voltadas a", curso="administracao"),
    aa("comunicacao", "Grupo de recados para divulgar ações do curso aos alunos", 2024, "em_andamento",
       "Uso efetivo de grupo de recados com links para a página do curso.", 54, "Utilização efetiva de", curso="administracao"),
    aa("coordenacao_curso", "Manter a página da Matemática no site do CPAR atualizada", 2024, "concluida",
       "Página atualizada com todas as informações.", 68, "A área da Matemática no site", curso="matematica"),
    aa("coordenacao_curso", "Reuniões periódicas com docentes e levantamento do perfil dos discentes", 2024, "concluida",
       "Realizada.", 68, "periódicas com os docentes do", curso="matematica"),
    aa("ensino_docentes", "Novas metodologias de ensino (sala de aula invertida, Método 300)", 2024, "em_andamento",
       "Em estudo.", 68, "como Sala de aula invertida", curso="matematica"),
    aa("outro:desempenho_estudantil", "Incentivar estudantes a procurarem os docentes", 2024, "em_andamento",
       "Em andamento.", 68, "procurarem os docentes", curso="matematica"),
    aa("equipamentos_ti", "Aulas dinâmicas com TICs no laboratório de informática", 2024, "em_andamento",
       "Em andamento.", 69, "Incentivar os discentes a", curso="matematica"),
    aa("outro:desempenho_estudantil", "Grupo de WhatsApp com líderes de turma e divulgação de eventos e projetos", 2023, "concluida",
       "Grupo implantado e descrito como excelente meio de comunicação.", 96, "O grupo de whatsapp", curso="psicologia"),
    aa("condicoes_trabalho", "Contratar mais um técnico de laboratório", 2023, "concluida",
       "Contratação efetivada ao longo de 2024.", 84, "de laboratório adicional foi atendida", curso="medicina_veterinaria"),
]

# ---------------- realizacoes ----------------
def re_(tema, texto, pag, tr, curso=None):
    return {"tema": tema, "curso": curso, "texto": texto, "pagina": pag, "trecho": tr}
realizacoes = [
    re_("autoavaliacao_participacao", "Uso inédito de Inteligência Artificial para produzir vídeos, imagens e posts da campanha de avaliação", 10,
        "o emprego de ferramentas de Inteligência Artificial (IA) na produção e disseminação de conteúdos"),
    re_("estacionamento", "Cobertura no estacionamento para veículos oficiais e vagas de pessoas com deficiência e idosos", 41, "O estacionamento recebeu cobertura"),
    re_("estacionamento", "Cobertura do bicicletário", 41, "Recebeu cobertura"),
    re_("salas_aula", "97 carteiras universitárias novas", 37, "97 carteiras universitárias novas, com"),
    re_("infraestrutura_geral", "Camionete zero quilômetro para o câmpus", 37, "- Conseguimos uma camionete zero km"),
    re_("infraestrutura_geral", "Novos aparelhos de ar-condicionado de 60 mil BTUs", 37, "- Conseguimos alguns aparelhos de ar"),
    re_("condicoes_trabalho", "Contratação de técnico de laboratório para Medicina Veterinária", 84, "de laboratório adicional foi atendida", curso="medicina_veterinaria"),
    re_("ensino_docentes", "Corpo docente de Medicina Veterinária passou de 8 para 10 professores", 84, "passou para 10 docentes em", curso="medicina_veterinaria"),
    re_("extensao", "Projetos de ensino, pesquisa e extensão e palestras sobre empreendedorismo, marketing e gestão da produção", 54, "palestras voltadas a", curso="administracao"),
    re_("comunicacao", "Grupo de WhatsApp com líderes de turma para comunicação com a coordenação", 96, "O grupo de whatsapp", curso="psicologia"),
    re_("coordenacao_curso", "Reuniões didáticas com todos os professores do curso mantidas em 2024", 69,
        "No ano de 2024, a coordenação manteve as reuniões didáticas com todos os professores", curso="matematica"),
]

# ---------------- potencialidades / fragilidades ----------------
def po(tema, texto, ev, pag, curso=None):
    return {"tema": tema, "curso": curso, "texto": texto, "evidencia": ev, "pagina": pag}
potencialidades = [
    po("imagem_instituicao", "Estudantes recomendam a UFMS como bom lugar para estudar e reconhecem seu prestígio.", "Médias 4,41 e 4,53, com 83,78% e 86,49% de avaliações positivas (Tabela 18).", 29),
    po("imagem_instituicao", "Servidores recomendam a UFMS como lugar para trabalhar e reconhecem sua relevância social.", "Médias 4,36 e 4,76, com 88% e 96% de avaliações positivas (Tabela 19).", 30),
    po("equipamentos_ti", "Recursos tecnológicos e sistemas institucionais são bem avaliados pela comunidade.", "E-mail 4,43, SISCAD 4,42, AVA 4,32, SIGPOS 4,32 (Tabela 17).", 28),
    po("atendimento_administrativo", "Atendimento da Secretaria Acadêmica com avaliação positiva.", "Média 4,08 (Tabela 17).", 28),
    po("condicoes_trabalho", "Salas de professores e laboratórios de informática bem avaliados.", "Médias 4,22 e 4,13 (Tabela 17).", 28),
    po("autoavaliacao_participacao", "Estratégias de sensibilização com IA tornaram a campanha mais atrativa; meios de comunicação foram bem avaliados.", "Tabelas 2 e 3; servidores deram 4,52 aos meios de comunicação.", 99),
    po("outro:desempenho_servidor", "Professores, coordenadores e diretor se autoavaliam de forma muito positiva, inclusive em postura ética.", "Médias de 4,62 a 5,00, todas classificadas como bem avaliadas (Tabela 9).", 21),
    po("pesquisa", "Docentes avaliam muito bem os programas e editais de ensino, pesquisa e extensão.", "Q5 com média 4,81 e 100% de avaliações positivas (Tabela 11).", 23),
    po("egressos", "Acompanhamento de egressos deixou de ser fragilidade e passou a oportunidade de melhoria.", "Evolução desde o ciclo 2022 (Quadro 2).", 100),
    po("biblioteca", "Em Administração, AVA e Biblioteca tiveram as melhores médias da infraestrutura do curso.", "AVA 4,89 e Biblioteca 4,52 (Tabela 27).", 52, "administracao"),
    po("ensino_docentes", "Em Administração, as respostas abertas dos estudantes foram predominantemente elogiosas aos docentes.", "Elogios à didática, clareza e respeito dos professores.", 52, "administracao"),
    po("ensino_docentes", "Em Matemática, todos os registros abertos dos estudantes sobre os docentes foram elogiosos.", "Sem críticas à atuação pedagógica.", 66, "matematica"),
    po("ensino_docentes", "Em Medicina Veterinária, houve elogios expressivos à didática e aos materiais de vários docentes.", "Respostas dissertativas dos discentes.", 81, "medicina_veterinaria"),
    po("condicoes_trabalho", "Medicina Veterinária ampliou o quadro: técnico de laboratório contratado e docentes passaram de 8 para 10.", "Seção Corpo Docente.", 84, "medicina_veterinaria"),
    po("equipamentos_ti", "Em Psicologia, AVA, Biblioteca e acervo estão na faixa de bem avaliados.", "AVA 4,43, Biblioteca 3,89 (77,77% nos escores 4 e 5), acervo 4,13 (Tabela 51).", 93, "psicologia"),
    po("coordenacao_curso", "Em Psicologia, a coordenação relata que a comunidade percebeu as melhorias e itens antes frágeis viraram pontos positivos.", "Resposta da coordenação.", 97, "psicologia"),
]
def fr(tema, texto, ev, grav, pag, curso=None):
    return {"tema": tema, "curso": curso, "texto": texto, "evidencia": ev, "gravidade": grav, "pagina": pag}
F, O = "fragilidade", "oportunidade_de_melhoria"
fragilidades = [
    fr("espacos_esportivos", "O câmpus não tem quadra nem espaços esportivos; é a pior nota do relatório e fragilidade recorrente.", "Média 1,46 com 60,29% de discordância total (Tabela 17); 54 menções nas questões abertas.", F, 33),
    fr("alimentacao", "Espaços de alimentação insuficientes, sem RU e com a cantina fechada em 2024.", "Média 2,50 (Tabela 17); 41 menções a RU/alimentação.", F, 33),
    fr("transporte", "Falta transporte público até o câmpus.", "Média 2,91 (Tabela 17).", F, 33),
    fr("capacitacao_servidores", "Técnicos-administrativos percebem pouco incentivo para capacitação e desenvolvimento profissional.", "Q1 da Tabela 8, média 2,89 (nova fragilidade).", F, 33),
    fr("capacitacao_servidores", "Incentivo à qualificação acadêmica dos técnicos é oportunidade de melhoria.", "Q2 da Tabela 8, média 3,50.", O, 36),
    fr("infraestrutura_geral", "Iluminação do câmpus precisa melhorar, sobretudo à noite.", "Média 3,03 (Tabela 17); 27 menções.", O, 41),
    fr("banheiros", "Instalações sanitárias com avaliação baixa.", "Média 3,24 (Tabela 17).", O, 40),
    fr("convivencia_lazer", "Faltam espaços de convivência no câmpus.", "Média 3,18 (Tabela 17).", O, 40),
    fr("internet_wifi", "Internet do câmpus ainda insuficiente.", "Média 3,44 (Tabela 17).", O, 40),
    fr("laboratorios", "Laboratórios e ambientes para atividades práticas precisam melhorar.", "Média 3,47 (Tabela 17).", O, 40),
    fr("infraestrutura_geral", "Auditório pequeno para as demandas do câmpus.", "Média 3,60 (Tabela 17).", O, 40),
    fr("salas_aula", "Salas de aula precisam de melhorias tecnológicas e de mobiliário.", "Média 3,60 (Tabela 17).", O, 40),
    fr("infraestrutura_geral", "Melhorias na infraestrutura para as aulas avaliadas como insuficientes por técnicos e docentes.", "Técnicos 3,00 (Tabela 12); docentes 3,44 (Tabela 11).", O, 37),
    fr("autoavaliacao_participacao", "Divulgação dos resultados de avaliações anteriores pouco percebida pelos estudantes.", "Q2 da Tabela 2, média 3,56, com 26,13% de NA/NQR/NSR.", O, 35),
    fr("autoavaliacao_participacao", "Baixa participação dos estudantes segue como principal desafio do processo avaliativo.", "Adesão discente de 24,5% (2024-1) e 23,2% (2024-2), Tabela 1.", None, 99),
    fr("laboratorios", "Em Administração, laboratórios e ambientes para atividades práticas têm sérias deficiências.", "Média 3,36 e apenas 8% de concordância total (Tabela 27).", None, 52, "administracao"),
    fr("internet_wifi", "Em Administração, insatisfação com a conectividade.", "Acesso à internet com média 4,00, mas só 24% de concordância total (Tabela 27).", None, 52, "administracao"),
    fr("coordenacao_curso", "Em Matemática, divulgação de documentos e proposição de melhorias pela coordenação são oportunidades de melhoria.", "Quadro 8, itens com média 3,0 (Tabela 28).", O, 70, "matematica"),
    fr("outro:desempenho_estudantil", "Em Matemática, baixo envolvimento dos estudantes em atividades do curso e na semana acadêmica.", "Avaliação da coordenação.", None, 67, "matematica"),
    fr("infraestrutura_geral", "Em Matemática, internet e laboratórios para atividades práticas tiveram as menores médias.", "Internet 3,18 e laboratórios 3,20 (Tabela 35).", None, 66, "matematica"),
    fr("outro:desempenho_estudantil", "Em Medicina Veterinária, professores apontam baixa assiduidade e pontualidade dos estudantes.", "Q2 da Tabela 42, média 2,85, única fragilidade do grupo.", F, 80, "medicina_veterinaria"),
    fr("laboratorios", "Medicina Veterinária funciona em laboratórios provisórios enquanto o prédio definitivo é construído.", "Média 3,45 (Tabela 43).", F, 81, "medicina_veterinaria"),
    fr("biblioteca", "Em Medicina Veterinária, a biblioteca é carente de exemplares do curso.", "Acervo com média 3,56 (Tabela 43); licitações sem propostas.", None, 83, "medicina_veterinaria"),
    fr("outro:desempenho_estudantil", "Em Psicologia, uso de tecnologias e contribuição dos estudantes para o curso são as fragilidades mais acentuadas entre os cursos.", "Q2 2,75 e Q3 2,88 (Tabela 49).", F, 92, "psicologia"),
    fr("laboratorios", "Em Psicologia, laboratórios e ambientes para atividades práticas são o item mais crítico da infraestrutura do curso.", "Média 2,80 com 44,44% de NA/NQR/NSR (Tabela 51).", None, 94, "psicologia"),
    fr("internet_wifi", "Em Psicologia, o acesso à internet é oportunidade de melhoria.", "Média 3,22 (Tabela 51).", O, 94, "psicologia"),
]

def fa(tema, pub, par, tom, pag, curso=None):
    return {"tema": tema, "publico": pub, "curso": curso, "parafrase": par, "tom": tom, "pagina": pag}
falas = [
    fa("imagem_instituicao", "estudantes", "Estudantes dizem ter orgulho da UFMS e a veem como a melhor universidade da região.", "elogio", 30),
    fa("espacos_esportivos", "todos", "A comunidade pede com insistência uma quadra; sem ela, a atlética e os grupos esportivos não têm onde treinar.", "critica", 30),
    fa("alimentacao", "estudantes", "Quem estuda em período integral ou à noite pede um restaurante universitário; a cantina foi vista como pequena e cara.", "critica", 30),
    fa("infraestrutura_geral", "estudantes", "Estudantes relatam dificuldade e insegurança para circular à noite por falta de iluminação.", "critica", 30),
    fa("salas_aula", "todos", "Carteiras pequenas e ar-condicionado barulhento atrapalham as aulas; sugerem trocar por splits.", "sugestao", 30),
    fa("internet_wifi", "todos", "A internet do câmpus foi descrita como fraca e instável.", "critica", 31),
    fa("biblioteca", "estudantes", "Alunos do noturno pedem que a biblioteca funcione depois das 17h.", "sugestao", 31),
    fa("condicoes_trabalho", "todos", "Servidores relatam sobrecarga pela falta de técnicos e de terceirizados de limpeza e vigilância.", "critica", 31),
    fa("transporte", "estudantes", "Não há ônibus até o câmpus nem calçadas no entorno, e estudantes andam pela avenida.", "critica", 32),
    fa("atendimento_administrativo", "estudantes", "Estudantes reclamam de demora nas respostas sobre editais e de informações que chegam tarde.", "critica", 32),
    fa("laboratorios", "todos", "Em Medicina Veterinária, pedem a conclusão do bloco do curso, fazenda-escola e centro cirúrgico.", "sugestao", 31, "medicina_veterinaria"),
    fa("ensino_docentes", "estudantes", "Estudantes de Administração elogiam a didática e o respeito de professores do curso.", "elogio", 52, "administracao"),
    fa("curriculo_ppc", "estudantes", "Estudantes de Matemática se preocupam com o aumento de disciplinas a distância.", "critica", 67, "matematica"),
    fa("curriculo_ppc", "estudantes", "Em Psicologia, houve quem achasse cansativas as aulas de quatro horas seguidas e sugerisse voltar à carga anterior.", "sugestao", 95, "psicologia"),
]

cursos = [
    {"curso": "administracao", "nome_exibicao": "Administração - Bacharelado",
     "indicadores_externos": [{"indicador": "guia_da_faculdade", "ano_ref": None, "valor": 4, "pagina": 57,
                               "trecho": "Nota 4, considerado como resultado satisfatório.",
                               "observacao": "Avaliação externa privada (Guia da Faculdade); ano não informado. ENADE previsto para 2025."}],
     "numeros": [],
     "resumo": "Coordenação, disciplinas e docentes foram bem avaliados, com médias acima de 4. Na infraestrutura do curso, AVA (4,89) e Biblioteca (4,52) se destacaram e os laboratórios para atividades práticas tiveram a menor média (3,36). O curso tem ENADE previsto para 2025.",
     "pagina_inicio": 45},
    {"curso": "matematica", "nome_exibicao": "Matemática - Licenciatura",
     "indicadores_externos": [{"indicador": "ENADE", "ano_ref": 2024, "valor": None, "pagina": 71,
                               "trecho": "O curso passou por avaliação no ENADE 2024, mas o resultado",
                               "observacao": "Resultado ainda não divulgado quando o relatório foi escrito."}],
     "numeros": [],
     "resumo": "Estudantes avaliaram bem disciplinas e docentes, e os comentários abertos sobre professores foram só elogios. Internet (3,18) e laboratórios para atividades práticas (3,20) tiveram as menores médias. A coordenação aponta pouco envolvimento dos estudantes em atividades e na semana acadêmica.",
     "pagina_inicio": 58},
    {"curso": "medicina_veterinaria", "nome_exibicao": "Medicina Veterinária",
     "indicadores_externos": [],
     "numeros": [{"indicador": "docentes", "valor": 10, "pagina": 84, "trecho": "passou para 10 docentes em"}],
     "resumo": "Curso em implantação, ainda em laboratórios provisórios enquanto o prédio definitivo é construído (laboratórios práticos com média 3,45). Em 2024 passou de 8 para 10 docentes e ganhou um técnico de laboratório. Professores criticaram a assiduidade e a pontualidade dos estudantes (2,85).",
     "pagina_inicio": 73},
    {"curso": "psicologia", "nome_exibicao": "Psicologia - Bacharelado",
     "indicadores_externos": [],
     "numeros": [],
     "resumo": "Estudantes deram muitos elogios e também críticas a parte dos docentes. A autoavaliação estudantil sobre uso de tecnologias (2,75) e contribuição ao curso (2,88) ficou baixa, e os laboratórios práticos tiveram média 2,80. O curso não passou por avaliação externa em 2024.",
     "pagina_inicio": 86},
]

balanco = ("O ciclo 2024 foi marcado pela greve docente de cerca de 70 dias, que reduziu a adesão, sobretudo de estudantes. "
           "A CSA usou pela primeira vez Inteligência Artificial na sensibilização, e os meios de comunicação foram bem avaliados. "
           "Destacam-se como pontos fortes a imagem da UFMS, a postura ética dos servidores e os sistemas institucionais. "
           "Persistem quatro fragilidades: espaços esportivos (1,46), alimentação (2,50), transporte (2,91) e incentivo à capacitação dos técnicos (2,89), "
           "sendo a quadra a demanda mais urgente da comunidade. A baixa participação estudantil segue como principal desafio, "
           "e a CSA recomenda divulgar melhor as melhorias concretas. O acompanhamento de egressos deixou de ser fragilidade.")

jovem = {
    "manchete": "Espaço esportivo teve a pior nota do câmpus: 1,46 de 5",
    "resumo_jovem": [
        "A avaliação de 2024 ouviu estudantes, professores e técnicos do câmpus em dois períodos do ano.",
        "A greve de cerca de 70 dias atrapalhou, e menos de 25% dos estudantes responderam.",
        "A imagem da UFMS foi bem avaliada: estudantes e servidores recomendam a universidade.",
        "As piores notas foram para espaços esportivos (1,46), alimentação (2,50) e transporte (2,91).",
        "A quadra coberta está em obra, com previsão de conclusão no 2º semestre de 2025, e a direção busca reabrir a cantina.",
    ],
    "numero_destaque": {"valor": "1,46", "legenda": "nota (de 1 a 5) dos espaços esportivos, a mais baixa do relatório", "pagina": 28},
}

def av(t, p):
    return {"texto": t, "pagina": p}
avisos = [
    av("Tabela 1: professores em 2024-2 aparecem com 25 de 36 participantes e 64,4%, mas 25/36 corresponde a 69,4%.", 11),
    av("Tabela 1: alguns percentuais usam ponto decimal (42.6, 23.4, 26.39, 5.45) e outros vírgula.", 11),
    av("Tabela 4 (auxílios) foi inserida como imagem e não aparece no texto extraído; na linha Auxílio permanência as parcelas por curso (2+22+1+17) somam 42, mas o total impresso é 41.", 14),
    av("O Balanço Crítico e as Considerações Finais afirmam que 2024-2 superou pela primeira vez 50% de adesão, mas a Tabela 1 mostra 26,91% no total da unidade em 2024-2.", 99),
    av("O critério de fragilidade muda ao longo do texto: na p. 10 é a maior frequência nos escores 1+2; na p. 33 é média igual ou inferior a 2,99. Transporte (2,91) é fragilidade pela média, embora a soma dos escores 4+5 (21,32%) supere a de 1+2 (20,59%).", 33),
    av("Tabelas 13 e 14 têm exatamente os mesmos números, mas legendas com ordem diferente de questões; o título da Tabela 13 fala só de egressos, e a lista de tabelas repete o número ('Tabela 13 13').", 25),
    av("Na lista de tabelas, a Tabela 10 aparece com título de autoavaliação de professores, mas no corpo é a autoavaliação dos técnicos-administrativos.", 6),
    av("Quadro 3 diz tratar de 2023, mas usa médias de 2024; várias médias atribuídas a professores (3,33; 3,50; 4,67; 4,33) e a servidores (4,42) não batem com as Tabelas 6 e 11, e itens com média acima de 4 são classificados como oportunidade (O).", 35),
    av("Quadro 2 e Quadro 3 apresentam como futuras ações com prazo em 2024 e 2025, embora o documento seja de abril de 2026.", 37),
    av("Quadro 4: a ação para carteiras e mobiliário repete o texto da ação sobre ar-condicionado (troca por splits).", 42),
    av("Quadros 5 e 6 (Administração) trazem médias 3,74, 3,78, 3,28 e 3,61 que não coincidem com as Tabelas 25 e 27; Quadro 5 classifica média 5,00 como oportunidade; o texto anuncia 2023 e o título do Quadro 6 diz 2024.", 54),
    av("Quadro 8 (Matemática): o texto fala em 2022 e o título em 2024; as médias 3,70, 3,65, 3,62, 3,89 e 3,79 não coincidem com as Tabelas 33 e 35.", 70),
    av("Quadro 9 (Medicina Veterinária): médias de professores 3,68, 3,57 e 3,62 coincidem com a Tabela 34 (Matemática), não com a Tabela 42; itens com 4,68 e 4,17 classificados como oportunidade.", 83),
    av("Quadro 10 (Psicologia) diz 2023 enquanto a lista de quadros diz 2022; Quadro 11 tem título 2023 e texto 2024; suas médias (3,77, 4,07, 3,32, 3,50, 3,88) não coincidem com as Tabelas 49 e 51.", 96),
    av("Tabelas 32 e 40: seis linhas de questões, mas a legenda descreve só Q1 a Q5.", 63),
    av("Tabela 35: três linhas de distribuição percentual somam 90,90%, não 100%.", 65),
    av("Tabela 37: a distribuição da Q4 soma 94,73%.", 74),
    av("Tabela 43: média de Laboratórios de Informática impressa 4,47, incompatível com a distribuição (cerca de 4,37).", 80),
    av("Tabela 51: médias de Laboratórios de Informática (3,37) e AVA (4,43) incompatíveis com as distribuições impressas (cerca de 3,75 e 4,33).", 93),
    av("A greve aparece como iniciada em abril (p. 10 e 99) e como iniciada em 10 de maio de 2024 (p. 81).", 81),
    av("O texto de Medicina Veterinária cita espaços de alimentação como fragilidade do curso, mas a Tabela 43 não tem esse item.", 81),
    av("A análise de Medicina Veterinária compara com a 'Tabela 33 (Administração)', que é de Matemática; a seção de Matemática remete à subseção 4.1.1.6, que é de Administração.", 79),
    av("As Considerações Finais dizem que a UFMS é 'instituição de excelência' para 83,78% dos estudantes e 88% dos servidores; esses números são da questão 'Recomendo a UFMS'.", 101),
    av("Os percentuais de respostas positivas por item não são impressos de forma sistemática; pct_positivo foi preenchido só onde o texto o traz.", None),
]

doc = {
    "ano": 2024,
    "titulo": "Relatório de Autoavaliação Setorial 2024",
    "fonte": {"url": "https://drive.google.com/file/d/1gpStnKHQcyIGrrWFndyRNrH01YPab4_j/view", "arquivo": "_pdfs/2024.pdf",
              "paginas": 104, "data_documento": "2026-04", "tipo_documento": "relatorio"},
    "comissao": {"portaria": "PORTARIA nº 20 - CPAR/UFMS, de 16 de março de 2026", "presidente": "Raildo Santos de Lima",
                 "membros": [{"nome": n, "segmento": "docente"} for n in ["Raildo Santos de Lima", "Ana Luiza Bossolani Martins", "Dalton de Sousa", "Francisco Rosa", "Gabriel Luis Pereira Nolasco", "Silvia Maria Bonassi"]]
                 + [{"nome": "Crislen Daniele dos Santos Rodrigues da Silva", "segmento": "tecnico"}]
                 + [{"nome": n, "segmento": "estudante"} for n in ["Érica Vitória Palhares Supriano", "Luzinete do Carmo Oliveira"]],
                 "pagina": 2},
    "metodologia": {
        "instrumento": "Questionários eletrônicos do Sistema de Avaliação Institucional (SIAI), aplicados em duas etapas (2024-1 e 2024-2).",
        "escala": "1 (Discordo totalmente) a 5 (Concordo totalmente), com opções NA, NQR e NSR",
        "criterio_classificacao": "Maior frequência nos escores 1+2 = fragilidade; no escore 3 = oportunidade de melhoria; nos escores 4+5 = bem avaliado (p. 10). No plano de ação (p. 33) fragilidade é descrita como média igual ou inferior a 2,99.",
        "periodo_coleta": [
            {"etapa": "1ª etapa (2024-1)", "inicio": "2024-06-03", "fim": "2024-07-22",
             "publicos": ["estudantes", "docentes", "coordenadores", "direcao", "tecnicos"], "pagina": 10, "trecho": "03/06 a 22/07 de 2024"},
            {"etapa": "2ª etapa (2024-2)", "inicio": "2024-10-21", "fim": "2024-11-11", "publicos": ["estudantes", "docentes"],
             "pagina": 10, "trecho": "ocorreu de 21/10 a 11/11 de 2024, referente à 2024-2, voltada a estudantes e professores"},
        ],
        "pagina": 10},
    "contexto": contexto,
    "adesao": adesao,
    "indicadores": indicadores,
    "potencialidades": potencialidades,
    "fragilidades": fragilidades,
    "falas_comunidade": falas,
    "acoes_planejadas": acoes_planejadas,
    "acoes_acompanhadas": acoes_acompanhadas,
    "realizacoes": realizacoes,
    "cursos": cursos,
    "balanco_critico": balanco,
    "jovem": jovem,
    "avisos": avisos,
}
json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("indicadores", len(indicadores), "pot", len(potencialidades), "frag", len(fragilidades),
      "acoes_plan", len(acoes_planejadas), "acomp", len(acoes_acompanhadas), "real", len(realizacoes), "falas", len(falas))
