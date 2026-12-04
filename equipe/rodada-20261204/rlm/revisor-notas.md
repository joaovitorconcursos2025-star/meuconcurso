# Revisor 2 · rlm (ttop_383 Razões especiais) · rodada 04/12/2026

## Fase 1 (às cegas) — uma linha por questão
- rlm04-01: B (72 km/h). 180/2,5 = 72. Única.
- rlm04-02: A (1). I V (45 min = 0,75 h); II F (80×1,5 = 120); III F (25×3,6 = 90); IV F (média harmônica 2·60·40/100 = 48). Única.
- rlm04-03: C (72). Tempo 1 + 1,5 = 2,5 h; 180/2,5 = 72. Única.
- rlm04-04: A (18 km). 10 m/s × 1800 s = 18.000 m. Única.
- rlm04-05: D (168 min). 238/85 = 2,8 h = 168 min. Única.
- rlm04-06: A (6 h). 360/v − 360/(v+30) = 2 → v² + 30v − 5400 = 0 → v = 60; t = 6. Única.
- rlm04-07: B (12 km/L). 360/30. Única.
- rlm04-08: D (2,7 g/cm³). 540/200. Única.
- rlm04-09: C (150.000). 1.200.000 cm / 8. Única.
- rlm04-10: A (18 m). 9 × 200 = 1800 cm. Única.
- rlm04-11: D (1,6 kg). 2000 cm³ × 0,8 = 1600 g. Única.
- rlm04-12: C. 1 cm = 2,5 km (não 25 km); A, B, D corretas (×2,5). Única INCORRETA.
- rlm04-13: B (500 g). 60x + 40(0,8 − x) = 42 → x = 0,5 kg. Única.
- rlm04-14: C (40). 60.000/1.500. Única.
- rlm04-15: D (3). I V (2400×25 = 60.000); II F (= 30); III V; IV V (A = 50, B = 40). Única.
- rlm04-16: A (4). Cada bomba 3.000 L/h; 12.000 L/h ÷ 3.000 = 4. Única.
- rlm04-17: C (120 min). 1.800/15. Única.
- rlm04-18: D (R$ 270). 45 L × 6. Única.
- rlm04-19: B. 54/3,6 = 15 m/s (não 18); A, C, D corretas. Única INCORRETA.
- rlm04-20: D (R$ 130). 40 + 6×15. Única.
- rlm04-21: C. 30/240 = 12,5% (não 15%); A, B, D corretas. Única INCORRETA.
- rlm04-22: B (40). Sem emenda: 0,45T + 0,20T = 0,65T = 130 → T = 200; Executivo com emenda = 0,2T = 40. Única.
- rlm04-23: A (R$ 250). 2,25B = 2250 → B = 1000, A = 1250. Única.
- rlm04-24: B (4). 0,06T = 0,3P → P = 0,2T; demais = 0,8T = 4P. Única.

## Fase 2 (conferência)
- Gabarito às cegas × questoes.json: 24/24 iguais. Nenhuma questão com duas corretas ou nenhuma.
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- Bases (conta) refeitas à mão: todas dão o primeiro número da alternativa correta (02: 1; 06: 6; 12: 1 cm; 15: 3; 19: 54; 21: 30; 24: 4) e de nenhuma errada.
- Assertivas conferidas uma a uma: 02 (só I) e 15 (I, III, IV) batem com as explanations.
- Item do edital "Razões especiais": todas cabem (velocidade, escala, densidade, consumo, vazão, preço/kg, tarifa, porcentagem como razão de base 100 — como a ordem pede).
- Modelos: todas as URLs estão no arquivo equipe/banca/rlm-razoes-especiais.md; escala e densidade dizem que o modelo é só formato; nenhuma cita "gabarito oficial".
- Distratores conferidos numericamente (78,3; 2,65/2,57 h; 2,47/2,63 h; 2,28/2,58/3,2 h; 0,37; 38/44/46 R$; 115/70/490; 26/52; 450/562,50 etc.).
- VETO rlm04-10: explanation diz que D (18.000 m) erra "por um fator de 10" — é fator 1.000 (afirmação falsa). Gabarito certo; só corrigir a frase.
- Ajustes: 04 (B sem justificativa), 16 (justificativa do 6 artificial), 12 (ideia vizinha da questão de escala já existente no app).
