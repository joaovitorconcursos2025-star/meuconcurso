# Engenheiro do app · Rodada 07/12/2026

Sete pacotes anexados no fim de `conteudo.json` (56 → 63 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com as 7 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 0f62d99129` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261204`: `formato` meu-concurso-pacote, `versao` 3, `concurso` igual ao de 04/12, matéria (ref, name, icon, desc) e tópico (ref, materiaRef, nome) copiados com ref e nome exatos dos já existentes no `conteudo.json`, sem resumo, com só os subtópicos usados (ref e nome exatos). Sem `plano`, sem `criarConcurso`/`soAdmin`, sem `leis`. Entraram só os ids de `aprovadas` do `decisao-comandante.json`, na ordem do `questoes.json` de cada slug. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra o `questoes.json`: 165 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" quando ausente (portugues, rlm, informatica, direito, legislacao).

Tópicos de origem conferidos: todos definidos no `cristalina-estudo-v1`/`cristalina-tecnico-parlamentar-v1` e nos cronogramas, sempre com a mesma matéria e o mesmo nome de `ordens.json`. `ttop_421` ("3 · Desempenho, conhecimento e competências", mmat_38) com ssub_top_421_1 a _5; `tp4` ("3.2 · Arquivo, protocolo e fluxo documental", mTP) com tp4_1, tp4_2 e tp4_3. Todos os topicoRef/subtopicoRef das questões existem e batem com `ordens.json`.

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json da pasta, rodado antes de anexar): 7 slugs com 24 questões cada; 0 reprovadas e código 0 em todos (portanto 0 reprovadas também nas aprovadas). Gabarito do lote 6/6/6/6 em todos.
- `confere.py` (base convertida para `[lei, artigo, trecho]` e ausentes para `[lei, artigo, termo]` em arquivo temporário no scratchpad, só as aprovadas, rodado antes de anexar): Legislação Específica (Regimento Interno, base "ri") 24 questões, 0 reprovadas, gabarito 6/6/6/6, código 0.
- JSON válido (`conteudo.json` e o índice, 63 entradas, mesma ordem dos pacotes).
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado do usuário montado aplicando os 56 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 3.322 questões, 14 leis); cada pacote novo aplicado 2 vezes. Final: 3.487 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis.

## Por pacote
| Pacote | Matéria · tópico | Questões | Gabarito A-D | Conferidor | 1ª aplicação | 2ª aplicação | Tópicos/matérias novos | Resumos |
|---|---|---|---|---|---|---|---|---|
| cristalina-portugues-20261207 | mmat_33 · ttop_372 Sintaxe da oração e do período | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-raciocinio-logico-20261207 | mmat_34 · ttop_381 Sequências lógicas (números, letras, figuras) | 23 (barrada 15) | 6/6/6/5 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-informatica-20261207 | mmat_35 · ttop_401 Arquivos, pastas e programas | 23 (vetada 09) | 6/5/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-direito-20261207 | mmat_36 · ttop_414 Acesso à informação (Lei 12.527/2011) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-legislacao-especifica-20261207 | mmat_37 · ttop_417 Regimento Interno da Câmara Municipal de Cristalina | 24 | 6/6/6/6 | OK (+ confere.py OK) | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-rh-20261207 | mmat_38 · ttop_421 / ssub_top_421_1 a _5 (5/4/6/3/6) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-tecnico-parlamentar-20261207 | mTP · tp4 / tp4_1 (3), tp4_2 (8), tp4_3 (12) | 23 (vetada 22) | 6/6/6/5 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |

Em todos: 0 subtópicos novos, 0 leis novas, toda questão nova ligada a matéria e tópico, subtópico resolvido em todas as que o pedem (47/47), nenhuma questão nova duplicada de questão já existente.

## Observações
- Nenhum pacote falhou; os 7 entraram (165 questões).
- Fora (vetadas pelo revisor): informatica07-09 (rótulo "Extensões de nome de arquivo" da página de suporte diverge do rótulo da interface pt-BR, "Extensões de nomes de arquivos"), tp07-22 (repete a ideia de tp07-14 no mesmo lote: SIGAD e metadados).
- Fora (barrada pelo Comandante): rlm07-15 (explanation diz que o distrator 93 vem de "15 blocos e 3 termos", mas a conta dá 96; precedente rlm04-10).
- Gabarito fora de 6/6/6/6 só por causa das que ficaram fora (a ordem das aprovadas não foi mexida; nenhuma letra passa de 7).
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas do revisor não foram aplicados.
- Commit local só com `conteudo.json` e `index.html`, sem push.
