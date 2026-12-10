# Engenheiro do app · Rodada 10/12/2026 · Informática e Direito até 30

Dois pacotes, `cristalina-informatica-20261210` e `cristalina-direito-20261210`, anexados no fim de `conteudo.json` (73 → 75 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo, no mesmo formato compacto dos demais). Índice `mc-conteudo-idx` do `index.html` com as 2 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 3f58250184` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261209`: `formato` meu-concurso-pacote, `versao` 3, `concurso` copiado dos já publicados; matéria copiada exatamente da existente (`mmat_35` Informática Básica 💻 "5 questões · 5 pts"; `mmat_36` Direito Administrativo e Constitucional ⚖️ "10 questões · 10 pts"); tópicos (ref, materiaRef, nome) com ref e nome exatos dos já existentes, na ordem de `ordens.json`, sem resumo e sem subtópicos. Os nomes batem com `topico_nome_exato` de `ordens.json` nos 20. Sem `plano`, sem `leis`, sem `criarConcurso`/`soAdmin`.

Entraram só os ids de `aprovadas` do `decisao-comandante.json` (227 = 34 + 193), na ordem do `questoes.json` de cada slug, slugs na ordem de `ordens.json`. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra os `questoes.json`: 227 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" em todas. Nenhum texto repetido dentro dos pacotes nem com questão já existente do concurso. Não há `correcoes.json` nesta rodada.

## Testes gerais
- `confere_esteira.py`: não rodado de novo pelo Engenheiro (os revisores rodaram nos 20 slugs: 0 reprovadas), conforme a ordem do Comandante.
- JSON válido (`conteudo.json`, 75 pacotes, e o índice, 75 entradas, mesma ordem dos pacotes). Questões no `conteudo.json`: 4.180 → 4.407.
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado montado aplicando os 73 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 4.272 questões, 14 leis); os 2 pacotes novos aplicados 2 vezes. 1ª: Informática +34, Direito +193 (total +227), 0 matérias, 0 tópicos, 0 resumos alterados. 2ª: +0 (34 e 193 dup.). Final: 4.499 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis; resumos intactos; 227/227 questões novas ligadas a matéria e tópico.
- Gabarito A-D: Informática 11/9/7/7; Direito 51/48/48/46.

## Por tópico
| Slug | Tópico | Aprovadas | No conteudo.json antes → depois |
|---|---|---|---|
| inf-m365 | ttop_396 Microsoft 365: Word, Excel e PowerPoint | 6/6 | 25 → 31 |
| inf-redes | ttop_397 Redes, Internet e intranet | 4/5 (vetada 04) | 26 → 30 |
| inf-naveg | ttop_398 Navegadores: Edge, Firefox, Chrome | 5/5 | 26 → 31 |
| inf-arq | ttop_401 Arquivos, pastas e programas | 5/5 | 26 → 31 |
| inf-win | ttop_395 Windows | 4/4 | 27 → 31 |
| inf-busca | ttop_399 Sites de busca e pesquisa | 3/4 (vetada 02) | 27 → 30 |
| inf-rsoc | ttop_400 Redes sociais | 4/4 | 27 → 31 |
| inf-seg | ttop_402 Segurança: malware, antivírus, firewall, anti-spyware | 3/3 | 28 → 31 |
| dir-licit | ttop_412 Licitações e contratos (Lei 14.133/2021) | 4/4 | 27 → 31 |
| dir-lai | ttop_414 Acesso à informação (Lei 12.527/2011) | 4/4 | 27 → 31 |
| dir-lgpd | ttop_415 LGPD (Lei 13.709/2018) | 4/4 | 27 → 31 |
| dir-adm | ttop_407 CF: administração pública (arts. 37 a 41) | 3/3 | 28 → 31 |
| dir-pad | ttop_413 Processo administrativo federal (Lei 9.784/1999) | 3/3 | 28 → 31 |
| dir-soc | ttop_405 CF: direitos sociais | 1/2 (vetada 02) | 29 → 30 |
| dir-princ | ttop_403 CF: princípios fundamentais | 29/29 | 4 → 33 |
| dir-dgf | ttop_404 CF: direitos e garantias fundamentais | 29/29 | 4 → 33 |
| dir-poder | ttop_408 CF: organização dos Poderes | 29/29 | 4 → 33 |
| dir-ordsoc | ttop_409 CF: ordem social | 29/29 | 4 → 33 |
| dir-orgadm | ttop_410 Organização administrativa: centralização, descentralização, autarquia, fundação, EP, SEM | 29/29 | 4 → 33 |
| dir-improb | ttop_411 Improbidade administrativa (Lei 8.429/1992) | 29/29 | 4 → 33 |

Todos os 20 tópicos ficaram com 30 ou mais questões (mínimo 30, em ttop_397, ttop_399 e ttop_405). A simulação no app dá os mesmos números. Total: 227 questões.

## Observações
- Fora (vetadas pelo revisor, mantidas fora pelo Comandante): inf-redes-04 (repete fato já cobrado no tópico), inf-busca-02 (filtro de Vídeos não confirmado na versão computador/pt-BR), dir-soc-02 (quase idêntica a questão existente). Nenhuma barrada pelo Comandante.
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas dos revisores não foram aplicados.
- Commit local só com `conteudo.json`, `index.html` e este relatório, sem push. Arquivos não rastreados de outros agentes (equipe/banca/direito-*.md, equipe/fontes/federal/*.txt) ficaram de fora do commit.
