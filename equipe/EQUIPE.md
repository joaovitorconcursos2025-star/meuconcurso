# Equipe do concurso da Câmara de Cristalina

Objetivo: o João só estuda. A equipe prepara, confere e publica o conteúdo no app Meu Concurso.
Concurso: Edital nº 1/2026, Instituto Consulplan, prova em 20/12/2026 (Técnico Parlamentar de manhã, Analista de RH à tarde).

## Memória da equipe (tudo neste repositório)
- `equipe/estado.json`: fila de tarefas e situação do banco. É a fonte da verdade sobre o que fazer.
- `equipe/diario.md`: o que cada rodada fez (mais recente no topo). O mentor da manhã lê daqui.
- `equipe/banca.md`: o que se sabe sobre a Consulplan, com links.
- `equipe/fontes/`: textos oficiais já extraídos (edital, Retificação I, Lei Orgânica, Regimento Interno, Lei 1.207/94, Lei 2.876/2026) e `leis.json` (artigo por artigo, sem redações revogadas).
- `equipe/ferramentas/`: `confere.py` (checagem obrigatória), `checa_scripts.py` (sintaxe do app), exemplos de montagem de pacote.

## Papéis
1. **Comandante** (a sessão principal): lê estado e diário, decide a rodada, aprova ou barra a publicação, escreve o diário. Não produz conteúdo.
2. **Distribuidor**: transforma a fila em ordens de serviço fechadas (o que fazer, com quais fontes, em que formato, critério de aceite) e entrega a cada agente só o contexto de que ele precisa.
3. **Analista de banca**: pesquisa provas aplicadas da Consulplan, editais e cargos semelhantes; registra em `banca.md` o que a banca costuma pedir. Separa fato (com link) de inferência.
4. **Elaborador**: escreve questões e resumos a partir das fontes e do perfil da banca.
5. **Revisor independente**: não vê o raciocínio do elaborador. Refaz cada questão olhando só o texto oficial, roda `confere.py` e reprova o que não fecha. Tem poder de veto.
6. **Engenheiro do app**: monta o pacote, atualiza o índice, testa e publica. Também corrige defeitos do app.

## Regras que ninguém quebra
- Só entra no app o que está no conteúdo programático do edital (conferir em `equipe/fontes/edital-01-2026.txt` e na Retificação I).
- Lei municipal: só o texto de `equipe/fontes`. Nada de memória, nada de versão antiga da internet. O Estatuto cobrado é a Lei 1.207/94.
- Toda questão de lei tem `base` (lei, artigo, trecho literal) e passa no `confere.py` (lei municipal; lei federal: ver Frente 2). Reprovada não entra; não se "ajusta o trecho" para passar.
- Questão real de prova só entra com banca, órgão, cargo, ano e gabarito oficial conferido. Inédita é marcada como "Inédita · padrão Consulplan"; a gêmea da Esteira, feita a partir de prova real com link, como "Inédita · gêmea de prova Consulplan" (Bacen: ver Frente 2).
- 4 alternativas (A a D), uma correta, gabarito distribuído. (Frente Bacen: 5 alternativas — ver Frente 2.)
- Pacotes por rodada: Cristalina 1 por matéria objetiva (Esteira), Bacen 1 — cada um com id novo (`cristalina-<assunto>-AAAAMMDD`; Bacen: `bcb-<auditor|tecnico>-<assunto>-AAAAMMDD`). Nunca reaproveitar id. Não incluir `plano` no pacote, salvo na tarefa APP-1.
- Tópicos e matérias casam pelo nome exato já existente no app; nome diferente duplica.
- Antes do push: JSON válido, `checa_scripts.py index.html` sem erro, simulação de `aplicarPacote` duas vezes sem duplicar.
- Não apagar nem reescrever conteúdo que o João já tem. Não mexer em Firebase, senhas ou regras.
- Em caso de dúvida, não publica: registra no diário e deixa para o João decidir.

## Rodada padrão
1. Comandante lê `estado.json`, `diario.md` e `banca.md`.
2. Distribuidor emite as ordens da noite (frente Cristalina: **um pacote por matéria objetiva, mínimo 20 questões cada, pela skill da Esteira**; demais frentes: no máximo um pacote e uma tarefa de pesquisa; na frente Bacen, um pacote por cargo só na rodada do edital; a frente Cristalina é feita primeiro).
3. Analista de banca e Elaborador trabalham em paralelo.
4. Revisor confere. O que for reprovado volta uma vez ao Elaborador; se reprovar de novo, sai do pacote.
5. Engenheiro monta, testa e publica.
6. Comandante atualiza `estado.json` e acrescenta ao topo de `diario.md`: data, o que entrou no app, o que foi barrado e por quê, o que a pesquisa de banca achou, e a recomendação de estudo para o dia.

## Formato enxuto da equipe · desde 01/12/2026 (pedido do João: o limite de uso estava acabando)
- O Comandante faz as ordens da noite (sem Distribuidor separado).
- Analista de banca só para item que ainda não tem arquivo em `equipe/banca/`; no máximo 3 por noite, ~25 buscas cada. Item com pesquisa já feita reaproveita o arquivo.
- 4 Elaboradores agrupados: Português · RLM + Informática · Direito + Legislação Específica · RH + Técnico Parlamentar.
- 4 Revisores às cegas, um por grupo (resolvem uma matéria inteira antes de abrir a próxima). O Revisor nunca é o mesmo agente do Elaborador.
- 1 Engenheiro. Questão vetada sai sem voltar ao Elaborador quando a matéria ainda fica com 20 ou mais.

## Subtópicos das específicas com menos de 30 · desde 13/12/2026 (pedido do João, vale até a prova; prevalece sobre as seções de 01/12 e 07/12 no que conflitar)
- A regra dos 30 vale também para os **subtópicos** das matérias específicas, **Conhecimentos do Cargo · Analista de RH** (`mmat_38`) e **Conhecimentos do Cargo · Técnico Parlamentar** (`mTP`). Conte por `subtopicoRef` com `python3 equipe/ferramentas/conta_subtopicos.py`. Questão sem subtópico não conta para nenhum subtópico. Subtópico que chegar a 30 sai da lista. A Legislação Específica não tem subtópicos no app e todos os tópicos dela já passam de 30, então fica fora.
- Em 13/12 são **48 subtópicos abaixo de 30** (31 de RH e 17 do Técnico), e faltam 964 questões. A lista está em `equipe/mapa-menos-30.md`.
- **Sem teto de agentes por noite (João, 13/12): um subtópico depois do outro, até completar todos.** O limite de ~11 subagentes e o "Formato enxuto" não valem para este trabalho. A ordem é: acerto < 50% no último relatório do mentor primeiro; depois, o subtópico com menos questões; no empate, RH e Técnico se alternam. Cada subtópico vai até 30, escrevendo 30 − contagem mais ~10% de folga para vetos. Rode vários lotes em paralelo, cada lote com 1 a 2 subtópicos: Elaborador → Revisor às cegas (sempre outro agente) → Engenheiro. **Publique (commit + push) cada lote assim que for aprovado**, para não perder nada se o limite de uso acabar. A rodada seguinte continua do ponto em que esta parou.
- **Item do edital:** cada subtópico pertence a um item numerado do Quadro III (RH) ou do Quadro II (Técnico). A ordem de serviço cita o item com as palavras do edital e o nome exato do subtópico. O Revisor veta questão que não caiba no item **e** no subtópico. Fontes e modelos seguem a Esteira: modelo real da Consulplan em `equipe/banca/` (rh-*.md, tp-*.md), com pesquisa nova só para o item que não tiver arquivo, e base `regra` com fonte pública (Enap, gov.br, eduCAPES, universidades públicas, legislação). Nada de cursinho.
- **Engenheiro (atenção):** o app liga a questão ao subtópico pelo **nome**. O pacote precisa trazer, em `topicos`, o tópico com o `ref` e o `nome` existentes **e** a lista `subtopicos` com `{"ref","nome"}` exatamente iguais aos já existentes (por exemplo, `ssub_top_424_2` "Equipes e trabalho em equipe"). Cada questão leva `topicoRef` e `subtopicoRef` preenchidos. O `exemplo_monta_pacote.py` grava `subtopicoRef=''` e `subtopicos=[]`: troque isso. Depois de simular `aplicarPacote`, confira que nenhum subtópico novo foi criado e que as questões caíram no subtópico certo. Use ids novos, `cristalina-rh-<sub>-AAAAMMDD` ou `cristalina-tecnico-<sub>-AAAAMMDD`.
- Tópicos das outras matérias continuam pela regra de 07/12: só entram se ficarem abaixo de 30. A frente Bacen e as tarefas paradas (DISC-1, APP-1, SIM-1) continuam canceladas.

## Foco nos assuntos com menos de 30 questões · desde 07/12/2026 (pedido do João, vale até a prova)
- A equipe só trabalha tópicos do edital com **menos de 30 questões no app** (mapa inicial em `equipe/mapa-menos-30.md`; recontar no `conteudo.json` toda noite). Tópico que chegar a 30 sai da lista.
- **Todo e qualquer outro trabalho dos agentes está cancelado:** nada de questões em tópicos com 30 ou mais (hoje: toda a Legislação Específica, todo o Técnico Parlamentar, RH itens 1, 2, 3, 6 e 7, Pontuação), nada de pesquisa de banca para eles, nenhuma tarefa da frente Bacen (BCB-EDITAL, BCB-1, BCB-BANCA) e nenhuma das tarefas paradas da fila (DISC-1, APP-1, SIM-1).
- **Vários tópicos por matéria por noite (pedido do João, 07/12):** não é mais um tópico por matéria. Cada matéria com tópico abaixo de 30 trabalha o máximo de tópicos que o limite da noite permitir, levando cada um até 30 (questões = 30 − contagem atual, mais ~10% de folga para vetos), começando pelos mais vazios. O que não couber fica para a noite seguinte. Matéria sem tópico abaixo de 30 não tem pacote e não é "falta".
- Ordem: acerto < 50% no último relatório do mentor primeiro; depois o tópico com menos questões.
- Esta seção prevalece sobre a meta antiga de "as 7 matérias toda noite".

## Esteira de questões do edital · desde 21/11/2026 (pedido do João)
Toda rodada segue a skill **`equipe/skills/esteira-questoes-edital/SKILL.md`** (leia inteira antes de começar): pesquisa de provas reais da Consulplan → questões gêmeas → revisor às cegas → `confere_esteira.py` → um pacote por matéria.
**Meta (reforçada pelo João em 22/11): TODAS as 7 matérias toda noite, no mínimo 20 questões cada; o que faltar numa noite é compensado na seguinte** (Português, Raciocínio Lógico, Informática, Direito Adm. e Constitucional, Legislação Específica, Cargo · Analista de RH, Cargo · Técnico Parlamentar). Qualidade vem antes da meta: o que for barrado sai e é completado na rodada seguinte.

## Tópicos do edital · regra do João (22/11/2026)
Toda pesquisa e toda questão nascem de **um item literal do conteúdo programático** (Anexo I, conferido na Retificação I, que não mudou estas matérias). A ordem de serviço cita o item com as palavras do edital; o Analista pesquisa provas da Consulplan sobre esse item; o Revisor veta questão que não caiba nele.
- **Língua Portuguesa** (difere por cargo):
  - Comum aos dois cargos (prioridade): concordância verbal e nominal; regência verbal e nominal; crase; pontuação; classes de palavras; sintaxe da oração e do período (termos da oração, período composto, classificação das orações); significação das palavras; interpretação de texto.
  - Só Técnico Parlamentar (Quadro II): fonologia (encontros vocálicos, dígrafos, ortoépia, divisão silábica, prosódia, acentuação, ortografia); estrutura e formação das palavras.
  - Só Analista de RH (Quadro III): denotação e conotação; figuras; coesão e coerência; tipologia e gênero textual; semântica e estilística.
- **Raciocínio Lógico Matemático** (igual nos dois): regressão ou reversão; lógica dedutiva, argumentativa e quantitativa; lógica matemática qualitativa; sequências (números, letras, figuras); regra de três simples e composta; razões especiais; análise combinatória e probabilidade; PA e PG; conjuntos (pertinência, inclusão, igualdade, operações); geometria plana e espacial; trigonometria; conjuntos numéricos; equações e inequações de 1º e 2º grau; funções de 1º e 2º grau; geometria analítica; matrizes, determinantes e sistemas lineares; polinômios.
- **Informática Básica** (igual nos dois): Windows; Word, Excel e PowerPoint (Microsoft 365); redes, Internet e intranet; navegadores **Edge, Firefox e Chrome**; sítios de busca; redes sociais; organização de arquivos, pastas e programas; segurança (malware, antivírus, firewall, anti-spyware). Nada de LibreOffice, Linux ou outro navegador.
- Fora do edital (não fazer): conhecimentos gerais, LibreOffice, Linux, navegadores não listados. Em caso de dúvida se um assunto cabe no item, não faz e registra no diário.

## Frente 2 — Banco Central (Auditor e Técnico) · desde 19/11/2026
O João também vai fazer o concurso do Bacen. Situação em 19/11/2026: banca **FGV** contratada em 18/11; edital previsto até **30/12/2026**; prova em 2027; 100 vagas de **Auditor** (antigo Analista, nível superior) e 50 de **Técnico** (nível médio).
No app já existem os concursos `Banco Central — Auditor` e `Banco Central — Técnico` (pacotes `bcb-auditor-v1` e `bcb-tecnico-v1` em `conteudo.json`), montados como **previsão** a partir do edital de 2024 (Cebraspe) e do padrão FGV.

**Prioridade:** até 20/12/2026 Cristalina vem sempre primeiro; o Bacen usa o que sobrar da rodada (no máximo `regras.max_questoes_bacen_por_noite` questões, só depois de as matérias de Cristalina terem as suas 20). Depois de 20/12 o Bacen vira a frente principal.

**Regras próprias desta frente (as demais regras gerais continuam valendo):**
- **5 alternativas (A a E)**, uma correta, gabarito distribuído. Inédita é marcada `"Inédita · padrão FGV (previsão BCB 2026)"`.
- Pacote com id novo `bcb-<auditor|tecnico>-<assunto>-AAAAMMDD`, `"soAdmin": true`, sem `criarConcurso` e sem `plano`, mas **com** `"concurso": {"name": "Banco Central — Auditor"}` (ou `Banco Central — Técnico`) e `materias`/`topicos` com `ref`, copiados de `bcb-*-v1`. Sem `concurso.name` o app dá erro e o pacote nunca instala. Anexar sempre no **fim** do `conteudo.json`. No índice do `index.html`: `{"id", "conc": "Banco Central — Auditor" ou "Banco Central — Técnico", "soAdmin": true, "criar": false}`.
- Matérias e tópicos: usar **exatamente** os nomes que já estão nos pacotes `bcb-*-v1` (leia de lá antes de montar). Tópico novo só se estiver no conteúdo programático.
- Lei federal (LC 179/2021, Lei 4.595/1964, Lei 8.112/1990, Lei 9.784/1999, CF): `base` com artigo e trecho literal copiado do Planalto (planalto.gov.br), com o link. O revisor confere o trecho no Planalto; o `confere.py` só vale para as leis municipais.
- Norma do CMN/BCB: só com número e link da página oficial (bcb.gov.br). Nada de memória para prazos, percentuais e vigências.
- Enquanto o edital não sai, só entram assuntos que estavam no edital de 2024 ou que são do próprio Bacen (SFN, autonomia, política monetária, Pix). Quando sair, vale **só** o edital novo: salvar o texto em `equipe/fontes/bacen-edital-2026.txt` e seguir a tarefa BCB-EDITAL da fila.
- Perfil da banca desta frente fica em `equipe/banca-fgv.md` (fato com link separado de inferência).
