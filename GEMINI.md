# Base Normativa e Operacional — Vigilância em Saúde de Braúnas-MG

Este repositório funciona como banco de conhecimento estruturado (Markdown + Grafo `graphify`) contendo legislação, notas técnicas, informativos e Procedimentos Operacionais Padrão (POPs) da Coordenação de Vigilância em Saúde de Braúnas-MG.

## Regra 1: Consulta via Grafo Primeiro
Antes de varrer arquivos inteiros, consulte sempre `graphify-out/GRAPH_REPORT.md` e `graphify-out/graph.json` para localizar exatamente os nós, comunidades e artigos relacionados à dúvida ou minuta em elaboração.

## Regra 2: Padrão de Ingestão de Novos Documentos (Leis, NTs, Informativos)
Ao receber um novo arquivo em `raw_pdfs/` para catalogar:
1. Extraia o texto limpo para Markdown usando `docling` ou `pymupdf4llm`, removendo cabeçalhos/rodapés institucionais repetidos, números de página soltos e hifens de quebra de linha.
2. Salve na pasta temática correspondente (`01_legislacao/`, `02_notas_tecnicas_e_portarias/` ou `03_informativos_e_comunicados/`) com nome em `snake_case` contendo ano e identificador (ex: `2026_nt_ses_mg_arboviroses.md`).
3. Adicione obrigatoriamente o **Frontmatter YAML** no topo:
   ```yaml
   ---
   tipo: "Nota Técnica | Lei | Portaria | Informativo | POP"
   esfera: "Municipal | Estadual | Federal"
   orgao: "Prefeitura de Braúnas | SES-MG | Ministério da Saúde | ANVISA"
   numero: "Ex: NT nº 12/2026"
   data: "AAAA-MM-DD"
   eixo: ["arboviroses", "vigilancia-sanitaria", "epidemiologia", "imunizacao"]
   status: "vigente"
   ---
4. Crie links Markdown relativos conectando o documento novo aos artigos aplicáveis da 01_legislacao/municipal_braunas/lei_207_2008_codigo_posturas/ e aos POPs em 04_fluxos_e_procedimentos_pops/.

## Regra 3: Padrão para Fluxos de Procedimentos (POPs)
Todo arquivo em 04_fluxos_e_procedimentos_pops/ deve conter:
1. Objetivo e setor responsável (VISA, Endemias/ACE, Epidemiologia).
2. Passo a passo numerado com prazos legais.
3. Seção ## Fundamentação Legal e Técnica com links diretos para os arquivos das pastas 01_legislacao/ e 02_notas_tecnicas_e_portarias/.

## Regra 4: Atualização do Grafo
Após adicionar ou editar qualquer arquivo .md, execute na raiz do projeto:graphify update .
---
### 3. Gerar o novo grafo unificado na raiz
Assim que mover a pasta da Lei 207/2008 e criar o `GEMINI.md` (e o primeiro rascunho de POP em `04_fluxos_e_procedimentos_pops/`), rode na raiz `C:\projetos\lei-postura`:

```powershell
graphify update .
---