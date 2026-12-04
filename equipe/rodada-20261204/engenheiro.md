# Engenheiro do app · Rodada 04/12/2026

Sete pacotes anexados no fim de `conteudo.json` (49 → 56 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com as 7 entradas novas `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 3dd685deb8` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261203`: `formato` meu-concurso-pacote, `versao` 3, `concurso` igual ao de 03/12, matéria (ref, name, icon, desc) e tópico (ref, materiaRef, nome) copiados com ref e nome exatos dos já existentes no `conteudo.json`, sem resumo, com só os subtópicos usados (ref e nome exatos). Sem `plano`, sem `criarConcurso`/`soAdmin`, sem `leis`. Entraram só os ids de `aprovadas` do `decisao-comandante.json`, na ordem do `questoes.json` de cada slug. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra o `questoes.json`: 159 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" quando ausente (portugues, rlm, informatica, direito, legislacao).

Tópicos de origem conferidos: todos definidos no `cristalina-estudo-v1`/`cristalina-tecnico-parlamentar-v1` e nos cronogramas, sempre com a mesma matéria e o mesmo nome. `ttop_420` ("2 · Desenvolvimento organizacional e de pessoas", mmat_38) com ssub_top_420_1 a _7; `tp1` ("1 · Direito Administrativo (Técnico)", mTP) com tp1_1, tp1_2, tp1_4 e tp1_5 (tp1_3, ato administrativo, não usado). Todos os topicoRef/subtopicoRef das questões existem e batem com `ordens.json`.

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json da pasta, rodado antes de anexar): 7 slugs com 24 questões cada; 0 reprovadas e código 0 em todos (portanto 0 reprovadas também nas aprovadas). Gabarito do lote 6/6/6/6 em todos.
- `confere.py` (base convertida para `[lei, artigo, trecho]` e ausentes para `[lei, artigo, termo]` em arquivo temporário no scratchpad, só as aprovadas): Legislação Específica (Lei Orgânica, base "lo") 24 questões, 0 reprovadas, código 0. Técnico Parlamentar não tem base de lei municipal nesta rodada (só regra, CTN, CC e Lei 9.784), então não passa no `confere.py`.
- JSON válido (`conteudo.json` e o índice, 56 entradas, mesma ordem dos pacotes).
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado do usuário montado aplicando os 49 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 3.163 questões, 14 leis); cada pacote novo aplicado 2 vezes. Final: 3.322 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis.

## Por pacote
| Pacote | Matéria · tópico | Questões | Gabarito A-D | Conferidor | 1ª aplicação | 2ª aplicação | Tópicos/matérias novos | Resumos |
|---|---|---|---|---|---|---|---|---|
| cristalina-portugues-20261204 | mmat_33 · ttop_375 Regência verbal e nominal | 21 (vetadas 02, 11, 12) | 6/5/5/5 | OK | +21 | +0 (21 dup.) | 0/0 | intactos |
| cristalina-raciocinio-logico-20261204 | mmat_34 · ttop_383 Razões especiais | 23 (vetada 10) | 5/6/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-informatica-20261204 | mmat_35 · ttop_402 Segurança: malware, antivírus, firewall, anti-spyware | 24 | 6/6/6/6 | OK | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-direito-20261204 | mmat_36 · ttop_407 CF: administração pública (arts. 37 a 41) | 23 (vetada 23) | 5/6/6/6 | OK | +23 | +0 (23 dup.) | 0/0 | intactos |
| cristalina-legislacao-especifica-20261204 | mmat_37 · ttop_416 Lei Orgânica do Município de Cristalina (nº 1/1990) | 24 | 6/6/6/6 | OK (+ confere.py OK) | +24 | +0 (24 dup.) | 0/0 | intactos |
| cristalina-rh-20261204 | mmat_38 · ttop_420 / ssub_top_420_1 a _7 (3/2/3/3/4/2/5) | 22 (barradas 05, 19) | 6/6/5/5 | OK | +22 | +0 (22 dup.) | 0/0 | intactos |
| cristalina-tecnico-parlamentar-20261204 | mTP · tp1 / tp1_1 (7), tp1_2 (6), tp1_4 (6), tp1_5 (3) | 22 (vetadas 03, 12) | 6/4/6/6 | OK | +22 | +0 (22 dup.) | 0/0 | intactos |

Em todos: 0 subtópicos novos, 0 leis novas, toda questão nova ligada a matéria e tópico, subtópico resolvido em todas as que o pedem (44/44), nenhuma questão nova duplicada de questão já existente.

## Observações
- Nenhum pacote falhou; os 7 entraram (159 questões).
- Fora (vetadas pelo revisor): portugues04-02 e 04-11 (base da ALESP não traz a regra da preposição antes do relativo), portugues04-12 (cujo/cujo o é pronome relativo, não regência), rlm04-10 (explanation diz fator 10 onde D erra por fator 1.000), direito04-23 (alternativa correta bem mais longa que as demais, entrega o gabarito), tp04-03 (base não define desconcentração × descentralização), tp04-12 (base não define excesso de poder).
- Fora (barradas pelo Comandante): rh04-05 e rh04-19 (base Tavares/Enap 2003 não aberta nem conferida).
- Gabarito fora de 6/6/6/6 só por causa das que ficaram fora (a ordem das aprovadas não foi mexida; nenhuma letra passa de 7).
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas do revisor não foram aplicados.
- Commit local só com `conteudo.json` e `index.html`, sem push.
