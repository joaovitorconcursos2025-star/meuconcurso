# Engenheiro do app · Rodada 03/12/2026

Sete pacotes anexados no fim de `conteudo.json` (42 → 49 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com as 7 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 19d4334a5f` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261202`: `formato` meu-concurso-pacote, `versao` 3, `concurso` igual ao de 02/12, matéria (ref, name, icon, desc) e tópico (ref, materiaRef, nome) copiados com ref e nome exatos dos já existentes no `conteudo.json`, sem resumo, com só os subtópicos usados (ref e nome exatos). Sem `plano`, sem `criarConcurso`/`soAdmin`, sem `leis`. Entraram só os ids de `aprovadas` do `decisao-comandante.json`, na ordem do `questoes.json` de cada slug. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra o `questoes.json`: 164 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" quando ausente (portugues, rlm, informatica, direito, legislacao).

Tópicos de origem conferidos: `pt_morf` ("Estrutura e formação das palavras (nível médio)") está definido no `cristalina-tecnico-parlamentar-v1` e nos cronogramas, sempre na matéria `mmat_33` (Língua Portuguesa); `tp3` ("3.1 · Rotinas administrativas e apoio parlamentar", subtópicos tp3_1 a tp3_4) está no `cristalina-tecnico-parlamentar-v1` e nos cronogramas, na matéria `mTP`. Os pacotes usam essas matérias. Todos os topicoRef/subtopicoRef das questões existem e batem com `ordens.json`.

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json da pasta, rodado antes de anexar): 7 slugs com 24 questões cada; 0 reprovadas e código 0 em todos (portanto 0 reprovadas também nas aprovadas). Gabarito do lote 6/6/6/6 em todos.
- `confere.py` (base convertida para `[lei, artigo, trecho]` em arquivo temporário, só as aprovadas, só as bases de lei municipal): Legislação Específica 23 questões, 0 reprovadas, código 0; Técnico Parlamentar, questões com base "ri" (tp03-01 a 14 e 21 a 24) 18 questões, 0 reprovadas, código 0.
- JSON válido (`conteudo.json` e o índice, 49 entradas, mesma ordem dos pacotes).
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado do usuário montado aplicando os 42 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 2.999 questões, 14 leis); cada pacote novo aplicado 2 vezes. Final: 3.163 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis.

## Por pacote
| Pacote | Matéria · tópico | Questões | Gabarito A-D | Conferidor | 1ª aplicação | 2ª aplicação | Tópicos/matérias novos | Resumos |
|---|---|---|---|---|---|---|---|---|
| cristalina-portugues-20261203 | mmat_33 · pt_morf Estrutura e formação das palavras (nível médio) | 23 (vetada 20) | 6/6/5/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-raciocinio-logico-20261203 | mmat_34 · ttop_384 Análise combinatória e probabilidade | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-informatica-20261203 | mmat_35 · ttop_397 Redes, Internet e intranet | 23 (vetada 15) | 5/6/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-direito-20261203 | mmat_36 · ttop_406 CF: organização do Estado | 23 (barrada 21) | 5/6/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-legislacao-especifica-20261203 | mmat_37 · ttop_418 Estatuto dos Servidores de Cristalina | 23 (barrada 05) | 6/6/6/5 | OK (+ confere.py OK) | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-rh-20261203 | mmat_38 · ttop_419 / ssub_top_419_1 a _8 (2/4/3/2/2/3/5/3) | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-tecnico-parlamentar-20261203 | mTP · tp3 / tp3_1 (6), tp3_2 (6), tp3_3 (7), tp3_4 (5) | 24 | 6/6/6/6 | OK (+ confere.py OK nas 18 de base "ri") | +24 | +0 (24 dup.) | 0/0 | intactos |

Em todos: 0 subtópicos novos, 0 leis novas, toda questão nova ligada a matéria e tópico, subtópico resolvido em todas as que o pedem (48/48), nenhuma questão nova duplicada de questão já existente.

## Observações
- Nenhum pacote falhou; os 7 entraram (164 questões).
- Fora: portugues03-20 (vetada pelo revisor: repete a ideia da 03-18, "pernalta"/aglutinação), informatica03-15 (vetada: navegador é outro item do edital), direito03-21 (barrada pelo Comandante: explanation atribui a decretação da intervenção à União, e não ao Presidente da República, art. 84, X), legislacao03-05 (barrada pelo Comandante: só a correta traz o número por extenso, o que entrega a resposta).
- Gabarito fora de 6/6/6/6 só por causa das que ficaram fora (a ordem das aprovadas não foi mexida; nenhuma letra passa de 7).
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas do revisor não foram aplicados.
- Commit local só com `conteudo.json` e `index.html`, sem push.
