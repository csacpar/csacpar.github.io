import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
TXT = sys.argv[1]
OUT = sys.argv[2]
t = open(TXT, encoding="utf-8").read()
parts = re.split(r"===== PAGINA (\d+) =====", t)
P = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
LINES = {p: P[p].splitlines() for p in P}
PROBLEMS = []

def found(p, tr):
    return any(tr in l for l in LINES.get(p, []))

def chk(p, tr, ctx):
    if tr is None:
        return
    if len(tr) > 160:
        PROBLEMS.append(("LONG", ctx, p, tr))
    if not found(p, tr):
        PROBLEMS.append(("NOTFOUND", ctx, p, tr))

def title(g, p):
    for l in LINES[p]:
        m = re.match(r"\s*Gr[áa]fico %d\b(.*)" % g, l)
        if m:
            return ("Gráfico %d" % g + m.group(1)).strip()
    PROBLEMS.append(("NOTITLE", g, p, ""))
    return "Gráfico %d" % g

# ---------------- question label sets ----------------
PLAN10 = ["Nível de conhecimento sobre o plano de autoavaliação institucional",
          "Atuação da Comissão Própria de Avaliação (CPA)",
          "Atuação da Comissão Setorial de Avaliação (CSA) da unidade",
          "Possibilidade de o plano de autoavaliação contribuir para melhorar ensino, pesquisa, extensão e gestão",
          "Representatividade dos segmentos e da sociedade civil no processo",
          "Adequação dos instrumentos de autoavaliação a cada segmento",
          "Estratégias de sensibilização e ampliação da participação",
          "Meios de divulgação dos resultados da autoavaliação",
          "Qualidade dos resultados da autoavaliação",
          "Melhorias feitas a partir de autoavaliações anteriores"]
PLAN_DOC = [PLAN10[0], PLAN10[1], PLAN10[2], PLAN10[3], PLAN10[4], PLAN10[6], PLAN10[7], PLAN10[9]]
PLAN_EST = [PLAN10[2], PLAN10[6], PLAN10[7], PLAN10[9]]
PLAN_TEC = [PLAN10[0], PLAN10[3], PLAN10[4], PLAN10[5], PLAN10[6], PLAN10[7],
            "Relevância dos resultados da autoavaliação para subsidiar os setores",
            "Melhorias feitas na unidade a partir de autoavaliações anteriores"]
PDI15 = ["Clareza da missão, objetivos, metas e valores da UFMS",
         "Articulação de objetivos, metas e valores com as políticas de ensino, extensão e pesquisa",
         "Possibilidade de as políticas aprimorarem a formação acadêmica e a responsabilidade social",
         "Alinhamento entre o PDI e a política de ensino",
         "Incorporação de avanços tecnológicos e metodologias interdisciplinares e inovadoras no ensino",
         "Alinhamento com a política de pesquisa, inovação e desenvolvimento artístico e cultural",
         "Práticas acadêmicas voltadas à produção e interpretação do conhecimento",
         "Proposição de linhas de pesquisa e de trabalho e comunicação dos resultados",
         "Políticas de valorização da diversidade, meio ambiente, memória e patrimônio cultural",
         "Ações afirmativas de defesa dos direitos humanos e da igualdade étnico-racial",
         "Políticas para o desenvolvimento social e o empreendedorismo",
         "Articulação com a política institucional de educação a distância (EaD)",
         "Alinhamento da base tecnológica com o projeto pedagógico dos cursos",
         "Estudo para implantação de polos EaD",
         "Contribuição dos cursos para o desenvolvimento da comunidade e expansão de vagas"]
PDI_TEC = [PDI15[0], PDI15[1], PDI15[8], PDI15[9], PDI15[10]]
ENS = ["Divulgação da política de ensino no meio acadêmico",
       "Implantação da política de ensino no âmbito do curso",
       "Frequência de atualização da grade curricular",
       "Adequação e qualidade dos componentes curriculares a distância",
       "Existência de programas de monitoria",
       "Existência de programa de mobilidade acadêmica (nacional ou internacional)"]
ENS_T = ["curriculo_ppc", "curriculo_ppc", "curriculo_ppc", "curriculo_ppc", "ensino_docentes", "internacionalizacao"]
PES = ["Divulgação da política de pesquisa no meio acadêmico",
       "Implantação da política de pesquisa na unidade/curso",
       "Estímulo à participação em projetos de pesquisa (PIBIC) e inovação (PIBIT) por bolsas",
       "Viabilização de publicações científicas, didático-pedagógicas e tecnológicas",
       "Previsão de organização e publicação de revista acadêmico-científica"]
EXT = ["Divulgação da política de extensão no meio acadêmico",
       "Implantação da política de extensão na unidade/curso",
       "Estímulo à participação em eventos e projetos de extensão, cultura e esporte por bolsas",
       "Incentivo à participação dos docentes em eventos locais, nacionais e internacionais",
       "Estímulo à publicação de revista da UFMS em extensão, cultura e esporte"]
EGR = ["Existência e divulgação de mecanismos de acompanhamento de egressos",
       "Atualização sistemática de informações sobre a vida acadêmica ou profissional dos egressos",
       "Estudo comparativo entre a atuação do egresso e a formação recebida",
       "Proposição de ações inovadoras para egressos"]
INT = ["Articulação da política de internacionalização com o PDI",
       "Divulgação da internacionalização no meio acadêmico",
       "Implantação da internacionalização no âmbito do curso",
       "Previsão de atividades de cooperação e intercâmbio",
       "Existência de coordenação/setor que sistematize acordos internacionais e mobilidade",
       "Ações inovadoras para a mobilidade acadêmica internacional"]
COM = ["Eficiência dos canais de comunicação (cursos, programas, extensão e pesquisa)",
       "Mecanismos de transparência institucional e de ouvidoria",
       "Acesso às informações sobre resultados da avaliação externa",
       "Publicação de documentos institucionais relevantes",
       "Acesso às informações sobre resultados da avaliação interna e externa",
       "Ações inovadoras em comunicação institucional"]
TIC3 = ["Uso das TIC para assegurar a execução do PDTIC",
        "Uso das TIC para viabilizar atividades acadêmico-administrativas com acessibilidade comunicacional",
        "Desenvolvimento de soluções tecnológicas inovadoras"]
ATD = ["Programas de acolhimento e permanência (bolsas e auxílios)",
       "Programas de acessibilidade",
       "Intermediação e acompanhamento de estágios não obrigatórios remunerados",
       "Apoio psicopedagógico",
       "Execução da política em todos os setores pedagógico-administrativos",
       "Ações inovadoras para o atendimento ao estudante"]
ATD_T = ["assistencia_estudantil", "acessibilidade_inclusao", "estagio", "saude_apoio_psicologico",
         "assistencia_estudantil", "assistencia_estudantil"]
EVT = ["Apoio financeiro ou logístico para organização e participação em eventos",
       "Apoio à produção acadêmica e à sua publicação"]
CAPD = ["Possibilidade de participação em eventos e cursos de desenvolvimento pessoal",
        "Qualificação acadêmica em mestrado e doutorado, com práticas regulamentadas"]
CAPT = ["Possibilidade de participação em eventos e cursos de desenvolvimento pessoal e profissional",
        "Qualificação acadêmica na graduação e/ou pós-graduação, com práticas regulamentadas"]
GES = ["Valorização da autonomia e da representatividade dos órgãos gestores e colegiados",
       "Participação de docentes, técnicos, estudantes e sociedade civil nos colegiados",
       "Regulamentação do mandato nos colegiados e divulgação das decisões",
       "Apropriação (divulgação/utilização) das decisões colegiadas pela comunidade interna"]
GES_EST = ["Participação de docentes, técnicos, estudantes e sociedade civil nos colegiados",
           "Divulgação das decisões colegiadas pela comunidade interna",
           "Utilização das decisões colegiadas pela comunidade interna"]
SUS = ["Articulação entre a proposta orçamentária e as políticas de ensino, extensão e pesquisa",
       "Previsão de ampliação e fortalecimento de fontes captadoras de recursos",
       "Propostas de estudos para gerir a distribuição de recursos com metas e indicadores"]
INST = ["Instalações administrativas: atendimento às necessidades institucionais",
        "Instalações administrativas: acessibilidade",
        "Instalações administrativas: manutenção do patrimônio"]
INST_T = ["infraestrutura_geral", "acessibilidade_inclusao", "limpeza_conservacao"]
SALA = ["Salas de aula: atendimento às necessidades institucionais",
        "Salas de aula: acessibilidade",
        "Salas de aula: manutenção do espaço físico",
        "Salas de aula: existência de recursos tecnológicos inovadores"]
SALA_T = ["salas_aula", "acessibilidade_inclusao", "salas_aula", "salas_aula"]
AUD = ["Auditório: atendimento às necessidades considerando a acessibilidade",
       "Auditório: conforto do mobiliário e qualidade acústica",
       "Auditório: recursos multimídia (internet e videoconferência)"]
AUD_T = ["acessibilidade_inclusao", "infraestrutura_geral", "infraestrutura_geral"]
PROF = ["Sala dos professores: adequabilidade para atendimento aos alunos",
        "Sala dos professores: acessibilidade",
        "Sala dos professores: manutenção do espaço físico",
        "Sala dos professores: recursos tecnológicos diferenciados"]
PROF_T = ["condicoes_trabalho", "acessibilidade_inclusao", "condicoes_trabalho", "condicoes_trabalho"]
CONV = ["Atendimento e adequação do serviço de alimentação",
        "Espaços de convivência e alimentação: acessibilidade e estado de conservação",
        "Suficiência dos espaços de convivência e alimentação"]
CONV_T = ["alimentacao", "convivencia_lazer", "convivencia_lazer"]
LAB = ["Laboratórios: adequação ao serviço prestado",
       "Laboratórios: acessibilidade",
       "Laboratórios: existência e disponibilização de normas de segurança",
       "Laboratórios: manutenção do espaço físico",
       "Laboratórios: existência de recursos tecnológicos"]
LAB_T = ["laboratorios", "acessibilidade_inclusao", "laboratorios", "laboratorios", "laboratorios"]
def noprint(prefix, n):
    return ["%s: questão Q%d (texto da questão não impresso no relatório)" % (prefix, i + 1) for i in range(n)]
CSA = noprint("Infraestrutura física e tecnológica destinada à CSA", 4)
BIB = noprint("Biblioteca: infraestrutura", 4)
INF = noprint("Salas de apoio de informática", 3)
SAN = noprint("Instalações sanitárias", 2)
TICI = noprint("Recursos de tecnologia da informação e comunicação", 3)
NDE = ["Atuação do Núcleo Docente Estruturante (NDE)", "Atuação do Colegiado de Curso"]

D1 = "Eixo 1 - Planejamento e Avaliação"
D2 = "Eixo 2 - Missão e PDI"
# (g, page, publico, dimensao, labels, temas(list or str), values, qnums(optional))
C = [
 (1, 21, "direcao", D1, None, "autoavaliacao_participacao", [5, 5, 5, 5, 5, 5, 4, 4, 4, 4], [1, 2, 3, 5, 6, 7, 8, 9, 10, 11]),
 (2, 22, "coordenadores", D1, PLAN10, "autoavaliacao_participacao", [2.67, 3.67, 3.67, 3.67, 3.67, 3.33, 3.33, 3.00, 3.33, 3.00]),
 (3, 23, "docentes", D1, PLAN_DOC, "autoavaliacao_participacao", [3.67, 4.06, 4.35, 4.21, 3.94, 4.00, 3.94, 3.94]),
 (4, 24, "estudantes", D1, PLAN_EST, "autoavaliacao_participacao", [3.49, 3.47, 3.27, 3.22]),
 (5, 25, "tecnicos", D1, PLAN_TEC, "autoavaliacao_participacao", [3.62, 3.85, 3.38, 3.31, 3.38, 3.29, 3.57, 3.85]),
 (6, 27, "direcao", D2, PDI15, "gestao_direcao", [4, 4, 4, 4, 4, 4, 4, 3, 4, 3, 3, 4, 0, 4, 5]),
 (7, 28, "coordenadores", D2, PDI15, "gestao_direcao", [3.67, 3.33, 3.33, 3.33, 3.00, 3.67, 3.67, 3.50, 4.50, 4.50, 3.33, 0, 0, 0, 4.00]),
 (8, 30, "docentes", D2, PDI15, "gestao_direcao", [3.83, 3.92, 3.92, 3.83, 3.92, 3.75, 3.92, 3.83, 3.75, 3.83, 3.83, 3.50, 3.50, 3.67, 3.57]),
 (9, 31, "estudantes", D2, PDI15[:2], "gestao_direcao", [3.64, 3.52]),
 (10, 32, "tecnicos", D2, PDI_TEC, "gestao_direcao", [4.07, 3.64, 3.57, 3.77, 3.85]),
 (11, 35, "direcao", "Eixo 3 - Políticas de ensino de graduação", ENS, ENS_T, [4, 4, 5, 0, 5, 5]),
 (12, 36, "coordenadores", "Eixo 3 - Políticas de ensino de graduação", ENS, ENS_T, [3.00, 3.33, 3.67, 1.00, 3.33]),
 (13, 37, "docentes", "Eixo 3 - Políticas de ensino de graduação", ENS, ENS_T, [3.71, 3.67, 3.65, 2.77, 4.05]),
 (14, 38, "estudantes", "Eixo 3 - Políticas de ensino de graduação", ENS, ENS_T, [3.54, 3.61, 3.42, 3.21, 3.31, 2.98]),
 (15, 41, "direcao", "Eixo 3 - Pesquisa e inovação", PES, "pesquisa", [4, 3, 5, 4, 1]),
 (16, 42, "coordenadores", "Eixo 3 - Pesquisa e inovação", PES, "pesquisa", [2.67, 2.67, 3.00, 3.00, 2.33]),
 (17, 43, "docentes", "Eixo 3 - Pesquisa e inovação", PES, "pesquisa", [3.42, 2.84, 3.26, 2.95, 2.50]),
 (18, 44, "estudantes", "Eixo 3 - Pesquisa e inovação", PES, "pesquisa", [3.35, 3.34, 2.90]),
 (19, 46, "direcao", "Eixo 3 - Extensão, cultura e esporte", EXT, "extensao", [5, 3, 5, 4, 4]),
 (20, 47, "coordenadores", "Eixo 3 - Extensão, cultura e esporte", EXT, "extensao", [4.00, 3.00, 3.33, 4.00, 2.50]),
 (21, 48, "docentes", "Eixo 3 - Extensão, cultura e esporte", EXT, "extensao", [3.65, 3.65, 3.72]),
 (22, 49, "estudantes", "Eixo 3 - Extensão, cultura e esporte", EXT, "extensao", [3.18, 3.13, 2.95]),
 (23, 51, "direcao", "Eixo 3 - Acompanhamento de egressos", EGR, "egressos", [2, 2, 0, 3]),
 (24, 52, "coordenadores", "Eixo 3 - Acompanhamento de egressos", EGR, "egressos", [2.00, 1.67, 2.00, 2.00]),
 (25, 53, "docentes", "Eixo 3 - Acompanhamento de egressos", EGR, "egressos", [2.44, 2.11, 1.89, 2.11]),
 (26, 55, "direcao", "Eixo 3 - Internacionalização", INT, "internacionalizacao", [4, 3, 0, 0, 4, 0]),
 (27, 56, "coordenadores", "Eixo 3 - Internacionalização", INT, "internacionalizacao", [3.00, 2.00, 2.00, 1.50, 2.00, 2.00]),
 (28, 57, "docentes", "Eixo 3 - Internacionalização", INT, "internacionalizacao", [3.00, 2.78, 2.72, 2.29, 2.76]),
 (29, 58, "estudantes", "Eixo 3 - Internacionalização", INT[1:3], "internacionalizacao", [2.79, 2.72]),
 (30, 60, "direcao", "Eixo 3 - Comunicação com a sociedade", COM, "comunicacao", [5, 5, 4, 5, 4, 5]),
 (31, 61, "coordenadores", "Eixo 3 - Comunicação com a sociedade", COM, "comunicacao", [2.33, 3.00, 3.67, 3.67, 3.67, 3.00]),
 (32, 62, "docentes", "Eixo 3 - Comunicação com a sociedade", COM, "comunicacao", [3.35, 3.58, 3.15, 3.65]),
 (33, 63, "estudantes", "Eixo 3 - Comunicação com a sociedade", COM, "comunicacao", [3.35, 3.31, 3.32]),
 (34, 64, "tecnicos", "Eixo 3 - Comunicação com a sociedade (gráfico de recursos de TIC)", TIC3, "equipamentos_ti", [3.92, 4.08, 3.75]),
 (35, 67, "direcao", "Eixo 3 - Atendimento aos discentes", ATD, ATD_T, [4, 3, 0, 2, 4, 3]),
 (36, 68, "coordenadores", "Eixo 3 - Atendimento aos discentes", ATD, ATD_T, [3.00, 3.00, 3.00, 3.50, 3.50, 3.50]),
 (37, 69, "docentes", "Eixo 3 - Atendimento aos discentes", [ATD[0], ATD[1], ATD[3], ATD[4]], [ATD_T[0], ATD_T[1], ATD_T[3], ATD_T[4]], [3.42, 3.30, 3.25, 3.53]),
 (38, 70, "estudantes", "Eixo 3 - Atendimento aos discentes", [ATD[0], ATD[1], ATD[3]], [ATD_T[0], ATD_T[1], ATD_T[3]], [3.00, 3.15, 3.19]),
 (39, 72, "direcao", "Eixo 3 - Produção discente e eventos", EVT, "eventos_cultura", [5, 4]),
 (40, 73, "coordenadores", "Eixo 3 - Produção discente e eventos", EVT, "eventos_cultura", [3.33, 2.67]),
 (41, 74, "docentes", "Eixo 3 - Produção discente e eventos", EVT, "eventos_cultura", [3.00, 2.89]),
 (42, 75, "estudantes", "Eixo 3 - Produção discente e eventos", EVT, "eventos_cultura", [2.91, 2.94]),
 (43, 81, "direcao", "Eixo 4 - Capacitação docente", CAPD, "capacitacao_servidores", [4, 4]),
 (44, 82, "coordenadores", "Eixo 4 - Capacitação docente", CAPD, "capacitacao_servidores", [4, 4]),
 (45, 83, "docentes", "Eixo 4 - Capacitação docente", CAPD, "capacitacao_servidores", [3.70, 4.24]),
 (46, 86, "direcao", "Eixo 4 - Capacitação dos técnicos-administrativos", CAPT, "capacitacao_servidores", [4, 4]),
 (47, 87, "tecnicos", "Eixo 4 - Capacitação dos técnicos-administrativos", CAPT, "capacitacao_servidores", [3.50, 3.21]),
 (48, 90, "direcao", "Eixo 4 - Gestão institucional", GES, "gestao_direcao", [4, 5, 5, 5]),
 (49, 91, "coordenadores", "Eixo 4 - Gestão institucional", GES, "gestao_direcao", [3.67, 3.33, 3.67, 3.00]),
 (50, 92, "docentes", "Eixo 4 - Gestão institucional", GES, "gestao_direcao", [3.58, 3.30, 3.79, 3.53]),
 (51, 94, "estudantes", "Eixo 4 - Gestão institucional", GES_EST, "gestao_direcao", [3.37, 2.81, 3.05]),
 (52, 95, "tecnicos", "Eixo 4 - Gestão institucional", GES, "gestao_direcao", [3.71, 3.36, 3.14, 3.50]),
 (53, 98, "direcao", "Eixo 4 - Sustentabilidade financeira", SUS, "gestao_direcao", [5, 5, 5]),
 (54, 99, "coordenadores", "Eixo 4 - Sustentabilidade financeira", SUS, "gestao_direcao", [2.67, 3.00, 3.00]),
 (55, 100, "tecnicos", "Eixo 4 - Sustentabilidade financeira", [SUS[1]], "gestao_direcao", [3.36]),
 (56, 103, "direcao", "Eixo 5 - Instalações administrativas", INST, INST_T, [4, 3, 4]),
 (57, 104, "coordenadores", "Eixo 5 - Instalações administrativas", INST, INST_T, [3.67, 3.33, 3.67]),
 (58, 105, "tecnicos", "Eixo 5 - Instalações administrativas", INST, INST_T, [4.14, 3.21, 4.07]),
 (59, 107, "direcao", "Eixo 5 - Salas de aula", SALA, SALA_T, [4, 4, 4, 2]),
 (60, 108, "coordenadores", "Eixo 5 - Salas de aula", SALA, SALA_T, [3.33, 3.33, 3.33, 3.00]),
 (61, 109, "docentes", "Eixo 5 - Salas de aula", SALA, SALA_T, [4.05, 3.67, 4.00, 3.05]),
 (62, 111, "direcao", "Eixo 5 - Auditório", AUD, AUD_T, [2, 3, 5]),
 (63, 112, "coordenadores", "Eixo 5 - Auditório", AUD, AUD_T, [2.67, 2.67, 2.67]),
 (64, 113, "docentes", "Eixo 5 - Auditório", AUD, AUD_T, [3.05, 3.25, 3.68]),
 (65, 114, "tecnicos", "Eixo 5 - Auditório", AUD, AUD_T, [3.50, 3.57, 4.00]),
 (66, 115, "estudantes", "Eixo 5 - Auditório", AUD, AUD_T, [3.26, 3.33, 3.35]),
 (67, 117, "direcao", "Eixo 5 - Salas de professores", PROF, PROF_T, [5, 4, 5, 3]),
 (68, 118, "coordenadores", "Eixo 5 - Salas de professores", PROF, PROF_T, [4.33, 4.00, 4.00, 3.33]),
 (69, 119, "docentes", "Eixo 5 - Salas de professores", PROF, PROF_T, [4.05, 4.43, 4.71, 3.60]),
 (70, 121, "direcao", "Eixo 5 - Espaços de convivência e alimentação", CONV, CONV_T, [4, 4, 3]),
 (71, 122, "coordenadores", "Eixo 5 - Espaços de convivência e alimentação", CONV, CONV_T, [2.50, 3.50, 3.00]),
 (72, 123, "docentes", "Eixo 5 - Espaços de convivência e alimentação", CONV, CONV_T, [3.79, 4.05, 3.63]),
 (73, 124, "tecnicos", "Eixo 5 - Espaços de convivência e alimentação", CONV, CONV_T, [4.09, 4.17, 4.08]),
 (74, 125, "estudantes", "Eixo 5 - Espaços de convivência e alimentação", CONV, CONV_T, [3.22, 3.59, 3.14]),
 (75, 128, "direcao", "Eixo 5 - Laboratórios", LAB, LAB_T, [3, 3, 4, 4, 3]),
 (76, 129, "coordenadores", "Eixo 5 - Laboratórios", LAB, LAB_T, [3.33, 3.67, 3.67, 3.33, 2.67]),
 (77, 130, "docentes", "Eixo 5 - Laboratórios", LAB, LAB_T, [3.80, 3.79, 3.67, 3.95, 3.40]),
 (78, 132, "direcao", "Eixo 5 - Infraestrutura destinada à CSA", CSA, "autoavaliacao_participacao", [4, 4, 5, 3]),
 (79, 133, "coordenadores", "Eixo 5 - Infraestrutura destinada à CSA", CSA, "autoavaliacao_participacao", [4, 4, 4, 4]),
 (80, 134, "docentes", "Eixo 5 - Infraestrutura destinada à CSA", CSA, "autoavaliacao_participacao", [3.64, 3.71, 3.71, 3.50]),
 (81, 136, "direcao", "Eixo 5 - Biblioteca", BIB, "biblioteca", [5, 5, 5, 5]),
 (82, 137, "coordenadores", "Eixo 5 - Biblioteca", BIB, "biblioteca", [4.00, 4.00, 4.33, 4.33]),
 (83, 138, "docentes", "Eixo 5 - Biblioteca", BIB, "biblioteca", [4.48, 4.62, 4.20, 4.38]),
 (84, 139, "tecnicos", "Eixo 5 - Biblioteca", BIB, "biblioteca", [4.64, 4.21, 4.71, 4.64]),
 (85, 140, "estudantes", "Eixo 5 - Biblioteca", BIB, "biblioteca", [4.29, 4.25, 4.36, 4.14]),
 (86, 142, "direcao", "Eixo 5 - Salas de apoio de informática", INF, "equipamentos_ti", [3, 4, 5]),
 (87, 143, "coordenadores", "Eixo 5 - Salas de apoio de informática", INF, "equipamentos_ti", [3.67, 3.00, 3.67]),
 (88, 144, "docentes", "Eixo 5 - Salas de apoio de informática", INF, "equipamentos_ti", [3.67, 3.57, 4.10]),
 (89, 145, "tecnicos", "Eixo 5 - Salas de apoio de informática", INF, "equipamentos_ti", [3.86, 4.00, 4.00]),
 (90, 146, "estudantes", "Eixo 5 - Salas de apoio de informática", INF, "equipamentos_ti", [3.68, 3.54, 3.71]),
 (91, 148, "direcao", "Eixo 5 - Instalações sanitárias", SAN, "banheiros", [4, 4]),
 (92, 149, "coordenadores", "Eixo 5 - Instalações sanitárias", SAN, "banheiros", [3.67, 4.33]),
 (93, 150, "docentes", "Eixo 5 - Instalações sanitárias", SAN, "banheiros", [4.14, 4.14]),
 (94, 151, "tecnicos", "Eixo 5 - Instalações sanitárias", SAN, "banheiros", [4.21, 3.57]),
 (95, 152, "estudantes", "Eixo 5 - Instalações sanitárias", SAN, "banheiros", [3.75, 3.78]),
 (96, 154, "direcao", "Eixo 5 - Tecnologias da informação e comunicação", TICI, "equipamentos_ti", [3, 4, 5]),
 (97, 155, "coordenadores", "Eixo 5 - Tecnologias da informação e comunicação", TICI, "equipamentos_ti", [2.33, 2.67, 4.00]),
 (98, 156, "docentes", "Eixo 5 - Tecnologias da informação e comunicação", TICI, "equipamentos_ti", [3.38, 3.48, 3.84]),
 (99, 157, "tecnicos", "Eixo 5 - Tecnologias da informação e comunicação", TICI, "equipamentos_ti", [3.50, 3.43, 3.86]),
 (100, 182, "estudantes", "Cursos - NDE e Colegiado de Curso", NDE, "coordenacao_curso", [3.61, 3.48]),
 (101, 183, "docentes", "Cursos - NDE e Colegiado de Curso", NDE, "coordenacao_curso", [4.17, 4.16]),
]

# text trechos: (g,q) -> (page, trecho)
T = {}
def tx(g, qs, p, tr):
    for q in qs:
        T[(g, q)] = (p, tr)
tx(43, [1, 2], 81, "os quais obtiveram pontuação de 4 pontos")
tx(44, [1, 2], 82, "com média de 4 pontos em ambos os quesitos")
tx(45, [1], 84, "ficou com média de 3.70 pontos")
tx(45, [2], 84, "a média foi de 4.24 pontos")
tx(46, [1, 2], 87, "com média nas perguntas de 4 pontos")
tx(47, [1], 88, "questão foi de 3.50 pontos")
tx(47, [2], 88, "pergunta foi de 3.21 pontos")
tx(48, [1], 90, "a média da resposta foi de 4 pontos")
tx(48, [2, 3, 4], 91, "com a pontuação máxima de 5 pontos")
tx(49, [1], 91, "sendo a média de 3.67 pontos")
tx(49, [2], 92, "com média geral de 3.33 pontos")
tx(49, [3], 92, "com média de 3.67")
tx(49, [4], 92, "com média final de 3 pontos")
tx(50, [1], 93, "A média da primeira questão foi de 3.58 pontos")
tx(50, [2], 93, "3.30 pontos. Para eles")
tx(50, [3], 93, "A terceira questão obteve a maior pontuação: 3.79 pontos")
tx(50, [4], 93, "obteve a média de 3.53 pontos")
tx(51, [1], 94, "Com a média de 3.37 pontos")
tx(51, [2], 94, "questão, com média de 2.81 pontos")
tx(51, [3], 95, "A média desta questão foi de 3.05 pontos")
tx(52, [1], 96, "A média da questão foi de 3.71 pontos")
tx(52, [2], 96, "A pergunta ficou com média de 3.36")
tx(52, [3], 96, "Com 3.14 pontos de média geral")
tx(52, [4], 96, "A quarta questão obteve a média de 3.50")
tx(53, [1, 2, 3], 98, "obtiveram a média de 5 pontos")
tx(54, [1], 99, "Com média geral de 2.67 pontos")
tx(54, [2], 100, "A segunda questão obteve média geral de 3.00 pontos")
tx(54, [3], 100, "Também com média geral de 3.00 pontos")
tx(55, [1], 100, "Com média geral de 3.36 pontos")
tx(56, [1, 3], 103, "com a média 4,00 e acessibilidade com a média")
tx(56, [2], 103, "3,00.")
tx(57, [1], 104, "adequação às atividades, com 3,67")
tx(57, [3], 104, "(mobiliário, equipamentos e similares) 3,67")
tx(57, [2], 104, "média 3,33 respectivamente")
tx(58, [1], 105, "média 4,14 referente ao atendimento")
tx(58, [2], 105, "acessibilidade com 3,21")
tx(59, [1, 2, 3], 107, "obtiveram e mesma média 4,00")
tx(59, [4], 107, "obteve a menor média 2,00")
tx(60, [1, 2, 3], 108, "obtiveram e mesma média 3,33")
tx(60, [4], 108, "obteve a menor média 3,00")
tx(62, [1], 111, "considerando a acessibilidade” média 2,00")
tx(62, [2], 111, "qualidade acústica” média 3,00")
tx(62, [3], 111, "a média máxima foi de 5,00")
tx(63, [1, 2, 3], 112, "todos com a média 2,67")
tx(64, [1, 3], 113, "média de 3,68 e menor de 3,05")
tx(65, [3], 114, "A média máxima foi de 4,00 ponto")
tx(66, [3], 115, "a média máxima foi de 3,35 pontos")
tx(67, [1, 3], 117, "similares) com média 5,00")
tx(67, [2, 4], 117, "média de 3,00 e acessibilidade 4,00")
tx(68, [1], 118, "com média 4,33")
tx(68, [4], 118, "com média 3,33")
tx(69, [1], 119, "atendimento aos alunos” média 4,05")
tx(69, [2], 119, "“Acessibilidade” 4,43")
tx(69, [3], 119, "similares)” média 4,71")
tx(69, [4], 119, "diferenciados” média 3,60")
tx(70, [1, 2], 121, "ambos com média 4,00")
tx(70, [3], 121, "“satisfatório” média 3,00")
tx(71, [1], 122, "(alimentação) ” média 2,50")
tx(71, [2], 122, "com média 3,50")
tx(71, [3], 122, "média 3,00. Tendo nesse quesito")
tx(72, [1], 123, "(alimentação)” média 3,79")
tx(72, [2], 123, "com média 4,05")
tx(72, [3], 123, "média 3,63. Tendo nesse quesito")
tx(73, [1], 124, "(alimentação)” média 4,09")
tx(73, [2], 124, "com média 4,17")
tx(73, [3], 124, "média 4,08. Tendo nesse quesito")
tx(74, [1], 125, "(alimentação)” média 3,22")
tx(74, [2], 125, "média 3,59 e no item")
tx(74, [3], 125, "média 3,14. Tendo nesse")
tx(75, [1, 2, 5], 128, "tiveram a média menor 3,00")
tx(75, [3, 4], 128, "ficaram com a média 4,00")
tx(76, [1], 129, "“Adequação ao serviço prestado” média 3,33")
tx(76, [2, 3], 129, "tiveram a média menor 3,67")
tx(76, [5], 129, "“Existência de recursos tecnológicos” média 2,67")
tx(76, [4], 129, "ficaram com a média 3,33")
tx(77, [1], 130, "“Adequação ao serviço prestado” média 3,80")
tx(77, [2], 130, "“Acessibilidade” média 3,79")
tx(77, [5], 130, "recursos tecnológicos” média 3,40")
tx(77, [3], 131, "das normas de segurança” média 3,67")
tx(78, [1, 2], 132, "a média foram 4,00")
tx(78, [3], 132, "no Q3 média 5,00")
tx(78, [4], 132, "no Q4 média 3,00")
tx(79, [1, 2, 3, 4], 133, "média 4,00, mas o nível")
tx(80, [1], 134, "Q1 média 3,64")
tx(80, [2, 3], 134, "Q2 e Q3 média 3,71")
tx(80, [4], 134, "média 3,50, mas o nível")
tx(81, [1, 2, 3, 4], 136, "todos os quesitos receberam média máxima 5,00")
tx(82, [1, 2], 137, "no Q1 e Q2 tiveram a média 4,00")
tx(82, [3, 4], 137, "no Q3 e Q4 tiveram a média 4,33")
for q, v in zip([1, 2, 3, 4], ["4,48", "4,62", "4,20", "4,38"]):
    tx(83, [q], 138, "no Q%d média %s" % (q, v))
tx(84, [1], 140, "no Q1 média 4,64")
tx(84, [2], 140, "média 4,21")
tx(84, [3], 140, "no Q3 média 4,71")
tx(84, [4], 140, "no Q4 média 4,64")
for q, v in zip([1, 2, 3, 4], ["4,29", "4,25", "4,36", "4,14"]):
    tx(85, [q], 141, "no Q%d média %s" % (q, v))
for q, v in zip([1, 2, 3], ["3,00", "4,00", "5,00"]):
    tx(86, [q], 142, "no Q%d média %s" % (q, v))
for q, v in zip([1, 2, 3], ["3,67", "3,00", "3,67"]):
    tx(87, [q], 143, "no Q%d média %s" % (q, v))
tx(88, [1], 144, "no Q1 média 3,67")
tx(88, [2], 144, "3,57, nível")
tx(88, [3], 144, "no Q3 média 4,10")
tx(89, [2], 145, "no Q2 média 4,00")
tx(89, [3], 145, "no Q3 média 4,00")
tx(90, [1], 146, "no Q1 média 3,68")
tx(90, [2], 146, "3,54, nível")
tx(90, [3], 146, "no Q3 média 3,71")
tx(91, [1], 148, "no Q1 média 4,00")
tx(91, [2], 148, "no Q2 média 4,00")
tx(92, [1], 149, "no Q1 média 3,67")
tx(92, [2], 149, "Q2 média 4,33")
tx(93, [1], 150, "no Q1 média 4,14")
tx(93, [2], 150, "4,14, nível")
tx(94, [1], 151, "no Q1 média 4,21")
tx(94, [2], 151, "Q2 média 3,57")
tx(95, [1], 152, "no Q1 média 3,75")
tx(95, [2], 152, "3,78, nível")
for g, p, vs in [(96, 154, ["3,00", "4,00", "5,00"]), (97, 155, ["2,33", "2,67", "4,00"]),
                 (98, 156, ["3,38", "3,48", "3,84"]), (99, 157, ["3,50", "3,43", "3,86"])]:
    tx(g, [1], p, "no Q1 média %s" % vs[0])
    tx(g, [2], p, "Q2 média %s" % vs[1])
    tx(g, [3], p, "Q3 média %s" % vs[2])
tx(100, [1, 2], 182, "com médias, 3,61 e 3,48")

# distributions (keys 5..1; NA in observacao)
DIST = {
 (45, 1): ({"5": 28.57, "4": 28.57, "3": 28.57, "1": 9.52}, "4,76% não se aplica/não respondeu (texto p. 83-84)."),
 (45, 2): ({"5": 28.57, "4": 42.86, "3": 9.52}, "19,05% não souberam ou não responderam (texto p. 84)."),
 (47, 1): ({"5": 14.29, "4": 42.86, "3": 28.57, "2": 7.14, "1": 7.14}, None),
 (47, 2): ({"5": 7.14, "4": 50.0, "3": 21.43, "1": 21.43}, None),
 (49, 1): ({"5": 33.33, "4": 33.33, "2": 33.33}, None),
 (49, 2): ({"5": 33.33, "3": 33.33, "2": 33.33}, None),
 (49, 3): ({"4": 66.67, "3": 33.33}, None),
 (49, 4): ({"4": 33.33, "3": 33.33, "2": 33.33}, None),
 (50, 1): ({"5": 28.57, "4": 23.81, "3": 19.05, "2": 9.52, "1": 9.52}, "9,52% não se aplica/não sabe responder."),
 (50, 2): ({"5": 23.81, "4": 14.29, "3": 28.57, "2": 23.81, "1": 4.76}, "4,76% não se aplica/não soube responder."),
 (50, 3): ({"5": 33.33, "4": 19.05, "3": 28.57, "2": 4.76, "1": 4.76}, "9,52% não se aplica/não soube responder."),
 (50, 4): ({"5": 23.81, "4": 28.57, "3": 19.05, "2": 9.52, "1": 9.52}, "9,52% não se aplica/não sabe responder."),
 (51, 1): ({"5": 14.63, "4": 34.76, "3": 25.61, "2": 14.63, "1": 6.71}, "3,66% não se aplica/não souberam responder."),
 (51, 2): ({"5": 6.71, "4": 25.0, "3": 28.05, "2": 18.29, "1": 19.51}, "2,44% não se aplica/não souberam responder."),
 (51, 3): ({"5": 6.10, "4": 33.54, "3": 25.61, "2": 18.90, "1": 10.98}, "4,88% não se aplica/não soube responder."),
 (52, 1): ({"5": 7.14, "4": 64.29, "3": 21.43, "2": 7.14}, None),
 (52, 2): ({"5": 7.14, "4": 50.0, "3": 21.43, "2": 14.29, "1": 7.14}, None),
 (52, 3): ({"5": 7.14, "4": 42.86, "3": 14.29, "2": 28.57, "1": 7.14}, None),
 (52, 4): ({"5": 7.14, "4": 57.14, "3": 14.29, "2": 21.43}, None),
 (54, 1): ({"4": 33.33, "3": 33.33, "1": 33.33}, None),
 (54, 2): ({"4": 33.33, "2": 33.33}, "33,33% não se aplica/não soube responder."),
 (54, 3): ({"3": 66.67}, "33,33% não se aplica/não souberam responder."),
 (55, 1): ({"4": 50.0, "3": 35.71, "2": 14.29}, None),
 (76, 1): ({"4": 66.67, "2": 33.33}, None),
 (76, 2): ({"5": 33.33, "4": 33.33, "2": 33.33}, None),
 (76, 3): ({"5": 33.33, "4": 33.33, "2": 33.33}, None),
 (76, 4): ({"4": 66.67, "2": 33.33}, None),
 (76, 5): ({"4": 33.33, "3": 33.33, "1": 33.33}, None),
}

CLS = {}
def cl(g, qs, c):
    for q in qs:
        CLS[(g, q)] = c
cl(2, [1, 8, 10], "oportunidade")
cl(7, [5], "oportunidade")
cl(12, [1], "oportunidade")
cl(13, [4], "oportunidade")
cl(15, [2], "oportunidade")
cl(16, [1, 2, 3, 4, 5], "oportunidade")
cl(17, [1, 2, 3, 4, 5], "oportunidade")
cl(18, [3], "oportunidade")
cl(19, [2], "oportunidade")
cl(20, [5], "oportunidade")
cl(22, [3], "oportunidade")
cl(23, [1, 2, 3, 4], "fragilidade")
cl(24, [1, 2, 3, 4], "oportunidade")
cl(25, [1, 2, 3, 4], "oportunidade")
cl(27, [2, 4, 5, 6], "oportunidade")
cl(28, [1, 2, 3, 4, 5], "oportunidade")
cl(29, [1, 2], "oportunidade")
cl(31, [1], "oportunidade")
cl(35, [2, 4, 6], "oportunidade")
cl(36, [1, 2, 3, 4, 5, 6], "oportunidade")
cl(38, [2, 3], "oportunidade")
cl(40, [2], "oportunidade")
cl(41, [1, 2], "oportunidade")
cl(42, [1, 2], "oportunidade")
cl(57, [1], "oportunidade")
cl(58, [1, 2], "oportunidade")
cl(61, [1, 2, 3, 4], "bem_avaliado")
cl(63, [1, 2, 3], "oportunidade")
cl(69, [1, 2, 3, 4], "bem_avaliado")
for g in range(81, 86):
    cl(g, [1, 2, 3, 4], "bem_avaliado")
cl(100, [1, 2], "bem_avaliado")
cl(101, [1, 2], "bem_avaliado")

ZERO_NOTE = "O gráfico imprime 'Média = 0.00', valor impossível na escala de 1 a 5 (provavelmente só houve respostas 'Não se aplica'); registrado como null."

ind = []
titles = {}
for row in C:
    g, p, pub, dim, labels, temas, vals = row[:7]
    qn = row[7] if len(row) > 7 else list(range(1, len(vals) + 1))
    tt = title(g, p)
    titles[g] = tt
    for i, (q, v) in enumerate(zip(qn, vals)):
        if labels is None:  # Gráfico 1
            if q <= 3:
                perg = PLAN10[q - 1]
            else:
                perg = "Barra rotulada (Q%d); os rótulos do gráfico não correspondem à legenda Q1 a Q10" % q
        elif g in (37, 38, 9, 10, 29, 55, 4, 3, 5):
            perg = labels[i]
        else:
            perg = labels[q - 1] if q - 1 < len(labels) else "Q%d" % q
        if g == 11 and q == 6:
            perg = ENS[5] + " (barra Q6 sem legenda neste gráfico; texto da questão conforme gráfico 14)"
        tema = temas if isinstance(temas, str) else temas[(q - 1) if g not in (37, 38) else i]
        rec = {"id": "2018-g%d-q%d-%s" % (g, q, pub), "dimensao": dim, "tema": tema,
               "pergunta": "(Q%d) %s" % (q, perg), "publico": pub, "curso": None}
        media = None if v == 0 else float(v)
        rec["media"] = media
        rec["escala_max"] = 5
        rec["pct_positivo"] = None
        rec["pct_negativo"] = None
        d = DIST.get((g, q))
        rec["distribuicao"] = d[0] if d else None
        rec["classificacao_relatorio"] = CLS.get((g, q))
        rec["tabela"] = tt
        obs = []
        if d and d[1]:
            obs.append(d[1])
        if (g, q) in T and v != 0:
            tp, tr = T[(g, q)]
            vs = ("%.2f" % v)
            ok = vs in tr or vs.replace(".", ",") in tr or ("%d" % v in tr and float(v).is_integer())
            if not ok:
                PROBLEMS.append(("VALNOTINTRECHO", g, q, tr))
            rec["pagina"] = tp
            rec["trecho"] = tr
            rec["origem"] = "texto"
            chk(tp, tr, "g%d q%d" % (g, q))
        else:
            rec["pagina"] = p
            rec["trecho"] = "Gráfico %d, rótulo (Q%d) Média = %.2f" % (g, q, v)
            rec["origem"] = "grafico"
        if v == 0:
            obs.append(ZERO_NOTE)
        if g == 77 and q == 4:
            obs.append("O texto (p. 131) informa média 3,97; o gráfico mostra 3.95. Registrado o valor do gráfico.")
        if g == 89 and q == 1:
            obs.append("O texto (p. 145) informa média 3,68; o gráfico mostra 3.86. Registrado o valor do gráfico.")
        if g == 34:
            obs.append("Gráfico inserido na seção de comunicação, mas título e legenda tratam de recursos de TIC.")
        if g == 13:
            obs.append("O texto atribui este gráfico aos técnico-administrativos; o título indica docentes.")
        if obs:
            rec["observacao"] = " ".join(obs)
        ind.append(rec)

# extra text-only indicators
def extra(id_, dim, tema, perg, pub, media, tab, p, tr, pctpos=None, cls=None, obs=None):
    chk(p, tr, id_)
    r = {"id": id_, "dimensao": dim, "tema": tema, "pergunta": perg, "publico": pub, "curso": None,
         "media": media, "escala_max": 5, "pct_positivo": pctpos, "pct_negativo": None, "distribuicao": None,
         "classificacao_relatorio": cls, "tabela": tab, "pagina": p, "trecho": tr, "origem": "texto"}
    if obs:
        r["observacao"] = obs
    ind.append(r)
extra("2018-g61-geral-docentes", "Eixo 5 - Salas de aula", "salas_aula", "Salas de aula: média geral do quesito",
      "docentes", 3.69, titles[61], 109, "a média geral para o presente quesito ficou em mais ou menos 3,69", cls="bem_avaliado",
      obs="O relatório escreve 'mais ou menos 3,69'.")
extra("2018-g66-conjunto-estudantes", "Eixo 5 - Auditório", "infraestrutura_geral",
      "Auditório: percentual que considera os itens bom, muito bom ou satisfatório", "estudantes", None, titles[66], 115,
      "um percentual de 70% dos avaliadores que consideram os itens avaliados como bom, muito", pctpos=70.0,
      obs="Percentual agregado dos itens do auditório; inclui 'satisfatório' entre as respostas favoráveis, como no texto.")
extra("2018-g69-geral-docentes", "Eixo 5 - Salas de professores", "condicoes_trabalho",
      "Sala dos professores: média geral do quesito", "docentes", 4.19, titles[69], 119, "a média geral foi 4,19", cls="bem_avaliado")
LABG = [("Q1: média geral 3,37", 3.37), ("no Q2: média geral 3,48", 3.48), ("no Q3: média geral 3,78", 3.78),
        ("geral 3,76, ficando com o nível", 3.76), ("Q5: média geral 3,02", 3.02)]
for i, (tr, v) in enumerate(LABG):
    extra("2018-lab-geral-q%d-todos" % (i + 1), "Eixo 5 - Laboratórios", LAB_T[i], "(Q%d) %s (média geral entre segmentos)" % (i + 1, LAB[i]),
          "todos", v, "Análise cruzada dos gráficos 75 a 77", 131, tr,
          obs="Média geral impressa no texto; o relatório não explica como foi calculada.")
extra("2018-biblioteca-insatisfacao-todos", "Eixo 5 - Biblioteca", "biblioteca",
      "Biblioteca: nível de insatisfação somando todos os segmentos", "todos", None, "Análise dos gráficos 81 a 85", 141,
      "nível baixo de insatisfação com um percentual de 2%", cls="bem_avaliado",
      obs="pct_negativo = 2 (insatisfação); o texto diz ainda que o nível 'Muito bom' ficou entre 50% e 100%.")
ind[-1]["pct_negativo"] = 2.0

ids = [r["id"] for r in ind]
assert len(ids) == len(set(ids)), "dup ids"

# ---------------- other sections ----------------
def tr_(p, tr, ctx):
    chk(p, tr, ctx)
    return tr

adesao = {
 "total": {"respondentes": None, "populacao": None, "pct": None, "pagina": 19, "trecho": None},
 "por_publico": [
  {"publico": "direcao", "curso": None, "etapa": "2018-2", "respondentes": 1, "populacao": 1, "pct": 100.0, "pct_calculado": False, "pagina": 19, "trecho": tr_(19, "1/1", "ad"), "trecho_pct": "100%"},
  {"publico": "coordenadores", "curso": None, "etapa": "2018-2", "respondentes": 3, "populacao": 3, "pct": 100.0, "pct_calculado": False, "pagina": 19, "trecho": tr_(19, "3/3", "ad"), "trecho_pct": "100%"},
  {"publico": "docentes", "curso": None, "etapa": "2018-2", "respondentes": 21, "populacao": 32, "pct": 66.0, "pct_calculado": False, "pagina": 19, "trecho": tr_(19, "21/32", "ad"), "trecho_pct": tr_(19, "66%", "ad")},
  {"publico": "estudantes", "curso": None, "etapa": "2018-1", "respondentes": 338, "populacao": 496, "pct": 68.0, "pct_calculado": False, "pagina": 19, "trecho": tr_(19, "338/496 68%", "ad")},
  {"publico": "estudantes", "curso": None, "etapa": "2018-2", "respondentes": 164, "populacao": 439, "pct": 37.0, "pct_calculado": False, "pagina": 19, "trecho": tr_(19, "164/439", "ad"), "trecho_pct": tr_(19, "37%", "ad")},
  {"publico": "tecnicos", "curso": None, "etapa": "2018-2", "respondentes": 14, "populacao": 18, "pct": 78.0, "pct_calculado": False, "pagina": 19, "trecho": tr_(19, "14/18", "ad"), "trecho_pct": tr_(19, "78%", "ad")},
 ],
 "por_curso": [],
 "observacao": "Tabela 3 (p. 19, fonte SIAI/AGETIC) traz respondentes/população e percentual por segmento. Estudantes aparecem nas duas etapas (2018-1 e 2018-2); direção, coordenadores, docentes e técnicos só em 2018-2. Não há total geral nem adesão por curso. A população de estudantes muda entre as etapas (496 e 439). Percentuais copiados como impressos (arredondados, ex.: 21/32 impresso como 66%)."
}

def num(ind_, valor, unidade, p, tr, curso=None):
    chk(p, tr, ind_)
    return {"indicador": ind_, "curso": curso, "valor": valor, "unidade": unidade, "pagina": p, "trecho": tr}

contexto = {
 "cursos_ofertados": ["administracao", "matematica", "psicologia"],
 "marcos": [
  {"texto": "Resolução do Conselho Universitário cria os cursos de Administração, Matemática e Psicologia em Paranaíba (2001).", "pagina": 15, "trecho": tr_(15, "Pela Resolução Coun nº 10, de 03 de maio de 2001, foram criados três cursos superiores de", "m")},
  {"texto": "Início da construção do prédio próprio do câmpus em janeiro de 2006; aulas no novo prédio a partir do 2º semestre de 2007.", "pagina": 15, "trecho": tr_(15, "Em 11 de Janeiro de 2006 foi iniciada a construção do prédio definitivo do Campus de", "m")},
  {"texto": "Inauguração do bloco anexo de Psicologia (clínica escola e laboratório de psicologia experimental) em 2008.", "pagina": 16, "trecho": tr_(16, "de nosso Campus, em 06/11/2008 foi inaugurado o bloco anexo ao Curso de Psicologia dividido em", "m")},
  {"texto": "Inauguração do bloco 2 em outubro de 2016, com biblioteca, secretarias, salas dos professores e espaço de convivência.", "pagina": 16, "trecho": tr_(16, "em outubro de 2016 foi inaugurado o bloco 2 do CPAR", "m")},
  {"texto": "Elaboração do Plano de Desenvolvimento da Unidade (PDU 2018/2021).", "pagina": 16, "trecho": tr_(16, "foi elaborado o Plano de Desenvolvimento da Unidade – PDU 2018/2021", "m")},
  {"texto": "Em 2018 não houve novos cursos nem aumento de vagas.", "pagina": 34, "trecho": tr_(34, "Não houve acréscimo de cursos e/ou aumento de vagas de cursos.", "m")},
  {"texto": "No fim de 2018, as vagas de representantes docente, discente e técnico no Conselho de Câmpus estavam vagas, por término de mandatos sem novas indicações.", "pagina": 88, "trecho": tr_(88, "docente, discente e técnico-administrativo se encontram vagas no final de 2018, tendo em", "m")},
 ],
 "numeros": [
  num("estudantes_graduacao", 439, "pessoas", 106, "que a unidade atendeu a 439 discentes, em 3 cursos"),
  num("docentes", 32, "pessoas", 18, "32"),
  num("tecnicos", 18, "pessoas", 18, "18"),
  num("docentes_doutores", 24, "pessoas", 77, "24"),
  num("docentes_mestres", 7, "pessoas", 77, "7"),
  num("docentes_mestres_e_doutores_pct", 96.87, "%", 77, "O corpo docente do Campus de Paranaíba é composto por 96,87% de mestres e"),
  num("docentes_tempo_integral_pct", 84.37, "%", 77, "doutores, e por 84,37% de docentes em tempo integral"),
  num("docentes_em_pos_doutorado", 3, "pessoas", 79, "3"),
  num("docentes_em_doutorado", 6, "pessoas", 79, "6"),
  num("cursos_capacitacao_docentes", 5, "cursos", 80, "Em 2018, foram oferecidos 5 cursos aos docentes do CPAR."),
  num("docentes_em_cursos_na_ies", 28, "pessoas", 80, "28"),
  num("docentes_com_auxilio_eventos", 10, "pessoas", 80, "10"),
  num("cursos_capacitacao_tecnicos", 4, "cursos", 85, "Em 2018, foram oferecidos 4 cursos de desenvolvimento pessoal e profissional aos"),
  num("tecnicos_em_cursos_na_ies", 18, "pessoas", 85, "18"),
  num("tecnicos_em_cursos_externos", 2, "pessoas", 85, "2"),
  num("vagas_anuais", 130, "vagas", 34, "Não houve acréscimo de cursos e/ou aumento de vagas de cursos.") if False else num("disciplinas_com_monitoria", 24, "disciplinas", 34, "24"),
  num("monitores_bolsistas", 6, "pessoas", 34, "6"),
  num("monitores_voluntarios", 22, "pessoas", 34, "22"),
  num("bolsistas_pibid", 11, "pessoas", 34, "11"),
  num("estudantes_iniciacao_cientifica", 8, "pessoas", 40, "8"),
  num("projetos_extensao", 11, "projetos", 45, "No CPAR foram desenvolvidos 11 projetos de extensão em 2018 com participação de"),
  num("docentes_em_extensao", 15, "pessoas", 45, "15"),
  num("estudantes_extensao_bolsistas", 3, "pessoas", 45, "3"),
  num("estudantes_extensao_voluntarios", 50, "pessoas", 45, "50"),
  num("estudantes_com_auxilios_e_bolsas", 147, "auxílios/bolsas", 66, "147"),
  num("auxilio_permanencia", 43, "pessoas", 65, "43"),
  num("auxilio_moradia", 23, "pessoas", 66, "23"),
  num("auxilio_alimentacao", 51, "pessoas", 66, "51"),
  num("atendimentos_psicologicos_estudantes", 43, "atendimentos", 180, "Foram realizados 43 atendimentos psicológicos para os acadêmicos no serviço de"),
  num("salas_de_aula", 15, "salas", 106, "A CPAR possui 15 salas de aula, com capacidade para atender, no total, 650"),
  num("capacidade_salas_de_aula", 650, "lugares", 106, "A CPAR possui 15 salas de aula, com capacidade para atender, no total, 650"),
  num("capacidade_auditorio", 109, "lugares", 110, "109"),
  num("laboratorios_e_ambientes_praticos", 7, "espaços", 126, "7"),
  num("computadores_laboratorios_informatica", 50, "computadores", 126, "No laboratório de informática e CPAC são disponibilizados 50 computadores, todos"),
  num("capacidade_biblioteca", 60, "lugares simultâneos", 135, "atender 60 estudantes em um mesmo período e em torno de cem estudantes de acordo"),
  num("cobertura_wifi_pct", 100.0, "%", 141, "100%"),
  num("sanitarios", 27, "sanitários", 147, "27"),
  num("sanitarios_adaptados", 8, "sanitários", 147, "8"),
 ]
}

metodologia = {
 "instrumento": "Questionários eletrônicos do SIAI (fonte SIAI/AGETIC), com versões para direção, coordenadores de graduação, docentes, estudantes de graduação presencial e técnicos-administrativos. Os resultados aparecem em gráficos com a média de cada questão e são comentados pela CSA.",
 "escala": "Muito Bom, Bom, Satisfatório, Parcialmente Satisfatório e Insatisfatório, além de 'Não se aplica/Não sei responder' e 'Não quero responder'. Médias com máximo 5; o texto associa 4 pontos a 'bom' e 5 a 'muito bom'.",
 "criterio_classificacao": "Não há critério numérico formal. O texto qualifica os resultados como bom/muito bom ou aponta itens que 'precisam ser melhorados'. Neste JSON, 'oportunidade' marca itens que o texto manda melhorar, 'fragilidade' o item chamado de 'deficitário' e 'bem_avaliado' os elogiados.",
 "periodo_coleta": [
  {"etapa": "2018-1", "inicio": None, "fim": None, "publicos": ["estudantes"], "pagina": 19, "trecho": tr_(19, "338/496 68% 164/439", "pc")},
  {"etapa": "2018-2", "inicio": None, "fim": None, "publicos": ["direcao", "coordenadores", "docentes", "estudantes", "tecnicos"], "pagina": 19, "trecho": tr_(19, "21/32", "pc")},
 ],
 "sensibilizacao": "WhatsApp e Facebook (semanal), página da Unidade (mensal), página da UFMS e Siscad (uma vez), conforme Tabela 2.",
 "pagina": 18,
 "observacao": "O relatório não informa as datas de coleta."
}

comissao = {
 "portaria": "Instrução de Serviço n. 95, de 8 de setembro de 2017",
 "presidente": "Geraldino Carneiro de Araújo",
 "membros": [
  {"nome": "Geraldino Carneiro de Araújo", "segmento": "docente"},
  {"nome": "Ana Cláudia dos Santos", "segmento": "docente"},
  {"nome": "Dalton de Sousa", "segmento": "docente"},
  {"nome": "Magno Pinheiro de Almeida", "segmento": "docente"},
  {"nome": "Tatiana Bertoldi Carlos", "segmento": "docente"},
  {"nome": "Leonardo Chaves de Carvalho", "segmento": "tecnico"},
  {"nome": "Luiz César Campos Domingues", "segmento": "estudante"},
 ],
 "mandato": "até 08 de setembro de 2020",
 "dirigente_unidade": "Profa. Dra. Andreia Cristina Ribeiro",
 "pagina": 3,
}

potencialidades = [
 {"tema": "biblioteca", "curso": None, "texto": "A estrutura da biblioteca foi avaliada como muito boa por todos os segmentos.", "evidencia": "Médias entre 4,00 e 5,00 nos gráficos 81 a 85; insatisfação de 2%.", "pagina": 141},
 {"tema": "condicoes_trabalho", "curso": None, "texto": "As salas dos professores têm alta satisfação dos docentes, com destaque para o espaço de atendimento aos alunos.", "evidencia": "Docentes: média geral 4,19; manutenção 4,71; atendimento aos alunos 4,05.", "pagina": 120},
 {"tema": "convivencia_lazer", "curso": None, "texto": "Os espaços de convivência são bem conservados; acessibilidade e conservação tiveram a maior média.", "evidencia": "Acessibilidade e conservação: 4,05 (docentes), 4,17 (técnicos), 3,59 (estudantes).", "pagina": 126},
 {"tema": "salas_aula", "curso": None, "texto": "As salas de aula atendem às necessidades do trabalho docente, com manutenção constante dos equipamentos.", "evidencia": "Docentes: média geral de cerca de 3,69; manutenção 4,00.", "pagina": 109},
 {"tema": "capacitacao_servidores", "curso": None, "texto": "As políticas do câmpus garantem a participação dos docentes em eventos e a qualificação em mestrado e doutorado.", "evidencia": "Docentes: médias 3.70 e 4.24; 5 cursos oferecidos e 10 auxílios para eventos.", "pagina": 84},
 {"tema": "ensino_docentes", "curso": None, "texto": "Corpo docente altamente titulado e quase todo em tempo integral.", "evidencia": "96,87% de mestres e doutores e 84,37% em tempo integral.", "pagina": 77},
 {"tema": "curriculo_ppc", "curso": None, "texto": "A política de ensino de graduação é avaliada de forma positiva.", "evidencia": "Estudantes: implantação 3,61; docentes: monitoria 4,05.", "pagina": 38},
 {"tema": "extensao", "curso": None, "texto": "Docentes e estudantes consideram boas as políticas de extensão, cultura e esporte.", "evidencia": "Docentes: 3,65 a 3,72; 11 projetos de extensão em 2018.", "pagina": 48},
 {"tema": "comunicacao", "curso": None, "texto": "A comunicação da UFMS com a comunidade é avaliada como boa.", "evidencia": "Docentes: 3,15 a 3,65; estudantes: 3,31 a 3,35; a unidade mantém página e rede social atualizada diariamente.", "pagina": 64},
 {"tema": "gestao_direcao", "curso": None, "texto": "A direção mostra prontidão para atender pedidos de servidores e alunos e busca recursos na Administração Superior quando falta verba.", "evidencia": "Relato da CSA na seção de sustentabilidade financeira.", "pagina": 97},
 {"tema": "gestao_direcao", "curso": None, "texto": "Há transparência no orçamento: as matrizes são levadas ao Conselho de Câmpus e enviadas por e-mail a todos os servidores.", "evidencia": "Relato da CSA na seção de sustentabilidade financeira.", "pagina": 97},
 {"tema": "autoavaliacao_participacao", "curso": None, "texto": "Os resultados da avaliação institucional são usados pela direção nas decisões sobre o orçamento.", "evidencia": "Exemplos citados: estacionamento, salas dos professores, biblioteca e espaços de convivência.", "pagina": 97},
 {"tema": "coordenacao_curso", "curso": None, "texto": "Os docentes avaliam muito bem a atuação do NDE e dos Colegiados de Curso, que seguem as normas e se reúnem com regularidade.", "evidencia": "Docentes: médias 4.17 (NDE) e 4.16 (Colegiado).", "pagina": 183},
 {"tema": "equipamentos_ti", "curso": None, "texto": "A infraestrutura tecnológica permite bom desempenho na comunicação entre os membros da comunidade.", "evidencia": "Afirmação da CSA; 50 computadores com internet e 100% de cobertura wi-fi.", "pagina": 153},
]

fragilidades = [
 {"tema": "egressos", "curso": None, "texto": "Não existe programa regular de acompanhamento de egressos; a direção considera a questão deficitária.", "evidencia": "Médias de 1,67 a 3,00 nos gráficos 23 a 25.", "gravidade": "fragilidade", "pagina": 51},
 {"tema": "internacionalizacao", "curso": None, "texto": "A política de internacionalização precisa de mais divulgação, implantação e atividades.", "evidencia": "Docentes: 2,29 a 3,00; estudantes: 2,72 e 2,79; coordenadores: 1,50 em cooperação e intercâmbio.", "gravidade": "oportunidade_de_melhoria", "pagina": 58},
 {"tema": "pesquisa", "curso": None, "texto": "As políticas de pesquisa e inovação precisam ser mais bem desenvolvidas, com ações que envolvam docentes e estudantes.", "evidencia": "Docentes: revista 2,50 e implantação 2,84; coordenadores: 2,33 a 3,00.", "gravidade": "oportunidade_de_melhoria", "pagina": 44},
 {"tema": "eventos_cultura", "curso": None, "texto": "É preciso melhorar o apoio financeiro e logístico a eventos e o apoio à produção e publicação acadêmica.", "evidencia": "Estudantes: 2,91 e 2,94; docentes: 3,00 e 2,89.", "gravidade": "oportunidade_de_melhoria", "pagina": 76},
 {"tema": "saude_apoio_psicologico", "curso": None, "texto": "O apoio psicopedagógico ao estudante precisa melhorar.", "evidencia": "Direção: 2,00; estudantes: 3,19.", "gravidade": "oportunidade_de_melhoria", "pagina": 70},
 {"tema": "acessibilidade_inclusao", "curso": None, "texto": "Programas de acessibilidade e acessibilidade dos espaços administrativos aparecem entre os pontos a melhorar.", "evidencia": "Estudantes: acessibilidade 3,15; técnicos: acessibilidade das instalações administrativas 3,21.", "gravidade": "oportunidade_de_melhoria", "pagina": 106},
 {"tema": "infraestrutura_geral", "curso": None, "texto": "A capacidade do auditório já é insuficiente para algumas atividades.", "evidencia": "Coordenadores: 2,67 em todos os itens; direção: acessibilidade 2,00; 109 lugares.", "gravidade": "fragilidade", "pagina": 116},
 {"tema": "infraestrutura_geral", "curso": None, "texto": "Faltam espaços administrativos específicos; atividades diferentes dividem as mesmas salas.", "evidencia": "Análise da CSA sobre as instalações administrativas.", "gravidade": "oportunidade_de_melhoria", "pagina": 106},
 {"tema": "comunicacao", "curso": None, "texto": "A eficiência dos canais de comunicação pode melhorar.", "evidencia": "Coordenadores: 2,33.", "gravidade": "oportunidade_de_melhoria", "pagina": 64},
 {"tema": "curriculo_ppc", "curso": None, "texto": "A oferta de componentes curriculares a distância recebeu ressalvas.", "evidencia": "Coordenadores: 1,00; docentes: 2,77.", "gravidade": "oportunidade_de_melhoria", "pagina": 37},
 {"tema": "extensao", "curso": None, "texto": "Falta estímulo à participação dos estudantes em projetos de extensão e à publicação em revistas da área.", "evidencia": "Estudantes: 2,95 no estímulo por bolsas; coordenadores: 2,50 na revista.", "gravidade": "oportunidade_de_melhoria", "pagina": 49},
 {"tema": "salas_aula", "curso": None, "texto": "Recursos tecnológicos inovadores nas salas de aula tiveram a menor média.", "evidencia": "Direção: 2,00; coordenadores: 3,00; docentes: 3,05.", "gravidade": "oportunidade_de_melhoria", "pagina": 107},
 {"tema": "laboratorios", "curso": None, "texto": "Os recursos tecnológicos dos laboratórios têm a menor média geral.", "evidencia": "Média geral 3,02; coordenadores: 2,67.", "gravidade": "oportunidade_de_melhoria", "pagina": 131},
 {"tema": "capacitacao_servidores", "curso": None, "texto": "O afastamento de técnicos para mestrado e doutorado ainda é um empecilho, porque a equipe é pequena.", "evidencia": "Técnicos: qualificação acadêmica com média 3.21.", "gravidade": "oportunidade_de_melhoria", "pagina": 88},
 {"tema": "gestao_direcao", "curso": None, "texto": "A limitação orçamentária ainda barra propostas nas unidades menores da UFMS.", "evidencia": "Coordenadores: articulação orçamento-políticas 2.67.", "gravidade": "fragilidade", "pagina": 101},
 {"tema": "gestao_direcao", "curso": None, "texto": "As representações docente, discente e técnica do Conselho de Câmpus ficaram vagas no fim de 2018, sem novas indicações.", "evidencia": "Relato da seção de processos de gestão.", "gravidade": "oportunidade_de_melhoria", "pagina": 88},
 {"tema": "coordenacao_curso", "curso": None, "texto": "Há lacuna de compreensão e de participação efetiva dos estudantes no NDE e nos Colegiados.", "evidencia": "Estudantes: 3,61 e 3,48, contra 4.17 e 4.16 dos docentes; críticas à divulgação de reuniões e decisões.", "gravidade": "fragilidade", "pagina": 183},
 {"tema": "autoavaliacao_participacao", "curso": None, "texto": "Os coordenadores pedem melhor divulgação do plano de autoavaliação e dos resultados, e mais melhorias a partir deles.", "evidencia": "Coordenadores: 2,67 (conhecimento do plano), 3,00 (divulgação e melhorias).", "gravidade": "oportunidade_de_melhoria", "pagina": 22},
 {"tema": "autoavaliacao_participacao", "curso": None, "texto": "A CSA não tem sala própria; reuniões ocorrem em salas de aula livres.", "evidencia": "Docentes: 3,50 a 3,71 para a infraestrutura da CSA.", "gravidade": "oportunidade_de_melhoria", "pagina": 131},
 {"tema": "autoavaliacao_participacao", "curso": None, "texto": "O questionário é extenso, dificulta a análise e parece levar a respostas automáticas.", "evidencia": "Balanço crítico da CSA.", "gravidade": "fragilidade", "pagina": 184},
]

falas = [
 {"tema": "coordenacao_curso", "publico": "estudantes", "curso": None, "parafrase": "Estudantes pedem que o calendário de reuniões do Colegiado e do NDE seja mais divulgado.", "tom": "critica", "pagina": 182},
 {"tema": "coordenacao_curso", "publico": "estudantes", "curso": None, "parafrase": "Estudantes querem saber melhor quais decisões o Colegiado e o NDE tomaram.", "tom": "critica", "pagina": 182},
 {"tema": "coordenacao_curso", "publico": "estudantes", "curso": None, "parafrase": "Estudantes reclamam da demora para nomear seus representantes nos colegiados.", "tom": "critica", "pagina": 182},
 {"tema": "capacitacao_servidores", "publico": "tecnicos", "curso": None, "parafrase": "Técnicos sentem dificuldade para se afastar e cursar mestrado ou doutorado, pois a equipe é pequena.", "tom": "critica", "pagina": 88},
]

acoes_planejadas = [
 {"tema": "autoavaliacao_participacao", "curso": None, "acao": "Sugerir à CPA a revisão do formulário de autoavaliação", "responsavel": "CPA", "prazo": None, "meta": None, "prioridade": None, "pagina": 184, "trecho": tr_(184, "Sugere-se que a CPA reveja o formulário.", "ap")},
 {"tema": "coordenacao_curso", "curso": None, "acao": "Dialogar com a representação estudantil para corrigir a demora na nomeação dos representantes discentes", "responsavel": None, "prazo": None, "meta": None, "prioridade": None, "pagina": 182, "trecho": tr_(182, "discentes é outro ponto destacado, fato que demanda o diálogo com o órgão de", "ap")},
 {"tema": "coordenacao_curso", "curso": None, "acao": "Esclarecer aos estudantes o papel do Colegiado e do NDE", "responsavel": None, "prazo": None, "meta": None, "prioridade": None, "pagina": 182, "trecho": tr_(182, "necessidade de mais esclarecimentos aos discentes sobre o papel do Colegiado e do NDE.", "ap")},
]

acoes_acompanhadas = [
 {"tema": t_, "curso": None, "acao": a_, "ano_origem": None, "status": "concluida",
  "detalhe": "Obra citada como exemplo de decisão orçamentária tomada a partir dos relatórios de avaliação institucional; o relatório não informa o ano.",
  "pagina": 97, "trecho": tr_(97, tr0, "aa")}
 for t_, a_, tr0 in [
  ("estacionamento", "Construção do estacionamento", "tomadas de decisões dos recursos orçamentários, exemplo disso é a construção do"),
  ("condicoes_trabalho", "Construção das salas dos professores", "estacionamento; das salas dos professores (pedido antigo dos docentes que fez elevar a"),
  ("biblioteca", "Construção da biblioteca", "produtividade e a qualidade do ambiente de trabalho); da biblioteca e dos espaços de"),
  ("convivencia_lazer", "Construção dos espaços de convivência", "convivência que existem hoje no CPAR."),
 ]
]

realizacoes = [
 {"tema": "equipamentos_ti", "curso": None, "texto": "Compra de notebooks e projetores multimídia com recursos do MBA em Gestão Estratégica de Organizações.", "pagina": 97, "trecho": tr_(97, "Unidades da UFMS ou outras instituições e a para a compra de notebooks e projetores", "r")},
 {"tema": "salas_aula", "curso": None, "texto": "Manutenção constante de ar-condicionado, troca de lâmpadas e manutenção dos projetores (Datashow).", "pagina": 109, "trecho": tr_(109, "A manutenção constante em aparelhos de ar-condicionado, troca de lâmpadas", "r")},
 {"tema": "extensao", "curso": None, "texto": "11 projetos de extensão desenvolvidos em 2018, com 15 docentes e 53 estudantes.", "pagina": 45, "trecho": tr_(45, "No CPAR foram desenvolvidos 11 projetos de extensão em 2018 com participação de", "r")},
 {"tema": "capacitacao_servidores", "curso": None, "texto": "5 cursos de capacitação oferecidos aos docentes em 2018.", "pagina": 80, "trecho": tr_(80, "Em 2018, foram oferecidos 5 cursos aos docentes do CPAR.", "r")},
 {"tema": "capacitacao_servidores", "curso": None, "texto": "4 cursos de desenvolvimento pessoal e profissional oferecidos aos técnicos em 2018.", "pagina": 85, "trecho": tr_(85, "Em 2018, foram oferecidos 4 cursos de desenvolvimento pessoal e profissional aos", "r")},
]

def ext(ind_, ano, v, p=20):
    chk(p, str(v), "ext")
    return {"indicador": ind_, "ano_ref": ano, "valor": v, "pagina": p, "trecho": str(v)}
def cn(ind_, v, p, tr):
    chk(p, tr, "cn " + ind_)
    return {"indicador": ind_, "valor": v, "pagina": p, "trecho": tr}

cursos = [
 {"curso": "administracao", "nome_exibicao": "Administração - Bacharelado",
  "indicadores_externos": [ext("ENADE", 2015, 3), ext("CPC", 2015, 4), ext("ENADE", 2012, 3), ext("CPC", 2012, 3),
                           ext("CC", 2011, 3), ext("ENADE", 2009, 3), ext("CPC", 2009, 2), ext("IDD", 2009, 2)],
  "numeros": [cn("vagas_anuais", 50, 158, "disponibilizando 50 vagas por ano"),
              cn("egressos_total", 307, 159, "Total 307 bacharéis em Administração"),
              cn("egressos_2018", 18, 159, "18"),
              cn("auxilio_permanencia", 7, 180, "7"),
              cn("auxilio_moradia", 3, 180, "3"),
              cn("auxilio_alimentacao", 7, 180, "7"),
              cn("atendimentos_psicologicos", 12, 180, "sendo 12 para o curso de Administração"),
              cn("membros_colegiado", 6, 89, "Curso de Administração – 6 membros")],
  "resumo": "Bacharelado noturno criado em 2001, com 50 vagas por ano. Já formou 307 bacharéis em 14 turmas, 18 deles em 2018. Na Tabela 4 tem conceito Enade 3 e CPC 4 em 2015.",
  "pagina_inicio": 158},
 {"curso": "matematica", "nome_exibicao": "Matemática - Licenciatura",
  "indicadores_externos": [ext("ENADE", 2017, 2), ext("CPC", 2017, 3), ext("IDD", 2017, 3), ext("ENADE", 2014, 3), ext("CPC", 2014, 3),
                           ext("ENADE", 2011, 3), ext("CPC", 2011, 3), ext("ENADE", 2008, 4), ext("CPC", 2008, 4), ext("IDD", 2008, 4),
                           ext("ENADE", 2005, 4), ext("CC", 2005, 4), ext("IDD", 2005, 3)],
  "numeros": [cn("vagas_anuais", 40, 170, "40"),
              cn("carga_horaria", 3213, 170, "3213"),
              cn("auxilio_permanencia", 7, 180, "7"),
              cn("auxilio_moradia", 1, 180, "1"),
              cn("auxilio_alimentacao", 12, 180, "12"),
              cn("atendimentos_psicologicos", 9, 180, "9 para Matemática"),
              cn("membros_colegiado", 4, 89, "Curso de Matemática – 4 membros")],
  "resumo": "Licenciatura noturna criada em 2001, com 40 vagas. O relatório destaca o PIBID e o reforço escolar feito no estágio. Na Tabela 4 tem Enade 2 e CPC 3 em 2017; o reconhecimento foi renovado por portaria de dezembro de 2018.",
  "pagina_inicio": 169},
 {"curso": "psicologia", "nome_exibicao": "Psicologia - Bacharelado",
  "indicadores_externos": [ext("ENADE", 2015, 3), ext("CPC", 2015, 2), ext("ENADE", 2012, 3), ext("CPC", 2012, 3),
                           ext("CC", 2011, 4), ext("ENADE", 2009, 3), ext("CPC", 2009, 2), ext("IDD", 2009, 2)],
  "numeros": [cn("vagas_anuais", 40, 34, "40"),
              cn("auxilio_permanencia", 28, 180, "28"),
              cn("auxilio_moradia", 18, 180, "18"),
              cn("auxilio_alimentacao", 33, 180, "33"),
              cn("atendimentos_psicologicos", 22, 180, "e 22 para"),
              cn("atividades_complementares_horas_aula", 221, 179, "cumprir, ao longo do curso, 221 horas-aula de atividades complementares de acordo com regulamento"),
              cn("membros_colegiado", 4, 89, "Psicologia – 4 membros")],
  "resumo": "Bacharelado com 40 vagas (turnos vespertino e noturno). Seus estudantes recebem a maior parte dos auxílios estudantis do câmpus. A seção do curso reproduz sobretudo a resolução do projeto pedagógico. Na Tabela 4 tem Enade 3 e CPC 2 em 2015.",
  "pagina_inicio": 174},
]

balanco = ("A CSA considera que o planejamento e a execução da autoavaliação de 2018 ocorreram como previsto e que foram identificados pontos que precisam de melhorias. "
           "Critica o questionário extenso: a grande quantidade de gráficos e dados dificulta a análise, muitas informações ficam sem a devida atenção e os respondentes parecem, por vezes, responder de forma automática. "
           "Por isso sugere que a CPA reveja o formulário. Ao longo do relatório, os resultados mais fracos aparecem no acompanhamento de egressos, na internacionalização, nas políticas de pesquisa e no apoio a eventos e publicações; "
           "a biblioteca e as salas dos professores estão entre os itens mais bem avaliados.")

jovem = {
 "manchete": "Biblioteca é destaque; egressos e intercâmbio ficam para trás",
 "resumo_jovem": [
  "Em 2018, estudantes, professores, técnicos, coordenadores e direção avaliaram o câmpus em questionários online.",
  "Na primeira etapa, 68% dos estudantes responderam. Na segunda, só 37%.",
  "A biblioteca foi a campeã: médias de 4 ou mais, numa escala até 5, em todos os grupos.",
  "Acompanhamento de ex-alunos, intercâmbio internacional, pesquisa e apoio a eventos tiveram as notas mais baixas.",
  "A comissão pediu um questionário mais curto e mais conversa com os estudantes sobre o Colegiado e o NDE.",
 ],
 "numero_destaque": {"valor": "68%", "legenda": "dos estudantes responderam na 1ª etapa de 2018", "pagina": 19},
}

avisos = [
 {"texto": "A introdução diz que o Eixo 2 (Missão/PDI e Responsabilidade Social) não seria abordado, mas os gráficos 6 a 10 avaliam esse eixo.", "pagina": 14},
 {"texto": "Placeholders do modelo não preenchidos: '[Unidade Administrativa Setorial]' (p. 13), '[UAS]' (p. 33) e '[sigla da UAS]' (p. 147).", "pagina": 13},
 {"texto": "A Tabela 1 indica 4 docentes na CSA, mas a Instrução de Serviço (p. 3) lista 5 docentes.", "pagina": 18},
 {"texto": "A Tabela 3 usa populações diferentes de estudantes nas duas etapas: 496 em 2018-1 e 439 em 2018-2.", "pagina": 19},
 {"texto": "Gráfico 1: os rótulos das barras pulam (Q4) e incluem (Q11), enquanto a legenda vai de Q1 a Q10 e repete o texto da Q10. Registrados com os rótulos impressos.", "pagina": 21},
 {"texto": "Médias 'Média = 0.00' impressas, impossíveis na escala 1 a 5 (provavelmente só 'Não se aplica'), registradas como null: gráfico 6 Q13 (p. 27), gráfico 7 Q12 a Q14 (p. 28), gráfico 11 Q4 (p. 35), gráfico 23 Q3 (p. 51), gráfico 26 Q3, Q4 e Q6 (p. 55), gráfico 35 Q3 (p. 67).", "pagina": 27},
 {"texto": "O gráfico 11 mostra uma barra (Q6) que não consta da legenda (Q1 a Q5).", "pagina": 35},
 {"texto": "O texto do gráfico 13 (docentes) atribui a avaliação aos técnico-administrativos.", "pagina": 37},
 {"texto": "O texto cita a 'Tabela 10' para os dados de iniciação científica, que estão na Tabela 7 (p. 40).", "pagina": 39},
 {"texto": "Numeração de seções inconsistente: 3.2.1.10 dentro de 3.3.1 (p. 54), 3.2.2.1 (p. 59), 3.4.1.3 repetido (p. 86), 3.4.4.1 no Eixo 5 (p. 102) e salto de 3.5.4.20 para 3.5.4.23 (p. 153).", "pagina": 54},
 {"texto": "O gráfico 34 está na seção de comunicação e o texto fala em 'comunicação', mas título da imagem e legenda tratam de recursos de TIC (PDTIC, acessibilidade comunicacional, soluções inovadoras).", "pagina": 64},
 {"texto": "A Tabela 14 tem seis níveis de escolaridade e só cinco valores (3, 4, 5, 4, 2; total 18), então não se sabe a que nível pertence cada número. A Tabela 16 traz dois valores (1 e 2) para cinco colunas e cita fonte de 2019.", "pagina": 85},
 {"texto": "A direção deu 4 pontos à Q1 de gestão (gráfico 48) e o texto chama esse resultado de 'satisfatório', embora 4 corresponda a 'bom'.", "pagina": 90},
 {"texto": "Os gráficos 59 a 61 (salas de aula) têm o título 'Avaliação das instalações administrativas'.", "pagina": 107},
 {"texto": "O texto anuncia os 'gráficos 103 a 106' para salas de professores; são os gráficos 67 a 69. A mesma página fala em 33 docentes lotados, contra 32 nas Tabelas 1 e 10 (o número 33 se repete na p. 120).", "pagina": 116},
 {"texto": "Laboratórios, docentes: o texto dá média 3,97 para manutenção, mas o gráfico 77 mostra 3.95. Registrado o valor do gráfico.", "pagina": 131},
 {"texto": "Resta a instrução do modelo 'Inserir texto introdutório e Gráficos do SIAI...' na seção sobre a infraestrutura da CSA.", "pagina": 131},
 {"texto": "Os gráficos 78 a 99 (CSA, biblioteca, informática, sanitários e TIC) não têm legenda: as questões aparecem só como Q1, Q2... e o texto das perguntas não é impresso.", "pagina": 132},
 {"texto": "Os textos dos gráficos 80 (docentes) e 99 (técnicos) começam com 'Na percepção dos coordenadores'.", "pagina": 134},
 {"texto": "A Tabela 24 não informa as velocidades de download e upload e deixa a fonte em branco.", "pagina": 141},
 {"texto": "Informática, técnicos: o texto dá média 3,68 para Q1, mas o gráfico 89 mostra 3.86. Registrado o valor do gráfico.", "pagina": 145},
 {"texto": "Administração: a matriz curricular soma 3.014 horas (p. 165), abaixo da carga mínima UFMS de 3015 horas indicada na p. 160; atividades complementares somam 294 na matriz, mas o texto fala em 340 horas/aula (p. 168).", "pagina": 165},
 {"texto": "Administração: 'Trabalho de Conclusão de Curso III' aparece no 6º semestre, o mesmo do TCC I.", "pagina": 169},
 {"texto": "O texto diz que Matemática teve nota 3 no Enade em 2005, 2008, 2011 e 2014, mas a Tabela 4 (p. 20) mostra conceito 4 em 2005 e 2008.", "pagina": 170},
 {"texto": "A seção de Psicologia reproduz sobretudo a Resolução nº 369/2017 (PPC); contém a instrução do modelo 'Conforme a condição de cada CSA, verificar a viabilidade...', projetos rotulados 'Edição 2019' e numeração '(10)' repetida.", "pagina": 178},
 {"texto": "O texto anuncia a percepção da comunidade sobre as disciplinas de 2018-1 e 2018-2, mas nenhum dado por curso é apresentado; não há indicadores de percepção por curso no relatório.", "pagina": 179},
 {"texto": "A Tabela 27 (auxílios por curso) não fecha com a Tabela 9 (p. 65-66): permanência soma 42 (contra 43), moradia 22 (contra 23) e alimentação 52 (contra 51).", "pagina": 180},
 {"texto": "O texto diz que 8 disciplinas tiveram monitores bolsistas, mas a Tabela 6 (p. 34) indica 24 disciplinas atendidas e 6 monitores bolsistas.", "pagina": 180},
 {"texto": "Não há plano de ação nem acompanhamento formal de ações de ciclos anteriores; a introdução promete 'propostas de ação para o ano subsequente', que não aparecem.", "pagina": 184},
]

doc = {
 "ano": 2018,
 "titulo": "Relatório de Autoavaliação Setorial 2018",
 "fonte": {"url": "https://cpar.ufms.br/files/2022/06/RELATORIO_CSAs_CPAR_2018.pdf", "arquivo": "_pdfs/2018.pdf",
           "paginas": 184, "data_documento": "2019", "tipo_documento": "resolucao_com_relatorio",
           "observacao": "PDF aberto pela Resolução nº 36, de 19 de março de 2020, do Conselho de Câmpus do CPAR, que aprova o relatório (anexo). A folha de rosto traz 'PARANAÍBA, MS 2019'. A numeração impressa é a página do PDF menos 1."},
 "comissao": comissao,
 "metodologia": metodologia,
 "contexto": contexto,
 "adesao": adesao,
 "indicadores": ind,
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

# checks
for f in [jovem["manchete"]] + jovem["resumo_jovem"]:
    if "—" in f or "–" in f:
        PROBLEMS.append(("DASH", f))
if len(jovem["manchete"]) > 70:
    PROBLEMS.append(("MANCHETE", len(jovem["manchete"])))
PROBLEMS.append(("INFO balanco words", len(balanco.split())))
with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)
from collections import Counter
print("indicadores", len(ind), Counter(r["origem"] for r in ind))
print("pot", len(potencialidades), "frag", len(fragilidades), "acoes", len(acoes_planejadas), len(acoes_acompanhadas), "real", len(realizacoes), "avisos", len(avisos))
for pr in PROBLEMS:
    print("PROBLEM", pr)
