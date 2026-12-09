# Engenheiro do app · Rodada 09/12/2026 (b) · Raciocínio Lógico até 30

Um pacote, `cristalina-raciocinio-logico-30-20261209`, anexado no fim de `conteudo.json` (72 → 73 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo, no mesmo formato compacto dos demais). Índice `mc-conteudo-idx` do `index.html` com a entrada nova `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 598c3e3e63` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261209`: `formato` meu-concurso-pacote, `versao` 3, `concurso` e matéria (`mmat_34` Raciocínio Lógico Matemático, icon, desc) copiados do `cristalina-raciocinio-logico-20261209`; 17 tópicos (ref, materiaRef, nome) com ref e nome exatos dos já existentes no `conteudo.json`, na ordem de `ordens.json`, sem resumo e sem subtópicos. Os nomes batem com `topico_nome_exato` de `ordens.json` nos 17. Sem `plano`, sem `leis`, sem `criarConcurso`/`soAdmin`.

Entraram só os ids de `aprovadas` do `decisao-comandante.json` (307), na ordem do `questoes.json` de cada slug, slugs na ordem de `ordens.json`. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra os `questoes.json`: 307 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" em todas. `rlm-logd/correcoes.json` só troca a `base` da rlm-logd-25 (conferido: nenhum outro campo difere); como a base não vai para o pacote, a questão entrou igual ao `questoes.json`. Nenhum texto repetido dentro do pacote nem com questão já existente.

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json de cada pasta, 17 em paralelo, timeout 300 s): nenhum estourou o tempo; 0 reprovadas e código 0 nos 17 slugs.
- JSON válido (`conteudo.json`, 73 pacotes, e o índice, 73 entradas, mesma ordem dos pacotes). Questões no `conteudo.json`: 3.873 → 4.180.
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado montado aplicando os 72 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 3.965 questões, 14 leis); pacote novo aplicado 2 vezes. 1ª: +307 questões, 0 matérias, 0 tópicos, 0 resumos alterados. 2ª: +0 (307 dup.). Final: 4.272 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis; resumos intactos; 307/307 questões novas ligadas a matéria e tópico.
- Gabarito do pacote A-D: 78/73/79/77.

## Por tópico
| Slug | Tópico | Aprovadas / escritas | Gabarito A-D | Conferidor | No conteudo.json antes → depois |
|---|---|---|---|---|---|
| rlm-trig | ttop_388 Trigonometria | 5/5 | 1/2/1/1 | OK | 26 → 31 |
| rlm-ganal | ttop_392 Geometria analítica | 31/31 | 8/8/8/7 | OK | 2 → 33 |
| rlm-polin | ttop_394 Polinômios | 31/31 | 8/8/7/8 | OK | 2 → 33 |
| rlm-logq | ttop_380 Lógica matemática qualitativa | 29/30 (vetada 03) | 7/6/8/8 | OK | 3 → 32 |
| rlm-pa-pg | ttop_385 Progressões aritmética e geométrica | 30/30 | 8/7/7/8 | OK | 3 → 33 |
| rlm-conj | ttop_386 Conjuntos: pertinência, inclusão, operações | 30/30 | 8/7/7/8 | OK | 3 → 33 |
| rlm-geom | ttop_387 Geometria plana e espacial | 30/30 | 8/7/8/7 | OK | 3 → 33 |
| rlm-equa | ttop_390 Equações e inequações de 1º e 2º grau | 29/30 (vetada 01) | 8/7/7/7 | OK | 3 → 32 |
| rlm-matr | ttop_393 Matrizes, determinantes e sistemas lineares | 30/30 | 7/8/8/7 | OK | 3 → 33 |
| rlm-logd | ttop_379 Lógica dedutiva, argumentativa e quantitativa | 26/29 (vetadas 10, 24, 29) | 7/4/8/7 | OK | 4 → 30 |
| rlm-cnum | ttop_389 Conjuntos numéricos | 8/8 | 2/2/2/2 | OK | 23 → 31 |
| rlm-func | ttop_391 Funções de 1º e 2º grau | 5/5 | 1/1/1/2 | OK | 26 → 31 |
| rlm-seq | ttop_381 Sequências lógicas (números, letras, figuras) | 5/5 | 1/1/2/1 | OK | 26 → 31 |
| rlm-r3 | ttop_382 Regra de três simples e composta | 5/5 | 1/1/2/1 | OK | 26 → 31 |
| rlm-razoes | ttop_383 Razões especiais | 5/5 | 1/2/1/1 | OK | 26 → 31 |
| rlm-regr | ttop_378 Princípio da regressão ou reversão | 4/4 | 1/1/1/1 | OK | 27 → 31 |
| rlm-comb | ttop_384 Análise combinatória e probabilidade | 4/4 | 1/1/1/1 | OK | 27 → 31 |

Todos os 17 tópicos de `mmat_34` ficaram com 30 ou mais questões (mínimo 30, em ttop_379). Total: 307 questões.

## Observações
- Fora (vetadas pelo revisor, mantidas fora pelo Comandante): rlm-logq-03 (tempo verbal ambíguo entre fatos e proposições), rlm-equa-01 (justificativa falsa do distrator D), rlm-logd-10/24/29 (base vazia, só a própria resposta). Nenhuma barrada pelo Comandante.
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas do revisor não foram aplicados.
- Commit local só com `conteudo.json`, `index.html` e este relatório, sem push.
