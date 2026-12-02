# Revisor 2 · Informática (Microsoft 365) · notas
## FASE 1 (às cegas, só revisor-entrada.json)
- 01: A (#DIV/0!: nenhuma célula > 1000).
- 02: C (1200+450+350 = 2000).
- 03: D (400+600 = 1000; 300 não é > 300).
- 04: C (3; CONT.SE não diferencia maiúsculas).
- 05: A (I, III, IV; II falsa: omitido = VERDADEIRO, aproximada).
- 06: C (2250).
- 07: B (=C$1*$B5).
- 08: B (I, II, IV; F2 edita, não exclui).
- 09: D (Barras de Dados).
- 10: B (o botão fica em Página Inicial > Estilos).
- 11: B (Ctrl+;). Atalho de pontuação, não de letra.
- 12: D (Ctrl+Enter).
- 13: D no pt-BR (Ctrl+J justifica; centralizar = Ctrl+E). DÚVIDA GRAVE: N/I/S são atalhos de letra que mudam do en-US (Ctrl+N = novo, Ctrl+S = salvar, Ctrl+B = negrito) → duas leituras.
- 14: C (Ctrl+R) só no en-US. DÚVIDA GRAVE: no Word pt-BR alinhar à direita é Ctrl+G (Ctrl+Q = esquerda) → em pt-BR NENHUMA alternativa correta.
- 15: A no pt-BR (Ctrl+O = novo, abrir = Ctrl+A). DÚVIDA GRAVE: no en-US as quatro são verdadeiras e não há alternativa "I, II, III e IV" → depende do idioma.
- 16: A (Ctrl+Enter).
- 17: C (Ctrl+Shift+E) — conferir se é igual no pt-BR.
- 18: B (15; Ctrl+] = +1 pt) — conferir pt-BR.
- 19: A (F7).
- 20: C (Shift+F5).
- 21: D (B ou ponto) — DÚVIDA: tecla de letra pode ser localizada no pt-BR.
- 22: D (Alt+F5).
- 23: C (Ctrl+D) — conferir pt-BR.
- 24: A (End vai ao último slide).

## FASE 2 (conferência)
- confere_esteira.py: "[informatica02-23] REPROVADA: revisor marcou C, gabarito B · 24 questões · reprovadas 1 · gabarito A-D [6, 6, 6, 6]".
- Às cegas: 23/24 iguais ao gabarito (só 23 divergiu). Mas 13, 14 e 15 bateram só por eu ter lido no pt-BR; já anotei dúvida grave na FASE 1.
- Páginas oficiais conferidas (4): Word pt-BR (atalhos), PowerPoint pt-BR criar, PowerPoint pt-BR veicular, Excel pt-BR (atalhos).
  - Word pt-BR: N/I/S negrito/itálico/sublinhado, B salvar, A abrir, O novo, R direita, Q esquerda, Y refazer, Ctrl+Enter quebra, Ctrl+Shift+E controle, Ctrl+Alt+M comentário, F7 Editor, Ctrl+] +1 pt. A página se contradiz (centralizar Ctrl+E e Ctrl+H; Ctrl+A e Ctrl+Q com duas ações).
  - PowerPoint: F5/Shift+F5/Alt+F5, B ou ponto (preto), W ou vírgula (branco), End último, Home primeiro, nº+Enter, Esc — confirmados. Criar: Ctrl+Shift+D cópia do slide; Ctrl+D "duplicar objetos" e também "fechar apresentação" (inconsistente); Ctrl+M novo slide.
  - Excel: Ctrl+; data, Ctrl+Shift+: hora, Alt+Enter, F2 editar, F4, Ctrl+Enter, Ctrl+PgDn, Alt+=, Ctrl+1 — confirmados.
- VETO 13, 14, 15: gabarito depende de atalho de letra que muda entre en-US e pt-BR (regra do João).
- VETO 23: duas defensáveis (Ctrl+D duplica slide selecionado nas miniaturas; Ctrl+Shift+D). Não é erro meu: defeito da questão; revisor.json mantido em C.
- Modelos: 4 URLs Consulplan constam em equipe/banca/informatica-microsoft365.md; nenhuma explanation cita "gabarito oficial". Bases = support.microsoft.com pt-BR. Item do edital ("Edição de textos, planilhas e apresentações — Microsoft 365") cobre todas. Sem repetição das 5 existentes (a do Ctrl+B pt-BR e a do F5 são diferentes das novas).
- Resultado: 20 aprovadas, 4 vetadas (mínimo de 20 atingido no limite).
