# Revisor 4 · rh (LC 101/2000) · rodada 02/12/2026

## FASE 1 — às cegas (só revisor-entrada.json + equipe/fontes/federal/lc101.txt)
- rh02-01: B — art. 1º §3º I a/b. B omite Judiciário/MP (inexistentes no Município); única defensável.
- rh02-02: C — I = §1º literal; II falsa (§2º obriga Municípios); III = §3º III.
- rh02-03: A — art. 2º II e III (excluídos recursos de aumento de participação acionária).
- rh02-04: D — RCL = 100 − 4 − 1 = 95 mi; 6% (art. 20 III a) = 5,7 mi.
- rh02-05: C — art. 2º IV c. (A seria a dedução dos Estados, alínea b, invertida.)
- rh02-06: D — operações de crédito são receita de capital.
- rh02-07: B — I (§1º) V; II (§2º) V; III F (onze anteriores, excluídas duplicidades); IV (inc. I) V.
- rh02-08: A — art. 16 I.
- rh02-09: C — art. 16 II.
- rh02-10: B (incorreta) — §3º fala em LDO, não LOA. A omite "realizadas e a realizar, previstas no programa de trabalho", mas omissão não a torna falsa.
- rh02-11: D — art. 17 caput.
- rh02-12: A — art. 17 §3º.
- rh02-13: B — art. 17 §6º.
- rh02-14: D — I (§7º), II (§5º), IV (§4º) V; III F (redução permanente).
- rh02-15: C — art. 42; maio está no 2º quadrimestre, já nos dois últimos do mandato.
- rh02-16: A — I e III V; II F (só a que não possa ser cumprida dentro do mandato).
- rh02-17: D — art. 54 II + parágrafo único.
- rh02-18: B (incorreta) — prazo é de trinta dias (art. 55 §2º).
- rh02-19: A — art. 55 §1º (só alínea a do inciso I).
- rh02-20: C — PIB é do art. 66, não do art. 59 §1º (A=IV, B=V, D=III).
- rh02-21: B — I (caput) e II (§2º) V; III F (inciso III do caput).
- rh02-22: D — art. 65 caput I e II.
- rh02-23: A — art. 66 caput e §3º.
- rh02-24: C — II F (IBGE, mesma metodologia); I, III, IV V.
Nenhuma questão com duas corretas ou nenhuma correta na leitura às cegas.
Obs.: o cabeçalho de lc101.txt (linhas 4 e 9) está desatualizado — diz que art. 2º não foi gravado e que 59/65 não foram pedidos, mas o arquivo contém arts. 1, 2, 16, 17, 42, 54, 55, 59, 65 e 66.

## FASE 2 — conferência
- Acertos às cegas: 24/24 (nenhuma divergência; revisor.json não foi corrigido).
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- (a) Nenhuma com duas corretas ou nenhuma correta. (b) Todas as `base` lei estão literalmente no lc101.txt e sustentam a explanation; rh02-04 conta (100−4−1)×0,06 = 5,7 mi correta; distratores B (prudencial 95%) e C (só uma dedução) bem explicados. (c) Todas cabem no item 7 (LC 101/2000) do edital de Analista de RH; topicoRef ttop_425; subtopicoRef ssub_top_425_1 só nas de RCL/16-17/59/65/66 (conforme a ordem). (d) modelo = Cotia Contador 2024 Q48, prova Consulplan listada em equipe/banca/rh-lrf.md com gabarito conferido. (e) Nenhuma explanation cita "gabarito oficial"; nada falso encontrado.
- Repetição: comparadas com as 28 de ttop_425 em conteudo.json; nenhuma repete ideia (rh02-04 traz as deduções da RCL, ângulo novo; rh02-20 é EXCETO do art. 59 sem o alerta de 90% de pessoal já existente).
- Planalto (2 aberturas de https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp101.htm, WebFetch, 02/12/2026): conferidos art. 2º § 3º ("nos onze anteriores, excluídas as duplicidades"; art. 2º só tem §§ 1º–3º), art. 17 § 6º (serviço da dívida e reajustamento do art. 37, X), art. 55 §§ 1º e 2º ("até trinta dias"), art. 59 § 1º I–V e art. 66 §§ 2º (IBGE, mesma metodologia) e 4º (Senado, art. 31, até quatro quadrimestres). Tudo bate com o lc101.txt.
- Revisão: 24 aprovadas, 0 vetadas. Ajustes sugeridos (não bloqueiam): subtopicoRef ausente em vez de "" nas 8 fora de pessoal; cabeçalho do lc101.txt desatualizado; nota opcional em rh02-01.
