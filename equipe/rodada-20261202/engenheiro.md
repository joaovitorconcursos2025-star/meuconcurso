# Engenheiro do app · Rodada 02/12/2026

Sete pacotes anexados no fim de `conteudo.json` (35 → 42 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com as 7 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = cb414aca5a` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261201`: `formato` meu-concurso-pacote, `versao` 3, `concurso` igual ao de 01/12, matéria (ref, name, icon, desc) e tópico (ref, materiaRef, nome) copiados com ref e nome exatos dos já existentes no `conteudo.json`, sem resumo, com só os subtópicos usados (ref e nome exatos). Sem `plano`, sem `criarConcurso`/`soAdmin`. Entraram só os ids de `aprovadas` do `revisao.json`, na ordem do `questoes.json`. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração; `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" quando ausente (portugues, rlm, informatica, direito, legislacao e as 8 questões de RH fora de despesa com pessoal). Todos os topicoRef/subtopicoRef das questões existem e batem com `ordens.json` (ttop_373, ttop_389, ttop_396, ttop_405, ttop_417, ttop_425 + ssub_top_425_1, tp5 + tp5_1/_2/_3).

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json, rodado antes de anexar): 7 slugs com 24 questões cada; código 0 em 6; na informática 1 reprovada, só a informatica02-23 (revisor marcou C, gabarito B), que já estava vetada. Gabarito do lote 6/6/6/6 em todos.
- `confere.py` (base convertida para `[lei, artigo, trecho]`, só as aprovadas): Legislação Específica 24 questões, 0 reprovadas, código 0; Técnico Parlamentar, questões com base "ri" (tp02-19, 20, 22, 23, 24) 5 questões, 0 reprovadas, código 0.
- JSON válido (`conteudo.json` e o índice, 42 entradas).
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado do usuário montado aplicando os 35 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 2.842 questões, 14 leis); cada pacote novo aplicado 2 vezes. Final: 2.999 questões, 218 tópicos, 35 matérias.

## Por pacote
| Pacote | Matéria · tópico | Questões | Gabarito A-D | Conferidor | 1ª aplicação | 2ª aplicação | Tópicos/matérias novos | Resumos |
|---|---|---|---|---|---|---|---|---|
| cristalina-portugues-20261202 | mmat_33 · ttop_373 Pontuação | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-raciocinio-logico-20261202 | mmat_34 · ttop_389 Conjuntos numéricos | 20 (vetadas 07, 10, 17, 24) | 5/5/6/4 | OK | +20 | +0 (20 dup.) | 0/0 | intactos |
| cristalina-informatica-20261202 | mmat_35 · ttop_396 Microsoft 365: Word, Excel e PowerPoint | 20 (vetadas 13, 14, 15, 23) | 5/5/5/5 | OK nas aprovadas (só a 23 reprovou, vetada) | +20 | +0 (20 dup.) | 0/0 | intactos |
| cristalina-direito-20261202 | mmat_36 · ttop_405 CF: direitos sociais | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-legislacao-especifica-20261202 | mmat_37 · ttop_417 Regimento Interno da Câmara Municipal de Cristalina | 24 | 6/6/6/6 | OK (+ confere.py OK) | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-rh-20261202 | mmat_38 · ttop_425 / ssub_top_425_1 (16) e "" (8) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-tecnico-parlamentar-20261202 | mTP · tp5 / tp5_1, tp5_2 e tp5_3 | 21 (vetadas 02, 05, 21) | 6/5/4/6 | OK (+ confere.py OK nas 5 de base "ri") | +21 | +0 (21 dup.) | 0/0 | intactos |

Em todos: 0 subtópicos novos, toda questão nova ligada a matéria e tópico, subtópico resolvido em todas as que o pedem, nenhuma questão nova duplicada de questão já existente.

## Observações
- Nenhum pacote falhou; os 7 entraram (157 questões).
- rlm02-07 ficou fora (barrada pelo Comandante, explanation com afirmação falsa sobre os distratores).
- Gabarito fora de 6/6/6/6 só por causa das vetadas (a ordem das aprovadas não foi mexida; nenhuma letra passa de 7).
- Os ajustes sugeridos pelo revisor (ex.: portugues02-07/12, rlm02-23, informatica02-21/19, direito02-16/17, legislacao02-06/18/19, rh02-01, tp02-03) não foram aplicados: o Engenheiro não altera conteúdo. Os dois marcados "OBRIGATÓRIO" na legislação (02-06 e 02-18) já estavam corrigidos no `questoes.json` da árvore de trabalho (alterado antes desta etapa, fora do commit; as frases falsas "D erra as três" e "datas típicas do orçamento anual" não aparecem mais) e entraram assim.
- Commit local só com `conteudo.json` e `index.html`, sem push.
