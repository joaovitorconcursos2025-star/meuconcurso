# Revisor independente · Informática (Sítios de busca e pesquisa na Internet, ttop_399) · 09/12/2026

## Fase 1 — às cegas
- 01: B (filetype:xlsx). Única.
- 02: A (site: sem espaço). Única.
- 03: C (aspas). Única.
- 04: D (manga -camisa, sem espaço após o hífen). Única.
- 05: A (espaço após site:). Única.
- 06: D (before:2020). Única.
- 07: C (after: início, before: fim). DÚVIDA: a ajuda do Google indica datas no formato AAAA-MM-DD ou só o ano; o formato DD/MM/AAAA da alternativa pode não ser o documentado. Conferir na fase 2.
- 08: B. Única.
- 09: C (before: é antes, não depois). Única.
- 10: C (maiúsculas não alteram). Única.
- 11: D (Google pode mostrar páginas sem todas as palavras). Única, se a página de dicas trouxer as outras três.
- 12: D (termos simples). Única.
- 13: A (Direitos de uso). Única.
- 14: B (Duração). Única.
- 15: C (I e II). DÚVIDA: conferir se a página de filtros diz literalmente que o filtro não altera as configurações e que idioma/SafeSearch ficam em Configurações.
- 16: D (Shopping). Única.
- 17: B (Ao pé da letra). Única.
- 18: A (language:en). Única.
- 19: A (loc:BR). Única.
- 20: A (intitle:). Única.
- 21: B (contains: é sobre links para tipos de arquivo, não título). Única.
- 22: B (sem espaço, como no exemplo da Microsoft). DÚVIDA: confirmar a regra de espaço na página do Bing.
- 23: D (I e II). Única.
- 24: C. DÚVIDA: confirmar se a página do Bing traz site: e filetype: e se fala de espaço após os dois-pontos.

## Fase 2 — conferência
- Gabarito às cegas = gabarito do Elaborador em 24/24. Nenhuma correção.
- confere_esteira.py: "24 questões · reprovadas 0 · gabarito A-D [6, 6, 6, 6]".
- URLs oficiais abertas (4): Google 2466433 (operadores), 134479 (dicas), 142143 (filtros), Microsoft Bing advanced-search-keywords. Todos os operadores/recursos usados estão descritos:
  - Google: aspas, site:, hífen, before:/after: (exemplos com DD/MM/AAAA e só o ano, combináveis — resolve a dúvida da 07), filetype:, "não coloque espaços entre o operador e o termo" (05, 24).
  - Dicas: maiúsculas não importam; corretor usa a grafia mais comum; começar simples; usar palavras do site; "pode incluir resultados que contêm apenas alguns dos termos" (11 D é de fato a incorreta).
  - Filtros: Shopping; Direitos de uso (licença anexada); Duração; Tempo; Ao pé da letra; filtros não mudam as configurações; SafeSearch/idiomas nas Configurações (15: I e II corretas, III falsa).
  - Bing: contains: (links para tipos de arquivo), ext:, filetype:, intitle:/inbody:, language:, loc: com exemplo "(loc:US OR loc:GB)", site:, url: (índice do Bing), e "não coloque espaço depois dos dois-pontos" (22, 24).
- (c) Todas no item "Sítios de busca e pesquisa na Internet." (ttop_399). Bing é sítio de busca, não navegador: cabe no item. Nenhum uso de OR/curinga como regra do Google.
- (d) Modelos: Pref. Vermelho Novo/MG 2025 e Pref. João Ramalho/SP 2025, Instituto Consulplan; URLs presentes em equipe/banca/informatica-busca.md. (e) Nenhuma explanation cita "gabarito oficial".
- Repetição com as 3 do app (filetype:pdf edital; concurso -federal; site:gov.br): 01, 02 e 04 usam os mesmos operadores, mas com cenário, sintaxe testada (espaço após operador/hífen) e distratores diferentes; não é repetição excessiva. Sem veto; registrado em ajustes_sugeridos.
- Resultado: 24 aprovadas, 0 vetadas.
