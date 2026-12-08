# Engenheiro do app · Rodada 08/12/2026

Quatro pacotes anexados no fim de `conteudo.json` (64 → 68 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com as 4 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 2004eb01e8` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261207`: `formato` meu-concurso-pacote, `versao` 3, `concurso` igual ao de 07/12, matéria (ref, name, icon, desc) copiada dos pacotes de 07/12 e tópico (ref, materiaRef, nome) com ref e nome exatos dos já existentes no `conteudo.json` (definidos no `cristalina-estudo-v1`; `ttop_422` também no `cristalina-cronograma-20261118`), sem resumo, com só os subtópicos usados (ref e nome exatos). Sem `plano`, sem `criarConcurso`/`soAdmin`, sem `leis`. Entraram só os ids de `aprovadas` do `decisao-comandante.json` (todas as 96), na ordem do `questoes.json` de cada slug. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra o `questoes.json`: 96 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" quando ausente (rlm, informatica, direito).

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json da pasta, rodado antes de anexar, com timeout): 4 slugs com 24 questões cada; 0 reprovadas e código 0 em todos. Gabarito do lote 6/6/6/6 em todos.
- JSON válido (`conteudo.json` e o índice, 68 entradas, mesma ordem dos pacotes). Questões no `conteudo.json`: 3.681 → 3.777.
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado do usuário montado aplicando os 64 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 3.773 questões, 14 leis); cada pacote novo aplicado 2 vezes. Final: 3.869 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis; resumos intactos.

## Por pacote
| Pacote | Matéria · tópico | Questões | Gabarito A-D | Conferidor | 1ª aplicação | 2ª aplicação | Tópicos/matérias novos | Resumos |
|---|---|---|---|---|---|---|---|---|
| cristalina-raciocinio-logico-20261208 | mmat_34 · ttop_391 Funções de 1º e 2º grau | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-informatica-20261208 | mmat_35 · ttop_400 Redes sociais | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-direito-20261208 | mmat_36 · ttop_415 LGPD (Lei 13.709/2018) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-rh-20261208 | mmat_38 · ttop_422 4 · Saúde do trabalhador / ssub_top_422_1 (8), _2 (9), _3 (7) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |

Em todos: 0 subtópicos novos, 0 leis novas, toda questão nova ligada a matéria e tópico, subtópico resolvido em todas as que o pedem (24/24 no RH), nenhuma questão nova duplicada de questão já existente.

## Observações
- Nenhum pacote falhou; os 4 entraram (96 questões). Nenhuma vetada nem barrada nesta rodada.
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas do revisor não foram aplicados.
- Commit local só com `conteudo.json`, `index.html` e este relatório, sem push.
