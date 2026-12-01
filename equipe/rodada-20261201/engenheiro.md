# Engenheiro do app · Rodada 01/12/2026

Sete pacotes anexados no fim de `conteudo.json` (28 → 35 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com as 7 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 2805564832` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261126`: `formato` meu-concurso-pacote, `versao` 3, `concurso` igual ao de 26/11, matéria (ref, name, icon, desc) e tópico (ref, materiaRef, nome) copiados com ref e nome exatos dos já existentes no `conteudo.json`, sem resumo, com só os subtópicos usados (ref e nome exatos). Sem `plano`, sem `criarConcurso`/`soAdmin`. Entraram só os ids de `aprovadas` do `revisao.json`. Das questões saíram `id`, `modelo`, `base` e `ausentes`; `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" quando o tópico não tem subtópico. Todos os topicoRef/subtopicoRef das questões existem (ttop_376, ttop_382, ttop_398, ttop_412, ttop_416, ttop_424 + ssub_top_424_1/_4, tp4 + tp4_1/_2/_3); não foi preciso usar o subtopicoRef de `ordens.json`.

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json): 7/7 slugs com 24 questões, 0 reprovadas, código 0.
- `confere.py` (Legislação Específica, base convertida para `[lei, artigo, trecho]`, só as aprovadas): 24 questões, 0 reprovadas, código 0.
- JSON válido (`conteudo.json` e o índice).
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado do usuário montado aplicando os 28 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 2.680 questões); cada pacote novo aplicado 2 vezes. Final: 2.842 questões, 218 tópicos.

## Por pacote
| Pacote | Matéria · tópico | Questões | Gabarito A-D | Conferidor | 1ª aplicação | 2ª aplicação | Tópicos/matérias novos | Resumos |
|---|---|---|---|---|---|---|---|---|
| cristalina-portugues-20261201 | mmat_33 · ttop_376 Crase | 23 (vetada 19) | 6/5/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-raciocinio-logico-20261201 | mmat_34 · ttop_382 Regra de três simples e composta | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-informatica-20261201 | mmat_35 · ttop_398 Navegadores: Edge, Firefox, Chrome | 23 (vetada 19) | 5/6/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-direito-20261201 | mmat_36 · ttop_412 Licitações e contratos (Lei 14.133/2021) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-legislacao-especifica-20261201 | mmat_37 · ttop_416 Lei Orgânica de Cristalina | 24 | 6/6/6/6 | OK (+ confere.py OK) | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-rh-20261201 | mmat_38 · ttop_424 / ssub_top_424_1 e _4 | 23 (vetada 20) | 6/5/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-tecnico-parlamentar-20261201 | mTP · tp4 / tp4_1, tp4_2 e tp4_3 | 21 (vetadas 03, 13, 19) | 5/6/6/4 | OK | +21 | +0 (21 dup.) | 0/0 | intactos |

Em todos: 0 subtópicos novos, toda questão nova ligada a matéria e tópico, subtópico resolvido em todas as que o pedem, nenhuma questão nova duplicada de questão já existente.

## Observações
- Nenhum pacote falhou; os 7 entraram.
- Gabarito fora de 6/6/6/6 só por causa das vetadas (a ordem das aprovadas não foi mexida; nenhuma letra passa de 7).
- Os ajustes sugeridos pelo revisor (ex.: portugues01-15/11, rlm01-07/23 nas bases, informatica01-23/02/15, direito01-03/19/22/23, legislacao01-10/12, rh01-11/12, tp01-07) não foram aplicados: o Engenheiro não altera conteúdo. rh01-12 ("aproveitamento" x "participação efetiva") e informatica01-23 (ressalva do Ctrl+Tab no Firefox) ficam com o Comandante.
- Commit local só com `conteudo.json` e `index.html`, sem push.
