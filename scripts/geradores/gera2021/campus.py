from ind import add, G
def d(*v, nsa=None):
    out = {}
    for k, x in zip(['5','4','3','2','1'], v):
        if x is not None: out[k] = float(x)
    if nsa is not None: out['nsa'] = float(nsa)
    return out or None

# ---------- Autoavaliação ----------
DA = "Planejamento e Avaliação Institucional"
T = "autoavaliacao_participacao"
AQ = {"Q001": "A comunicação sobre o processo de autoavaliação foi adequada",
      "Q002": "Os resultados da autoavaliação foram divulgados",
      "Q003": "Compreendo a importância da autoavaliação institucional"}
for q, v in [("Q001", 4.00), ("Q002", 3.75), ("Q003", 4.50)]:
    add(DA, T, AQ[q], "direcao", None, v, 17, q=q, tabela="Figura 1 - Autoavaliação pelo diretor e coordenadores", graf=G(1, q, v))
add(DA, T, AQ["Q001"], "docentes", None, 4.00, 17, "4,00", q="Q001", tabela="Figura 2 - Autoavaliação pelos docentes", dist=d(48,24,14,10,4))
add(DA, T, AQ["Q002"], "docentes", None, 4.00, 17, "4,00", q="Q002", tabela="Figura 2 - Autoavaliação pelos docentes", dist=d(29,29,14,None,4,nsa=24))
add(DA, T, AQ["Q003"], "docentes", None, 4.14, 17, "4,14", q="Q003", tabela="Figura 2 - Autoavaliação pelos docentes", dist=d(43,38,14,None,5))
add(DA, T, AQ["Q001"], "estudantes", None, 4.54, 18, "4,54", q="Q001", tabela="Figura 3 - Autoavaliação pelos estudantes", dist=d(63,21,10))
add(DA, T, AQ["Q002"], "estudantes", None, 4.29, 18, "4,29", q="Q002", tabela="Figura 3 - Autoavaliação pelos estudantes", dist=d(42,19,nsa=26))
add(DA, T, AQ["Q003"], "estudantes", None, 4.57, 18, "4,57", q="Q003", tabela="Figura 3 - Autoavaliação pelos estudantes", dist=d(65,14,11))
for q, v in [("Q001", 4.67), ("Q002", 4.57), ("Q003", 4.67)]:
    add(DA, T, AQ[q], "tecnicos", None, v, 18, q=q, tabela="Figura 4 - Autoavaliação pelos técnico-administrativos", graf=G(4, q, v))

# ---------- Políticas acadêmicas (ERE e políticas) ----------
DP = "Políticas de Ensino, Pesquisa, Extensão e Internacionalização"
P_ = {"disc": ("curriculo_ppc", "Disciplinas adequadas aos objetivos de formação"),
      "inov": ("ensino_docentes", "Disciplinas propiciam experiências inovadoras de aprendizagem"),
      "crit": ("ensino_docentes", "Disciplinas desenvolvem o pensamento crítico"),
      "aces": ("equipamentos_ti", "Acesso a biblioteca, laboratórios, AVA e ferramentas de TICs"),
      "prog": ("outro:programas_academicos", "Programas e editais de ensino, pesquisa e extensão contribuíram com a formação"),
      "infra": ("infraestrutura_geral", "Houve melhorias na infraestrutura"),
      "pos": ("pos_graduacao", "Articulação de ações da pós-graduação com a graduação"),
      "int": ("internacionalizacao", "Oportunidades de internacionalização e mobilidade acadêmica"),
      "pub": ("pesquisa", "Apoio à publicação científica e participação em eventos"),
      "opp": ("outro:programas_academicos", "Oportunidades de participar de programas e projetos de ensino, pesquisa e extensão"),
      "cult": ("eventos_cultura", "Oportunidade de participar de atividades culturais e esportivas")}
def pa(k, pub, v, pag, needle=None, q='', **kw):
    tema, perg = P_[k]
    return add(DP, tema, perg, pub, None, v, pag, needle, q=q, **kw)
# direção e coordenadores (Q001..Q010: disc,inov,crit,aces,prog,infra,pos,int,pub,cult)
pa("aces", "direcao", 5.00, 20, "100%", q="Q004", pp=100.0, tabela="Figura 5 - ERE pelo diretor e coordenadores")
pa("infra", "direcao", 4.25, 20, q="Q006", tabela="Figura 5 - ERE pelo diretor e coordenadores", graf=G(5, "Q006", 4.25))
pa("int", "direcao", 4.50, 28, "4,5", q="Q008", dist=d(50,50), tabela="Políticas de internacionalização - diretor e coordenadores")
pa("disc", "direcao", 4.67, 32, "4,67", q="Q001", dist=d(67,33), tabela="Políticas de ensino - diretor e coordenadores")
pa("inov", "direcao", 4.25, 32, "4,25", q="Q002", dist=d(25,75), tabela="Políticas de ensino - diretor e coordenadores")
pa("crit", "direcao", 4.00, 32, "4,00", q="Q003", dist=d(25,50,25), tabela="Políticas de ensino - diretor e coordenadores")
pa("pos", "direcao", 1.00, 32, "1,00", q="Q007", tabela="Políticas de ensino - diretor e coordenadores", dist={"1": 25.0, "nsa": 75.0})
pa("prog", "direcao", 5.00, 36, "5,00", q="Q005", tabela="Políticas de pesquisa - diretor e coordenadores")
pa("pub", "direcao", 4.25, 36, "4,25", q="Q009", dist=d(50,25,25), tabela="Políticas de pesquisa - diretor e coordenadores")
pa("cult", "direcao", 4.00, 40, "4,00", q="Q010", dist=d(25,50,25), tabela="Políticas de extensão, cultura e esporte - diretor e coordenadores")
# docentes
pa("aces", "docentes", 4.71, 21, "4,71", q="Q004", dist=d(81,10,10), tabela="Figura 6 - ERE pelos docentes")
pa("int", "docentes", 3.80, 29, "3,80", q="Q008", dist=d(24,19,24,5,nsa=29), tabela="Políticas de internacionalização - docentes")
pa("disc", "docentes", 4.52, 33, "4,52", q="Q001", dist=d(57,38,5), tabela="Políticas de ensino - docentes")
pa("inov", "docentes", 4.29, 33, "4,29", q="Q002", dist=d(52,24,24), tabela="Políticas de ensino - docentes")
pa("crit", "docentes", 4.48, 33, "4,48", q="Q003", dist=d(62,24,14), tabela="Políticas de ensino - docentes")
pa("infra", "docentes", 3.89, 33, "3,89", q="Q006", dist=d(29,33,14,5,5,nsa=14), tabela="Políticas de ensino - docentes")
pa("pos", "docentes", 3.43, 33, "3,43", q="Q007", tabela="Políticas de ensino - docentes", dist={"5": 14.0, "3": 10.0, "nsa": 67.0})
pa("prog", "docentes", 4.55, 37, "4,55", q="Q005", dist=d(62,24,10,nsa=5), tabela="Políticas de pesquisa - docentes")
pa("pub", "docentes", 3.89, 37, "3,89", q="Q009", tabela="Políticas de pesquisa - docentes", dist={"nsa": 14.0})
pa("cult", "docentes", 3.68, 41, "3,68", q="Q010", dist=d(33,33,5,None,19,nsa=10), tabela="Políticas de extensão, cultura e esporte - docentes")
add("Desempenho docente (ERE)", "ensino_docentes", "Apresentei didática e competência técnica adequadas (autoavaliação docente)", "docentes", None, 4.74, 22, "4,74", q="Q005", dist=d(74,26), tabela="Figura 8 - Avaliação do ERE pelos docentes")
# estudantes (Q007 int, Q008 pub, Q009 opp, Q010 cult)
pa("aces", "estudantes", 4.73, 22, "4,73", q="Q004", dist=d(81,8,7), tabela="Figura 7 - ERE pelos estudantes")
pa("int", "estudantes", 4.31, 30, "4,31", q="Q007", dist=d(43,17,8,nsa=27), tabela="Políticas de internacionalização - estudantes")
pa("disc", "estudantes", 4.62, 34, "4,62", q="Q001", tabela="Políticas de ensino - estudantes")
pa("inov", "estudantes", 4.52, 34, "4,52", q="Q002", tabela="Políticas de ensino - estudantes")
pa("crit", "estudantes", 4.56, 34, "4,56", q="Q003", tabela="Políticas de ensino - estudantes")
pa("infra", "estudantes", 4.34, 34, "4,34", q="Q006", dist=d(37,19,8,nsa=33), tabela="Políticas de ensino - estudantes")
pa("prog", "estudantes", 4.60, 38, "4,60", q="Q005", dist=d(64,15,8,2,nsa=11), tabela="Políticas de pesquisa - estudantes")
pa("pub", "estudantes", 4.44, 38, "4,44", q="Q008", dist=d(60,10,12,nsa=15), tabela="Políticas de pesquisa - estudantes")
pa("opp", "estudantes", 4.50, 38, "4,50", q="Q009", dist=d(57,18,nsa=14), tabela="Políticas de pesquisa - estudantes")
pa("cult", "estudantes", 4.50, 42, "4,50", q="Q010", dist=d(61,17,7,nsa=12), tabela="Políticas de extensão, cultura e esporte - estudantes")
# técnicos (Q001 aces, Q002 prog, Q003 infra, Q004 pos, Q005 int, Q006 pub, Q007 cult)
pa("aces", "tecnicos", 5.00, 24, "5,0", q="Q001", pp=100.0, tabela="Figura 10 - ERE pelos técnico-administrativos")
pa("pos", "tecnicos", 4.18, 23, q="Q004", tabela="Figura 10 - ERE pelos técnico-administrativos", graf=G(10, "Q004", 4.18, "o texto diz que não foi analisada por não haver pós-graduação"))
pa("int", "tecnicos", 4.29, 31, "4,29", q="Q005", dist=d(47,27,20,nsa=7), tabela="Políticas de internacionalização - técnico-administrativos")
pa("infra", "tecnicos", 4.20, 35, "4,20", q="Q003", dist=d(20,47,6,nsa=27), tabela="Políticas de ensino - técnico-administrativos")
pa("prog", "tecnicos", 4.80, 39, "4,80", q="Q002", dist=d(80,20), tabela="Políticas de pesquisa - técnico-administrativos")
pa("pub", "tecnicos", 4.40, 39, "4,40", q="Q006", dist=d(53,40,None,7), tabela="Políticas de pesquisa - técnico-administrativos")
pa("cult", "tecnicos", 4.20, 43, "4,20", q="Q007", dist=d(47,33,13,7), tabela="Figura 30 - Extensão, cultura e esporte pelos técnico-administrativos")

# ---------- Desempenho estudantil geral (campus, ERE) ----------
DE = "Desempenho estudantil (autoavaliação)"
SG = {"Q001": ("outro:desempenho_estudantil", "Busco participar de atividades (eventos, projetos, grupos de estudo) da área do curso"),
      "Q002": ("equipamentos_ti", "Tenho habilidade para usar Tecnologias de Informação e Comunicação (TICs)"),
      "Q003": ("outro:desempenho_estudantil", "Contribuo para o desenvolvimento do curso (participação, publicações, eventos)"),
      "Q004": ("outro:desempenho_estudantil", "Tenho postura ética nas aulas e atividades"),
      "Q005": ("comunicacao", "Acesso com frequência o e-mail institucional e os canais oficiais")}
for q, v in [("Q001", 4.00), ("Q003", 3.69), ("Q004", 4.79), ("Q005", 4.46)]:
    add(DE, SG[q][0], SG[q][1], "estudantes", None, v, 23, q=q, tabela="Figura 9 - ERE pelos estudantes de graduação", graf=G(9, q, v))
add(DE, SG["Q002"][0], SG["Q002"][1], "estudantes", None, 4.06, 23, "4,06", q="Q002", dist=d(40,26,20,3.6,2.4,nsa=7), tabela="Figura 9 - ERE pelos estudantes de graduação")

# ---------- Desenvolvimento institucional ----------
DD = "Desenvolvimento Institucional"
DQ = {"Q001": ("gestao_direcao", "Conheço a missão e as políticas da UFMS"),
      "Q002": ("sustentabilidade", "Ações ligadas aos Objetivos de Desenvolvimento Sustentável (ODS)"),
      "Q003": ("acessibilidade_inclusao", "Ações afirmativas e de inclusão"),
      "Q004": ("eventos_cultura", "Produção artística, cultural e esportiva")}
T_dd = "Desenvolvimento institucional"
add(DD, *DQ["Q001"], "direcao", None, 4.25, 25, "4,25", q="Q001", dist=d(50,25,25), tabela=T_dd + " - diretor e coordenadores")
add(DD, *DQ["Q002"], "direcao", None, 4.25, 25, "4,25", q="Q002", dist=d(50,25,25), tabela=T_dd + " - diretor e coordenadores")
add(DD, *DQ["Q003"], "direcao", None, 4.00, 25, "4,00", q="Q003", dist=d(50,25), tabela=T_dd + " - diretor e coordenadores")
add(DD, *DQ["Q004"], "direcao", None, 4.50, 25, "4,50", q="Q004", dist=d(50,50), tabela=T_dd + " - diretor e coordenadores")
add(DD, *DQ["Q001"], "docentes", None, 4.28, 26, "4,28", q="Q001", dist=d(33,48,nsa=14), tabela=T_dd + " - docentes")
add(DD, *DQ["Q002"], "docentes", None, 4.50, 26, "4,50", q="Q002", pp=72.0, dist={"3": 4.0, "nsa": 24.0}, tabela=T_dd + " - docentes")
add(DD, *DQ["Q003"], "docentes", None, 4.44, 26, "4,44", q="Q003", dist=d(48,29,10,nsa=14), tabela=T_dd + " - docentes")
add(DD, *DQ["Q004"], "docentes", None, 4.21, 26, "4,21", q="Q004", dist=d(48,19,19,4,nsa=10), tabela=T_dd + " - docentes")
add(DD, *DQ["Q001"], "estudantes", None, 4.56, 26, "4,56", q="Q001", dist=d(61,12,11,1,nsa=15), tabela=T_dd + " - estudantes")
add(DD, *DQ["Q002"], "estudantes", None, 4.39, 26, "4,39", q="Q002", dist=d(46,21,8,5,nsa=20), tabela=T_dd + " - estudantes")
add(DD, *DQ["Q003"], "estudantes", None, 4.52, 26, "4,52", q="Q003", dist=d(54,20,6,2,nsa=18), tabela=T_dd + " - estudantes")
for q, v in [("Q001", 4.73), ("Q002", 4.67), ("Q003", 4.27), ("Q004", 4.27)]:
    add(DD, *DQ[q], "tecnicos", None, v, 27, q=q, tabela="Figura 14 - Desenvolvimento institucional pelos técnico-administrativos", graf=G(14, q, v))

# ---------- Atendimento aos estudantes ----------
DAE = "Políticas de Atendimento aos Estudantes"
AE = {"Q001": ("assistencia_estudantil", "Oportunidade de participar de programas de assistência estudantil (auxílios, empréstimo de equipamentos, chip)"),
      "Q002": ("acessibilidade_inclusao", "Ferramentas de acessibilidade disponíveis aos estudantes"),
      "Q003": ("egressos", "Existe acompanhamento de egressos")}
add(DAE, *AE["Q001"], "direcao", None, 5.00, 44, "5,00", q="Q001", tabela="Figura 31 - Atendimento pelo diretor e coordenadores")
add(DAE, *AE["Q002"], "direcao", None, 4.75, 44, "4,75", q="Q002", dist=d(75,25), tabela="Figura 31 - Atendimento pelo diretor e coordenadores")
add(DAE, *AE["Q001"], "docentes", None, 4.47, 44, "4,47", q="Q001", dist=d(62,14,10,4,nsa=10), tabela="Atendimento aos estudantes - docentes")
add(DAE, *AE["Q002"], "docentes", None, 4.35, 44, "4,35", q="Q002", dist=d(48,14,19,nsa=19), tabela="Atendimento aos estudantes - docentes")
add(DAE, *AE["Q001"], "estudantes", None, 4.66, 45, "4,66", q="Q001", dist=d(70,11,8,1,nsa=10), tabela="Atendimento aos estudantes - estudantes")
add(DAE, *AE["Q002"], "estudantes", None, 4.54, 45, "4,54", q="Q002", dist=d(57,7,12,None,1,nsa=23), tabela="Atendimento aos estudantes - estudantes")
add(DAE, *AE["Q001"], "tecnicos", None, 4.79, 45, "4,79", q="Q001", tabela="Atendimento aos estudantes - técnico-administrativos")
add(DAE, *AE["Q002"], "tecnicos", None, 4.46, 45, "4,46", q="Q002", tabela="Atendimento aos estudantes - técnico-administrativos")
add(DAE, *AE["Q003"], "direcao", None, 2.75, 47, "2,75", q="Q003", dist=d(None,25,25,50), tabela="Políticas para egressos - diretor e coordenadores")
add(DAE, *AE["Q003"], "tecnicos", None, 4.08, 48, "4,08", q="Q003", dist=d(27,40,20,nsa=13), tabela="Políticas para egressos - técnico-administrativos")

# ---------- Comunicação ----------
DC = "Comunicação com a Sociedade"
CQ = {"Q001": ("comunicacao", "Divulgação das ações e informações da UFMS"), "Q002": ("comunicacao", "Conheço e uso a Ouvidoria")}
add(DC, *CQ["Q001"], "direcao", None, 4.50, 48, "4,50", q="Q001", dist=d(75,None,25), tabela="Comunicação - diretor e coordenadores")
add(DC, *CQ["Q002"], "direcao", None, 3.67, 48, "3,67", q="Q002", dist=d(None,50,25,nsa=25), tabela="Comunicação - diretor e coordenadores")
add(DC, *CQ["Q001"], "docentes", None, 4.58, 49, "4,58", q="Q001", dist=d(62,19,10,nsa=10), tabela="Comunicação - docentes")
add(DC, *CQ["Q002"], "docentes", None, 4.35, 49, "4,35", q="Q002", dist=d(48,24,nsa=19), tabela="Comunicação - docentes")
add(DC, *CQ["Q001"], "estudantes", None, 4.57, 49, "4,57", q="Q001", dist=d(68,17,6,3,nsa=6), tabela="Comunicação - estudantes")
add(DC, *CQ["Q002"], "estudantes", None, 4.39, 49, "4,39", q="Q002", dist=d(51,13,12,4,nsa=20), tabela="Comunicação - estudantes")
add(DC, *CQ["Q001"], "tecnicos", None, 4.87, 50, "4,87", q="Q001", dist=d(87,13), tabela="Comunicação - técnico-administrativos")
add(DC, *CQ["Q002"], "tecnicos", None, 4.29, 50, "4,29%", q="Q002", dist=d(47,27,20,nsa=6), tabela="Comunicação - técnico-administrativos")

# ---------- Gestão ----------
DG = "Políticas de Gestão"
add(DG, "gestao_direcao", "Conheço a atuação da comunidade em órgãos colegiados da UFMS", "direcao", None, 4.75, 50, "4,75", q="Q001", dist=d(75,25), tabela="Processos de gestão - diretor e coordenadores")
add(DG, "gestao_direcao", "Conheço a atuação da comunidade em órgãos colegiados da UFMS", "docentes", None, 4.39, 51, "4,39", q="Q001", dist={"nsa": 14.0}, tabela="Processos de gestão - docentes")
add(DG, "gestao_direcao", "Oportunidade de atuar como representante estudantil em órgãos colegiados (DCE)", "estudantes", None, 4.71, 51, "4,71", q="Q004", dist=d(65,12,6,nsa=17), tabela="Figura 43 - Gestão pelos estudantes")
add(DG, "gestao_direcao", "Conheço a atuação da comunidade em órgãos colegiados da UFMS", "tecnicos", None, 4.07, 51, "4,07", q="Q001", dist=d(40,33,20,7), tabela="Figura 44 - Gestão pelos técnico-administrativos")
CP = {"Q001": "Oferta de cursos de capacitação", "Q002": "Apoio à qualificação acadêmica (pós-graduação)"}
add(DG, "capacitacao_servidores", CP["Q001"], "direcao", None, 4.75, 52, "4,75", q="Q001", dist=d(75,25), tabela="Capacitação - diretor e coordenadores")
add(DG, "capacitacao_servidores", CP["Q002"], "direcao", None, 5.0, 52, "5 ", q="Q002", tabela="Capacitação - diretor e coordenadores")
add(DG, "capacitacao_servidores", CP["Q001"], "docentes", None, 4.42, 52, "4,42", q="Q001", dist=d(48,33,10,nsa=10), tabela="Capacitação - docentes")
add(DG, "capacitacao_servidores", CP["Q002"], "docentes", None, 4.16, 52, "4,16", q="Q002", tabela="Capacitação - docentes", dist={"nsa": 10.0})
add(DG, "capacitacao_servidores", CP["Q001"], "tecnicos", None, 4.07, 53, "4,07", q="Q001", dist=d(40,27,33), tabela="Capacitação - técnico-administrativos")
add(DG, "capacitacao_servidores", CP["Q002"], "tecnicos", None, 4.0, 53, "4", q="Q002", dist=d(47,13,20,13,nsa=7), tabela="Capacitação - técnico-administrativos")

# ---------- Infraestrutura ----------
DI = "Infraestrutura"
IQ = [("salas_aula", "Salas de aula"), ("condicoes_trabalho", "Salas de professores"), ("infraestrutura_geral", "Salas administrativas"),
      ("infraestrutura_geral", "Auditórios"), ("banheiros", "Instalações sanitárias"), ("laboratorios", "Laboratório de informática"),
      ("internet_wifi", "Internet no câmpus"), ("equipamentos_ti", "Ambiente Virtual de Aprendizagem (AVA)"), ("equipamentos_ti", "E-mail institucional"),
      ("laboratorios", "Laboratórios de aulas práticas"), ("convivencia_lazer", "Espaços de convivência"), ("espacos_esportivos", "Espaços esportivos"),
      ("alimentacao", "Espaços de alimentação (copas, RU, cantinas)"), ("biblioteca", "Biblioteca"), ("biblioteca", "Acervo da biblioteca"),
      ("seguranca", "Segurança"), ("infraestrutura_geral", "Iluminação"), ("acessibilidade_inclusao", "Acessibilidade"),
      ("limpeza_conservacao", "Limpeza"), ("transporte", "Parada de ônibus e carona amiga"), ("estacionamento", "Estacionamento"),
      ("estacionamento", "Bicicletário"), ("infraestrutura_geral", "Vias internas"), ("transporte", "Transporte"),
      ("infraestrutura_geral", "Telefonia"), ("equipamentos_ti", "Sistema acadêmico SISCAD"), ("equipamentos_ti", "Sistema SIGPOS"),
      ("atendimento_administrativo", "Secretaria Acadêmica")]
INF = {
 ("direcao", 48, 54, "pelo diretor e coordenadores"): [4.00,5.00,3.75,2.25,4.50,4.50,3.75,4.50,4.75,4.25,2.50,1.25,3.00,4.75,4.75,5.00,4.50,4.25,4.75,2.50,4.25,5.00,4.75,2.00,4.00,4.00,4.00,5.00],
 ("tecnicos", 49, 55, "pelos técnico-administrativos"): [4.67,4.57,4.53,4.07,4.47,4.67,4.27,4.79,4.80,4.13,4.47,2.64,4.07,4.87,4.67,4.67,4.40,4.00,4.80,3.23,4.53,4.33,4.21,3.17,4.07,4.75,4.67,4.87],
 ("estudantes", 50, 56, "pelos estudantes de graduação"): [4.52,4.60,4.61,4.64,4.53,4.60,4.38,4.54,4.67,4.60,4.58,3.45,4.02,4.65,4.59,4.58,4.41,4.52,4.70,3.91,4.54,4.52,4.46,4.02,4.44,4.59,4.61,4.63],
}
for (pub, fig, pag, lab), vals in INF.items():
    for i, v in enumerate(vals):
        q = f"Q{i+1:03d}"
        tema, perg = IQ[i]
        add(DI, tema, perg, pub, None, v, pag, q=q, tabela=f"Figura {fig} - Infraestrutura {lab}", graf=G(fig, q, v, perg))

# ---------- Imagem ----------
DM = "Imagem da UFMS"
MQ = {"Q001": "Recomendo a UFMS como um bom lugar para estudar ou trabalhar", "Q002": "A UFMS tem prestígio e contribui para o desenvolvimento de MS e do Brasil"}
for pub, fig, pag, v1, v2, lab in [("direcao", 51, 57, 4.00, 4.00, "pelo diretor e coordenadores"), ("docentes", 52, 57, 4.57, 4.60, "pelos docentes"),
                                   ("estudantes", 53, 58, 4.78, 4.85, "pelos estudantes"), ("tecnicos", 54, 58, 4.73, 4.53, "pelos técnico-administrativos")]:
    for q, v in (("Q001", v1), ("Q002", v2)):
        add(DM, "imagem_instituicao", MQ[q], pub, None, v, pag, q=q, tabela=f"Figura {fig} - Imagem da UFMS {lab}", graf=G(fig, q, v))

# ---------- Tabela 8 (Direção) ----------
T8 = "Tabela 8 - Fragilidades e oportunidades de melhoria (Direção)"
add("Desempenho estudantil (visão docente)", "outro:desempenho_estudantil", "Os estudantes foram assíduos e pontuais", "docentes", None, 3.96, 60, "3,96", q="Q002", etapa="2021/1", tabela=T8, classif="oportunidade")
add(DE, "outro:desempenho_estudantil", "Fui atento e participativo nas aulas", "estudantes", None, 3.94, 60, "3,94", q="Q001", etapa="2021/1", tabela=T8, classif="oportunidade")
add(DE, "outro:desempenho_estudantil", "Assimilei adequadamente os conteúdos", "estudantes", None, 3.97, 60, "3,97", q="Q004", etapa="2021/1", tabela=T8, classif="oportunidade")
add(DE, "outro:desempenho_estudantil", "Tive iniciativa de contatar o docente em caso de dúvidas", "estudantes", None, 3.95, 60, "3,95", q="Q005", etapa="2021/1", tabela=T8, classif="oportunidade")
add(DE, SG["Q001"][0], SG["Q001"][1], "estudantes", None, 3.99, 61, "3,99", q="Q001", tabela=T8, classif="oportunidade")
add(DE, SG["Q003"][0], SG["Q003"][1], "estudantes", None, 3.66, 61, "3,66", q="Q003", tabela=T8, classif="oportunidade")
add(DP, "pos_graduacao", P_["pos"][1], "todos", None, 2.79, 61, "2,79", q="Q007", tabela=T8, classif="oportunidade")
add(DAE, "egressos", AE["Q003"][1], "todos", None, 3.16, 61, "3,16", q="Q003", tabela=T8, classif="oportunidade")
add(DI, "espacos_esportivos", "Espaço esportivo", "todos", None, 3.33, 61, "3,33", q="Q012", tabela=T8, classif="oportunidade")
add(DI, "alimentacao", "Espaço de alimentação (copas, RUs, cantinas)", "todos", None, 3.98, 61, "3,98", q="Q013", tabela=T8, classif="oportunidade")
add(DI, "transporte", "Parada de ônibus e carona amiga", "todos", None, 3.80, 61, "3,80", q="Q020", tabela=T8, classif="oportunidade")
add(DI, "transporte", "Transporte", "todos", None, 3.88, 61, "3,88", q="Q024", tabela=T8, classif="oportunidade")
