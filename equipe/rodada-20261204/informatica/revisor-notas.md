# Revisor 2 · informatica (ttop_402 Segurança) · rodada 04/12/2026

## Fase 1 (às cegas) — uma linha por questão
- informatica04-01: B (vírus). Definição da Cartilha (depende do hospedeiro). Única.
- informatica04-02: D (cavalo de troia). Programa que faz o prometido + funções maliciosas. Única.
- informatica04-03: A (screenlogger). Posição do cursor/tela, teclado virtual. Única.
- informatica04-04: C (adware). Única.
- informatica04-05: D (backdoor). Retorno do invasor. Única.
- informatica04-06: A (rootkit). Única.
- informatica04-07: C (botnet). Única.
- informatica04-08: B INCORRETA (descreve worm, não spyware). Única.
- informatica04-09: C (I, II, III). III: Cartilha diz que o cavalo de troia precisa ser explicitamente executado; IV falsa (bot se comunica com o invasor). Única.
- informatica04-10: A (vírus de macro). Conferir na fase 2 se a definição está na Cartilha citada.
- informatica04-11: D (phishing). Única.
- informatica04-12: B (pharming). Única.
- informatica04-13: B (engenharia social). Única.
- informatica04-14: D INCORRETA (descreve spam, não pharming). Única.
- informatica04-15: C (antimalware). Nobreak é só distrator. Única.
- informatica04-16: A INCORRETA (firewall não remove vírus nem dispensa antimalware). Única.
- informatica04-17: B (evitar antimalware simultâneos — conflito). Única.
- informatica04-18: D (Defender desativa-se e volta se o outro for desinstalado). Dúvida leve: "verificação periódica limitada" é opcional e desligada por padrão; A segue errada. Única.
- informatica04-19: C (Limpeza de disco não é área do Segurança do Windows). Única.
- informatica04-20: A (permitir app pelo firewall). Única.
- informatica04-21: D (rede pública). Única.
- informatica04-22: C (rápida, completa, personalizada). Única.
- informatica04-23: B (backups redundantes em locais diferentes). Única.
- informatica04-24: A (I e II). III e IV falsas; IV é falsa por senso comum, conferir se a explanation afirma algo sobre nobreak fora das fontes.

## Fase 2 (conferência)
- Gabarito às cegas × questoes.json: 24/24 iguais. Nenhuma com duas corretas ou nenhuma.
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- Cartilha 4.0 (PDF lido inteiro via WebFetch; curl bloqueado pelo proxy, 403): conferidos vírus de macro (p. 24), cavalo de troia "explicitamente executados" (p. 28), spam (p. 33 e glossário p. 120), engenharia social (glossário p. 115), phishing (glossário p. 118), backups redundantes/dois locais (7.5), antimalware e "evite executar simultaneamente" (7.7), firewall pessoal (7.8), cap. 12 p. 94–95 (atualização automática, firewall ativo, antimalware com assinaturas). "Nobreak" não aparece em nenhuma parte do PDF.
- Microsoft "Visão geral do aplicativo Segurança do Windows": Defender desativa/reativa automaticamente; 7 áreas + Histórico de proteção; verificações rápida, completa e personalizada. "Firewall e proteção de rede" (4028544): domínio (trabalho), privada (confiável), pública (não confiável, Wi-Fi da cafeteria), pública mais rígida; permitir app em vez de desativar; desativar torna vulnerável. Tudo bate com as bases.
- 10 (vírus de macro): base literal da Cartilha; sem LibreOffice. Aprovada.
- 15 e 24 (nobreak): a afirmação "nobreak é equipamento de energia" está fora das fontes, mas é verdadeira e só sustenta distrator/assertiva falsa; a correta de cada uma tem base literal. Aprovadas com ajuste de redação.
- Item do edital: malware (1–10), aplicativos (15–22), atualização/backup (23–24) cabem; golpes (11–14) cabem pela ordem, com ressalva registrada em ajustes.
- Sem vetos.
