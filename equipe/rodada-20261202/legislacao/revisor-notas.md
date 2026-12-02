# Revisor 3 · legislacao (RI Cristalina) · rodada 02/12/2026

## FASE 1 — às cegas (só revisor-entrada.json + texto do RI em equipe/fontes/leis.json "ri")

- 01: B — art. 1º §5º (A é assessoramento §7º; C é legislativa §2º; D contraria §3º "mediante auxílio do TCM"). Única.
- 02: C — art. 2º §2º exclui brasão/bandeiras E crucifixo da vedação. A=§1º, B=§3º, D=art. 218. Única.
- 03: D — I art. 3º caput; II §2º; III falsa (§3º não interrompe sem LDO); IV §5º I. Única.
- 04: A — art. 14 (eleição suplementar na 1ª reunião ordinária seguinte, art. 10). Obs.: o art. 13 não lista a renúncia ao cargo na Mesa entre as hipóteses de vacância (só §3º trata da forma), mas A é a única compatível. Única.
- 05: C — art. 33 literal. A/D erram art. 31 (Presidente, Secretário, Relator e Suplente, definidos entre eles na mesma reunião); B contraria art. 34. Única.
- 06: A — arts. 57, 54 e 55. Única.
- 07: D — art. 66 não prevê julgar/aplicar sanções; A=I, B=III, C=VI. Única.
- 08: B — art. 72 literal. Única.
- 09: A — art. 75 (I e II); III contraria art. 76. Única.
- 10: D — I art. 54; II art. 83; III art. 207; IV contraria art. 207 p.ú. Única.
- 11: B — art. 90 literal. Única.
- 12: C — art. 96 p.ú.: só antes da apresentação em Plenário. A=art. 93, B=art. 96, D=art. 97. Única.
- 13: D — art. 180 (revisão pela assessoria de gabinete) + art. 126 (encaminhada a quem de direito pela Secretaria). Obs.: art. 180 fala em "encaminhamento pelo Presidente"; D combina os dois artigos sem contradição. Única.
- 14: A — art. 147. B contraria art. 149 (falta de matéria); C contraria art. 151 p.ú. (Secretário); D contraria art. 125 (obrigatoriamente). Única.
- 15: B — I art. 136 §5º; III §7º; IV §6º; II falsa (§6º faculta híbrida). Única.
- 16: C — art. 138 (decisão do Plenário). Única.
- 17: A — art. 140 p.ú. Única.
- 18: D — art. que trata da LDO §1º: 15/abril e 30/junho. Única.
- 19: C — art. 201. A contraria "independentemente da leitura"; B relator especial tem 13 dias (art. 201 §2º); D prazo é 30 dias da juntada das alegações e prorrogável (§1º). Única.
- 20: B — art. 203 permite esclarecimentos ao Prefeito E ao Presidente da Câmara. A=art. 199, C=art. 200, D=art. 203. Única.
- 21: D — art. 208 IV, VI; art. 209; II falsa (art. 208 III exige unanimidade, voto nominal, quórum 2/3). Única.
- 22: A — art. 211 caput e §2º; III falsa (art. 212: Plenário, e constitui precedente). Única.
- 23: C — art. 220 §1º. A falsa (exige requerimento escrito; 15 dias); D contraria "dentro do horário de expediente". Única.
- 24: B — art. 222 §1º veda eventos técnico-científicos. A=I, C=III, D=IV. Única.

Nenhuma questão com duas alternativas defensáveis nem sem resposta.

## FASE 2 — conferência

- Gabarito às cegas × questoes.json: 24/24 iguais (nenhuma divergência; revisor.json não precisou de correção).
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- confere.py (base convertida para [[lei, artigo, trecho]] em scratchpad/legislacao_confere.json): "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]" — todos os trechos literais nos artigos citados; nenhum termo de 'ausentes' aparece no artigo; nenhum enunciado repetido no app.
- (a) Nenhuma com duas corretas ou nenhuma correta.
- (b) Bases conferidas contra o RI: todos os artigos citados provam o gabarito. Artigos usados estão todos na lista "ainda sem questão" da ordem; nenhum da lista proibida (29, 30, 150, 192, 202, 213, 178 §2º) nem de artigos_ja_cobertos.ri / artigos_usados_tp6.ri.
- (c) Todas cabem no item do edital ("Regimento Interno da Câmara Municipal de Cristalina-GO"); materiaRef mmat_37 / topicoRef ttop_417 conforme a ordem.
- (d) Todos os modelo.url estão no arquivo de banca (BH Coord. 2024 e BH TL II 2024 com gabarito preliminar; Caratinga 2024, Cotia Lic./Proc. 2024 e Araraquara 2025 listados como "sem gabarito" — usados só como formato, permitido pela ordem).
- (e) Nenhuma explanation cita "gabarito oficial". Duas afirmações falsas/imprecisas nas explanations:
  - 06: "D erra as três" — falso, D acerta (2) Comissão Processante. Ajuste obrigatório.
  - 18: "A traz datas típicas do orçamento anual" — 31/8 é envio do PPA (art. 185 §1º); só 15/12 é da LOA (art. 187). Ajuste obrigatório.
- Formato: 9 casos práticos (≥6), 5 INCORRETA/EXCETO (≥5), 6 de assertivas; gabarito 6/6/6/6 sem ciclo.
- Resultado: 24 aprovadas, 0 vetadas; ajustes obrigatórios de texto em 06 e 18 (gabarito não muda), opcional em 19.
