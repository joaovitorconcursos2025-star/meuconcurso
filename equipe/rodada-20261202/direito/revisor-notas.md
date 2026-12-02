# Revisor 3 · direito (CF arts. 6º–11) · rodada 02/12/2026

## FASE 1 — às cegas (só revisor-entrada.json + equipe/fontes/federal/cf.txt)

- 01: B — art. 6º p.ú. (EC 114/2021) literal. Única.
- 02: C — I e III (art. 6º caput); II falsa ("na forma desta Constituição", não lei complementar). Única.
- 03: D — art. 7º IV: nacionalmente unificado e "vedada sua vinculação para qualquer fim". Única.
- 04: A — art. 7º VI. Única entre as opções (XIII/XIV também falam em negociação, mas não estão nas alternativas).
- 05: C — art. 7º XIV. Jornada diária de turnos; não depende de jornada semanal nem da EC 141 (XIV não foi alterado). Única.
- 06: A — art. 7º XVIII. Única.
- 07: D — art. 7º XXI. Única.
- 08: B — art. 7º XXIX (EC 28/2000). Única.
- 09: A — XVI: no mínimo 50% → R$ 30,00. Única.
- 10: D — XXXIII. Única.
- 11: B — VII. Única.
- 12: C — XXVIII e XXIII; II falsa. Única.
- 13: D — XXXII proíbe a distinção sem ressalva. Única.
- 14: A — I. Única.
- 15: B — caput "além de outros que visem à melhoria de sua condição social". Única.
- 16: C — § 1º: XVIII direto; FGTS (III) e seguro-desemprego (II) dependem de lei; PLR (XI) não é estendida. Única. Nenhuma opção usa XIII/XV.
- 17: A — XI não está no § 1º. Única.
- 18: D — art. 8º I. Única.
- 19: C — art. 8º VIII. Única.
- 20: B — art. 8º VII. Única.
- 21: D — I (art. 8º IV) e II (p.ú.); III falsa (VI: obrigatória). Única.
- 22: A — art. 9º caput e § 2º. Única.
- 23: C — art. 10. Única.
- 24: B — art. 11 (mais de 200 → um representante). Única.

Nenhuma com duas defensáveis ou nenhuma. Às cegas, nenhum gabarito depende de jornada semanal (XIII), repouso semanal (XV) ou da transição da EC 141.

## FASE 2 — conferência

- Gabarito às cegas × questoes.json: 24/24 iguais. revisor.json sem correção.
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- confere.py só aceita lo/ri/est. Por isso conferi por script cada `base` de lei contra o artigo correspondente em equipe/fontes/federal/cf.txt: todos os trechos são literais e nenhum termo de 'ausentes' aparece no artigo. 02-09 tem base "conta" 20*1.5 = 30, correta.
- Planalto (1 abertura de constituicao.htm, 02/12/2026): conferi literalmente o art. 6º p.ú. (base de 02-01); o art. 7º XIII com a redação da EC 141/2026 ("8 (oito) horas diárias e 40 (quarenta) horas semanais"), XIV, XV ("vide EC 141/2026, vigência no art. 10"), XVIII e §§ 1º–3º com as notas da EC 141 (base de 02-05, 02-06, 02-16 e 02-17); o art. 8º VIII (02-19); e o art. 11 (02-24). Tudo bate com o cf.txt.
- Regra da coordenação: nenhuma questão tem gabarito que dependa de jornada semanal, do inciso XV ou da transição da EC 141. Em 02-05 (XIV), o inciso não foi alterado. Em 02-16 e 02-17 (§ 1º, domésticos), a EC 141 só renumerou o dispositivo de parágrafo único para § 1º; o gabarito depende de XVIII, XI, XXI, III e da previdência. Por isso não houve veto.
- (a) Nenhuma questão com duas corretas ou sem correta. (c) Todas cabem em "CF/88: Direitos Sociais"; mmat_36/ttop_405. (d) O modelo de todas é BH Procurador 2024 (108310), que está no arquivo de banca sem gabarito conferido. Serve só como formato, e nenhuma explanation cita "gabarito oficial". (e) Não encontrei afirmação falsa nas explanations.
- Observação para a coordenação: a ordem ("jornada 8h/44h") e o arquivo de banca ("8h/44h (XIII)") estão desatualizados, porque desde a EC 141/2026 o texto vigente é 40h semanais. Nenhuma questão desta rodada usa esse número, mas convém corrigir os dois para que rodadas futuras não o reproduzam.
- Resultado: 24 aprovadas, 0 vetadas; ajustes opcionais de nota em 02-16 e 02-17.
