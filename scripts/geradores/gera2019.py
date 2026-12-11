import re, json, sys
TXT, INDS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
raw = open(TXT, encoding='utf-8').read()
pages = {}
_p = re.split(r'===== PAGINA (\d+) =====', raw)
pages.update({int(_p[i]): _p[i+1] for i in range(1, len(_p), 2)})


def L(pg, needle):
    """linha (aparada) da pagina que contem needle"""
    for ln in pages[pg].split('\n'):
        if needle in ln:
            s = ln.strip()
            if len(s) > 160:
                i = s.index(needle)
                s = s[max(0, i - 40):max(0, i - 40) + 158].strip()
            return s
    raise SystemExit(f'nao achei {needle!r} na p{pg}')


def C(pg, val):
    """celula de tabela: linha cujo conteudo aparado e exatamente val"""
    for ln in pages[pg].split('\n'):
        if ln.strip() == val:
            return val
    raise SystemExit(f'celula {val!r} ausente na p{pg}')


def num(ind, curso, valor, unid, pg, tr, obs=None):
    d = {'indicador': ind, 'curso': curso, 'valor': valor, 'unidade': unid, 'pagina': pg, 'trecho': tr}
    if obs:
        d['observacao'] = obs
    return d


numeros = [
    num('alunos_matriculados', None, 421, 'pessoas', 17, C(17, '421'), 'Tabela 1, total de discentes na unidade.'),
    num('alunos_atendidos_salas_aula', None, 439, 'pessoas', 107, L(107, '439 discentes'), 'Valor citado na seção de salas de aula; difere dos 421 da Tabela 1.'),
    num('docentes', None, 30, 'pessoas', 17, C(17, '30'), 'Tabela 1, total de docentes na unidade.'),
    num('docentes_tabela_titulacao', None, 33, 'pessoas', 78, C(78, '33'), 'Tabela 10, total por titulação e regime.'),
    num('docentes_doutores', None, 27, 'pessoas', 78, C(78, '27'), 'Tabela 10, linha Doutor, coluna Total.'),
    num('docentes_mestres_e_doutores_pct', None, 96.96, '%', 78, L(78, '96,96%')),
    num('docentes_tempo_integral_pct', None, 81.81, '%', 78, L(78, '81,81%')),
    num('tecnicos', None, 18, 'pessoas', 17, C(17, '18'), 'Tabela 1, total de técnicos-administrativos.'),
    num('vagas_anuais', 'administracao', 50, 'vagas', 35, C(35, '50'), 'Tabela 5.'),
    num('vagas_anuais', 'matematica', 40, 'vagas', 35, C(35, '40'), 'Tabela 5.'),
    num('vagas_anuais', 'psicologia', 40, 'vagas', 35, C(35, '40'), 'Tabela 5 (turno V/N).'),
    num('disciplinas_com_monitoria', None, 24, 'disciplinas', 36, C(36, '24'), 'Tabela 6.'),
    num('monitores_bolsistas', None, 8, 'pessoas', 36, C(36, '8'), 'Tabela 6.'),
    num('monitores_voluntarios', None, 21, 'pessoas', 36, C(36, '21'), 'Tabela 6.'),
    num('bolsistas_pibid', None, 19, 'pessoas', 36, C(36, '19'), 'Tabela 6.'),
    num('estudantes_iniciacao_cientifica', None, 8, 'pessoas', 42, C(42, '8'), 'Tabela 7, total de estudantes em IC (2 PIBIC CNPq, 2 PIBIC UFMS, 4 PIVIC).'),
    num('projetos_extensao', None, 11, 'projetos', 47, L(47, '11 projetos de extens')),
    num('docentes_em_projetos_extensao', None, 14, 'pessoas', 47, C(47, '14'), 'Tabela 8.'),
    num('estudantes_extensao_bolsistas', None, 3, 'pessoas', 47, C(47, '3'), 'Tabela 8.'),
    num('estudantes_extensao_voluntarios', None, 45, 'pessoas', 47, C(47, '45'), 'Tabela 8.'),
    num('auxilios_e_bolsas_total', None, 179, 'benefícios', 68, C(68, '179'), 'Tabela 9, linha Total (soma de auxílios e bolsas).'),
    num('auxilio_permanencia', None, 55, 'pessoas', 67, C(67, '55'), 'Tabela 9.'),
    num('auxilio_moradia', None, 30, 'pessoas', 68, C(68, '30'), 'Tabela 9.'),
    num('auxilio_alimentacao', None, 54, 'pessoas', 68, C(68, '54'), 'Tabela 9.'),
    num('auxilio_creche', None, 4, 'pessoas', 68, C(68, '4'), 'Tabela 9.'),
    num('cursos_capacitacao_docentes', None, 7, 'cursos', 80, L(80, 'foram oferecidos 7 cursos')),
    num('docentes_com_auxilio_eventos', None, 11, 'pessoas', 81, C(81, '11'), 'Tabela 13.'),
    num('tecnicos_em_cursos_na_ies', None, 11, 'pessoas', 86, C(86, '11'), 'Tabela 15.'),
    num('salas_de_aula', None, 15, 'salas', 107, L(107, 'possui 15 salas de aula')),
    num('capacidade_salas_de_aula', None, 650, 'lugares', 107, L(107, 'possui 15 salas de aula')),
    num('capacidade_auditorio', None, 109, 'lugares', 110, C(110, '109'), 'Tabela 19.'),
    num('laboratorios', None, 7, 'espaços', 126, C(126, '7'), 'Tabela 22.'),
    num('computadores_laboratorios_informatica', None, 50, 'computadores', 126, L(126, '50 computadores')),
    num('velocidade_internet', None, 20, 'Mbit/s', 146, L(146, '20Mbits/s')),
    num('sanitarios', None, 10, 'sanitários', 146, C(146, '10'), 'Tabela 25.'),
    num('sanitarios_adaptados', None, 6, 'sanitários', 146, C(146, '6'), 'Tabela 25.'),
]
marcos = [
    {'texto': 'Um curso de graduação do câmpus foi avaliado por comissão do INEP/MEC em 2019.', 'pagina': 18,
     'trecho': L(18, 'No ano de 2019 a Unidade teve um curso')},
    {'texto': 'As dificuldades financeiras das universidades federais em 2019 reduziram o apoio à capacitação; o apoio a eventos dos técnicos foi suspenso.', 'pagina': 89,
     'trecho': L(89, 'Registra-se, por fim, que as dificuldades financeiras')},
    {'texto': 'As vagas de representação docente e discente no Conselho de Câmpus e a representação discente nos colegiados ficaram sem indicação no fim de 2019.', 'pagina': 89,
     'trecho': L(89, 'As representações docente e discente se')},
    {'texto': 'O contrato para ampliar a internet para 100 Mb/s não se concretizou porque a empresa desistiu.', 'pagina': 146,
     'trecho': L(146, 'Foi firmado contrato com a Oi')},
]
EST = C(18, '223/497 45% 191/421')
adesao = {
    'total': {'respondentes': None, 'populacao': None, 'pct': None, 'pagina': 18, 'trecho': None},
    'por_publico': [
        {'publico': 'direcao', 'curso': None, 'etapa': '2019-2', 'respondentes': 1, 'populacao': 1, 'pct': 100.0, 'pct_calculado': False, 'pagina': 18, 'trecho': C(18, '1/1')},
        {'publico': 'coordenadores', 'curso': None, 'etapa': '2019-2', 'respondentes': 3, 'populacao': 3, 'pct': 100.0, 'pct_calculado': False, 'pagina': 18, 'trecho': C(18, '3/3')},
        {'publico': 'docentes', 'curso': None, 'etapa': '2019-2', 'respondentes': 25, 'populacao': 30, 'pct': 83.0, 'pct_calculado': False, 'pagina': 18, 'trecho': C(18, '25/30')},
        {'publico': 'estudantes', 'curso': None, 'etapa': '2019-1', 'respondentes': 223, 'populacao': 497, 'pct': 45.0, 'pct_calculado': False, 'pagina': 18, 'trecho': EST},
        {'publico': 'estudantes', 'curso': None, 'etapa': '2019-2', 'respondentes': 191, 'populacao': 421, 'pct': 45.0, 'pct_calculado': False, 'pagina': 18, 'trecho': EST},
        {'publico': 'tecnicos', 'curso': None, 'etapa': '2019-2', 'respondentes': 18, 'populacao': 18, 'pct': 100.0, 'pct_calculado': False, 'pagina': 18, 'trecho': C(18, '18/18')},
    ],
    'por_curso': [],
    'observacao': 'A Tabela 3 traz adesão por segmento e semestre (estudantes nos dois semestres; demais segmentos só em 2019-2). Não há total geral nem adesão por curso. Percentuais como impressos (arredondados).',
}
metodologia = {
    'instrumento': 'Questionários eletrônicos do SIAI (AGETIC/UFMS) respondidos por direção, coordenadores, docentes, estudantes e técnicos; resultados apresentados em gráficos com a média de cada questão.',
    'escala': 'Conceitos Muito Bom, Bom, Satisfatório, Parcialmente Satisfatório e Insatisfatório, com médias de até 5; há ainda as opções Não se aplica/Não sei responder e Não quero responder.',
    'criterio_classificacao': 'O relatório não fixa corte numérico; descreve os resultados de forma qualitativa (bom, satisfatório, precisa melhorar) a partir das médias e percentuais.',
    'periodo_coleta': [
        {'etapa': '2019-1', 'inicio': None, 'fim': None, 'publicos': ['estudantes'], 'pagina': 18, 'trecho': EST},
        {'etapa': '2019-2', 'inicio': None, 'fim': None, 'publicos': ['direcao', 'coordenadores', 'docentes', 'estudantes', 'tecnicos'], 'pagina': 18, 'trecho': C(18, '25/30')},
    ],
    'pagina': 18,
}
comissao = {
    'portaria': 'Instrução de Serviço n. 95, de 8 de setembro de 2017',
    'presidente': 'Geraldino Carneiro de Araújo',
    'membros': [
        {'nome': 'Geraldino Carneiro de Araújo', 'segmento': 'docente'},
        {'nome': 'Ana Cláudia dos Santos', 'segmento': 'docente'},
        {'nome': 'Dalton de Sousa', 'segmento': 'docente'},
        {'nome': 'Magno Pinheiro de Almeida', 'segmento': 'docente'},
        {'nome': 'Tatiana Bertoldi Carlos', 'segmento': 'docente'},
        {'nome': 'Leonardo Chaves de Carvalho', 'segmento': 'tecnico'},
        {'nome': 'Luiz César Campos Domingues', 'segmento': 'estudante'},
    ],
    'pagina': 3,
}


def P(tema, texto, ev, pg, curso=None):
    return {'tema': tema, 'curso': curso, 'texto': texto, 'evidencia': ev, 'pagina': pg}


potencialidades = [
    P('biblioteca', 'A biblioteca é o espaço mais bem avaliado: o conjunto dos segmentos chega ao nível Muito bom.', 'Médias de 4,00 a 5,00 em todos os segmentos (gráficos 80 a 84).', 141),
    P('ensino_docentes', 'Estudantes avaliam bem as disciplinas e o desempenho dos professores.', 'Menor média entre as 20 questões foi 4,15 (Gráfico 103).', 189),
    P('coordenacao_curso', 'Colegiados e NDEs são bem avaliados por estudantes e docentes, com reuniões periódicas e registro no SEI.', 'Médias próximas a 4 (estudantes) e acima de 4 (docentes), gráficos 111 e 112.', 202),
    P('salas_aula', 'As salas de aula atendem às necessidades de professores e estudantes, com manutenção constante.', 'Direção e coordenadores dão médias de 4,00 a 5,00 (gráficos 59 e 60).', 110),
    P('condicoes_trabalho', 'As salas de professores, com computador para cada docente, são bem avaliadas por quem as usa.', 'Docentes dão média 4,48 nas duas questões (Gráfico 68).', 119),
    P('equipamentos_ti', 'As salas de informática atendem às necessidades, mesmo com internet de 20 Mbit/s.', 'Avaliação entre Satisfatória e Muito Boa (gráficos 85 a 88).', 146),
    P('banheiros', 'As instalações sanitárias são avaliadas como boas.', 'Médias de 3,73 a 4,38 entre docentes, técnicos e estudantes (gráficos 91 a 93).', 152),
    P('comunicacao', 'A comunicação da UFMS é avaliada como boa ou muito boa por todos os segmentos.', 'Comentários dos gráficos 30 a 34.', 66),
    P('curriculo_ppc', 'A política de ensino é avaliada de forma positiva.', 'Estudantes com médias iguais ou superiores a 3,43 (Gráfico 97).', 41),
    P('gestao_direcao', 'Há transparência na divisão do orçamento: matrizes e propostas são levadas ao Conselho de Câmpus e enviadas aos servidores.', 'Relato da seção de sustentabilidade financeira.', 98),
    P('autoavaliacao_participacao', 'Estudantes veem a autoavaliação como indutora de avanços.', 'Maioria das respostas satisfatório ou superior (Gráfico 109).', 198),
]


def F(tema, texto, ev, grav, pg, curso=None):
    return {'tema': tema, 'curso': curso, 'texto': texto, 'evidencia': ev, 'gravidade': grav, 'pagina': pg}


fragilidades = [
    F('egressos', 'Não existe programa nem rotina de acompanhamento de egressos; direção, coordenadores e docentes pedem melhorias.', 'Coordenadores com médias de 1,33 a 2,33 (Gráfico 24).', 'fragilidade', 52),
    F('pesquisa', 'A política de pesquisa teve um dos menores graus de satisfação dos docentes em toda a avaliação.', 'Médias de 2,94 a 3,30 (Gráfico 100); docentes citam a falta de revista acadêmica (p. 45).', 'fragilidade', 185),
    F('eventos_cultura', 'O apoio à produção acadêmica e à participação em eventos é visto como insuficiente.', 'Docentes dão médias abaixo de 3 (2,61 e 2,53, Gráfico 108).', 'fragilidade', 196),
    F('capacitacao_servidores', 'A política de capacitação docente teve notas menores por causa das dificuldades financeiras de 2019.', 'Participação em eventos com média 2,85 entre docentes, menor que no ano anterior (Gráfico 45).', 'fragilidade', 84),
    F('capacitacao_servidores', 'Técnicos têm dificuldade para se afastar e fazer mestrado ou doutorado numa unidade pequena.', 'Médias 3,22 e 3,28 (Gráfico 47).', 'oportunidade_de_melhoria', 89),
    F('internacionalizacao', 'A internacionalização precisa de mais atividades, segundo coordenadores e docentes.', 'Docentes com médias de 2,56 a 3,00 (Gráfico 28).', 'oportunidade_de_melhoria', 60),
    F('outro:sustentabilidade_financeira', 'A limitação orçamentária é barreira para unidades menores; técnicos avaliam mal a captação de recursos.', 'Técnicos com média 2,81 (Gráfico 55).', 'fragilidade', 102),
    F('acessibilidade_inclusao', 'A acessibilidade das instalações administrativas pode melhorar.', 'Técnicos dão média 3,28 (Gráfico 58).', 'oportunidade_de_melhoria', 107),
    F('outro:auditorio', 'O auditório já é pequeno para algumas atividades, com o aumento de turmas.', 'Coordenadores dão 2,00 para acessibilidade do auditório (Gráfico 62).', 'oportunidade_de_melhoria', 116),
    F('autoavaliacao_participacao', 'A CSA não tem sala própria; reuniões e análises ocorrem em espaços emprestados.', 'Relato da seção 3.5.1.13.', 'oportunidade_de_melhoria', 131),
    F('internet_wifi', 'A internet do câmpus é de 20 Mbit/s e a ampliação contratada não aconteceu.', 'A empresa contratada desistiu do serviço.', 'oportunidade_de_melhoria', 146),
    F('gestao_direcao', 'Faltam representantes discentes nos colegiados e representantes docente e discente no Conselho de Câmpus.', 'Mandatos terminaram sem nova indicação.', 'oportunidade_de_melhoria', 90),
    F('assistencia_estudantil', 'Estudantes são mais críticos aos programas de acolhimento e permanência (bolsas e auxílios).', 'Menor média entre as questões de atendimento ao estudante (Gráfico 105).', 'oportunidade_de_melhoria', 192),
    F('estagio', 'Direção e coordenadores pedem melhorar a intermediação de estágios não obrigatórios remunerados.', 'Comentários dos gráficos 35 e 36.', 'oportunidade_de_melhoria', 70),
    F('extensao', 'O estímulo à extensão por meio de bolsas é o item mais fraco da área.', 'Q3 com a menor nota entre estudantes e docentes (gráficos 101 e 102).', 'oportunidade_de_melhoria', 187),
    F('autoavaliacao_participacao', 'A divulgação dos resultados da autoavaliação e das melhorias feitas precisa melhorar.', 'Menor média dos docentes em meios de divulgação (Q7, Gráfico 110) e dos estudantes em melhorias percebidas (Q4, Gráfico 109).', 'oportunidade_de_melhoria', 199),
    F('autoavaliacao_participacao', 'O questionário é longo, dificulta a análise e parece gerar respostas automáticas.', 'Balanço crítico da CSA.', 'oportunidade_de_melhoria', 203),
]


def FA(tema, pub, par, tom, pg):
    return {'tema': tema, 'publico': pub, 'curso': None, 'parafrase': par, 'tom': tom, 'pagina': pg}


falas = [
    FA('extensao', 'estudantes', 'Estudantes pedem mais projetos de extensão e mais bolsas.', 'sugestao', 186),
    FA('espacos_esportivos', 'estudantes', 'Estudantes pedem uma quadra poliesportiva no câmpus.', 'sugestao', 186),
    FA('extensao', 'docentes', 'Docentes pedem mais transparência na avaliação dos projetos de extensão.', 'critica', 187),
    FA('condicoes_trabalho', 'docentes', 'Docentes dizem que há poucos professores por curso para tocar projetos.', 'critica', 187),
    FA('alimentacao', 'estudantes', 'Estudantes pedem um restaurante universitário.', 'sugestao', 192),
    FA('assistencia_estudantil', 'estudantes', 'Estudantes reclamam dos critérios para receber e acumular bolsas e auxílios.', 'critica', 192),
    FA('assistencia_estudantil', 'docentes', 'Docentes se preocupam com o número de bolsas para manter os estudantes no curso.', 'critica', 194),
    FA('eventos_cultura', 'estudantes', 'Estudantes ligados à pesquisa querem mais recursos para eventos e publicações.', 'sugestao', 195),
    FA('coordenacao_curso', 'estudantes', 'Estudantes criticam a demora na indicação de representantes discentes nos colegiados.', 'critica', 201),
]


def AP(tema, acao, resp, pg, tr):
    return {'tema': tema, 'curso': None, 'acao': acao, 'responsavel': resp, 'prazo': None, 'meta': None, 'prioridade': None, 'pagina': pg, 'trecho': tr}


acoes_planejadas = [
    AP('autoavaliacao_participacao', 'Rever o formulário da autoavaliação, hoje extenso demais', 'CPA', 203, L(203, 'Sugere-se que a CPA reveja o formulário.')),
    AP('autoavaliacao_participacao', 'Melhorar o planejamento e o processo de avaliação junto às coordenações de curso', 'CSA', 25, L(25, 'especialmente junto as')),
    AP('autoavaliacao_participacao', 'Aprimorar a publicidade e a discussão dos resultados da autoavaliação', None, 199, L(199, 'aprimoramento da publicidade')),
    AP('assistencia_estudantil', 'Esclarecer os critérios de concessão e acumulação de bolsas e auxílios', None, 193, L(193, 'esclarecer sobre tais processos')),
    AP('outro:sustentabilidade_financeira', 'Ampliar e fortalecer as fontes captadoras de recursos', 'Direção', 102, L(102, 'desejo da Unidade ampliar')),
    AP('pesquisa', 'Buscar recursos para o desenvolvimento da pesquisa nas unidades', 'UFMS', 185, L(185, 'Um alerta est')),
    AP('infraestrutura_geral', 'Ouvir também os docentes sobre as instalações administrativas', None, 107, L(107, 'Ouvi-los seria')),
]


def AA(tema, acao, ano, st, det, pg, tr, curso=None):
    return {'tema': tema, 'curso': curso, 'acao': acao, 'ano_origem': ano, 'status': st, 'detalhe': det, 'pagina': pg, 'trecho': tr}


acoes_acompanhadas = [
    AA('estacionamento', 'Construção do estacionamento', None, 'concluida', 'Citada como obra decidida a partir dos relatórios de avaliação institucional.', 98, L(98, 'estacionamento; das salas dos professores')),
    AA('condicoes_trabalho', 'Construção das salas dos professores', None, 'concluida', 'Pedido antigo dos docentes atendido a partir dos relatórios de avaliação.', 98, L(98, 'estacionamento; das salas dos professores')),
    AA('biblioteca', 'Construção da biblioteca e dos espaços de convivência', None, 'concluida', 'Citadas como resultado do uso dos relatórios nas decisões de orçamento.', 98, L(98, 'convivência que existem hoje no CPAR')),
    AA('infraestrutura_geral', 'Investimentos em espaço físico, equipamentos, softwares, acervo e laboratório de informática apontados na avaliação de reconhecimento', 2005, 'concluida', 'O relatório diz que o problema foi sanado com investimentos nos últimos anos.', 158, L(158, 'sanado com investimentos'), 'administracao'),
    AA('internet_wifi', 'Ampliação da internet para 100 Mb/s', None, 'cancelada', 'Contrato firmado, mas a empresa desistiu da licitação.', 146, L(146, 'Foi firmado contrato com a Oi')),
]


def R(tema, texto, pg, tr, curso=None):
    return {'tema': tema, 'curso': curso, 'texto': texto, 'pagina': pg, 'trecho': tr}


realizacoes = [
    R('extensao', '11 projetos de extensão desenvolvidos em 2019', 47, L(47, '11 projetos de extens')),
    R('capacitacao_servidores', '7 cursos de capacitação oferecidos aos docentes em 2019', 80, L(80, 'foram oferecidos 7 cursos')),
    R('assistencia_estudantil', '179 auxílios e bolsas concedidos a estudantes em 2019', 68, C(68, '179')),
    R('ensino_docentes', '8 disciplinas com monitores bolsistas, 4 em cada semestre', 191, L(191, '8 disciplinas tiveram apoio')),
    R('salas_aula', 'Manutenção constante de ar-condicionado, lâmpadas e projetores das salas', 110, L(110, 'troca de lâmpadas')),
    R('outro:sustentabilidade_financeira', 'Captação de recursos com o aluguel da cantina e do espaço para concurso da Prefeitura', 98, L(98, 'duas fontes captadoras de recurso')),
]
T4 = 'Tabela 4 - Conceito Enade e CPC dos cursos da UAS'


def ext(rows):
    return [{'indicador': ind, 'ano_ref': ano, 'valor': v, 'pagina': 19, 'trecho': C(19, str(v)),
             'observacao': f'{T4}, linha {ano}, coluna {ind}.'} for ano, ind, v in rows]


def aux(vals):
    nomes = ['auxilio_permanencia', 'auxilio_moradia', 'auxilio_alimentacao', 'auxilio_creche']
    return [{'indicador': n, 'valor': v, 'pagina': 191, 'trecho': C(191, str(v)), 'observacao': 'Tabela 30 (auxílios por curso).'} for n, v in zip(nomes, vals)]


cursos = [
    {'curso': 'administracao', 'nome_exibicao': 'Administração - Bacharelado',
     'indicadores_externos': ext([(2018, 'ENADE', 4), (2018, 'IDD', 5), (2015, 'ENADE', 3), (2015, 'CPC', 4), (2012, 'ENADE', 3), (2012, 'CPC', 3),
                                  (2011, 'CC', 3), (2009, 'ENADE', 3), (2009, 'CPC', 2), (2009, 'IDD', 2)]),
     'numeros': [{'indicador': 'vagas', 'valor': 50, 'pagina': 159, 'trecho': L(159, 'Número de Vagas Ofertadas por Ingresso: 50 vagas')},
                 {'indicador': 'egressos', 'valor': 307, 'pagina': 158, 'trecho': L(158, 'Total 307 bacharéis'), 'observacao': 'Diplomados de 2005 a 2018 (Tabela 26).'},
                 {'indicador': 'membros_colegiado', 'valor': 6, 'pagina': 90, 'trecho': L(90, 'Curso de Administração – 6 membros')}] + aux([6, 3, 4, 1]),
     'resumo': 'Curso noturno com 50 vagas por ano e 307 diplomados até 2018. Teve conceito Enade 4 e IDD 5 em 2018. O relatório lembra que a falta de estrutura apontada no reconhecimento de 2005 foi resolvida com investimentos.',
     'pagina_inicio': 157},
    {'curso': 'matematica', 'nome_exibicao': 'Matemática - Licenciatura',
     'indicadores_externos': ext([(2017, 'ENADE', 2), (2017, 'CPC', 3), (2017, 'IDD', 3), (2014, 'ENADE', 3), (2014, 'CPC', 3), (2011, 'ENADE', 3), (2011, 'CPC', 3),
                                  (2008, 'ENADE', 4), (2008, 'CPC', 4), (2008, 'IDD', 4), (2005, 'ENADE', 4), (2005, 'CC', 4), (2005, 'IDD', 3)]),
     'numeros': [{'indicador': 'vagas', 'valor': 40, 'pagina': 170, 'trecho': C(170, '40')},
                 {'indicador': 'carga_horaria', 'valor': 3213, 'pagina': 170, 'trecho': C(170, '3213')},
                 {'indicador': 'membros_colegiado', 'valor': 4, 'pagina': 90, 'trecho': L(90, 'Curso de Matemática – 4 membros')}] + aux([7, 1, 8, 1]),
     'resumo': 'Licenciatura noturna com 40 vagas. O relatório destaca o PIBID e o reforço escolar feito no estágio. O último Enade da tabela (2017) teve conceito 2 e CPC 3.',
     'pagina_inicio': 169},
    {'curso': 'psicologia', 'nome_exibicao': 'Psicologia - Bacharelado',
     'indicadores_externos': ext([(2018, 'ENADE', 3), (2018, 'CC', 4), (2018, 'IDD', 1), (2015, 'ENADE', 3), (2015, 'CPC', 2), (2012, 'ENADE', 3), (2012, 'CPC', 3),
                                  (2011, 'CC', 4), (2009, 'ENADE', 3), (2009, 'CPC', 2), (2009, 'IDD', 2)]),
     'numeros': [{'indicador': 'vagas', 'valor': 40, 'pagina': 35, 'trecho': C(35, '40'), 'observacao': 'Tabela 5.'},
                 {'indicador': 'membros_colegiado', 'valor': 4, 'pagina': 90, 'trecho': L(90, 'Psicologia – 4 membros')}] + aux([27, 19, 31, 0]),
     'resumo': 'Curso com 40 vagas e o maior número de estudantes com auxílios entre os três cursos. O relatório transcreve alterações do PPC (Resolução 369/2017) e lista projetos de ensino, pesquisa e extensão. Em 2018 teve Enade 3, CC 4 e IDD 1.',
     'pagina_inicio': 174},
]


def A(t, p):
    return {'texto': t, 'pagina': p}


avisos = [
    A('A introdução diz que o Eixo 2 (Desenvolvimento Institucional) não seria abordado, mas ele aparece nas pp. 25 a 34 (gráficos 6 a 10).', 13),
    A('A Tabela 1 indica 4 docentes na CSA, mas a Instrução de Serviço da p. 3 nomeia 5 docentes.', 17),
    A('Número de estudantes diverge: 421 (tabelas 1, 3, 7 e 8) e 439 na seção de salas de aula; em 2019-1 a população era 497.', 107),
    A('Número de docentes diverge: 30 nas tabelas 1 e 3, 33 na Tabela 10 e na p. 116.', 78),
    A('A p. 84 diz que 21 docentes responderam sobre capacitação; a Tabela 3 indica 25 docentes respondentes.', 84),
    A('Gráfico 1: os rótulos das barras pulam Q4 e vão até Q11, enquanto a legenda lista Q1 a Q10 e repete o texto da Q10.', 20),
    A("Gráficos 6, 7, 15, 23, 26 e 78 mostram 'Média = 0.00' em questões em que todas as respostas foram 'Não se aplica'; essas médias foram gravadas como null.", 26),
    A('O texto do Gráfico 13 (docentes) atribui o resultado aos técnico-administrativos.', 39),
    A('A p. 41 remete à Tabela 10 para dados de iniciação científica, que estão na Tabela 7.', 41),
    A('Numeração de seções irregular: 3.3.1.6 salta para 3.3.1.8, há itens 3.2.1.10 e 3.2.2.1 dentro do Eixo 3, e 3.5.1.20 salta para 3.5.1.23.', 52),
    A("Marcadores de modelo não preenchidos: '[Unidade Administrativa Setorial]' (p. 12) e '[UAS]' (p. 34).", 34),
    A("Texto-modelo não editado: 'foram oferecidos XX cursos' aos técnicos.", 85),
    A('A Tabela 14 (técnicos por escolaridade) tem colunas desalinhadas no texto extraído; os valores não foram usados.', 85),
    A("O texto escreve 'média geral de ambas ficou em 33.33 pontos'; o Gráfico 49 mostra 3.33.", 93),
    A('Os percentuais citados para a 1ª questão dos estudantes (Gráfico 51) somam cerca de 90%.', 95),
    A("O texto cita '5.58%' na 1ª questão dos técnicos (Gráfico 52); com os demais valores a soma passa de 100%.", 97),
    A("Os percentuais citados para técnicos no Gráfico 55 somam 77,78% (falta uma categoria) e há '27.78%%'.", 102),
    A('O texto atribui ao diretor as médias 4,33, 3,67 e 4,00 das instalações administrativas, que são do gráfico dos coordenadores (Gráfico 57).', 105),
    A("Os gráficos 59 e 60 têm legenda 'instalações administrativas', mas tratam de salas de aula.", 108),
    A("O texto do Gráfico 70 (coordenadores) fala em 'docentes'.", 122),
    A("O texto do Gráfico 73 (estudantes) fala em 'técnicos'.", 125),
    A("Texto-modelo não editado: 'Inserir texto introdutório e Gráficos do SIAI'.", 131),
    A("O texto do Gráfico 79 (docentes) começa com 'Na percepção do diretor'.", 134),
    A('O texto cita 4,33 para a Q4 dos docentes sobre a biblioteca; o Gráfico 82 mostra 4.43.', 138),
    A("Os textos dos gráficos 83 (técnicos) e 84 (estudantes) dizem 'Na percepção dos docentes'.", 139),
    A('A conclusão sobre sanitários cita médias de 3,87 a 4,69, faixa que não bate com os gráficos 89 a 93 (3,00 a 4,38).', 152),
    A('O texto cita 4,00 para a Q3 dos técnicos sobre TIC; o Gráfico 96 mostra 3.94.', 155),
    A('A p. 169 diz que Matemática teve Enade 3 em 2005, 2008, 2011 e 2014; a Tabela 4 mostra 4 em 2005 e 2008.', 169),
    A('A p. 170 cita renovação de reconhecimento de Matemática pela Portaria 1.097/2015; a p. 19 cita a Portaria 920 de 27/12/2018.', 170),
    A('Na lista de projetos de extensão de Psicologia a numeração (10) se repete.', 179),
    A('A seção 4 reapresenta gráficos da seção 3 com os mesmos valores (97=14, 98=13, 99=18, 100=17, 101=22, 102=21, 105=38, 106=37, 107=42, 108=41, 109=4, 110=3).', 181),
    A('Nos gráficos 98, 99 e 100 a legenda impressa não corresponde às barras.', 182),
    A("O texto cita 'Gráfico 157' (p. 186) e 'Gráfico 163' (p. 190), que não existem.", 186),
    A('A Tabela 30 salta da numeração da Tabela 26; seus totais por auxílio (permanência 40, moradia 23, alimentação 43, creche 2) não batem com a Tabela 9 (55, 30, 54, 4).', 191),
]
balanco = ('A CSA considera que o planejamento e a execução da autoavaliação de 2019 seguiram o previsto, mas com pontos a melhorar. '
           'O questionário extenso gera muitos gráficos, dificulta a análise e parece levar a respostas automáticas; por isso a comissão sugere que a CPA reveja o formulário. '
           'Ao longo do relatório, biblioteca, salas, disciplinas e colegiados aparecem bem avaliados, enquanto acompanhamento de egressos, pesquisa, apoio a eventos e publicações, '
           'internacionalização e capacitação, afetada pelas restrições financeiras de 2019, são os pontos que mais pedem atenção.')
jovem = {
    'manchete': 'Biblioteca brilha, mas pesquisa e ex-alunos pedem atenção',
    'resumo_jovem': [
        'Em 2019, estudantes, professores, técnicos, coordenadores e direção do câmpus de Paranaíba avaliaram a universidade.',
        'Cerca de 45% dos estudantes responderam ao questionário em cada semestre.',
        'A biblioteca, as salas e o trabalho dos colegiados de curso receberam as melhores notas.',
        'Pesquisa, apoio a eventos, contato com ex-alunos e intercâmbio ficaram entre os pontos fracos.',
        'A comissão pede um questionário mais curto e mais divulgação dos resultados.',
    ],
    'numero_destaque': {'valor': '45%', 'legenda': 'dos estudantes responderam em cada semestre', 'pagina': 18},
}
doc = {
    'ano': 2019,
    'titulo': 'Relatório de Autoavaliação Setorial 2019',
    'fonte': {'url': 'https://cpar.ufms.br/files/2022/06/RELATORIO_CSAs_CPAR_-2019.pdf', 'arquivo': '_pdfs/2019.pdf', 'paginas': 204,
              'data_documento': '2020-04', 'tipo_documento': 'resolucao_com_relatorio'},
    'comissao': comissao, 'metodologia': metodologia,
    'contexto': {'cursos_ofertados': ['administracao', 'matematica', 'psicologia'], 'marcos': marcos, 'numeros': numeros},
    'adesao': adesao,
    'indicadores': json.load(open(INDS, encoding='utf-8')),
    'potencialidades': potencialidades, 'fragilidades': fragilidades, 'falas_comunidade': falas,
    'acoes_planejadas': acoes_planejadas, 'acoes_acompanhadas': acoes_acompanhadas, 'realizacoes': realizacoes,
    'cursos': cursos, 'balanco_critico': balanco, 'jovem': jovem, 'avisos': avisos,
}
assert len(jovem['manchete']) <= 70
assert len(balanco.split()) <= 120, len(balanco.split())
nchk = 0


def walk(o, path=''):
    global nchk
    if isinstance(o, dict):
        if o.get('trecho') is not None and o.get('origem') != 'grafico':
            pg = o['pagina']
            t = o['trecho']
            assert len(t) <= 160, (path, t)
            assert t in pages[pg], (path, pg, t)
            nchk += 1
        for k, v in o.items():
            walk(v, path + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f'{path}[{i}]')


walk(doc)
jj = json.dumps(jovem, ensure_ascii=False)
assert '—' not in jj and '–' not in jj
open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
print('ok', 'trechos verificados', nchk, 'ind', len(doc['indicadores']), 'pot', len(potencialidades), 'frag', len(fragilidades),
      'ap', len(acoes_planejadas), 'aa', len(acoes_acompanhadas), 'real', len(realizacoes), 'palavras', len(balanco.split()))
