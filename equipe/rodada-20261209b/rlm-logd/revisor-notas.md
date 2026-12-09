# Revisor · rlm-logd · notas
## Fase 1 (às cegas)
- 01: C (silogismo hipotético + modus ponens).
- 02: A (silogismo disjuntivo).
- 03: D (afirmação do consequente).
- 04: B (II modus tollens; IV ou-exclusivo; I e III inválidos).
- 05: D.
- 06: D (C fala em "a favor", outra proposição).
- 07: B (1).
- 08: A.
- 09: C.
- 10: B (102; únicos casos testados: só 102 dá exatamente um mentiroso).
- 11: D (modus tollens em cadeia).
- 12: A.
- 13: A (De Morgan + negação do "todos").
- 14: C (~(p→q) ⇔ p ∧ ~q).
- 15: D (30).
- 16: B (3; casa dos pombos).
- 17: C (4·2+1 = 9).
- 18: C (afirmação 4; autorreferência consistente e única).
- 19: A.
- 20: C (I, III, IV válidos).
- 21: D.
- 22: B (obra F, prazo F).
- 23: A.
- 24: B (X verdadeiro, Y mentiroso).
- 25: C (Ana, Dani, Bia, Caio).
- 26: A.
- 27: D.
- 28: C.
- 29: B (caixa 2).
Sem casos de duas defensáveis ou nenhuma.

## Fase 2 (conferência)
- Gabarito às cegas 29/29 igual ao de questoes.json; sem correções.
- Conferidor: "29 questões · reprovadas 0 · gabarito A-D [7, 7, 8, 7]".
- Base (guia PROFMAT/UFCA, eduCAPES, via WebFetch; 2 aberturas): confirmados modus ponens, modus tollens, silogismo hipotético (regra VII, Seç. 3.2), silogismo disjuntivo (regra VI), argumento válido, De Morgan, ~(p→q) ⇔ p ∧ ~q (2.12), Tabela 2.29 (Todo/Algum/Nenhum). Casa dos pombos e verdade/mentira não aparecem no guia (questões 10, 16–18, 24, 29 se apoiam em conta).
- Modelos: as três provas Consulplan 2025 (Itumbiara, João Ramalho, Vermelho Novo) constam dos cadernos equipe/banca/rlm-*.md.
- Item do edital "Lógica dedutiva, argumentativa e quantitativa": todas cabem.
- Nenhuma com duas corretas ou nenhuma correta.
- VETOS 10, 24, 25, 29: base é só uma "conta" igual à própria resposta (102, 1, 3, 2), que não prova o gabarito. Conteúdo correto; refazer a base.
- Ajustes: 03 (sujeito genérico × Paulo), 28 (linha ausente na Tabela 2.29, derivação ok), 07/15 (contas triviais, regra já sustenta).
- Correção 25 (correcoes.json): base nova conta "2+1" = 2 pessoas à frente de Bia (Ana e Dani) + 1 = 3ª posição; prova o gabarito C. Texto, alternativas e gabarito iguais ao original. VETO RETIRADO, 25 aprovada.
