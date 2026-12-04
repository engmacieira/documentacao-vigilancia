---
lei: "Lei Municipal nº 207/2008"
municipio: "Braúnas - MG"
titulo: "Mapa de Navegação Geral — Código de Posturas"
artigos: "Art. 1º ao Art. 376"
temas: ["código de posturas", "índice geral", "navegação", "graphify"]
---

# Código de Posturas do Município de Braúnas-MG (Lei Municipal nº 207/2008)

Este diretório contém o texto integral da **Lei Municipal nº 207/2008** estruturado em blocos temáticos coesos (até 40 artigos por arquivo), com frontmatter YAML e links cruzados explícitos para indexação pelo `graphify`.

## Mapa de Navegação

- **Índice e Disposições Preliminares**
  - [00_indice_e_disposicoes_preliminares.md](00_indice_e_disposicoes_preliminares.md) — Preâmbulo, Índice Remissivo e Título I (Arts. 1º ao 5º)
- **01. Do Licenciamento (Título II)**
  - [01_alvara_localizacao_funcionamento.md](01_licenciamento/01_alvara_localizacao_funcionamento.md) — Cap. I: Alvará de Localização e Funcionamento (Arts. 6º ao 22)
  - [02_logradouros_e_horarios.md](01_licenciamento/02_logradouros_e_horarios.md) — Caps. II e III: Logradouros e Horários de Funcionamento (Arts. 23 ao 33)
- **02. Da Polícia Administrativa e Higiene (Título III)**
  - [01_disposicoes_gerais_e_poluicao.md](02_policia_administrativa_e_higiene/01_disposicoes_gerais_e_poluicao.md) — Caps. I e II: Disposições Gerais e Poluição (Arts. 34 ao 42)
  - [02_higiene_logradouros_e_habitacoes.md](02_policia_administrativa_e_higiene/02_higiene_logradouros_e_habitacoes.md) — Cap. III, Seções I a III: Higiene dos Logradouros e Habitações (Arts. 43 ao 69)
  - [03_higiene_estabelecimentos_e_alimentacao.md](02_policia_administrativa_e_higiene/03_higiene_estabelecimentos_e_alimentacao.md) — Cap. III, Seções IV e V: Higiene dos Estabelecimentos e Alimentação (Arts. 70 ao 101)
  - [04_limpeza_publica_e_lixo.md](02_policia_administrativa_e_higiene/04_limpeza_publica_e_lixo.md) — Cap. IV: Limpeza Pública e Lixo (Arts. 102 ao 108)
  - [05_divertimentos_culto_transito_equipamentos.md](02_policia_administrativa_e_higiene/05_divertimentos_culto_transito_equipamentos.md) — Caps. V a VIII: Divertimentos, Culto, Trânsito e Equipamentos (Arts. 109 ao 149)
  - [06_inflamaveis_queimadas_mineracao.md](02_policia_administrativa_e_higiene/06_inflamaveis_queimadas_mineracao.md) — Cap. IX: Inflamáveis, Queimadas e Mineração (Arts. 150 ao 184)
  - [07_impedimentos_vias_estradas_muros.md](02_policia_administrativa_e_higiene/07_impedimentos_vias_estradas_muros.md) — Cap. X: Impedimentos das Vias, Estradas e Muros (Arts. 185 ao 211)
- **03. Dos Animais e Insetos Nocivos (Título IV)**
  - [01_controle_animais_e_apreensao.md](03_animais_e_insetos_nocivos/01_controle_animais_e_apreensao.md) — Caps. I e II: Controle e Apreensão de Animais (Arts. 212 ao 224)
  - [02_extincao_insetos_nocivos.md](03_animais_e_insetos_nocivos/02_extincao_insetos_nocivos.md) — Cap. III: Extinção de Insetos Nocivos (Arts. 225 ao 231)
- **04. Das Atividades em Logradouros e Obras (Título V)**
  - [01_comercio_ambulante_feiras_bancas.md](04_atividades_logradouros_e_obras/01_comercio_ambulante_feiras_bancas.md) — Caps. I a IV: Comércio Ambulante, Feiras e Bancas (Arts. 232 ao 261)
  - [02_publicidade_e_cemiterios.md](04_atividades_logradouros_e_obras/02_publicidade_e_cemiterios.md) — Caps. V e VI: Publicidade e Cemitérios (Arts. 262 ao 301)
  - [03_policia_urbanistica_e_obras.md](04_atividades_logradouros_e_obras/03_policia_urbanistica_e_obras.md) — Cap. VII: Polícia Urbanística e Obras (Arts. 302 ao 314)
- **05. Das Infrações, Penalidades e Processo (Título VI)**
  - [01_infracoes_penalidades_cassacao_lacre.md](05_infracoes_penalidades_e_processo/01_infracoes_penalidades_cassacao_lacre.md) — Caps. I e II: Infrações, Penalidades, Cassação e Lacre (Arts. 315 ao 336)
  - [02_apreensao_demolicao_interdicao.md](05_infracoes_penalidades_e_processo/02_apreensao_demolicao_interdicao.md) — Caps. III a VI: Apreensão, Demolição e Interdição (Arts. 337 ao 349)
  - [03_autos_infracao_processo_recursos.md](05_infracoes_penalidades_e_processo/03_autos_infracao_processo_recursos.md) — Caps. VII a X: Autos de Infração, Processo e Recursos (Arts. 350 ao 369)
- **06. Das Disposições Especiais e Finais (Título VII)**
  - [01_disposicoes_especiais_e_finais.md](06_disposicoes_especiais_e_finais/01_disposicoes_especiais_e_finais.md) — Título VII: Disposições Especiais e Finais (Arts. 370 ao 376)

## Como indexar com o `graphify`

```bash
graphify build lei_207_md/lei_207_2008 --token-budget 4000
```
