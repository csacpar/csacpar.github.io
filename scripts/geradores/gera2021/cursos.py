from ind import add, G
from base import tr
COORD = {"Q001": ("coordenacao_curso", "Divulguei informações e documentos da UFMS e do curso (PDI, PDU, PPC)"),
         "Q002": ("coordenacao_curso", "Divulguei oportunidades de programas de ensino, pesquisa, extensão e assistência"),
         "Q003": ("coordenacao_curso", "Divulguei informações sobre a avaliação institucional"),
         "Q004": ("coordenacao_curso", "Estive disponível no horário de atendimento"),
         "Q005": ("coordenacao_curso", "O Colegiado de Curso desempenhou adequadamente suas funções"),
         "Q006": ("coordenacao_curso", "O NDE desempenhou adequadamente suas funções")}
CEST = {"Q001": ("coordenacao_curso", "A Coordenação divulgou informações e documentos da UFMS e do curso"),
        "Q002": ("coordenacao_curso", "A Coordenação divulgou oportunidades de programas e de assistência"),
        "Q003": ("coordenacao_curso", "A Coordenação esteve disponível para atendimento"),
        "Q004": ("gestao_direcao", "Houve oportunidade de atuar como representante em órgãos colegiados (DCE)")}
ATD = {"Q001": ("assistencia_estudantil", "Oportunidade de participar de programas de assistência estudantil"),
       "Q002": ("acessibilidade_inclusao", "Ferramentas de acessibilidade disponíveis"),
       "Q003": ("egressos", "Existe acompanhamento de egressos")}
DIS1 = {"Q001": "O Plano de Ensino foi cumprido adequadamente", "Q002": "Bibliografia e conteúdos contribuíram para o aprendizado",
        "Q003": "Houve coerência entre conteúdo e avaliações", "Q004": "Prazos de divulgação das notas foram cumpridos",
        "Q005": "O docente apresentou didática e competência técnica", "Q006": "O docente foi assíduo e pontual",
        "Q007": "O docente teve disponibilidade para atendimento", "Q008": "O docente teve bom relacionamento com os estudantes"}
DIS2 = {"Q001": "O Plano de Ensino foi apresentado", "Q002": "Bibliografia e conteúdos indicados", "Q003": "Os conteúdos contribuíram para a aprendizagem",
        "Q004": "Houve coerência entre conteúdo e avaliações", "Q005": "Prazos de divulgação das notas foram cumpridos",
        "Q006": "O docente apresentou didática e competência técnica", "Q007": "O docente foi assíduo e pontual",
        "Q008": "O docente teve disponibilidade para atendimento", "Q009": "O docente teve bom relacionamento com os estudantes"}
DOC1 = {"Q001": "O Plano de Ensino foi apresentado e cumprido", "Q002": "Os prazos de notas e frequências foram cumpridos",
        "Q003": "Apresentei didática e competência técnica adequadas", "Q004": "Fui assíduo e pontual",
        "Q005": "Tive disponibilidade para atender os estudantes", "Q006": "Tive bom relacionamento com os estudantes"}
DOC2 = {"Q001": "O Plano de Ensino foi apresentado", "Q002": "O Plano de Ensino foi cumprido", "Q003": "Prazos de notas e frequências foram cumpridos",
        "Q004": "Prazos de divulgação das notas foram cumpridos", "Q005": "Apresentei didática e competência técnica adequadas",
        "Q006": "Fui assíduo e pontual", "Q007": "Tive disponibilidade para atender os estudantes", "Q008": "Tive bom relacionamento com os estudantes"}
DEST = {"Q001": "Os estudantes foram atentos e participativos", "Q002": "Os estudantes foram assíduos e pontuais",
        "Q003": "Os estudantes tiveram iniciativa de tirar dúvidas", "Q004": "Os estudantes mostraram postura ética",
        "Q005": "Os estudantes assimilaram adequadamente os conteúdos"}
AUT1 = {"Q001": "Fui atento e participativo nas aulas", "Q002": "Dediquei tempo extraclasse aos estudos", "Q003": "Fui assíduo e pontual",
        "Q004": "Assimilei adequadamente os conteúdos", "Q005": "Tive iniciativa de contatar o docente em caso de dúvidas",
        "Q006": "Tive bom relacionamento com o docente"}
AUT2 = {"Q001": "Fui atento e participativo nas aulas", "Q002": "Fui assíduo e pontual", "Q003": "Assimilei adequadamente os conteúdos",
        "Q004": "Tive iniciativa de contatar o docente", "Q005": "Tive bom relacionamento com o docente"}
GER = {"Q001": "Busco participar de atividades (eventos, projetos, grupos de estudo) da área do curso",
       "Q002": "Tenho habilidade para usar TICs", "Q003": "Contribuo para o desenvolvimento do curso (participação, publicações, eventos)",
       "Q004": "Tenho postura ética nas aulas e atividades", "Q005": "Acesso o e-mail institucional e os canais oficiais"}

def serie(curso, dim, pub, fig, pag, etapa, vals, labels, tema=None, tabfig=None, over=None):
    over = over or {}
    for i, v in enumerate(vals):
        q = f"Q{i+1:03d}"
        lab = labels.get(q) if isinstance(labels, dict) else None
        if isinstance(lab, tuple): t, perg = lab
        else: t, perg = tema, (lab or f"Questão {q} (legenda do gráfico não corresponde ou é ilegível)")
        tab = f"Figura {fig} - {tabfig}"
        if q in over:
            p2, nd, tabname = over[q]
            add(dim, t, perg, pub, curso, v, p2, nd, q=q, etapa=etapa, tabela=tabname, classif="oportunidade")
        else:
            add(dim, t, perg, pub, curso, v, pag, q=q, etapa=etapa, tabela=tab, graf=G(fig, q, v))

DC, DD, DE = "Coordenação, Colegiado e NDE", "Disciplinas e docentes", "Desempenho estudantil"
DA = "Atendimento aos estudantes"
# ---------------- Administração ----------------
c = "administracao"; T10 = "Tabela 10 - Fragilidades e oportunidades de melhoria (Administração)"
serie(c, DC, "coordenadores", 55, 64, "2021/2", [4.00,5,5,5,5,5], COORD, tabfig="Autoavaliação da coordenação")
serie(c, DC, "estudantes", 56, 65, "2021/2", [4.55,4.68,4.72,4.57], CEST, tabfig="Coordenação pelos estudantes")
serie(c, DA, "coordenadores", 58, 66, "2021/2", [5,5,2.00], ATD, tabfig="Atendimento pelo coordenador")
serie(c, DA, "estudantes", 59, 66, "2021/2", [4.69,4.64], ATD, tabfig="Atendimento pelos estudantes")
serie(c, DD, "estudantes", 60, 67, "2021/1", [4.46,4.40,4.48,4.53,4.49,4.62,4.45,4.58], DIS1, "ensino_docentes", "Disciplinas e docentes pelos estudantes")
serie(c, DD, "estudantes", 61, 67, "2021/2", [4.57,4.40,4.63,4.58,4.72,4.57,4.68,4.67,4.75], DIS2, "ensino_docentes", "Disciplinas e docentes pelos estudantes")
serie(c, DD, "docentes", 62, 68, "2021/1", [4.59,4.85,4.19,4.74,4.74,4.74], DOC1, "ensino_docentes", "Autoavaliação docente")
serie(c, DD, "docentes", 63, 68, "2021/2", [4.95,5.00,4.74,5.00,5.00,5.00], None, "ensino_docentes", "Autoavaliação docente")
serie(c, DE, "docentes", 64, 69, "2021/1", [4.11,3.74,4.04,4.59,4.04], DEST, "outro:desempenho_estudantil", "Desempenho estudantil pelos docentes",
      over={"Q002": (72, "3,74", T10)})
serie(c, DE, "docentes", 65, 70, "2021/2", [3.84,3.95,3.95,4.44,3.83], DEST, "outro:desempenho_estudantil", "Desempenho estudantil pelos docentes",
      over={"Q001": (72, "3,84", T10), "Q002": (72, "3,95", T10), "Q005": (72, "3,83", T10)})
serie(c, DE, "estudantes", 66, 70, "2021/1", [4.08,4.13,4.30,4.15,3.97,4.49], AUT1, "outro:desempenho_estudantil", "Autoavaliação dos estudantes",
      over={"Q005": (72, "3,97", T10)})
serie(c, DE, "estudantes", 67, 71, "2021/2", [4.21,4.50,4.28,4.26,4.74], AUT2, "outro:desempenho_estudantil", "Autoavaliação dos estudantes")
serie(c, DE, "estudantes", 68, 71, "2021/2", [3.97,4.10,3.76,4.83,4.33], GER, "outro:desempenho_estudantil", "Desempenho estudantil geral",
      over={"Q001": (73, "3,97", T10), "Q003": (73, "3,76", T10)})
# ---------------- Matemática ----------------
c = "matematica"; T11 = "Tabela 11 - Fragilidades e oportunidades de melhoria (Matemática)"
serie(c, DC, "coordenadores", 69, 74, "2021/2", [4,5,5,4,5,4], COORD, tabfig="Autoavaliação da coordenação, Colegiado e NDE")
serie(c, DC, "estudantes", 70, 75, "2021/2", [4.78,4.74,4.75,4.82], CEST, tabfig="Coordenação pelos estudantes")
serie(c, DA, "coordenadores", 71, 75, "2021/2", [5,5,4], ATD, tabfig="Atendimento pelo coordenador")
serie(c, DA, "estudantes", 72, 75, "2021/2", [4.68,4.48,4.00], ATD, tabfig="Atendimento pelos estudantes")
serie(c, DD, "estudantes", 73, 76, "2021/1", [4.46,4.40,4.48,4.53,4.49,4.62,4.45,4.58], DIS1, "ensino_docentes", "Disciplinas e docentes pelos estudantes (idêntica à Figura 60)")
serie(c, DD, "estudantes", 74, 77, "2021/2", [4.23,4.69,4.63,4.18,4.59,4.34,4.09,4.69,4.30,4.66,4.35,4.72,4.20,4.75,4.53,4.66], None, "ensino_docentes", "Disciplinas e docentes pelos estudantes")
serie(c, DD, "docentes", 75, 78, "2021/1", [4.13,4.00,4.26,4.65,4.96,4.39], DOC1, "ensino_docentes", "Autoavaliação docente")
serie(c, DD, "docentes", 76, 78, "2021/2", [4.95,4.13,4.85,4.00,4.58,4.81,4.98,4.58], DOC2, "ensino_docentes", "Autoavaliação docente")
serie(c, DE, "docentes", 77, 79, "2021/1", [3.17,2.91,2.65,3.78,3.30], DEST, "outro:desempenho_estudantil", "Desempenho estudantil pelos docentes",
      over={q: (81, n, T11) for q, n in [("Q001","3,17"),("Q002","2,91"),("Q003","2,65"),("Q004","3,78"),("Q005","3,30")]})
serie(c, DE, "docentes", 78, 79, "2021/2", [3.40,3.42,3.05,3.93,3.47], DEST, "outro:desempenho_estudantil", "Desempenho estudantil pelos docentes")
serie(c, DE, "estudantes", 79, 80, "2021/1", [3.86,3.77,4.00,3.91,3.98,4.63], AUT1, "outro:desempenho_estudantil", "Autoavaliação dos estudantes")
serie(c, DE, "estudantes", 80, 80, "2021/2", [4.14,4.32,3.98,4.09,4.74], AUT2, "outro:desempenho_estudantil", "Autoavaliação dos estudantes")
serie(c, DE, "estudantes", 81, 80, "2021/2", [3.59,3.75,3.13,4.56,4.64], GER, "outro:desempenho_estudantil", "Desempenho estudantil geral",
      over={"Q001": (81, "3,59", T11), "Q002": (81, "3,75", T11), "Q003": (81, "3,13", T11)})
# ---------------- Psicologia ----------------
c = "psicologia"; T12 = "Tabela 12 - Fragilidades e oportunidades de melhoria (Psicologia)"
serie(c, DC, "coordenadores", 82, 83, "2021/2", [5,5,5,5,5,5], COORD, tabfig="Autoavaliação da coordenação")
serie(c, DC, "estudantes", 83, 83, "2021/2", [4.78,4.72,4.79,4.80], CEST, tabfig="Coordenação pelos estudantes")
add(DC, "coordenacao_curso", "O Colegiado de Curso desempenhou adequadamente suas funções", "coordenadores", c, 5.00, 84, q="Q005", tabela="Figura 84 - Colegiado e NDE", graf=G(84, "Q005", 5.00))
add(DC, "coordenacao_curso", "Avaliação do Colegiado e do NDE (pontuação citada no texto)", "coordenadores", c, 4.61, 84, "4.61", q="Q006", tabela="Figura 84 - Colegiado e NDE")
serie(c, DA, "coordenadores", 85, 84, "2021/2", [5,5,2.0], ATD, tabfig="Atendimento pelo coordenador", over={"Q003": (90, "2,0", T12)})
serie(c, DA, "estudantes", 86, 85, "2021/2", [4.65,4.52], ATD, tabfig="Atendimento pelos estudantes")
serie(c, DD, "estudantes", 87, 85, "2021/1", [4.25,4.33,4.35,4.26,4.24,4.44,4.39,4.52], DIS1, "ensino_docentes", "Disciplinas e docentes pelos estudantes")
serie(c, DD, "estudantes", 88, 86, "2021/2", [4.65,4.74,4.58,4.76,4.69,4.66,4.67,4.76,4.83], DIS2, "ensino_docentes", "Disciplinas e docentes pelos estudantes")
serie(c, DD, "docentes", 89, 86, "2021/1", [4.57,4.65,4.46,4.75,4.65,4.68], DOC1, "ensino_docentes", "Autoavaliação docente")
serie(c, DD, "docentes", 90, 87, "2021/2", [4.85,4.72,4.85,4.84,4.67,4.85,4.66,4.84], DOC2, "ensino_docentes", "Autoavaliação docente")
serie(c, DE, "docentes", 91, 88, "2021/1", [3.88,4.09,4.31,3.87,3.92,4.44], DEST, "outro:desempenho_estudantil", "Desempenho estudantil pelos docentes")
serie(c, DE, "docentes", 92, 88, "2021/2", [4.03,4.21,4.00,4.48,4.10], DEST, "outro:desempenho_estudantil", "Desempenho estudantil pelos docentes")
serie(c, DE, "estudantes", 93, 88, "2021/1", [3.88,4.09,4.31,3.87,3.92,4.44], AUT1, "outro:desempenho_estudantil", "Autoavaliação dos estudantes",
      over={"Q001": (90, "3,88", T12)})
serie(c, DE, "estudantes", 94, 89, "2021/2", [4.41,4.57,4.52,4.75,4.39], AUT2, "outro:desempenho_estudantil", "Autoavaliação dos estudantes")
serie(c, DE, "estudantes", 95, 89, "2021/2", [4.38,4.33,4.17,4.96,4.44], GER, "outro:desempenho_estudantil", "Desempenho estudantil geral")
