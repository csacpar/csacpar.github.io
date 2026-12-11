import json, sys
from base import tr, P, ERR
from ind import IND
import campus, cursos

def num(ind, cur, val, un, p, nd, nth=0):
    return {"indicador": ind, "curso": cur, "valor": val, "unidade": un, "pagina": p, "trecho": tr(p, nd, nth)}

fonte = {"url": "https://cpar.ufms.br/files/2023/01/RESOLUCAO-N-432-CAS_CPAR_UFMS-DE-22-DE-NOVEMBRO-DE-2022.pdf",
         "arquivo": "_pdfs/2021.pdf", "paginas": 92, "data_documento": "2022-11",
         "tipo_documento": "resolucao_com_relatorio"}
comissao = {"portaria": "Instrução de Serviço nº 43/CPAR, de 4 de junho de 2020 e Portaria nº 2-GAB/CPAR/UFMS, de 9 de fevereiro de 2022",
            "presidente": "Carlos Rodrigues da Silva",
            "membros": [{"nome": n, "segmento": s} for n, s in [
                ("Carlos Rodrigues da Silva", "docente"), ("Ana Claudia dos Santos", "docente"), ("Rafael Pazeto Alvarenga", "docente"),
                ("Tatiana Bertoldi Carlos", "docente"), ("Fabíola Cristina de Freitas", "tecnico"), ("Ani Caroline Machado", "tecnico"),
                ("Carolina Helena de Moura Zamai", "estudante"), ("Diego Francis Alves da Silva", "estudante")]],
            "pagina": 3}
metodologia = {
    "instrumento": "Questionários eletrônicos do Sistema de Avaliação Institucional (SIAI/UFMS), aplicados em duas etapas; os resultados aparecem em gráficos de barras por segmento.",
    "escala": "5 (Concordo totalmente) a 1 (Discordo totalmente), além de 'Não sei / Não se aplica'",
    "criterio_classificacao": "Fragilidade quando a maior frequência está nos escores 1 e 2 somados; oportunidade de melhoria quando está no escore 3; bem avaliado quando está nos escores 4 e 5 somados.",
    "periodo_coleta": [
        {"etapa": "1ª etapa (2021-1)", "inicio": "2021-07-12", "fim": "2021-08-12", "publicos": ["estudantes", "docentes"], "pagina": 12,
         "trecho": tr(12, "12 de julho a 12 de agosto de 2021")},
        {"etapa": "2ª etapa (2021-2)", "inicio": "2021-12-06", "fim": "2021-12-30", "publicos": ["estudantes", "docentes", "tecnicos", "coordenadores", "direcao"], "pagina": 12,
         "trecho": tr(12, "ocorreu de 06 a 30 de dezembro de 2021")}],
    "pagina": 12}
contexto = {
    "cursos_ofertados": ["administracao", "matematica", "psicologia"],
    "marcos": [
        {"texto": "Pandemia de Covid-19: trabalho remoto e ausência de aulas presenciais dificultaram a sensibilização e a participação", "pagina": 12, "trecho": tr(12, "No ano de 2021, devido à atuação via trabalho remoto")},
        {"texto": "Renovação do reconhecimento do curso de Psicologia, sem avaliação presencial", "pagina": 16, "trecho": tr(16, "SERES / MEC")},
        {"texto": "Plano de Desenvolvimento da Unidade (PDU) 2020-2024 orienta as ações planejadas para 2021-2023", "pagina": 15, "trecho": tr(15, "Fonte: PDU-CPAR 2020-2024")}],
    "numeros": [
        num("vagas_anuais", "administracao", 50, "vagas", 14, "50"),
        num("vagas_anuais", "matematica", 40, "vagas", 14, "40"),
        num("vagas_anuais", "psicologia", 40, "vagas", 14, "40", 1),
        num("docentes", None, 31, "pessoas", 14, "31"),
        num("docentes_doutores", None, 28, "pessoas", 14, "28/3"),
        num("tecnicos", None, 19, "pessoas", 14, "19"),
        num("auxilio_permanencia_beneficiarios", None, 57, "estudantes", 14, "57"),
        num("auxilio_alimentacao_beneficiarios", None, 45, "estudantes", 14, "45"),
        num("auxilio_moradia_beneficiarios", None, 27, "estudantes", 14, "27"),
        num("atendimentos_assistencia_social", None, 25, "estudantes", 15, "25")]}

def ad(pub, cur, et, popu, resp, pct, p, nd, nth=0):
    return {"publico": pub, "curso": cur, "etapa": et, "respondentes": resp, "populacao": popu, "pct": pct, "pct_calculado": False, "pagina": p, "trecho": tr(p, nd, nth)}
adesao = {
    "total": {"respondentes": 217, "populacao": 573, "pct": 37.87, "pagina": 16, "trecho": tr(16, "37,87")},
    "por_publico": [
        ad("docentes", None, "2021-1", 29, 25, 86.2, 15, "86,2"),
        ad("estudantes", None, "2021-1", 544, 192, 35.3, 15, "35,3"),
        ad("todos", None, "2021-1", 573, 217, 37.87, 16, "37,87"),
        ad("direcao", None, "2021-2", 1, 1, 100.0, 15, "100,0"),
        ad("coordenadores", None, "2021-2", 3, 3, 100.0, 15, "100,0", 1),
        ad("docentes", None, "2021-2", 27, 21, 77.78, 15, "77,78"),
        ad("estudantes", None, "2021-2", 480, 84, 17.5, 15, "17,5"),
        ad("tecnicos", None, "2021-2", 17, 15, 88.24, 16, "88,24"),
        ad("todos", None, "2021-2", 528, 124, 23.48, 16, "23.48")],
    "por_curso": [
        {"curso": "administracao", "publico": "estudantes", "etapa": "2021-1", "respondentes": 89, "populacao": 221, "pct": 40.27, "pagina": 16, "trecho": tr(16, "40,27")},
        {"curso": "matematica", "publico": "estudantes", "etapa": "2021-1", "respondentes": 33, "populacao": 125, "pct": 26.40, "pagina": 16, "trecho": tr(16, "26,40")},
        {"curso": "psicologia", "publico": "estudantes", "etapa": "2021-1", "respondentes": 70, "populacao": 198, "pct": 35.35, "pagina": 16, "trecho": tr(16, "35,35")},
        {"curso": "administracao", "publico": "estudantes", "etapa": "2021-2", "respondentes": 31, "populacao": 180, "pct": 17.22, "pagina": 16, "trecho": tr(16, "17,22")},
        {"curso": "matematica", "publico": "estudantes", "etapa": "2021-2", "respondentes": 26, "populacao": 112, "pct": 23.21, "pagina": 16, "trecho": tr(16, "23,21")},
        {"curso": "psicologia", "publico": "estudantes", "etapa": "2021-2", "respondentes": 27, "populacao": 188, "pct": 14.36, "pagina": 16, "trecho": tr(16, "14,36")}],
    "observacao": "A Tabela 5 traz duas etapas. O campo total é o da 1ª etapa (2021-1: 217 de 573, 37,87%). Na 2ª etapa (2021-2) o total foi 124 de 528 (23,48%, impresso com ponto). Diretor, coordenadores e técnicos só responderam na 2ª etapa. Os números de cada linha estão em células separadas da tabela; o trecho cita o percentual."}

def pot(tema, cur, texto, ev, p): return {"tema": tema, "curso": cur, "texto": texto, "evidencia": ev, "pagina": p}
potencialidades = [
    pot("equipamentos_ti", None, "Acesso a biblioteca, laboratórios, AVA e ferramentas digitais bem avaliado por todos os segmentos durante o ensino remoto", "Médias 5,00 (direção e coordenadores), 4,71 (docentes), 4,73 (estudantes) e 5,0 (técnicos)", 22),
    pot("autoavaliacao_participacao", None, "Estudantes avaliaram bem a comunicação e a importância da autoavaliação", "Médias entre 4,29 e 4,57 entre os estudantes", 18),
    pot("assistencia_estudantil", None, "Programas de assistência estudantil bem avaliados", "Médias 5,00 (direção e coordenadores), 4,66 (estudantes) e 4,79 (técnicos)", 45),
    pot("comunicacao", None, "Divulgação das ações e informações da UFMS bem avaliada", "Médias 4,87 (técnicos), 4,58 (docentes) e 4,57 (estudantes)", 49),
    pot("biblioteca", None, "Biblioteca e acervo entre os itens de infraestrutura mais bem avaliados", "Biblioteca: 4,87 (técnicos), 4,75 (direção e coordenadores) e 4,65 (estudantes) nos gráficos", 56),
    pot("limpeza_conservacao", None, "Limpeza bem avaliada pelos três segmentos que avaliaram a infraestrutura", "Médias 4,80 (técnicos), 4,75 (direção e coordenadores) e 4,70 (estudantes) nos gráficos", 56),
    pot("imagem_instituicao", None, "Estudantes recomendam a UFMS e reconhecem seu prestígio", "85% dos estudantes avaliaram como muito bom recomendar a UFMS e 87% reconheceram muito prestígio", 58),
    pot("gestao_direcao", None, "Conhecimento sobre órgãos colegiados melhorou em relação a 2020", "Direção e coordenadores: de 3,50 em 2020 para 4,75; docentes: de 3,38 para 4,39", 51),
    pot("capacitacao_servidores", None, "Capacitação e qualificação de servidores mais bem avaliadas que em 2020", "Docentes: cursos de capacitação de 3,21 para 4,42; técnicos: de 3,00 para 4,07", 52),
    pot("ensino_docentes", None, "Docentes autoavaliaram bem sua didática no ensino remoto", "Média 4,74, com 74% muito boa e 26% boa", 22),
    pot("ensino_docentes", "administracao", "Disciplinas e docentes bem avaliados pelos estudantes de Administração", "Em 2021/2, mais de 78% de avaliações positivas; médias de 4,40 a 4,75 no gráfico", 68),
    pot("coordenacao_curso", "matematica", "Coordenação de Matemática bem avaliada pelos estudantes", "Médias de 4,74 a 4,82 no gráfico", 75),
    pot("coordenacao_curso", "psicologia", "Coordenação de Psicologia avaliada como excelente", "Autoavaliação com média 5,00 em todos os itens e médias de 4,72 a 4,80 pelos estudantes", 83),
    pot("ensino_docentes", "psicologia", "Disciplinas e docentes de Psicologia com médias altas em 2021/2", "Todas as médias acima de 4,58", 86)]

def fr(tema, cur, texto, ev, g, p): return {"tema": tema, "curso": cur, "texto": texto, "evidencia": ev, "gravidade": g, "pagina": p}
OM, FG = "oportunidade_de_melhoria", "fragilidade"
fragilidades = [
    fr("espacos_esportivos", None, "Falta de espaço esportivo e de quadra poliesportiva", "Item mais mal avaliado da infraestrutura: 1,25 (direção e coordenadores), 2,64 (técnicos), 3,45 (estudantes); média geral 3,33 na Tabela 8; pedido frequente nas questões abertas", OM, 61),
    fr("pos_graduacao", None, "Pouca articulação entre pós-graduação e graduação, pois o câmpus não tem pós-graduação", "Média 2,79 na Tabela 8; 1,00 para direção e coordenadores e 3,43 para docentes", OM, 61),
    fr("egressos", None, "Acompanhamento de egressos insuficiente", "Média 3,16 na Tabela 8; 2,75 para direção e coordenadores; nota 2 dos coordenadores de Administração e Psicologia", OM, 61),
    fr("transporte", None, "Transporte, parada de ônibus e carona com avaliação mais baixa", "Médias 3,88 (transporte) e 3,80 (parada de ônibus e carona) na Tabela 8; 2,00 e 2,50 para direção e coordenadores", OM, 61),
    fr("alimentacao", None, "Espaços de alimentação precisam melhorar; há pedidos de restaurante universitário", "Média 3,98 na Tabela 8; 3,00 para direção e coordenadores", OM, 61),
    fr("infraestrutura_geral", None, "Auditórios e espaços de convivência mal avaliados pela direção e coordenadores", "Médias 2,25 (auditórios) e 2,50 (espaços de convivência) no gráfico; o texto cita itens abaixo de 3", OM, 54),
    fr("autoavaliacao_participacao", None, "Baixa participação dos estudantes na autoavaliação durante o ensino remoto", "Na 2ª etapa responderam 17,5% dos estudantes; houve problemas de internet, acesso ao SIAI e senhas", OM, 15),
    fr("autoavaliacao_participacao", None, "Questionário extenso, com muitos gráficos, dificulta a análise e pode gerar respostas automáticas", "Balanço crítico da CSA sugere que a CPA reveja o formulário", OM, 91),
    fr("outro:desempenho_estudantil", None, "Desempenho dos estudantes (participação, assiduidade, assimilação) é ponto de atenção no câmpus", "Médias entre 3,66 e 3,99 na Tabela 8", OM, 60),
    fr("outro:desempenho_estudantil", "matematica", "Docentes de Matemática deram notas baixas à assiduidade e à iniciativa dos estudantes em 2021/1", "Médias 2,91 (assiduidade) e 2,65 (iniciativa de tirar dúvidas) na Tabela 11", FG, 81),
    fr("outro:desempenho_estudantil", "administracao", "Docentes de Administração apontam participação, assiduidade e assimilação dos estudantes como oportunidades de melhoria", "Médias de 3,74 a 3,95 na Tabela 10", OM, 72),
    fr("outro:desempenho_estudantil", "psicologia", "Docentes de Psicologia apontam participação, postura ética e assimilação como oportunidades de melhoria", "Médias 3,88, 3,87 e 3,92 na Tabela 12", OM, 90)]

def fala(tema, pub, cur, par, tom, p): return {"tema": tema, "publico": pub, "curso": cur, "parafrase": par, "tom": tom, "pagina": p}
falas = [
    fala("imagem_instituicao", "estudantes", None, "Estudantes elogiam os profissionais e consideram a universidade a melhor da região.", "elogio", 59),
    fala("assistencia_estudantil", "estudantes", None, "Estudantes acham que o edital de empréstimo de chips e Chromebooks tem poucas vagas e critérios rígidos.", "critica", 59),
    fala("equipamentos_ti", "estudantes", None, "Estudantes relatam instabilidade do AVA durante as provas.", "critica", 59),
    fala("assistencia_estudantil", "estudantes", None, "Estudantes pedem um espaço infantil para quem precisa estudar e não tem com quem deixar os filhos.", "sugestao", 59),
    fala("equipamentos_ti", "estudantes", None, "Estudantes pedem mais computadores, pois havia só uma sala de informática.", "sugestao", 59),
    fala("espacos_esportivos", "docentes", None, "Docentes pedem uma quadra poliesportiva coberta, demanda frequente no câmpus.", "sugestao", 59),
    fala("gestao_direcao", "docentes", None, "Docentes criticam processos de decisão da UFMS feitos com pressa e sem discussão com a comunidade.", "critica", 59),
    fala("salas_aula", "docentes", None, "Docentes apontam carteiras inadequadas para adultos e goteiras no prédio das salas de professores.", "critica", 59),
    fala("infraestrutura_geral", "docentes", None, "Docentes reclamam da falta de asfalto e calçadas no entorno do câmpus.", "critica", 59),
    fala("internet_wifi", "tecnicos", None, "Técnicos pedem internet mais rápida, telefonia melhor e mais câmeras de segurança.", "sugestao", 60),
    fala("alimentacao", "estudantes", "psicologia", "Estudantes de Psicologia, em curso integral, pedem mais opções de comida além de frituras.", "critica", 85),
    fala("estagio", "estudantes", "psicologia", "Estudantes de Psicologia sugerem estágios e contato com a comunidade desde os primeiros semestres.", "sugestao", 85),
    fala("assistencia_estudantil", "estudantes", "matematica", "Estudantes de Matemática criticam o baixo valor das bolsas.", "critica", 76)]

def ap(tema, cur, acao, resp, p, nd, prazo=None, meta=None, nth=0):
    return {"tema": tema, "curso": cur, "acao": acao, "responsavel": resp, "prazo": prazo, "meta": meta, "prioridade": None, "pagina": p, "trecho": tr(p, nd, nth)}
acoes_planejadas = [
    ap("pos_graduacao", None, "Informar PROPP e PROGRAD sobre a baixa articulação entre pós-graduação e graduação (e-mail de 25/10/2022)", "Direção", 61, "PROPP e PROGRAD, via e-mail, em"),
    ap("egressos", None, "Informar a PROAES sobre a avaliação do acompanhamento de egressos (e-mail de 25/10/2022)", "Direção", 61, "PROAES, via e-mail, em 25/10/2022."),
    ap("assistencia_estudantil", None, "Pedir à SECAE estudo para ampliar o empréstimo de chips e Chromebooks junto à PROAES", "Direção", 61, "E-mail enviado à SECAE, 25/10/2022"),
    ap("equipamentos_ti", None, "Informar a AGEAD sobre a oscilação do AVA durante as provas", "Direção", 61, "informando à AGEAD"),
    ap("espacos_esportivos", None, "Buscar recursos para a quadra poliesportiva (ofícios à bancada federal desde 2019 e pedido à PROECE em 05/08/2022)", "Direção", 61, "A direção também fez a solicitação à PROECE EM 05/08/2022"),
    ap("gestao_direcao", None, "Encaminhar à Reitoria as críticas sobre a forma de tomada de decisões", "Direção", 61, "E-mail encaminhado à Reitoria no dia 25/10/2022"),
    ap("infraestrutura_geral", None, "Pedir asfalto, meio-fio e calçadas no entorno do câmpus à Prefeitura, à Câmara e à PROADI (ofícios de 2022)", "Direção", 61, "OFÍCIO nº 17/2022"),
    ap("salas_aula", None, "Substituir carteiras inadequadas (pedidos em 25/08/2021 e 17/08/2022)", "Direção", 62, "Solicitado a substituição em 25/08/2021 e 17/08/2022"),
    ap("limpeza_conservacao", None, "Manutenção do telhado do prédio das salas de professores (pedidos em maio e junho de 2022)", "Direção", 62, "Solicitado a manutenção do telhado"),
    ap("autoavaliacao_participacao", None, "Apresentar o relatório ao Conselho de Câmpus, publicar no site e enviar por e-mail", "Direção", 62, "Será apresentado ao Conselho de Campus"),
    ap("pos_graduacao", None, "Levar a demanda de pós-graduação ao Conselho; propostas de MBA em Gestão Estratégica de Organizações e de Mestrado MultiCampi em avaliação na Capes", "Direção", 62, "Mestrado MultiCampi em Avaliação na Capes"),
    ap("assistencia_estudantil", None, "Acompanhar o plano da PROAES de espaço infantil nas unidades", "Direção", 62, "A PROAES está planejando a implantação desse espaço"),
    ap("assistencia_estudantil", None, "Pedir à SECAE estudos para justificar aumento dos auxílios", "Direção", 62, "justificar os pedidos da Direção."),
    ap("ensino_docentes", None, "Encaminhar aos coordenadores os pedidos de mais monitores, projetos de escrita científica e atividades de teoria e prática", "Direção", 62, "Disponibilização de mais monitores;"),
    ap("curriculo_ppc", None, "Novos cursos: Medicina Veterinária em implantação, Ciências Contábeis aprovado no COUN e Engenharia Civil com estudo de viabilidade", "Direção", 62, "O curso de Medicina Veterinária está em processo de"),
    ap("alimentacao", None, "Pedir à SECAE estudo para subsidiar pedido de restaurante universitário à PROAES", "Direção", 62, "E-mail enviado à SECAE, solicito um estudo"),
    ap("seguranca", None, "Pedir instalação de mais câmeras de segurança (SESEG e PROADI)", "Direção", 62, "Em 27/08/2021 foi solicitado à SECRETARIA DE SEGURANÇA E"),
    ap("estacionamento", None, "Encaminhar à SECAD a ampliação do estacionamento", "Direção", 63, "e-mail enviado em 25/10/2028"),
    ap("transporte", None, "Pedir transporte coletivo à Prefeitura e à Câmara Municipal", "Direção", 63, "Em 04/08/2022, foi enviado um OFÍCIO nº 86/2022"),
    ap("transporte", None, "Levar ao Conselho uma campanha de incentivo às caronas", "Direção", 63, "Levar ao conselho para pensar em campanha."),
    ap("convivencia_lazer", None, "Pedir à PROADI a reforma da academia ao ar livre", "Direção", 63, "Solicitado em à PROADI"),
    ap("comunicacao", None, "Pedir à PROPP e PROGRAD que os editais saiam no início do semestre", "Direção", 63, "E-mail enviado à PROPP e a PROGRAD em 25/10/2022"),
    ap("infraestrutura_geral", None, "Encaminhar à SECAD a melhoria da telefonia, a garagem para veículos oficiais e um auditório maior", "Direção", 63, "Demanda encaminha à SECAD via e-mail em 25/10/2022, para"),
    ap("comunicacao", None, "Encaminhar à Reitoria o pedido de melhor comunicação entre a administração central e o câmpus", "Direção", 63, "E-mail encaminhado à Reitoria no dia 25/10/2022"),
    ap("outro:desempenho_estudantil", "administracao", "Criar mecanismo para identificar causas de atrasos e faltas e conversar com os estudantes", "Coordenação de curso", 72, "Conversar com os estudantes que"),
    ap("outro:desempenho_estudantil", "administracao", "Buscar metodologias que estimulem a participação dos estudantes", "Coordenação de curso", 72, "participação do estudante."),
    ap("outro:desempenho_estudantil", "administracao", "Melhorar o relacionamento entre professor e estudante e estimular a busca por tirar dúvidas", "Coordenação de curso", 72, "dirimir dúvidas."),
    ap("ensino_docentes", "administracao", "Ampliar as metodologias de ensino para incluir diferentes perfis de estudantes", "Coordenação de curso", 72, "possibilitem a inclusão dos diferentes"),
    ap("comunicacao", "administracao", "Manter atualizadas na página do CPAR as oportunidades de participação dos estudantes", "Coordenação de curso", 73, "a página do CPAR. Outrossim, manter"),
    ap("outro:desempenho_estudantil", "administracao", "Estimular a participação ativa em ensino, pesquisa e extensão", "Coordenação de curso", 73, "de ensino pesquisa e extensão."),
    ap("ensino_docentes", "matematica", "Adotar novas metodologias para aumentar a atenção e participação dos estudantes", "Coordenação de curso", 81, "Adotar novas metodologias para que os"),
    ap("outro:desempenho_estudantil", "matematica", "Incentivar os estudantes a tirar dúvidas, presencialmente ou não", "Coordenação de curso", 81, "Incentivo à prática de tirar dúvidas quando"),
    ap("outro:desempenho_estudantil", "matematica", "Dialogar e debater em sala sobre postura ética", "Coordenação de curso", 81, "Dialogar e debater sobre o tema em sala de"),
    ap("ensino_docentes", "matematica", "Novas metodologias e critérios de avaliação e estímulo ao estudo extraclasse", "Coordenação de curso", 81, "Adoção de novas metodologia"),
    ap("comunicacao", "matematica", "Manter as informações do curso atualizadas na página do CPAR e melhorar a comunicação com os estudantes", "Coordenação de curso", 81, "Manter as informações sobre o curso"),
    ap("equipamentos_ti", "matematica", "Prever cursos de capacitação sobre o uso de TICs", "Coordenação de curso", 81, "Prever cursos de capacitação do uso e das"),
    ap("egressos", "psicologia", "Criar uma linha direta entre estudantes e curso para trocar informações, oferecer extensão e divulgar ações", "Coordenação de curso", 90, "Desenvolver uma linha direta entre"),
    ap("ensino_docentes", "psicologia", "Pesquisar metodologias participativas para incluir os estudantes", "Coordenação de curso", 90, "participativas"),
    ap("outro:desempenho_estudantil", "psicologia", "Promover reflexão sobre postura ética", "Coordenação de curso", 90, "Promover reflexão constante sobre"),
    ap("ensino_docentes", "psicologia", "Promover reflexão sobre didática e relacionamento entre professor e estudante", "Coordenação de curso", 90, "Promover reflexão sobre didática e")]

def aa(tema, acao, st, det, nd):
    return {"tema": tema, "curso": None, "acao": acao, "ano_origem": 2021, "status": st, "detalhe": det, "pagina": 15, "trecho": tr(15, nd)}
EA = "Situação informada como 'Em andamento' no quadro do PDU-CPAR (ações 2021-2023)"
acoes_acompanhadas = [
    aa("evasao_permanencia", "Alcançar a taxa de sucesso da graduação", "em_andamento", EA, "Alcançar a Taxa de sucesso da graduação"),
    aa("evasao_permanencia", "Diminuir a taxa de vagas ociosas", "em_andamento", EA, "Diminuir a taxa de vagas ociosas"),
    aa("evasao_permanencia", "Diminuir a taxa de retenção", "em_andamento", EA, "Diminuir a taxa de retenção"),
    aa("pos_graduacao", "Implantar curso de pós-graduação stricto sensu", "em_andamento", EA, "Implantação de Curso de Pós-Graduação Stricto-Sensu"),
    aa("pos_graduacao", "Ofertar cursos de pós-graduação lato sensu", "em_andamento", EA, "Oferta de cursos de Pós-Graduação Lato-Sensu"),
    aa("curriculo_ppc", "Elevar a média geral do CPC dos cursos de graduação", "em_andamento", EA, "Elevar a média geral do CPC dos cursos de graduação"),
    aa("assistencia_estudantil", "Ampliar os auxílios da assistência estudantil a estudantes em vulnerabilidade", "em_andamento", EA, "Ampliar o número de auxílios da assistência estudantil"),
    aa("pesquisa", "Elevar publicações em periódicos Qualis A1-A4 e B1-B4", "em_andamento", EA, "Elevar as publicações de artigos científicos"),
    aa("pesquisa", "Elevar projetos de pesquisa com fomento externo", "em_andamento", EA, "Elevar os projetos de pesquisa apoiados com fomento externo"),
    aa("extensao", "Elevar ações de extensão com fomento externo", "em_andamento", EA, "Elevar a quantidade de ações extensionistas com fomento externo."),
    aa("outro:empreendedorismo", "Aumentar a participação de estudantes na Empresa Júnior de Administração", "em_andamento", EA, "Aumentar o número de acadêmicos que participam da Empresa Júnior"),
    aa("outro:empreendedorismo", "Cursos de graduação com disciplinas de conteúdo de empreendedorismo", "concluida", "Situação informada como 'Implementada' no quadro do PDU-CPAR", "Taxa de cursos de graduação com disciplinas com conteúdo de empreendedorismo"),
    aa("equipamentos_ti", "Melhorar a infraestrutura de TI e serviços digitais da unidade", "em_andamento", EA, "Melhorar a infraestrutura de TI e Serviços Digitais da unidade.")]

realizacoes = [
    {"tema": "equipamentos_ti", "curso": None, "texto": "10 computadores instalados na biblioteca em janeiro de 2022, além dos 40 do laboratório de informática", "pagina": 62, "trecho": tr(62, "informática, em janeiro de 2022 foram instalados mais 10")},
    {"tema": "internet_wifi", "curso": None, "texto": "Internet do câmpus ampliada de 20 para 100 megas (pedido de 2021 atendido em 2022)", "pagina": 63, "trecho": tr(63, "Atendido em 2022, aumento de 20 para 100 megas.")},
    {"tema": "comunicacao", "curso": None, "texto": "Outdoor de divulgação da UFMS instalado às margens da BR 497", "pagina": 63, "trecho": tr(63, "Foi Instalado um Outdoor as margens da Rodovia BR 497")},
    {"tema": "curriculo_ppc", "curso": "psicologia", "texto": "Renovação do reconhecimento do curso de Psicologia (Portaria SERES/MEC nº 334/2021)", "pagina": 16, "trecho": tr(16, "SERES / MEC")}]

def ie(ind, ano, v, p, nd, nth=0): return {"indicador": ind, "ano_ref": ano, "valor": v, "pagina": p, "trecho": tr(p, nd, nth)}
def cn(ind, v, p, nd, nth=0): return {"indicador": ind, "valor": v, "pagina": p, "trecho": tr(p, nd, nth)}
cursos_b = [
    {"curso": "administracao", "nome_exibicao": "Administração - Bacharelado",
     "indicadores_externos": [ie("CC", 2011, 3, 16, "2011"), ie("ENADE", 2012, 3, 16, "2012"), ie("CPC", 2012, 3, 16, "2012"),
                              ie("ENADE", 2015, 3, 16, "2015"), ie("CPC", 2015, 4, 16, "2015"), ie("ENADE", 2018, 4, 16, "2018", 1), ie("CPC", 2018, 4, 16, "2018", 1)],
     "numeros": [cn("vagas_anuais", 50, 14, "50"), cn("estudantes_aptos_avaliacao_2021_1", 221, 16, "221"), cn("estudantes_respondentes_2021_1", 89, 16, "89"),
                 cn("estudantes_aptos_avaliacao_2021_2", 180, 16, "180"), cn("estudantes_respondentes_2021_2", 31, 16, "31")],
     "resumo": "Os estudantes avaliaram bem a coordenação (médias de 4,55 a 4,72) e as disciplinas, com mais de 78% de respostas positivas em 2021/2. Os pontos mais fracos foram o desempenho dos estudantes na visão dos docentes (3,74 a 3,95) e o acompanhamento de egressos, com nota 2 do coordenador. A coordenação afirma que quadra e refeitório seguem pendentes.",
     "pagina_inicio": 63},
    {"curso": "matematica", "nome_exibicao": "Matemática - Licenciatura",
     "indicadores_externos": [ie("ENADE", 2011, 3, 16, "2011", 1), ie("CPC", 2011, 3, 16, "2011", 1), ie("ENADE", 2014, 3, 16, "2014"), ie("CPC", 2014, 3, 16, "2014"),
                              ie("ENADE", 2017, 2, 16, "2017"), ie("CPC", 2017, 3, 16, "2017")],
     "numeros": [cn("vagas_anuais", 40, 14, "40"), cn("estudantes_aptos_avaliacao_2021_1", 125, 16, "125"), cn("estudantes_respondentes_2021_1", 33, 16, "33"),
                 cn("estudantes_aptos_avaliacao_2021_2", 112, 16, "112"), cn("estudantes_respondentes_2021_2", 26, 16, "26")],
     "resumo": "A coordenação foi bem avaliada pelos estudantes (4,74 a 4,82) e mais de 80% avaliaram bem as disciplinas em 2021/1. Os docentes deram notas baixas ao desempenho dos estudantes em 2021/1, como 2,65 na iniciativa de tirar dúvidas e 2,91 na assiduidade, com pequena melhora em 2021/2. Os estudantes criticaram o baixo valor das bolsas e a falta de espaço para esportes.",
     "pagina_inicio": 73},
    {"curso": "psicologia", "nome_exibicao": "Psicologia - Bacharelado",
     "indicadores_externos": [ie("CC", 2018, 4, 16, "4,27"), ie("ENADE", 2012, 3, 16, "2012", 1), ie("CPC", 2012, 3, 16, "2012", 1),
                              ie("ENADE", 2015, 3, 16, "2015", 1), ie("CPC", 2015, 2, 16, "2015", 1), ie("ENADE", 2018, 3, 16, "2018", 2), ie("CPC", 2018, 2, 16, "2018", 2)],
     "numeros": [cn("vagas_anuais", 40, 14, "40", 1), cn("estudantes_aptos_avaliacao_2021_1", 198, 16, "198"), cn("estudantes_respondentes_2021_1", 70, 16, "70"),
                 cn("estudantes_aptos_avaliacao_2021_2", 188, 16, "188"), cn("estudantes_respondentes_2021_2", 27, 16, "27")],
     "resumo": "A coordenação foi avaliada como excelente e as disciplinas tiveram médias acima de 4,58 em 2021/2. O acompanhamento de egressos recebeu nota 2,0 do coordenador, e a coordenação propõe criar um canal direto com os estudantes. Estudantes pedem melhor alimentação no câmpus e estágios desde os primeiros semestres.",
     "pagina_inicio": 82}]

balanco = ("Segundo a CSA, o planejamento e a execução da autoavaliação de 2021 seguiram o previsto, mas há pontos a melhorar. "
           "O questionário é extenso e gera muitos gráficos, o que dificulta a análise e pode levar a respostas automáticas; a comissão sugere que a CPA revise o formulário. "
           "A pandemia tornou 2020 e 2021 atípicos, com atividades remotas, enquanto o questionário manteve as características do ensino presencial. "
           "A participação caiu, sobretudo entre estudantes (17,5% na 2ª etapa). "
           "A comissão espera que o relatório sirva de base para novas ações no CPAR e na UFMS.")
jovem = {"manchete": "Quadra de esportes segue como o maior pedido do câmpus",
         "resumo_jovem": [
             "Em 2021 as aulas foram remotas por causa da pandemia, e a avaliação foi feita pela internet em duas etapas.",
             "A maioria das notas ficou acima de 4, numa escala que vai até 5.",
             "Biblioteca, limpeza e acesso ao AVA e às ferramentas digitais foram bem avaliados.",
             "Espaço para esportes, transporte e acompanhamento de quem já se formou tiveram as notas mais baixas.",
             "A Direção pediu quadra coberta, calçadas e asfalto, e a internet do câmpus passou de 20 para 100 megas em 2022."],
         "numero_destaque": {"valor": "17,5%", "legenda": "dos estudantes responderam na 2ª etapa", "pagina": 15}}

def av(t, p): return {"texto": t, "pagina": p}
avisos = [
    av("O PDF é a Resolução nº 432-CAS/CPAR/UFMS, de 22/11/2022, que aprova o relatório; a capa do relatório é datada de fevereiro de 2022.", 1),
    av("O sumário mostra números de página com caracteres trocados.", 4),
    av("O eixo de Infraestrutura Física não foi tratado como eixo próprio por causa das atividades remotas; ainda assim há gráficos de infraestrutura na seção 4.3.", 11),
    av("Tabela 5: o percentual total da 2ª etapa está impresso com ponto (23.48), ao contrário dos demais.", 16),
    av("Tabela 7: na linha de Psicologia 2018 aparecem três valores (4, 3 e 2); registrou-se CC 4 (igual à Tabela 6), Enade 3 e CPC 2.", 16),
    av("O texto fala em participação reduzida 'com relação a 2022', quando o ano comparado deveria ser 2020.", 19),
    av("Figura 8 (ERE pelos docentes) traz o rótulo 'Avaliação 2022/1' e tem menos barras que itens na legenda.", 22),
    av("Desenvolvimento institucional (docentes): o texto compara com a 'avaliação de 2021' quando deveria ser 2020.", 26),
    av("Desenvolvimento institucional (técnicos): os percentuais da Q003 somam menos de 100% e a frase está truncada.", 27),
    av("Políticas de pesquisa (docentes): o texto repete 'bom' em '38% bom, 24% bom'.", 37),
    av("Atendimento (técnicos): '47 como bom' sem o símbolo de porcentagem.", 46),
    av("Comunicação (técnicos): a média da Ouvidoria aparece como '4,29%'.", 50),
    av("Gestão (docentes): percentuais 52%, 24%, 34%, 10% e 14% somam mais de 100%.", 51),
    av("Gestão (estudantes): a Figura 43 traz outras três questões da coordenação (médias 4,69, 4,71 e 4,75) que não são comentadas; só a Q004 foi registrada.", 51),
    av("Imagem (estudantes): o texto diz 'lugar para se trabalhar' quando a questão trata de estudar.", 58),
    av("Questões abertas dos técnicos: o cabeçalho diz 'na perspectiva dos docentes'.", 60),
    av("Tabela 8: o texto introdutório fala em 'auto avaliação institucional de 2020', mas a tabela é de 2021; o mesmo ocorre nas Tabelas 10, 11 e 12.", 60),
    av("Tabela 8: as médias do desempenho estudantil geral (3,99 e 3,66) diferem levemente das do gráfico do câmpus (Figura 9: 4,00 e 3,69).", 61),
    av("Tabela 9: datas com erro de digitação ('25/10/10' e '25/10/2028').", 62),
    av("Tabela 9: pedido de câmeras datado de 05/08/2021 com processo numerado de 2022 (23456.000486/2022-47).", 63),
    av("Administração: o texto diz que o coordenador deu pontuação máxima, mas a Q001 da Figura 55 tem média 4,00; a Figura 57 repete a Figura 55.", 65),
    av("Administração, Figura 61: o texto fala em '08 diferentes tópicos', mas o gráfico tem 9 questões; a Figura 63 tem 6 barras sem legenda correspondente.", 68),
    av("Parte das páginas de Matemática e Psicologia usa fonte com caracteres trocados no texto extraído; os trechos preservam essa grafia.", 73),
    av("A Figura 73 (Matemática, disciplinas 2021/1) é idêntica à Figura 60 (Administração, disciplinas 2021/1).", 76),
    av("Matemática, Figura 74: 16 barras com legenda duplicada e ilegível; as perguntas ficaram sem texto.", 77),
    av("Matemática, Tabela 11: médias 2,91 e 2,65 estão abaixo de 3, mas aparecem na coluna 'oportunidade de melhoria'.", 81),
    av("Psicologia, Figura 84: a legenda risca as questões Q001 a Q004, mas o gráfico mostra seis barras.", 84),
    av("Psicologia, Figuras 89 e 90: o texto cita médias 'acima de 4,47' e 'acima de 4,67', mas há itens com 4,46 e 4,66; a legenda da Figura 90 lista 6 questões para 8 barras.", 87),
    av("Psicologia: a Figura 91 (desempenho estudantil pelos docentes, 2021/1) é idêntica à Figura 93 (autoavaliação dos estudantes, 2021/1) e tem 6 barras para 5 questões.", 88),
    av("Psicologia, Tabela 12: as médias 3,88, 3,87 e 3,92 atribuídas aos docentes em 2021/2 coincidem com a Figura 91 (2021/1); a Figura 92 (2021/2) mostra 4,03, 4,48 e 4,10. A linha de egressos (2,0) é indicada como 2021/1, mas a Figura 85 é de 2021/2.", 90)]

doc = {"ano": 2021, "titulo": "Relatório de Autoavaliação Setorial 2021", "fonte": fonte, "comissao": comissao, "metodologia": metodologia,
       "contexto": contexto, "adesao": adesao, "indicadores": IND, "potencialidades": potencialidades, "fragilidades": fragilidades,
       "falas_comunidade": falas, "acoes_planejadas": acoes_planejadas, "acoes_acompanhadas": acoes_acompanhadas, "realizacoes": realizacoes,
       "cursos": cursos_b, "balanco_critico": balanco, "jovem": jovem, "avisos": avisos}

bad = []
def walk(o, path=''):
    if isinstance(o, dict):
        if 'trecho' in o and o.get('origem') != 'grafico':
            t = o['trecho']; p = o.get('pagina')
            if t is None or t not in P.get(p, '') or len(t) > 160:
                bad.append((path, p, t))
        for k, v in o.items(): walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f'{path}[{i}]')
walk(doc)
js = json.dumps(jovem, ensure_ascii=False)
if '—' in js or '–' in js: print('TRAVESSAO no jovem')
print('ERR', ERR)
print('BAD', bad)
print('ind', len(IND), 'graf', sum(1 for i in IND if i['origem'] == 'grafico'), 'pot', len(potencialidades), 'frag', len(fragilidades),
      'ap', len(acoes_planejadas), 'aa', len(acoes_acompanhadas), 'falas', len(falas), 'avisos', len(avisos))
print('manchete', len(jovem['manchete']), 'balanco palavras', len(balanco.split()))
if not ERR and not bad and '--write' in sys.argv:
    open(r'D:/Users/Raildo/Documents/Claude/Projects/SiteCSA/dados/relatorios/2021.json', 'w', encoding='utf-8').write(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
    print('gravado')
