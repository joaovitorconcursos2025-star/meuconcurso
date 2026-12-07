# Engenheiro do app · Rodada 07/12/2026 (b) · Português até 30

Um pacote, `cristalina-portugues-30-20261207`, anexado no fim de `conteudo.json` (63 → 64 pacotes; o prefixo do arquivo ficou byte a byte igual ao do HEAD, só houve acréscimo). Índice `mc-conteudo-idx` do `index.html` com a entrada nova `{id, conc: "Câmara de Cristalina — Analista de RH", soAdmin: false, criar: false}` e `data-v = 4e02ba2cad` (md5 do `conteudo.json`, 10 primeiros hex). Só uma linha do `index.html` mudou.

Estrutura igual à dos pacotes `cristalina-*-20261207`: `formato` meu-concurso-pacote, `versao` 3, `concurso` e matéria (`mmat_33` Língua Portuguesa, icon, desc) copiados do `cristalina-portugues-20261207`; 14 tópicos (ref, materiaRef, nome) copiados com ref e nome exatos dos já existentes no `conteudo.json`, sem resumo e sem subtópicos. `pt_fon` e `pt_morf` vêm do `cristalina-tecnico-parlamentar-v1` (onde foram criados, mesmo concurso "Câmara de Cristalina — Analista de RH", matéria `mmat_33`). Os nomes batem com `topico_nome_exato` de `ordens.json` em todos os 14. Sem `plano`, sem `leis`, sem `criarConcurso`/`soAdmin`.

Entraram só os ids de `aprovadas` do `decisao-comandante.json` (chave `_ressalvas` ignorada), na ordem do `questoes.json` de cada slug, slugs na ordem de `ordens.json`. Das questões saíram `id`, `modelo`, `base` e `ausentes`; texto, alternativas, gabarito e explanation sem nenhuma alteração (conferido campo a campo contra os `questoes.json`: 286 idênticas); `tipo` "abcd" e `veCorrect` 1 em todas; `subtopicoRef` "" em todas. Nenhum texto repetido dentro do pacote nem com questão já existente.

## Testes gerais
- `confere_esteira.py` (questoes.json + revisor.json de cada pasta, rodado antes de anexar, 14 em paralelo, timeout 600 s): 0 reprovadas e código 0 nos 14 slugs (portanto 0 reprovadas também nas aprovadas).
- JSON válido (`conteudo.json`, 64 pacotes, e o índice, 64 entradas, mesma ordem dos pacotes).
- `checa_scripts.py index.html`: scripts 3, 5 e 6 OK, código 0.
- Simulação Node: `aplicarPacote`, `aplicarLeisPacote` e `semAcento` extraídos do `index.html`; estado montado aplicando os 63 pacotes já publicados (5 concursos, 35 matérias, 218 tópicos, 205 subtópicos, 3.487 questões, 14 leis); pacote novo aplicado 2 vezes. 1ª: +286 questões, 0 matérias, 0 tópicos, 0 resumos alterados. 2ª: +0 (286 dup.). Final: 3.773 questões, 218 tópicos, 205 subtópicos, 35 matérias, 14 leis; resumos intactos; toda questão nova ligada a matéria e tópico.
- Gabarito do pacote A-D: 73/75/73/65 (nenhuma letra acima de 30%).

## Por tópico
| Slug | Tópico | Aprovadas / escritas | Gabarito A-D | Conferidor | No app antes → depois |
|---|---|---|---|---|---|
| pt-interp | ttop_365 Compreensão e interpretação de textos | 30/30 | 8/8/7/7 | OK | 3 → 33 |
| pt-denot | ttop_366 Denotação e conotação | 31/31 | 8/8/8/7 | OK | 2 → 33 |
| pt-fig | ttop_367 Figuras de linguagem | 30/30 | 8/8/7/7 | OK | 3 → 33 |
| pt-coes | ttop_368 Coesão e coerência | 29/29 | 7/8/7/7 | OK | 4 → 33 |
| pt-tipo | ttop_369 Tipologia e gênero textual | 30/31 (vetada 31) | 8/8/8/6 | OK | 2 → 32 |
| pt-signif | ttop_370 Significação das palavras | 30/30 | 8/8/7/7 | OK | 3 → 33 |
| pt-classes | ttop_371 Emprego das classes de palavras | 30/30 | 7/8/8/7 | OK | 3 → 33 |
| pt-sem | ttop_377 Semântica e estilística | 27/28 (vetada 26) | 7/7/7/6 | OK | 3 → 30 |
| pt-fon | pt_fon Fonologia, acentuação e ortografia (nível médio) | 24/27 (vetadas 10, 20, 25) | 6/6/7/5 | OK | 6 → 30 |
| pt-reg | ttop_375 Regência verbal e nominal | 7/9 (vetadas 02, 09) | 2/1/2/2 | OK | 23 → 30 |
| pt-crase | ttop_376 Crase | 6/6 | 2/1/2/1 | OK | 26 → 32 |
| pt-sint | ttop_372 Sintaxe da oração e do período | 5/5 | 1/2/1/1 | OK | 27 → 32 |
| pt-conc | ttop_374 Concordância verbal e nominal | 5/5 | 1/2/1/1 | OK | 27 → 32 |
| pt-morf | pt_morf Estrutura e formação das palavras (nível médio) | 2/4 (vetadas 02, 03) | 0/0/1/1 | OK | 28 → 30 |

Todos os 14 tópicos ficaram com 30 ou mais questões. Total: 286 questões.

## Observações
- Fora (vetadas pelo revisor, mantidas fora pelo Comandante): pt-tipo-31 (justificativa da A falsa sobre pretérito perfeito), pt-sem-26 (base não sustenta "amplo/extenso/importante"), pt-fon-10 (exemplos atribuídos à Base III que não estão no texto do Acordo), pt-fon-20 e pt-fon-25 (base fraca: tritongo e dígrafo × encontro consonantal sem fonte pública com autoria), pt-reg-02/09 (base fraca), pt-morf-02/03 (base fraca/atribuição falsa). Nenhuma barrada pelo Comandante.
- O Engenheiro não altera conteúdo: ajustes sugeridos nas notas do revisor não foram aplicados.
- Commit local só com `conteudo.json` e `index.html`, sem push.
