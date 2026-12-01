# Ordens da noite · 01/12/2026 (Esteira, ESTEIRA-1)

Distribuidor. Uma ordem por matéria, sete matérias, 24 questões cada (mínimo 20 aprovadas), gabarito 6/6/6/6. Contagem feita em `conteudo.json` (todos os pacotes do concurso "Câmara de Cristalina — Analista de RH", incluindo mTP e tópicos tp*) pelo script `conta.py` no scratchpad da sessão. Prova em 20/12: faltam 19 dias.

## Regra de escolha
- **(a) acerto < 50%:** não há relatório do mentor novo desde 17/11 (pior: RH › Gestão de pessoas, 58%). Informação do João (27/11): **Legislação Específica, 1ª passada, 49% no total** (sem detalhe por lei) → a matéria fura a fila; vai a lei com menos questões, a **Lei Orgânica (62)**.
- **(b) ordem da lista `topicos` de ESTEIRA-1** (saem os feitos: Pontuação 23, Concordância 27, Regressão 27, CF organização do Estado 28): Português → Crase (Interpretação adiada: exige texto-base próprio e gabarito não comprovável por regra objetiva); RLM → Regra de três.
- **(c) item do edital com menos questões no app** para as demais: Informática → Navegadores (3; Microsoft 365 tem 5, não 3 como diz o status); Direito → Licitações (3, empate com LAI e LGPD); RH → item 6 (9, empate com 4 e 5; desempate pela fonte oficial); TP → item 3 (30 = tp3 12 + tp4 18), tp4 por ter fonte oficial.
- **Contexto do João (27/11):** até 12/12 foco em Analista de RH; de 13 a 19/12 revisão de Conhecimentos do Cargo do Técnico Parlamentar (itens 1 a 4). O pacote de TP desta noite (item 3) fica pronto antes disso.
- **Edital:** Anexo I do Edital 1/2026 (Quadro II = Técnico Parlamentar; Quadro III = Analista de RH), conferido na Retificação I, que só trocou o Estatuto (Lei 475/1971 → Lei 1.207/94) nestas matérias.
- **BANCA-RH** é feita nesta rodada pelo Analista de banca de RH: `equipe/banca/rh-mapa-itens.md`.
- **Leis federais a salvar antes do Elaborador** (brief-lei-federal.md; hoje existem cf, lc101, l9784): `l14133` (Direito), `l8159` (TP) e, se usado literal, `d9991` (RH).

## Resumo

| # | Matéria | Item do edital (cargo) | topicoRef · tópico | no app | arquivo de banca | base | lei federal a salvar |
|---|---|---|---|---|---|---|---|
| 1 | Língua Portuguesa (`mmat_33`) | crase (ambos) | `ttop_376` · Crase | 3 | `equipe/banca/portugues-crase.md` (criar) | regra | — |
| 2 | Raciocínio Lógico Matemático (`mmat_34`) | Regra de três simples e compostas (ambos) | `ttop_382` · Regra de três simples e composta | 2 | `equipe/banca/rlm-regra-de-tres.md` (criar) | conta | — |
| 3 | Informática Básica (`mmat_35`) | Programas de navegação (Edge, Firefox, Chrome) (ambos) | `ttop_398` · Navegadores: Edge, Firefox, Chrome | 3 | `equipe/banca/informatica-navegadores.md` (criar) | regra | — |
| 4 | Direito Administrativo e Constitucional (`mmat_36`) | Licitações e Contratos (Lei 14.133/2021) (ambos) | `ttop_412` · Licitações e contratos (Lei 14.133/2021) | 3 | `equipe/banca/direito-licitacoes-14133.md` (criar) | lei | l14133 (15 arts.) |
| 5 | Legislação Específica (`mmat_37`) | Lei Orgânica nº 1/1990 (ambos) | `ttop_416` · Lei Orgânica do Município de Cristalina (nº 1/1990) | 62 | `equipe/banca/legislacao-lei-organica.md` (criar) | lei | — |
| 6 | Conhecimentos do Cargo · Analista de RH (`mmat_38`) | 6. Educação corporativa … Treinamento e capacitação (só Analista de RH) | `ttop_424` · 6 · Educação corporativa e equipes | 9 | `equipe/banca/rh-educacao-corporativa.md` (criar) | regra (e lei, se citar o decreto literal) | d9991 (até 10 arts., só se citar o texto) |
| 7 | Conhecimentos do Cargo · Técnico Parlamentar (`mTP`) | 3. Técnicas de arquivo, protocolo e controle de fluxo documental (só Técnico Parlamentar) | `tp4` · 3.2 · Arquivo, protocolo e fluxo documental | 18 | `equipe/banca/tp-arquivo-protocolo.md` (criar) | lei + regra | l8159 (15 arts.) |

## 1. Língua Portuguesa · `mmat_33`

- **Item do edital (ambos):** Quadro II: "crase" (em "Sintaxe: termos da oração; período composto; conceito e classificação das orações; concordância verbal e nominal; regência verbal e nominal; crase e pontuação.") · Quadro III: "estudo da crase"
- **Tópico:** `ttop_376` — "Crase" · **3 questões no app** · subtópico: nenhum
- **Arquivo de banca:** `equipe/banca/portugues-crase.md` (a criar)
- **Tipo de base:** regra
- **Fontes:**
  - equipe/banca/portugues-crase.md (CRIAR; Analista de banca: 8–15 questões reais Consulplan de crase com gabarito pós-recursos). Ponto de partida: os cadernos já mapeados em equipe/banca/portugues-concordancia.md e portugues-pontuacao.md (Cotia 2024, BH 2024 Técnico Legislativo II, Mariana 2025, Araraquara 2025, Nova Iguaçu 2025) trazem questões de crase e "iscas" de crase.
  - Manual de Redação da Presidência da República, 3ª ed. (2018): https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica/manual-de-redacao.pdf (o Analista indica a página/seção sobre crase ou acento grave, se houver)
  - Academia Brasileira de Letras, VOLP e página de dúvidas da ABL: https://www.academia.org.br/nossa-lingua (só páginas oficiais da ABL)
  - Gramática normativa já aceita na rodada de 26/11 (Bechara, Moderna Gramática Portuguesa; Cunha & Cintra, Nova Gramática do Português Contemporâneo), citada com capítulo/seção no campo regra. Nada de cursinho.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "medio". base {"tipo":"regra","fonte":...,"url":...,"regra":...}. Distribuir: a + a(s) (artigo + preposição) diante de feminino (~4); proibida diante de masculino, verbo, pronome pessoal/de tratamento, "a" singular + plural (~4); locuções adverbiais/prepositivas/conjuntivas femininas ("às pressas", "à medida que") (~3); horas e "de… a / da… à" (~3); casa/terra/distância (determinadas x não determinadas) (~3); topônimos ("vou a / volto da") (~2); facultativa (possessivo feminino, "até a") (~2); aquele/aquela/aquilo e "à que/à qual" (~3). Pelo menos 6 no formato lista de frases "INCORRETA"/"preenchimento de lacunas".
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Nenhum caso facultativo como único gabarito de questão "obrigatória" (só em questão que pergunta pelo facultativo); não repetir as 3 existentes (acento grave correto; uso facultativo; "irei ___ Cristalina e ___ Bahia").
- **Justificativa / observações:** Regra (b): na lista ESTEIRA-1, depois de Pontuação (23, concluída) vem "Compreensão e interpretação de textos" (ttop_365, 3), Concordância (27, feita em 26/11) e Crase (3). Interpretação ficou para depois por inviabilidade nesta noite: cada questão exige texto-base próprio (ou de domínio público) e o gabarito não é comprovável por regra objetiva no confere_esteira.py; precisa de um desenho próprio (texto + 4–6 questões por texto). Crase é comum aos dois cargos, tem regra objetiva e é muito cobrada como "isca" (ver portugues-concordancia.md). Próxima de Português: Regência verbal e nominal (ttop_375, 2 — a de menos questões da matéria), depois Interpretação.

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `ttop_366` | Denotação e conotação | 2 |
| `ttop_369` | Tipologia e gênero textual | 2 |
| `ttop_375` | Regência verbal e nominal | 2 |
| `ttop_365` | Compreensão e interpretação de textos | 3 |
| `ttop_367` | Figuras de linguagem | 3 |
| `ttop_370` | Significação das palavras | 3 |
| `ttop_371` | Emprego das classes de palavras | 3 |
| `ttop_372` | Sintaxe da oração e do período | 3 |
| `ttop_376` | Crase | 3 |
| `ttop_377` | Semântica e estilística | 3 |
| `ttop_368` | Coesão e coerência | 4 |
| `pt_morf` | Estrutura e formação das palavras (nível médio) | 5 |
| `pt_fon` | Fonologia, acentuação e ortografia (nível médio) | 6 |
| `ttop_373` | Pontuação | 23 |
| `ttop_374` | Concordância verbal e nominal | 27 |

</details>

## 2. Raciocínio Lógico Matemático · `mmat_34`

- **Item do edital (ambos):** "Regra de três simples e compostas."
- **Tópico:** `ttop_382` — "Regra de três simples e composta" · **2 questões no app** · subtópico: nenhum
- **Arquivo de banca:** `equipe/banca/rlm-regra-de-tres.md` (a criar)
- **Tipo de base:** conta
- **Fontes:**
  - equipe/banca/rlm-regra-de-tres.md (CRIAR): provas Consulplan 2021–2026 (Câmaras/Prefeituras, nível médio e superior) com regra de três simples e composta; preferir gabarito pós-recursos (arquivos.qconcursos.com/prova/arquivo_gabarito/...). Cadernos já abertos em rodadas anteriores (Mariana 2025, Cotia 2024, BH 2024, João Ramalho, Vermelho Novo) são o primeiro lugar a olhar (ver rlm-regressao-reversao.md).
  - Base de cada questão: {"tipo":"conta","expr":...} — a conta tem de dar o número da alternativa correta e de nenhuma errada.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "medio". Distribuir: simples direta (~5) e inversa (~5); composta com 3 grandezas (~8) e com 4 grandezas (~3); grandeza inversamente proporcional escondida (velocidade/tempo, operários/dias, torneiras/tempo) (~3). Contexto de serviço público (processos, servidores, impressão, protocolo). Respostas exatas (inteiras ou decimais finitas); distratores = erros típicos (tratar inversa como direta, inverter a razão errada).
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Toda base é conta recalculável; nenhum enunciado igual aos 2 existentes (3 servidores/90 processos/6 dias → 5 servidores/4 dias; 8 operários/15 dias + 4 operários).
- **Justificativa / observações:** Regra (b): depois de "Princípio da regressão ou reversão" (27, feito em 26/11), o próximo item de RLM na lista ESTEIRA-1 é "Regra de três simples e composta" (2 questões). Coincide com a regra (c): 2 é o mínimo da matéria (empatado com Trigonometria ttop_388, Funções ttop_391, Geometria analítica ttop_392 e Polinômios ttop_394). Próximo da lista: Razões especiais (ttop_383, 3).

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `ttop_382` | Regra de três simples e composta | 2 |
| `ttop_388` | Trigonometria | 2 |
| `ttop_391` | Funções de 1º e 2º grau | 2 |
| `ttop_392` | Geometria analítica | 2 |
| `ttop_394` | Polinômios | 2 |
| `ttop_380` | Lógica matemática qualitativa | 3 |
| `ttop_381` | Sequências lógicas (números, letras, figuras) | 3 |
| `ttop_383` | Razões especiais | 3 |
| `ttop_384` | Análise combinatória e probabilidade | 3 |
| `ttop_385` | Progressões aritmética e geométrica | 3 |
| `ttop_386` | Conjuntos: pertinência, inclusão, operações | 3 |
| `ttop_387` | Geometria plana e espacial | 3 |
| `ttop_389` | Conjuntos numéricos | 3 |
| `ttop_390` | Equações e inequações de 1º e 2º grau | 3 |
| `ttop_393` | Matrizes, determinantes e sistemas lineares | 3 |
| `ttop_379` | Lógica dedutiva, argumentativa e quantitativa | 4 |
| `ttop_378` | Princípio da regressão ou reversão | 27 |

</details>

## 3. Informática Básica · `mmat_35`

- **Item do edital (ambos):** "Programas de navegação (Microsoft Edge, Mozilla Firefox, Google Chrome)."
- **Tópico:** `ttop_398` — "Navegadores: Edge, Firefox, Chrome" · **3 questões no app** · subtópico: nenhum
- **Arquivo de banca:** `equipe/banca/informatica-navegadores.md` (a criar)
- **Tipo de base:** regra
- **Fontes:**
  - equipe/banca/informatica-navegadores.md (CRIAR): questões Consulplan 2021–2026 sobre Edge, Firefox e Chrome com gabarito; ver também os cadernos de informatica-windows.md (Divinópolis 2024, CISBAF 2025, Araraquara 2025).
  - Microsoft Edge — Suporte Microsoft (pt-BR): https://support.microsoft.com/pt-br/microsoft-edge (atalhos de teclado do Edge, InPrivate, favoritos, coleções, histórico, downloads, SmartScreen)
  - Mozilla Firefox — Suporte Mozilla (pt-BR): https://support.mozilla.org/pt-BR/products/firefox (atalhos de teclado, navegação privativa, favoritos, proteção aprimorada contra rastreamento)
  - Google Chrome — Ajuda do Google Chrome (pt-BR): https://support.google.com/chrome/?hl=pt-BR (atalhos do Chrome, modo anônimo, favoritos, histórico, Navegação segura)
  - O Analista registra no arquivo de banca a URL exata de cada página oficial usada (ex.: a página de atalhos de cada navegador) e confirma que abre.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "medio". base {"tipo":"regra","fonte":"Suporte Microsoft/Mozilla/Google","url":<página oficial>,"regra":...}. Distribuir entre os três navegadores (~8 cada): atalhos (nova aba, reabrir aba fechada, janela privativa/InPrivate/anônima, histórico, downloads, favoritos, localizar na página, recarregar ignorando cache), navegação privativa (o que salva e o que não salva), favoritos/barra de favoritos, histórico e limpeza de dados, gerenciador de downloads, página inicial/configurações, bloqueio de pop-ups e proteção (SmartScreen, Navegação segura, proteção contra rastreamento). Pegadinha típica: atalho correto atribuído ao navegador errado ou com modificador trocado (Ctrl+Shift+N x Ctrl+Shift+P).
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Só Edge, Firefox e Chrome (nada de Internet Explorer, Opera, Safari, Brave, Linux, macOS ou LibreOffice); cada atalho/comportamento comprovado em página oficial do fabricante (url no base.url) na versão atual para Windows; não repetir as 3 existentes (navegação anônima em geral; Ctrl+Shift+T no Chrome; janela privativa no Firefox).
- **Justificativa / observações:** Regra (c): Informática não está na lista ESTEIRA-1. Contagem: Windows 27 (feito em 26/11); Microsoft 365 (Word/Excel/PowerPoint, ttop_396) 5; Segurança 4; e cinco itens empatados com 3 (Redes ttop_397, Navegadores ttop_398, Busca ttop_399, Redes sociais ttop_400, Arquivos ttop_401). ATENÇÃO: o status de ESTEIRA-1 diz "Word/Excel com 3", mas a contagem em conteudo.json dá 5 para ttop_396; por isso Word/Excel não é o de menos questões hoje. Desempate entre os de 3: Navegadores é item literal do edital com os três programas nomeados e tem documentação oficial dos três fabricantes. Próximos: Microsoft 365 (ttop_396, 5 — Word e Excel, base nas páginas oficiais do Suporte Microsoft) e Arquivos, pastas e programas (ttop_401, 3).

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `ttop_397` | Redes, Internet e intranet | 3 |
| `ttop_398` | Navegadores: Edge, Firefox, Chrome | 3 |
| `ttop_399` | Sites de busca e pesquisa | 3 |
| `ttop_400` | Redes sociais | 3 |
| `ttop_401` | Arquivos, pastas e programas | 3 |
| `ttop_402` | Segurança: malware, antivírus, firewall, anti-spyware | 4 |
| `ttop_396` | Microsoft 365: Word, Excel e PowerPoint | 5 |
| `ttop_395` | Windows | 27 |

</details>

## 4. Direito Administrativo e Constitucional · `mmat_36`

- **Item do edital (ambos):** "Licitações e Contratos Administrativos (Lei nº 14.133/2021): princípios, definições, modalidades, limites, inexigibilidade, dispensa e contratos."
- **Tópico:** `ttop_412` — "Licitações e contratos (Lei 14.133/2021)" · **3 questões no app** · subtópico: nenhum
- **Arquivo de banca:** `equipe/banca/direito-licitacoes-14133.md` (a criar)
- **Tipo de base:** lei
- **Fontes:**
  - federal id "l14133" → equipe/fontes/federal/l14133.txt (CRIAR; ainda não existe) seguindo equipe/rodada-20261201/brief-lei-federal.md, copiado de https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm
  - Artigos a salvar (15): Art. 5º (princípios), Art. 11 (objetivos do processo licitatório), Art. 17 (fases), Art. 28 (modalidades), Art. 29 (concorrência e pregão para bens e serviços comuns), Art. 30 (concurso), Art. 31 (leilão), Art. 33 (critérios de julgamento), Art. 72 (processo de contratação direta), Art. 74 (inexigibilidade), Art. 75 (dispensa — inclui os limites dos incisos I e II), Art. 89 (regência dos contratos), Art. 95 (instrumento de contrato e substitutos), Art. 105 (duração dos contratos), Art. 125 (acréscimos e supressões: 25% / 50%).
  - Art. 6º (definições) NÃO entra nesta rodada: tem mais de 60 incisos e não cabe no limite de ~15 artigos com dupla leitura; fica para uma rodada própria.
  - equipe/banca/direito-licitacoes-14133.md (CRIAR): questões Consulplan de Licitações (Cotia 2024 tem caderno de Licitações citado em legislacao-regimento-interno.md; Araraquara 2025; Mariana 2025) com gabarito pós-recursos.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "medio". base {"tipo":"lei","lei":"l14133","artigo":"Art. 75","trecho":"literal (≤ ~120 caracteres) copiado de l14133.txt"}; "ausentes" quando o distrator troca modalidade, percentual ou prazo (ex.: "tomada de preços", "convite" — modalidades extintas que não aparecem no art. 28). Distribuir: princípios (art. 5º) ~3; modalidades e critérios (28–31, 33) ~7; inexigibilidade x dispensa (72, 74, 75) ~7; contratos (89, 95, 105, 125) ~5; objetivos/fases (11, 17) ~2.
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Trecho literal conferido no l14133.txt salvo do Planalto (redação vigente). Valores de dispensa (art. 75, I e II): a questão cobra só o valor do TEXTO da lei e diz "segundo o texto da Lei 14.133/2021"; a explanation avisa que os valores são atualizados anualmente por decreto (art. 182) e nenhuma questão cobra o valor atualizado. Não repetir as 3 existentes (pregão para bens/serviços comuns; inexigibilidade para artista consagrado; habilitação após julgamento). Nada de Lei 8.666/1993 como regra vigente.
- **Justificativa / observações:** Regra (c): Direito não tem mais itens na lista ESTEIRA-1 (CF organização do Estado feito em 26/11, 28). Mínimo da matéria = 3, empatados: Licitações ttop_412, LAI ttop_414, LGPD ttop_415. Licitações vem primeiro porque é a próxima indicada no status de ESTEIRA-1 e na ordem de 26/11, aparece também no item 1 do Técnico Parlamentar e o edital detalha os subitens (princípios, definições, modalidades, limites, inexigibilidade, dispensa, contratos). Sem sobreposição com o pacote de TP desta noite (arquivo/protocolo). Próximos: LAI (ttop_414) e LGPD (ttop_415).

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `ttop_412` | Licitações e contratos (Lei 14.133/2021) | 3 |
| `ttop_414` | Acesso à informação (Lei 12.527/2011) | 3 |
| `ttop_415` | LGPD (Lei 13.709/2018) | 3 |
| `ttop_403` | CF: princípios fundamentais | 4 |
| `ttop_404` | CF: direitos e garantias fundamentais | 4 |
| `ttop_408` | CF: organização dos Poderes | 4 |
| `ttop_409` | CF: ordem social | 4 |
| `ttop_410` | Organização administrativa: centralização, descentralização, autarquia, fundação, EP, SEM | 4 |
| `ttop_411` | Improbidade administrativa (Lei 8.429/1992) | 4 |
| `ttop_413` | Processo administrativo federal (Lei 9.784/1999) | 4 |
| `ttop_405` | CF: direitos sociais | 5 |
| `ttop_407` | CF: administração pública (arts. 37 a 41) | 5 |
| `ttop_406` | CF: organização do Estado | 28 |

</details>

## 5. Legislação Específica · `mmat_37`

- **Item do edital (ambos):** "Lei Orgânica do Município de Cristalina-GO - nº 1/1990"
- **Tópico:** `ttop_416` — "Lei Orgânica do Município de Cristalina (nº 1/1990)" · **62 questões no app** · subtópico: nenhum
- **Arquivo de banca:** `equipe/banca/legislacao-lei-organica.md` (a criar)
- **Tipo de base:** lei
- **Fontes:**
  - lei "lo" em equipe/fontes/leis.json (texto: equipe/fontes/lei-organica.txt); conferência obrigatória também em equipe/ferramentas/confere.py
  - Artigos prioritários NÃO cobertos (35), por bloco: Organização e competência do Município — Art. 1º, Art. 4º, Art. 5º, Art. 12, Art. 13, Art. 15, Art. 16, Art. 17; Prefeito e auxiliares — Art. 57, Art. 58, Art. 68, Art. 74, Art. 78; Administração pública, servidores e guarda — Art. 81, Art. 83-A, Art. 84; Estrutura e atos municipais — Art. 85, Art. 87, Art. 88, Art. 89, Art. 91; Bens municipais — Art. 93, Art. 95, Art. 97, Art. 98, Art. 99, Art. 100; Tributos, despesa e orçamento — Art. 114, Art. 123, Art. 134, Art. 136, Art. 137-A, Art. 138; Educação — Art. 165.
  - Reserva (não cobertos): Art. 2º, 3º, 6º a 11, 14, 79, 87-A, 94, 101, 102, 104, 109, 111, 115 a 117-D, 118 a 125-A, 126, 128, 133, 135, 136-A a 137-D (exceto 137-A), Disp. Transitórias arts. 2º a 6º.
  - Modelos de banca: equipe/banca.md e equipe/banca/legislacao-regimento-interno.md (Cotia 2024 ASP — gabarito pós-recursos; BH 2024 Técnico Legislativo II e Coordenador do Processo Legislativo; Mariana 2025; Araraquara 2025) — questões de Lei Orgânica de Câmaras/Municípios. O Analista grava equipe/banca/legislacao-lei-organica.md com as questões de Lei Orgânica achadas nesses cadernos.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "medio". base {"tipo":"lei","lei":"lo","artigo":"Art. 13","trecho":"literal"} (artigo escrito exatamente como em leis.json); "ausentes" nos distratores de número/quórum/prazo/órgão. Peso maior para os blocos que a banca cobra em Câmara: competência privativa x comum x suplementar (13, 15, 16), Prefeito (57, 58, 68), administração pública e servidores (81, 83-A), atos do Prefeito por decreto x portaria (89), bens municipais (93–100) e despesa com pessoal (137-A, 138). Pelo menos 6 casos práticos e 5 EXCETO/INCORRETA.
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Passa também em equipe/ferramentas/confere.py; nenhum artigo de banco_atual.artigos_ja_cobertos.lo nem de artigos_usados_tp6.lo (127, 131, 132); nenhum vetado (LO 25, 41, 42, 96, 113 III, 127 §2º III, 129). Art. 105 (concessão "precedida de concorrência pública") só com a pergunta "segundo a Lei Orgânica" — mesmo cuidado do LO 96 x Lei 14.133. Art. 81: ler o artigo inteiro e usar só incisos com redação vigente na leis.json. Atualizar estado.json (artigos_ja_cobertos.lo e contagem lei_organica).
- **Justificativa / observações:** Regra (a): o João informou em 27/11 que fez a 1ª passada de Legislação Específica com 49% de acerto no total (sem detalhe por lei) — abaixo de 50%, a matéria fura a fila. Não há relatório do mentor novo desde 17/11. Sem detalhe por lei, vai a lei com menos questões e menos coberta: Lei Orgânica 62 (ttop_416) < Estatuto 64 < Regimento 81; e a LO tem capítulos inteiros sem questão (organização e competência do Município, Prefeito, administração pública, atos e bens municipais, tributação e orçamento). Coincide com o status de ESTEIRA-1 (Lei Orgânica, 62). Recomendação ao Comandante: pedir ao João o acerto por lei (LO, RI, Estatuto) na próxima conversa.

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `ttop_416` | Lei Orgânica do Município de Cristalina (nº 1/1990) | 62 |
| `ttop_418` | Estatuto dos Servidores de Cristalina (Anexo I cita Lei 475/1971; item 1.4 cita Lei 1.207/1994) | 64 |
| `ttop_417` | Regimento Interno da Câmara Municipal de Cristalina | 81 |

</details>

## 6. Conhecimentos do Cargo · Analista de RH · `mmat_38`

- **Item do edital (só Analista de RH):** "6. Educação corporativa. Equipes, trabalho em equipe e motivação. Treinamento e capacitação." — partes "Educação corporativa" e "Treinamento e capacitação"
- **Tópico:** `ttop_424` — "6 · Educação corporativa e equipes" · **9 questões no app** · subtópico `ssub_top_424_4`
- **Arquivo de banca:** `equipe/banca/rh-educacao-corporativa.md` (a criar) + `equipe/banca/rh-mapa-itens.md` (BANCA-RH)
- **Tipo de base:** regra (e lei, se citar o decreto literal)
- **Fontes:**
  - BANCA-RH (prioridade 1, pedido do João 26/11): o Analista de banca de RH grava TAMBÉM equipe/banca/rh-mapa-itens.md — item por item do Quadro III (1 a 7), o que a Consulplan cobra, com link da prova e gabarito quando houver (Araraquara 2025 AGP, Cotia 2024 ASP e outras); fato com link separado de inferência. Depois grava equipe/banca/rh-educacao-corporativa.md (as questões do item 6 achadas no mapeamento + busca específica).
  - Decreto nº 9.991/2019 (Política Nacional de Desenvolvimento de Pessoas — PNDP; Plano de Desenvolvimento de Pessoas — PDP; ações de desenvolvimento; escolas de governo): https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/decreto/D9991.htm. Se alguma questão citar o texto literal, salvar como federal id "d9991" → equipe/fontes/federal/d9991.txt (brief-lei-federal.md): Art. 1º a Art. 5º (PNDP, objetivos, PDP e diagnóstico de competências) e Art. 13 a Art. 17 (Enap, escolas de governo, ações de desenvolvimento) — no máximo esses 10 artigos, redação vigente (o decreto foi alterado pelo Decreto 10.506/2020).
  - Enap — Escola Nacional de Administração Pública: https://www.enap.gov.br e Repositório Enap https://repositorio.enap.gov.br (publicações oficiais sobre educação corporativa, escolas de governo, levantamento de necessidades de capacitação e avaliação de treinamento); gov.br/servidor — guia oficial de elaboração do PDP (SGP/SIPEC). O Analista lista as URLs exatas que abriu.
  - Proibido: cursinho, blog, resumo de apostila. Se a regra só existir em doutrina (Chiavenato, Eboli, Kirkpatrick) e não houver página oficial que a confirme, a questão não entra.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "superior". base {"tipo":"regra","fonte":"Decreto 9.991/2019 / Enap / gov.br","url":...,"regra":...} ou {"tipo":"lei","lei":"d9991","artigo":"Art. 3º","trecho":"literal"} se o d9991.txt for salvo. subtopicoRef por questão: ssub_top_424_4 (Treinamento e capacitação: necessidades, planejamento, execução e avaliação de ações de desenvolvimento; PDP; licença/afastamento para capacitação só como previsto no decreto) e ssub_top_424_1 (Educação corporativa: escolas de governo, universidade corporativa, educação continuada, diferença em relação ao T&D tradicional). Casos práticos no RH da Câmara Municipal (servidor, chefia, unidade de gestão de pessoas), dizendo quando a regra é federal ("segundo o Decreto 9.991/2019, aplicável à administração federal").
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Toda regra comprovada em página oficial (gov.br, Enap, Planalto) aberta pelo Analista; nenhuma questão afirma que o Decreto 9.991 obriga o Município de Cristalina; nada de Lei 8.112 como regra do servidor de Cristalina (o regime é a Lei Municipal 1.207/94); não repetir as existentes do tópico (princípios de Eboli; educação corporativa x T&D tradicional; treinamento de integração; role playing/sensitividade).
- **Justificativa / observações:** Regra (a) não se aplica: pior tópico do último relatório do mentor (17/11) foi "1 · Gestão de pessoas nas organizações", 58% (≥ 50%). ESTEIRA-1 não lista RH; BANCA-RH pede começar pelos itens de gestão de pessoas. Regra (c): itens 4 (ttop_422), 5 (ttop_423) e 6 (ttop_424) empatados com 9 (LRF já tem 28). Desempate pela fonte oficial pública: o item 6 (educação corporativa, treinamento e capacitação) tem base oficial no Decreto 9.991/2019 e nas publicações da Enap; o item 4 (psicodinâmica do trabalho) depende de doutrina (Dejours) e o item 5 (organograma, desenho de cargos) tem pouca fonte oficial. Subtópicos de ttop_424 hoje: 424_1 Educação corporativa 2, 424_4 Treinamento e capacitação 2 (os dois menores, junto com 424_2). Foco do João até 12/12 é Analista de RH. Próximo de RH: item 5 ou 4, conforme o rh-mapa-itens.md.

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `ttop_422` | 4 · Saúde do trabalhador | 9 |
| `ttop_423` | 5 · Planejamento de pessoal e cargos | 9 |
| `ttop_424` | 6 · Educação corporativa e equipes | 9 |
| `ttop_421` | 3 · Desempenho, conhecimento e competências | 13 |
| `ttop_420` | 2 · Desenvolvimento organizacional e de pessoas | 18 |
| `ttop_425` | 7 · Lei de Responsabilidade Fiscal | 28 |
| `ttop_419` | 1 · Gestão de pessoas nas organizações | 29 |

</details>

## 7. Conhecimentos do Cargo · Técnico Parlamentar · `mTP`

- **Item do edital (só Técnico Parlamentar):** "3. Rotinas Administrativas e Apoio Parlamentar: … Técnicas de arquivo, protocolo e controle de fluxo documental. Métodos de acesso e organização de arquivos físicos e digitais. …"
- **Tópico:** `tp4` — "3.2 · Arquivo, protocolo e fluxo documental" · **18 questões no app** · subtópico `tp4_2`
- **Arquivo de banca:** `equipe/banca/tp-arquivo-protocolo.md` (a criar)
- **Tipo de base:** lei + regra
- **Fontes:**
  - federal id "l8159" → equipe/fontes/federal/l8159.txt (CRIAR; ainda não existe) seguindo equipe/rodada-20261201/brief-lei-federal.md, copiado de https://www.planalto.gov.br/ccivil_03/leis/l8159.htm — Lei 8.159/1991 (política nacional de arquivos). Artigos a salvar (15): Art. 1º, Art. 2º, Art. 3º, Art. 4º, Art. 5º, Art. 6º, Art. 7º, Art. 8º, Art. 9º, Art. 10, Art. 11, Art. 12, Art. 17, Art. 21, Art. 25 — só a redação vigente (conferir o que a Lei 12.527/2011 alterou ou revogou; artigo revogado não se grava).
  - Conselho Nacional de Arquivos (Conarq) / Arquivo Nacional — Dicionário Brasileiro de Terminologia Arquivística (Arquivo Nacional, 2005), publicação oficial em gov.br/conarq ou gov.br/arquivonacional: definições de protocolo, arquivo corrente/intermediário/permanente, gestão de documentos, métodos de arquivamento, temporalidade, eliminação. O Analista confirma a URL oficial e a página.
  - Portaria Interministerial MJ/MP nº 1.677/2015 (procedimentos gerais de protocolo na administração pública federal: recebimento, registro, classificação, autuação, tramitação, expedição) — só a versão oficial (DOU/in.gov.br ou gov.br); o Analista confirma a vigência. Conarq: Resoluções sobre gestão e digitalização de documentos (ex.: digitalização e eliminação de originais) e e-ARQ Brasil — só o que estiver em gov.br/conarq.
  - equipe/banca/tp-arquivo-protocolo.md (CRIAR): questões Consulplan de arquivologia/protocolo (as de tp4 em cristalina-tecnico-parlamentar-v1 citam Prefeitura de João Ramalho — o Analista localiza o caderno e o gabarito), Câmaras 2024–2025.
- **Formato:** 4 alternativas (A a D), uma única correta; 24 questões (mínimo 20 aprovadas; as extras cobrem vetos); gabarito 6/6/6/6 (nenhuma letra > 7, sem ciclo); mistura de formatos como na banca (diretas, "INCORRETA/EXCETO" ~1/5, assertivas I–IV ~1/4, casos práticos); banca "Inédita · gêmea de prova Consulplan", ano "2026", nivel; modelo {orgao,cargo,ano,url} de prova Consulplan registrada no arquivo de banca; explanation com a regra, por que cada distrator erra e no fim "Modelo: <órgão> · <cargo> · <ano> — <link>"; ids "<slug>01-01" … "<slug>01-24"; pacote cristalina-<materia>-20261201, sem plano, materiaRef/topicoRef existentes, modelo/base/ausentes fora do pacote. nivel "medio". base lei {"tipo":"lei","lei":"l8159","artigo":"Art. 8º","trecho":"literal"} para teoria das três idades, gestão de documentos, eliminação e arquivos públicos; base regra {"tipo":"regra","fonte":"Conarq/Arquivo Nacional/Portaria 1.677","url":...,"regra":...} para protocolo, métodos de arquivamento e documentos digitais. subtopicoRef por questão: tp4_2 (três idades, métodos de arquivamento, Lei 8.159) ~10; tp4_1 (protocolo: recebimento, registro, tramitação, expedição) ~9; tp4_3 (conservação e documentos digitais, digitalização) ~5. Casos práticos na Câmara (protocolo geral, gabinete de vereador, arquivo da Secretaria Legislativa).
- **Critério de aceite:** Mínimo 20 questões aprovadas (de 24); 0 reprovadas em equipe/ferramentas/confere_esteira.py; revisor às cegas confirma 100% dos gabaritos (questão com duas defensáveis sai); toda questão cabe no item_edital literal; topicoRef/subtopicoRef exatamente os indicados; nenhuma repete questão já existente no tópico; modelo com link de prova Consulplan real (prova sem gabarito oficial conferido serve só de formato e a explanation não cita "gabarito oficial"); gabarito 6/6/6/6; JSON válido, checa_scripts.py OK, aplicarPacote 2x sem duplicar e 0 tópicos novos. Trecho de lei conferido no l8159.txt salvo do Planalto; método de arquivamento só com definição em fonte oficial (Dicionário do Arquivo Nacional/Conarq), senão sai; nenhuma questão afirma que a Portaria 1.677/2015 obriga a Câmara de Cristalina (é norma federal, usar como referência de procedimento: "segundo a Portaria…"); não repetir as 18 existentes (ex.: arquivos permanentes na Lei 8.159; ordem alfabética de nomes com "Neto"/"de"/"São"; método que exige índice auxiliar; eliminação após digitalização; definição de protocolo do Dicionário p. 140).
- **Justificativa / observações:** Regra (a) não se aplica (sem dado < 50% de TP). Contexto do João (27/11): de 13 a 19/12 ele revisa Conhecimentos do Cargo de Técnico Parlamentar, sobretudo os itens só do Técnico 1 a 4; o pacote precisa estar no app antes de 13/12. Regra (c) por item do Quadro II: item 1 = 45 (tp1); item 2 = 122 (tp2); item 3 = 30 (tp3 12 + tp4 18); item 4 = 34 (tp5). O item 3 é o de menos questões. Dentro dele, tp3 (12; gabinete, agenda, atendimento) tem só doutrina, sem fonte oficial que prove gabarito; tp4 (18; arquivo, protocolo e fluxo documental) tem lei federal (Lei 8.159/1991) e normas oficiais do Conarq/Arquivo Nacional, e a Consulplan cobra arquivologia nas provas de nível médio (as questões de tp4 do pacote v1 vêm de Prefeitura de João Ramalho). Próximo de TP: item 4, Redação Oficial (tp5, 34), com o Manual de Redação da Presidência da República (https://www4.planalto.gov.br/centrodeestudos/assuntos/manual-de-redacao-da-presidencia-da-republica/manual-de-redacao.pdf), sobretudo tp5_3 Expedientes parlamentares (5).

<details><summary>Contagem por tópico da matéria</summary>

| topicoRef | tópico (nome exato) | questões |
|---|---|---|
| `tp3` | 3.1 · Rotinas administrativas e apoio parlamentar | 12 |
| `tp4` | 3.2 · Arquivo, protocolo e fluxo documental | 18 |
| `tp5` | 4 · Redação oficial e expedientes parlamentares | 34 |
| `tp1` | 1 · Direito Administrativo (Técnico) | 45 |
| `tp6` | 5 · Processo legislativo municipal (LOM e RI: ver Legislação Específica) | 55 |
| `tp2` | 2 · Administração Pública | 122 |

</details>
