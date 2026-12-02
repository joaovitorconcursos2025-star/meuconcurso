# Revisor 2 · RLM (Conjuntos numéricos) · notas
## FASE 1 (às cegas, só revisor-entrada.json) — todas com uma única alternativa defensável
- rlm02-01: A (√2 irracional; aproximação não o torna racional). B,C,D verdadeiras.
- rlm02-02: A. Demais falsas (22/7 também é só aproximação).
- rlm02-03: B (dízima periódica é infinita e racional). A: 27/99=0,2727... ok; C irracional ok; √9=3 ok.
- rlm02-04: C (I, II, IV). III falsa: −√16 = −4 ∈ Z.
- rlm02-05: A (6): −3, 0, 2/7, 1,25, √49=7, 0,333...; irracionais √5 e π.
- rlm02-06: C (23): (27−2)/90 = 25/90 = 5/18.
- rlm02-07: B (7): 2/3+1/2 = 7/6; ×6 = 7.
- rlm02-08: A (9): 15/33 = 5/11 = 0,4545...
- rlm02-09: B (36): mmc(12,18)=36.
- rlm02-10: A (10h): mmc(40,60)=120 min.
- rlm02-11: D (24): mdc(48,72)=24.
- rlm02-12: A (5): mdc=60; 2+3 pedaços.
- rlm02-13: B (120): mmc(4,6,10)=60; único múltiplo em ]100,150[ é 120.
- rlm02-14: C (2400): sobra 3/4·1/3 = 1/4 do salário = 600.
- rlm02-15: D (2/3): 0,6 < 0,65 < 0,666... < 0,7.
- rlm02-16: C (5): 1 + 4.
- rlm02-17: D (18,84): 2·3,14·3.
- rlm02-18: B (2): 13+x múltiplo de 3 → x∈{2,5,8}; par garantido pelo final 2.
- rlm02-19: C (4): 23, 29, 31, 37.
- rlm02-20: C (12): 72=2³·3² → 4·3 divisores.
- rlm02-21: D (3): A∩B = ]2,6[ → 3,4,5.
- rlm02-22: B (3): A−B = [−2,1[.
- rlm02-23: D (6): 8+6n ≤ 45 → n ≤ 6,17.
- rlm02-24: D (5): x(x+3)=40 → x=5.

## FASE 2 (conferência)
- Gabarito às cegas × questoes.json: 24/24 iguais. Nenhuma com duas corretas ou nenhuma correta. Todas as afirmativas das questões 01–04 conferidas uma a uma; contagem da 05 conferida item a item; contas 06–24 refeitas à mão e as `expr` da base batem.
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- Modelos: todas as URLs são cadernos Consulplan listados em equipe/banca/rlm-conjuntos-numericos.md (João Ramalho/SP 2025 AA, Secretário, Fiscal; Vermelho Novo/MG 2025 AA). Explanations não citam "gabarito oficial". Base regra = PDF OBMEP/IMPA (oficial, não cursinho).
- VETO rlm02-17: comprimento da circunferência = geometria plana (item próprio do edital), fora de "Conjuntos numéricos".
- VETO rlm02-24: equação do 2º grau (item próprio do edital), fora do item.
- VETO rlm02-10: repete a ideia da questão existente no tópico (ônibus partem juntos às 6h, MMC → horário).
- Ajuste rlm02-07: explanation diz que 6/8 vêm de "somar numeradores e denominadores" — falso (daria 3,6).
- Ressalvas: rlm02-23 na fronteira de inequações (aprovada por ser divisão euclidiana em N); rlm02-09 mesmo molde MMC-coincidência.
- Resultado: 21 aprovadas, 3 vetadas (mínimo de 20 atendido).
