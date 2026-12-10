# Revisor · inf-m365 · rodada 10/12/2026

## Fase 1 (às cegas)
- inf-m365-01: B — B (110: média de 120 e 100; texto ignorado).
- inf-m365-02: D — D (4).
- inf-m365-03: A — A (Ctrl+Alt+M).
- inf-m365-04: C — C (Ctrl+D duplica, não cria slide em branco no fim). Dúvida: conferir se a doc Microsoft lista Ctrl+Shift+D para duplicar slide; se não, haveria duas incorretas.
- inf-m365-05: A — A (Alt+=).
- inf-m365-06: B — B (III é falsa: Ctrl+Shift+: insere a hora).

## Fase 2 (conferência)
- Gabarito às cegas = gabarito do Elaborador em 6/6; revisor.json sem correção.
- confere_esteira.py: 6 questões · reprovadas 0 · gabarito A-D [2, 2, 1, 1]
- (a) Nenhuma com duas corretas ou nenhuma correta. (d) Todos os modelo.url constam de equipe/banca/ e repetem-se no fim da explanation. (e) Nenhuma explanation cita "gabarito oficial" de prova-modelo.
- (b) Abertura das URLs hoje NÃO foi possível (WebFetch sem permissão; proxy 403 para support.microsoft.com, support.google.com, senado.leg.br). Conferência feita pelos registros de páginas abertas: banca (P1 atalhos Windows, P4 reparar apps, Chrome 157179, Edge atalhos e pop-ups, Cartilha, fascículo Redes Sociais, Segurança do Windows, Interlegis, Bing, Google 142143) e revisões anteriores (02/12 Word/Excel/PowerPoint; 03/12 OneDrive; 07/12 file-explorer e change-default-apps; 09/12 Google/Bing). Todas as regras citadas batem com esses registros, salvo inf-busca-02.
- (c) Todas cabem no item do edital da ordem (ordens.json).
- Nota inf-m365-04: Confirmado pela revisão de 02/12 (página PowerPoint pt-BR aberta): Ctrl+Shift+D copia o slide; Ctrl+D duplica objetos (e também duplica o slide quando a miniatura está selecionada). A alternativa C (slide em branco ao final) é falsa de qualquer modo; B verdadeira. Se reescrever a explanation, mencionar que Ctrl+D também duplica slide selecionado nas miniaturas.
- Resultado: 6 aprovadas, 0 vetada(s).
