# Esquema do banco de dados dos Relatórios de Autoavaliação Setorial (CSA/CPAR)

Um arquivo JSON por relatório: `dados/relatorios/<ano>.json` (UTF-8, indentação 2).
O site lê esses arquivos (consolidados em `site/data/`) e nada mais.

## Princípios

1. **Todo número tem origem.** Cada valor numérico vem com `pagina` (número da página no PDF, contando a capa como 1, igual ao marcador `===== PAGINA N =====` do texto extraído) e `trecho` (cópia literal curta, até 160 caracteres, do texto onde o número aparece). Um verificador automático procura o `trecho` na página indicada.
2. **Valor lido de gráfico** (que não está no texto extraído) leva `"origem": "grafico"` e `trecho` descreve o gráfico (ex.: "Gráfico 12, barra 'Biblioteca'"). Caso contrário `"origem": "texto"` (padrão, pode omitir).
3. **Lacuna é `null`**, nunca zero nem estimativa. Explique em `observacao` quando útil.
4. **Sem recálculo**: só entram percentuais e médias impressos no relatório. Exceção única: `adesao.*.pct` pode ser calculado de `respondentes/populacao` quando ambos estão impressos; então marque `"pct_calculado": true`.
5. **Ninguém é exposto**: críticas nunca identificam pessoas (nem por cargo único, ex. "o coordenador de X"); falas da comunidade são **paráfrases** curtas e anônimas, nunca transcrição; nomes próprios só em elogio ou na composição da comissão.
6. **Textos para o público jovem** (`manchete`, `resumo_jovem`, `texto_jovem`): português brasileiro simples, frases curtas, tom direto e respeitoso, sem gíria forçada, sem travessão longo (—) nem meia-risca (–). Nada que o relatório não sustente.
7. Decimais como número JSON com ponto (`3.45`), mesmo que o relatório use vírgula. O `trecho` mantém a grafia original (vírgula).

## Vocabulários controlados

### `tema` (use exatamente um destes; crie `outro:<slug>` só se nada servir)
`salas_aula`, `laboratorios`, `biblioteca`, `internet_wifi`, `equipamentos_ti`, `alimentacao` (RU, cantina, refeitório), `transporte`, `espacos_esportivos`, `convivencia_lazer`, `acessibilidade_inclusao`, `seguranca`, `limpeza_conservacao`, `banheiros`, `estacionamento`, `infraestrutura_geral`, `comunicacao`, `atendimento_administrativo` (secretarias, SECAC etc.), `assistencia_estudantil` (bolsas, auxílios, moradia), `saude_apoio_psicologico`, `ensino_docentes` (didática, desempenho docente), `curriculo_ppc`, `coordenacao_curso`, `gestao_direcao`, `pesquisa`, `extensao`, `estagio`, `pos_graduacao`, `internacionalizacao`, `egressos`, `eventos_cultura`, `capacitacao_servidores`, `condicoes_trabalho`, `autoavaliacao_participacao`, `imagem_instituicao`, `evasao_permanencia`, `sustentabilidade`.

### `publico`
`estudantes`, `docentes`, `tecnicos`, `coordenadores`, `direcao`, `egressos`, `comunidade_externa`, `todos` (quando o relatório agrega).

### `curso` (slug)
`administracao`, `matematica`, `psicologia`, `medicina_veterinaria`, `direito`, `historia`, `pedagogia`, `letras`, `ciencias_sociais`, `sistemas_informacao`. Outro curso: crie slug em minúsculas sem acento. `null` = câmpus inteiro.

### `status` de ação
`concluida`, `em_andamento`, `nao_iniciada`, `proposta` (aparece só como plano), `cancelada`, `sem_informacao`.

## Estrutura do arquivo

```jsonc
{
  "ano": 2025,                       // ano-base do ciclo avaliativo
  "titulo": "Relatório de Autoavaliação Setorial 2025",
  "fonte": {
    "url": "https://...",            // link oficial em cpar.ufms.br/avaliacao-institucional
    "arquivo": "_pdfs/2025.pdf",
    "paginas": 145,
    "data_documento": "2026-03",     // se impressa; senão null
    "tipo_documento": "relatorio"    // ou "resolucao_com_relatorio", etc.
  },
  "comissao": {
    "portaria": "PORTARIA nº 20-CPAR/UFMS, de 16 de março de 2026",
    "presidente": "Nome",            // ou null
    "membros": [{"nome": "...", "segmento": "docente|tecnico|estudante|externo"}],
    "pagina": 2
  },
  "metodologia": {
    "instrumento": "Questionário eletrônico do SIAI ...",  // 1 a 2 frases
    "escala": "1 (Discordo totalmente) a 5 (Concordo totalmente)",
    "criterio_classificacao": "como o relatório classifica (ex.: média < 2,5 fragilidade)",
    "periodo_coleta": [{"etapa": "1ª etapa", "inicio": "2025-05-05", "fim": "2025-06-06", "publicos": ["estudantes","docentes"], "pagina": 13, "trecho": "..."}],
    "pagina": 13
  },
  "contexto": {
    "cursos_ofertados": ["administracao", "matematica"],
    "marcos": [{"texto": "Greve dos servidores federais afetou o calendário", "pagina": 10, "trecho": "..."}],
    "numeros": [                      // dados gerais do câmpus
      {"indicador": "alunos_matriculados|ingressantes|egressos|docentes|tecnicos|docentes_doutores|evadidos|...",
       "curso": null, "valor": 1234, "unidade": "pessoas", "pagina": 19, "trecho": "..."}
    ]
  },
  "adesao": {
    "total": {"respondentes": 412, "populacao": 1500, "pct": 27.47, "pagina": 15, "trecho": "..."},
    "por_publico": [{"publico": "estudantes", "curso": null, "etapa": null, "respondentes": 300, "populacao": 1200, "pct": 25.0, "pct_calculado": false, "pagina": 15, "trecho": "..."}],
    "por_curso": [{"curso": "matematica", "publico": "estudantes", "respondentes": 40, "populacao": 200, "pct": 20.0, "pagina": 16, "trecho": "..."}],
    "observacao": null
  },
  "indicadores": [                    // TODOS os resultados quantitativos de percepção impressos
    {
      "id": "2025-infra-biblioteca-estudantes",       // único no arquivo
      "dimensao": "Infraestrutura",                     // seção/eixo do relatório
      "tema": "biblioteca",
      "pergunta": "Biblioteca (acervo, espaço e atendimento)",   // texto da questão, resumido se longo
      "publico": "estudantes",
      "curso": null,
      "media": 3.45,                 // média impressa (ou null)
      "escala_max": 5,
      "pct_positivo": 62.0,          // % de respostas favoráveis (concordo/bom/ótimo) SE impresso; senão null
      "pct_negativo": 15.0,          // idem desfavoráveis
      "distribuicao": null,          // opcional: {"1": 5.0, "2": 10.0, ...} se a tabela trouxer
      "classificacao_relatorio": "fragilidade|oportunidade|potencialidade|bem_avaliado|null",
      "tabela": "Tabela 19 - Infraestrutura pela comunidade",   // título da tabela/gráfico
      "pagina": 45, "trecho": "...", "origem": "texto"
    }
  ],
  "potencialidades": [               // o que vai bem, segundo o relatório
    {"tema": "ensino_docentes", "curso": null, "texto": "frase curta e fiel", "evidencia": "dado ou fala que sustenta", "pagina": 47}
  ],
  "fragilidades": [                  // o que precisa melhorar, segundo o relatório
    {"tema": "alimentacao", "curso": null, "texto": "...", "evidencia": "...", "gravidade": "fragilidade|oportunidade_de_melhoria", "pagina": 47}
  ],
  "falas_comunidade": [              // paráfrases anônimas de comentários abertos (até ~10 por relatório)
    {"tema": "transporte", "publico": "estudantes", "curso": null, "parafrase": "Estudantes pedem mais horários de ônibus à noite.", "tom": "critica|elogio|sugestao", "pagina": 48}
  ],
  "acoes_planejadas": [              // plano de ação do PRÓPRIO relatório (para o próximo ciclo)
    {"tema": "espacos_esportivos", "curso": null, "acao": "Construir complexo poliesportivo", "responsavel": "Direção", "prazo": "2º sem/2026", "meta": "texto ou null", "prioridade": "alta|media|baixa|null", "pagina": 52, "trecho": "..."}
  ],
  "acoes_acompanhadas": [            // situação de ações de ciclos anteriores relatada NESTE relatório
    {"tema": "alimentacao", "curso": null, "acao": "...", "ano_origem": 2024, "status": "concluida", "detalhe": "o que foi feito", "pagina": 27, "trecho": "..."}
  ],
  "realizacoes": [                   // melhorias concretas que o relatório registra como feitas no ano (obras, compras, serviços novos)
    {"tema": "laboratorios", "curso": null, "texto": "Novo laboratório de informática com 40 computadores", "pagina": 25, "trecho": "..."}
  ],
  "cursos": [                        // um bloco por curso avaliado no relatório
    {
      "curso": "matematica",
      "nome_exibicao": "Matemática - Licenciatura",
      "indicadores_externos": [{"indicador": "ENADE|CPC|CC|IDD|nota_mec", "ano_ref": 2021, "valor": 4, "pagina": 76, "trecho": "..."}],
      "numeros": [{"indicador": "matriculados|ingressantes|egressos|evadidos|docentes", "valor": 120, "pagina": 76, "trecho": "..."}],
      "resumo": "2 a 3 frases fiéis sobre o curso neste ciclo",
      "pagina_inicio": 76
    }
  ],
  "balanco_critico": "parágrafo-síntese fiel (até 120 palavras) das conclusões do próprio relatório",
  "jovem": {
    "manchete": "Até 70 caracteres. O fato mais marcante do ciclo.",
    "resumo_jovem": ["3 a 5 frases curtas: o que foi avaliado, o que foi bem, o que pesou, o que vem aí"],
    "numero_destaque": {"valor": "27%", "legenda": "da comunidade respondeu", "pagina": 15}
  },
  "avisos": [                        // defeitos do original preservados: somas erradas, tabelas sem título, páginas trocadas, dados ausentes
    {"texto": "...", "pagina": 30}
  ]
}
```

Arrays vazios são permitidos (`[]`). Campos obrigatórios: `ano`, `fonte`, `adesao` (mesmo que com `null`s), `indicadores`, `potencialidades`, `fragilidades`, `jovem`.
