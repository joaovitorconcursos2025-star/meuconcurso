# Revisor independente 2 · RLM · 03/12/2026
## Fase 1 (às cegas)
- rlm03-01: B — 10!/(2!·2!) (I e A duplas) = 907.200. Única.
- rlm03-02: A — 6!/3! = 120. Única.
- rlm03-03: C — fixa P, resta A,P,E,L distintas: 4! = 24. Única.
- rlm03-04: D — 3 vogais × 5! = 360. Única.
- rlm03-05: C — 4 consoantes/3 vogais ⇒ só CVCVCVC: 4!·3! = 144. Única.
- rlm03-06: B — 10·9·8·7 = 5.040. Única (zero inicial explicitado).
- rlm03-07: C — 26²·10³ = 676.000. Única.
- rlm03-08: D — ida 3·4=12, volta 2·3=6 ⇒ 72. Única.
- rlm03-09: A — 4·3·2 = 24. Única.
- rlm03-10: A — 4 finais pares × 8 × 7 = 224. Única.
- rlm03-11: B — 2·8·7 = 112. Única.
- rlm03-12: B — C(9,3) = 84. Única.
- rlm03-13: B — C(10,4) − C(6,4) = 210 − 15 = 195. Única.
- rlm03-14: D — C(5,2)·7 = 70. Única.
- rlm03-15: C — A(7,3) − C(7,3) = 210 − 35 = 175. Única.
- rlm03-16: A — 2·4! = 48. Única.
- rlm03-17: D — 3/12 = 25%. Única.
- rlm03-18: A — 1 − 25/36 = 11/36. Única.
- rlm03-19: C — 2·(6/10·4/9) = 8/15. Sem reposição explícito; ordem não altera ("cores diferentes"). Única.
- rlm03-20: A — 5/12·4/11 = 5/33. Sem reposição explícito. Única.
- rlm03-21: D — 1 − C(5,2)/C(9,2) = 1 − 10/36 = 13/18. "Dois deles" = pessoas distintas, sem reposição implícito e inevitável. Única.
- rlm03-22: B — 0,9·0,8 = 72%. Única.
- rlm03-23: C — 12/18 = 2/3. Única.
- rlm03-24: D — 6/10 = 3/5. Única.
Nenhuma ambiguidade de ordem/reposição identificada às cegas.

## Fase 2 (conferência)
- confere_esteira.py: 24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]. Gabarito às cegas = gabarito do pacote em 24/24 (sem correções).
- (a) Nenhuma com duas corretas ou nenhuma; reposição/ordem explícitas nas de urna/crachá (19, 20) e implícita sem ambiguidade em 21 (duas pessoas distintas).
- (b) Todas as bases `conta` dão o 1º número da correta; distratores conferidos nas explanations (nenhuma afirmação falsa; 08 e 04 com justificativa de distrator vaga).
- (c) Todas no item "Análise combinatória e probabilidade", topicoRef ttop_384.
- (d) Modelos: Vermelho Novo/MG (136760, 136766) e João Ramalho/SP (137290, 137280) — todos listados em equipe/banca/rlm-analise-combinatoria.md.
- (e) Banca sem gabarito oficial conferido; nenhuma explanation cita "gabarito oficial".
- Repetição: 15 reaproveita o cenário 7 → C(7,3) da questão existente, com ângulo novo; aprovada com ajuste sugerido.
- Formato: faltam INCORRETA/EXCETO e assertivas I–IV (ajuste, não veto).
Resultado: 24 aprovadas, 0 vetadas.
