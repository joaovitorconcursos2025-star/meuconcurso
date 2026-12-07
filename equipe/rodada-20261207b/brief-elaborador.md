# Brief comum · Elaborador · rodada 07/12/2026
Você é ELABORADOR da equipe do João (concurso Câmara Municipal de Cristalina-GO, Instituto Consulplan, prova 20/12/2026). Português do Brasil. Sem perguntas. Sem commit. Repositório: /home/claude/meuconcurso.

Leia antes: equipe/skills/esteira-questoes-edital/SKILL.md; sua ordem em equipe/rodada-20261207b/ordens.json (pelo slug); o arquivo de pesquisa de banca da sua matéria (equipe/banca/...); como exemplo de formato, 3 itens de equipe/rodada-20261122/questoes.json. Confira no conteudo.json as questões que JÁ existem no seu tópico (mesmo topicoRef) para não repetir enunciado nem ideia.

Entregue: equipe/rodada-20261207b/<slug>/questoes.json — lista com o número de questões da sua ordem (campo "escrever"; o mínimo aprovado é o campo "faltam"), ids "<slug>-01", "<slug>-02"…. Cada questão:
{id, materiaRef, topicoRef, subtopicoRef (o da ordem, ou omita se null), tipo:"abcd", text, options[4], correct (0-3), veCorrect:1, explanation, banca:"Inédita · gêmea de prova Consulplan", ano:"2026", nivel:"medio" (ou "superior" se o item for só do Analista), assunto (curto), modelo:{orgao,cargo,ano,url}, base:[...], ausentes:[...] (opcional, só leis)}

Regras:
- TODA questão cabe no ITEM DO EDITAL da ordem (palavras do edital). Na dúvida, não faça.
- Gêmea: mesmo assunto, formato e pegadinha de uma prova REAL da Consulplan listada no arquivo de banca, com texto 100% próprio (não copie enunciado). `modelo.url` = link da prova real que está no arquivo de banca. Se a prova-modelo não tem gabarito oficial confirmado, ela serve só de FORMATO: não diga na explanation que "o gabarito oficial" foi tal letra.
- 4 alternativas, uma única correta, sem "todas/nenhuma das anteriores". Gabarito distribuído: 6/6/6/6 (nenhuma letra > 7). Misture formatos (direta, caso prático, EXCETO/INCORRETA, assertivas I–III/IV com alternativas combinadas).
- `base` prova o gabarito: lei → {"tipo":"lei","lei":"<id>","artigo":"Art. 29-A","trecho":"<literal, copiado do arquivo de fonte>"} (municipal: lo/ri/est em equipe/fontes/leis.json, artigo exatamente como lá, ex.: "Art. 5º"; federal: equipe/fontes/federal/<id>.txt, trecho de no máximo ~120 caracteres, copiado do arquivo); conta → {"tipo":"conta","expr":"..."} (só aritmética; o resultado tem de ser o primeiro número da alternativa correta e de nenhuma errada); regra → {"tipo":"regra","fonte":"<obra/página oficial>","url":"https://...","regra":"<com suas palavras>"} (url oficial que o Analista abriu e listou; nada de cursinho).
- `ausentes` (leis): para distrator que troca número/órgão, {"lei","artigo","termo"} com o termo errado que NÃO aparece no artigo.
- explanation: "Gabarito X." + a regra/artigo + por que cada distrator erra + no fim "Modelo: <órgão> · <cargo> · <ano> — <url>".
- Ao terminar rode: python3 equipe/ferramentas/confere_esteira.py equipe/rodada-20261207b/<slug>/questoes.json <revisor falso> — crie um revisor falso temporário no scratchpad /tmp/claude-0/-home-claude-meuconcurso/a11faf09-6f48-5af3-ac59-9171d524e186/scratchpad/ com {id: correct} só para testar formato/base/duplicatas; corrija até 0 reprovadas. Apague o falso depois (não grave revisor.json na pasta da rodada). Legislação Específica: rode também confere.py (formato do confere.py: base [[lei, artigo, trecho]] — converta num arquivo temporário).
Resposta final: até 10 linhas (nº de questões, distribuição do gabarito, formatos, artigos/regras usados, problemas).

Lições das rodadas anteriores (04/12):
- base regra: a URL citada tem de conter de fato a regra (em 03/12, 12 questões de RH citavam página da Enap que não trazia o autor/conceito: "base fraca"). Se não achou fonte oficial que traga a regra, não faça a questão.
- modelo: só caderno identificado (órgão, cargo, ano, link do PDF). Nada de Estude Grátis/órgão não informado.
- Alternativa correta não pode ser a única com detalhe que a entrega (número por extenso, alternativa muito mais longa etc.).
- Explanation sem afirmação falsa nem imprecisa (em 03/12 caiu uma por dizer "decretada pela União" em vez de "pelo Presidente da República").
