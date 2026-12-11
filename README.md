# Autoavaliação CPAR: o que o câmpus ouviu de você

Site da Comissão Setorial de Avaliação (CSA) do Câmpus de Paranaíba (UFMS). Ele resume, para estudantes, os Relatórios de Autoavaliação Setorial (RSA) de 2012 e de 2014 a 2025, publicados em https://cpar.ufms.br/avaliacao-institucional/.

Publicado em https://csacpar.github.io/ (GitHub Pages, pasta `docs/` do ramo `main`).

## Regras do banco

- Todo número tem tabela e página de origem, e um `trecho` copiado literalmente do texto do PDF.
- Lacuna fica `null` e aparece como "sem dado". Nada é estimado nem recalculado.
- Valores lidos de gráfico (`"origem": "grafico"`) só entram quando o gráfico imprime o número no rótulo. Barra sem número fica `null`.
- Defeitos do documento original não são corrigidos. Ficam registrados em `avisos`.
- Críticas não identificam pessoas.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `dados/ESQUEMA.md` | Esquema do banco e vocabulários controlados |
| `dados/relatorios/<ano>.json` | Um arquivo por relatório (fonte da verdade) |
| `dados/fontes_urls.json` | Link oficial de cada PDF |
| `fontes/texto/<ano>.txt` | Texto extraído de cada PDF, página a página |
| `scripts/extrair.py` | PDF para texto (PyMuPDF) |
| `scripts/verificar.py` | Confere cada trecho e cada número contra o texto |
| `scripts/consolidar.py` | Gera `docs/data/` a partir de `dados/relatorios/` |
| `scripts/geradores/` | Scripts usados para montar alguns anos (referência) |
| `docs/` | O site (HTML, CSS e JS sem dependências) |

`_pdfs/` fica fora do repositório (50 MB). Para recriar: baixe cada PDF pelos links de `dados/fontes_urls.json`.

## Fluxo para um novo relatório

```powershell
python scripts/extrair.py _pdfs fontes/texto
```

1. Montar `dados/relatorios/<ano>.json` seguindo `dados/ESQUEMA.md`.
2. Conferir até dar 0 erros:

```powershell
python scripts/verificar.py <ano> -v
```

3. Gerar os dados do site:

```powershell
python scripts/consolidar.py
```

4. Ver localmente em http://localhost:8765:

```powershell
python -m http.server 8765 -d docs
```

O GitHub Actions (`.github/workflows/validar.yml`) roda o verificador e confere se `docs/data/` está em dia a cada push.

## Números atuais

13 relatórios, 3.591 notas (médias e percentuais), 333 fragilidades, 229 potencialidades, 404 ações planejadas ou acompanhadas. Todos os anos passam no verificador com 0 erros.
