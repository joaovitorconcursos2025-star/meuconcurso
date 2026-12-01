# Como a Consulplan cobra LEI ORGÂNICA MUNICIPAL (levantamento de 01/12/2026)

Item do edital: Legislação Específica › "Lei Orgânica do Município de Cristalina-GO - nº 1/1990" (ttop_416, comum aos dois cargos). Lei de referência no app: `lo` (`equipe/fontes/lei-organica.txt`; texto por artigo em `fontes/leis.json["lo"]`).

**Resumo.** Não existe prova da Consulplan sobre a LO de Cristalina. Por isso o levantamento usa questões de Lei Orgânica de **outros municípios** aplicadas pela banca em 2024–2025. Achei **26 questões reais com gabarito**:
- **12 com gabarito DEFINITIVO em domínio oficial** (Câmara de Cotia/SP 2024, cotia.sp.leg.br): ASP Q21–25, Agente Contábil/Licitações Q21, 22, 23, 29, Procurador Q13, 14, 29.
- **5 com gabarito DEFINITIVO em cópia de terceiro** (Câmara de Itumbiara/GO 2025, PDF "Gabarito Definitivo" hospedado no Estratégia CJ): Analista de Controle Interno Q24; Procurador Q06, 07, 08, 09.
- **9 com gabarito só PRELIMINAR** (Câmara de BH/MG 2024): Técnico Legislativo II Q36, 38, 44, 46; Coordenador do Processo Legislativo Q24, 29, 34, 36, 37.

**Atenção:** toda letra abaixo vale para a lei **daquele** município. Para Cristalina, aproveite o formato e a pegadinha; a resposta tem de sair do texto da LO de Cristalina (`leis.json["lo"]`).

**Método:** 9 WebSearch e 12 WebFetch (cerca de 21 aberturas). Só abri links vindos de busca ou de páginas abertas; nada bloqueado foi contornado. Enunciados **parafraseados**. Reaproveitei o que já estava em `equipe/banca.md` e `equipe/banca/legislacao-regimento-interno.md`. Novidades desta rodada: (1) o gabarito pós-recursos de Cotia traz **todos os cargos**, e transcrevi as questões de LO do Agente Contábil/Licitações e do Procurador; (2) **Itumbiara/GO 2025** (Câmara goiana, 4 alternativas A–D, como Cristalina) tem 6 questões de LO com gabarito definitivo; (3) mapeei por alternativa as questões de LO de BH.

---

## 1. Questões reais com gabarito (FATO)

### 1A. Câmara Municipal de Cotia/SP · Assistente de Serviço de Pessoal · 2024 (A–E) — DEFINITIVO
- **Caderno:** [PDF](https://arquivos.qconcursos.com/prova/arquivo_prova/123201/instituto-consulplan-2024-camara-de-cotia-sp-assistente-de-servico-de-pessoal-prova.pdf). Nesta rodada a capa foi lida: **"TIPO 1 – BRANCA"**. Isso confirma a inferência de 19/11.
- **Gabarito:** [Pós-recursos oficial (cotia.sp.leg.br)](https://www.cotia.sp.leg.br/concurso-publico/concurso-1-2024/CONCURSO%201-2024%20-%20GABARITOS%20POS-RECURSOS.pdf/@@download/file/CONCURSO%201-2024%20-%20GABARITOS%20P%C3%93S-RECURSOS.pdf), bloco ASP Tipo 1. A Q24 teve recurso indeferido ([decisão](https://www.cotia.sp.leg.br/concurso-publico/concurso-1-2024/CONCURSO%201-2024%20-%20DECISAO%20DOS%20RECURSOS%20-%20GABARITOS%20PRELIMINARES.pdf/@@download/file/CONCURSO%201-2024%20-%20DECIS%C3%83O%20DOS%20RECURSOS%20-%20GABARITOS%20PRELIMINARES.pdf)).

| # | Q | Gab. | Regra cobrada | Formato | Pegadinha |
|---|---|---|---|---|---|
| 1 | 21 | E | Processo legislativo na LO: a iniciativa sobre aumento de remuneração dos servidores é privativa do Prefeito | "afirmativa correta" | Os distratores dão ao **Presidente da Câmara** a iniciativa de emenda à LO, trocam o prazo de sanção (30 dias **úteis**), dispensam a justificativa do veto por interesse público e trocam o prazo de urgência (15 dias) |
| 2 | 22 | C (I e IV) | **Competência privativa** do Município: serviço funerário e cemitérios (I); remoção e destinação de lixo (IV) | assertivas I–IV, "apenas" | II (habitação e saneamento) e III (impedir a destruição de obras de arte) são **competência comum** com União e Estado (CF art. 23), postas como se fossem privativas |
| 3 | 23 | C | Tributo municipal: ITBI (*inter vivos*) | "qual é de competência do Município" | IPI e ITR (União), ITCMD e ICMS (Estado). O ITCMD *causa mortis* aparece ao lado do ITBI *inter vivos* |
| 4 | 24 | D | Iniciativa popular de **emenda à LO** exige 2% do eleitorado. Caso de associação com 1% | caso: "a proposta deverá ser aceita/rejeitada porque…" | Percentuais vizinhos (1%, 5%), "não há iniciativa popular", "não há quórum mínimo". O recurso foi **indeferido** |
| 5 | 25 | A | Compete privativamente à Câmara autorizar referendo | "afirmativa correta" | Inviolabilidade "em todo o território nacional" (o certo é na circunscrição); "maioria **relativa**" para a Ordem do Dia; sessão extraordinária no recesso "**exclusivamente** pelo Presidente"; vereador obrigado a testemunhar por maioria absoluta |

### 1B. Cotia/SP · Agente Contábil (mesmo caderno do Agente de Licitações e do Analista de Redes) · 2024 (A–E) — DEFINITIVO
- **Caderno:** [Agente Contábil, Tipo 1 Branca (capa lida)](https://arquivos.qconcursos.com/prova/arquivo_prova/123195/instituto-consulplan-2024-camara-de-cotia-sp-agente-contabil-prova.pdf). Também: [Agente de Licitações](https://arquivos.qconcursos.com/prova/arquivo_prova/123197/instituto-consulplan-2024-camara-de-cotia-sp-agente-de-licitacoes-compras-e-contratos-prova.pdf).
- **Gabarito:** o mesmo pós-recursos oficial acima. No bloco Tipo 1, as letras das Q11–30 são **idênticas** para Agente Contábil, Agente de Licitações e Analista de Redes: 21 E · 22 A · 23 E · 24 B · 25 B · 26 C · 27 C · 28 B · 29 B · 30 D. Isso resolve as candidatas "Cotia Lic. 21 e 22", que no arquivo do RI estavam sem gabarito.

| # | Q | Gab. | Regra cobrada | Formato | Pegadinha |
|---|---|---|---|---|---|
| 6 | 21 | E (II e III) | Inviolabilidade na **circunscrição** do Município (II). A Câmara dispõe sobre sua organização **sem sanção** do Prefeito (III) | I–III | O item I traz o número de vereadores e o requisito de idade ("maiores de 18 anos") com detalhe trocado |
| 7 | 22 | A (nenhum perde) | **Perda de mandato**, caso com 3 vereadores: faltar a **1/4** das sessões (a regra é 1/3); contrato com **cláusulas uniformes** (exceção); vereadora investida como **Secretária Municipal** (permitido) | caso "quem perde o mandato" | Três situações que **parecem** causa de perda, mas cada uma esbarra numa exceção ou num número abaixo do limite |
| 8 | 23 | E | Participação popular: o projeto de iniciativa popular exige identificação dos assinantes (título de eleitor e residência) | "afirmativa correta" | Pedido de informação "só por entidade"; plebiscito proposto por "1/3 dos vereadores"; audiência pública pedida por "qualquer pessoa, mesmo sem direitos políticos"; "não há iniciativa popular de emenda à LO" |
| 9 | 29 | B | O **veto parcial** tem de abranger texto integral de artigo, parágrafo, inciso ou alínea. Vetar uma **palavra** é vício | caso com etapas I–V: "qual item tem vício" | Etapas corretas misturadas com números verdadeiros: rejeição por maioria absoluta, 48 h para promulgar, Presidente e depois Vice-Presidente |

### 1C. Cotia/SP · Procurador Legislativo · 2024 (A–E) — DEFINITIVO
- **Caderno:** [PDF, Tipo 1 Branca](https://arquivos.qconcursos.com/prova/arquivo_prova/123193/instituto-consulplan-2024-camara-de-cotia-sp-procurador-legislativo-prova.pdf). **Gabarito:** o mesmo pós-recursos oficial, bloco Procurador Tipo 1: 11 A · 12 A · 13 A · 14 C · 15 C · 16 E · 17 C · 18 D · 19 D · 20 A · 21 D · 22 A · 23 C · 24 D · 25 C · 26 E · 27 E · 28 E · 29 A · 30 B.

| # | Q | Gab. | Regra cobrada | Formato | Pegadinha |
|---|---|---|---|---|---|
| 10 | 13 | A | **EXCETO**, atribuições **privativas** do Município. O intruso é "política de educação para a segurança do trânsito", que é competência **comum** | EXCETO | As outras são privativas e soam parecidas: plano diretor, guarda municipal, depósito de animais e mercadorias apreendidos, limpeza e lixo |
| 11 | 14 | C | **EXCETO**, competências das comissões. O intruso é "expedir decreto regulamentar", que é ato do Executivo | EXCETO | Ato de **outro Poder** inserido entre atribuições verdadeiras (depoimento, audiência, convocar Secretário, parecer sobre planos) |
| 12 | 29 | A (I–IV) | Bens públicos: autorização de uso extinta por cassação (descumprimento) ou caducidade (lei nova); multa como poder de polícia; parecer como ato enunciativo | I–IV | Troca de nomes das formas de extinção (cassação × caducidade × revogação). É doutrina, mas é a única questão real sobre **uso de bem público** |

Também nesse caderno, sem LO: Q20 A (Município na CF, serviço funerário); Q22 A (guarda municipal: porte de arma, pela jurisprudência). Servem de apoio para os moldes de competência e guarda.

### 1D. Câmara Municipal de Itumbiara/GO · 2025 (A–D, Goiás) — DEFINITIVO, cópia de terceiro
- **Cadernos:** [Analista de Controle Interno, Tipo 1 Branca](https://arquivos.qconcursos.com/prova/arquivo_prova/144657/instituto-consulplan-2025-camara-de-itumbiara-go-analista-de-controle-interno-prova.pdf), com 40 questões A–D, das quais as Q21–25 são de Legislação Municipal. [Procurador do Legislativo, Tipo 1 Branca](https://arquivos.qconcursos.com/prova/arquivo_prova/144656/instituto-consulplan-2025-camara-de-itumbiara-go-procurador-do-legislativo-prova.pdf), com as Q06–15 de Legislação Municipal.
- **Gabarito:** ["Gabarito Definitivo" (PDF hospedado no Estratégia CJ)](https://cj.estrategia.com/portal/wp-content/uploads/2026/01/12172344/34_156968gabaritoposrecursoprocurador.pdf). O link veio da [página do Estratégia CJ](https://cj.estrategia.com/portal/concurso-procurador-camara-de-itumbiara-go/). **Ressalva:** é cópia de terceiro, e o texto extraído não nomeia a Consulplan. Os cadernos são da Consulplan e os números de questões e anulações batem. Traz ACI T1/T2, Analista, Contador, Procurador e Técnico do Legislativo T1/T2. ACI T1: 21 C · 22 C · 23 B · **24 B** · **25 #** (anulada). Procurador T1: 01 D · 02 A · 03 D · 04 C · 05 C · **06 D · 07 C · 08 D · 09 B** · 10 C · 11 D · 12 C · 13 A · 14 C · 15 A.
- **Não achei o caderno do Técnico do Legislativo** (nível médio). As letras dele estão no gabarito (T1: 21 D, 22 A, 23 D, 24 B, 25 B), mas sem caderno não se sabe o assunto.

| # | Q | Gab. | Regra cobrada | Formato | Pegadinha |
|---|---|---|---|---|---|
| 13 | ACI 24 | B (I e II) | Matérias de **lei complementar** na LO: Plano Diretor e Código de Posturas, sim; Plano Municipal de Educação, não | I–III | Uma matéria "parecida" (plano setorial) posta como se exigisse LC |
| 14 | Proc 06 | D | O **único ato** do Prefeito que **dispensa autorização** da Câmara: decreto de desapropriação por utilidade pública | caso ("o Prefeito supôs ser competência privativa sua") | Fixar preço público, convênio com o Estado e concessão de bem de uso comum aparecem como atos próprios do Prefeito, mas exigem lei ou autorização |
| 15 | Proc 07 | C (F, V, F, V) | Vereador: vedações desde a diplomação × desde a posse; perda por residência fora do Município; perda por decoro (quórum e forma de votação); licença para interesse particular de até 120 dias por sessão | V/F (4 itens) | Momento trocado (diplomação × posse); quórum ou forma de votação trocados |
| 16 | Proc 08 | D | Vereador licenciado para ser Secretário que se recusa a comparecer à Câmara: procedimento incompatível com o decoro, que leva à cassação | caso | "Separação de poderes impede sanção"; "pode acumular sem licença"; "crime de responsabilidade, sem afetar o mandato" |
| 17 | Proc 09 | B (III e IV) | Destituição de membro da Mesa por **2/3**; licenças dos vereadores pelas regras dos deputados | I–V, "correto apenas" | I: imunidade "não limitada ao território"; II: plano de desenvolvimento "privativo da Câmara, **sem sanção**"; V: urgência "em 60 dias" para LC |

**Anulada (não usar como modelo de letra):** ACI Q25 (lacunas sobre o adicional por tempo de serviço na LO de Itumbiara: triênio/quinquênio, sexta/quinta parte, 20/25 anos). Serve **só de formato** (lacuna tripla com números).

### 1E. Câmara Municipal de Belo Horizonte/MG · 2024 (A–D) — só PRELIMINAR
- **TL II (nível médio):** [caderno Tipo 2 Verde (cmbh.mg.gov.br)](https://www.cmbh.mg.gov.br/sites/default/files/pagina-basica/2024/04/tecnico_legislativo_ii_-_tipo_2_-_verde.pdf). **Coordenador:** [caderno Tipo 1 Branca (capa lida nesta rodada)](https://arquivos.qconcursos.com/prova/arquivo_prova/108321/instituto-consulplan-2024-camara-de-belo-horizonte-mg-coordenador-do-processo-legislativo-prova.pdf).
- **Gabarito:** [preliminar (cópia do Ache Concursos)](https://www.acheconcursos.com.br/imagens/post/70838/gabaritos-camara-bh-2024.pdf), relido hoje. TL II Tipo 2 Verde: 36 B · 38 B · 44 C · 46 D. Coordenador Tipo 1: 24 D · 29 B · 34 B · 36 C · 37 B (e 38 A · 45 A · 56 B).

| # | Prova · Q | Gab. (prelim.) | Regra cobrada | Formato | Pegadinha |
|---|---|---|---|---|---|
| 18 | TL II · 36 | B | Quórum de **2/3** para lei de parcelamento, ocupação e uso do solo (LO de BH) | caso com vereador, "qual quórum" | Maioria dos membros, 2/5, "maioria simples mais um" |
| 19 | TL II · 38 | B (I, II, III) | **Competência privativa da Câmara** (sem sanção): eleger a Mesa; dispor sobre os cargos dos **seus** serviços; indicar representantes metropolitanos | I–V | IV (cargos da **administração direta**) e V (empregos das estatais) são matéria de **lei com sanção do Prefeito**, não privativa da Câmara. É o mesmo tema "dos seus serviços" × "da Prefeitura" |
| 20 | TL II · 44 | C | Número de vereadores da Câmara (41) | número | Números vizinhos (39, 40, 42) |
| 21 | TL II · 46 | D (I, II, III) | Espécies do processo legislativo municipal: emenda à LO, lei, resolução | I–IV | Item intruso: "atos *interna corporis*" |
| 22 | Coord · 24 | D | Projeto do Prefeito que cria cargo na administração direta: cabe **processo sumário** (urgência) a pedido do Prefeito | caso, "correta" | "Iniciativa **concorrente**" (é privativa); "só por emenda à LO"; quórum de 2/3 |
| 23 | Coord · 29 | B | Rejeição do veto pela **maioria dos membros** | caso (código sanitário vetado) | Prazo de 48 h para publicar o veto; veto "sempre por inconstitucionalidade"; 30 dias contados "da publicação" |
| 24 | Coord · 34 | B | Fiscalização: a Câmara susta ato normativo do Executivo que exorbita o poder regulamentar | "correta" | Parecer do TC "vinculante"; CPI "votada em Plenário"; funções típicas trocadas com as atípicas |
| 25 | Coord · 36 | C (V, F, F) | Iniciativa popular (5% em BH) **com restrições de matéria**; iniciativa privativa da Mesa | V/F com STF | "Sem restrição de matérias"; quadro de empregos das estatais atribuído à Mesa |
| 26 | Coord · 37 | B (só a 1ª) | Emenda à LO: proposta por 5% do eleitorado (correta). Os erros: turno **único** (são dois), **sanção** do Executivo (a emenda é promulgada pela Mesa) e o quórum indicado | etapas, "quais estão de acordo" | Etapas plausíveis com uma palavra trocada. **INFERÊNCIA:** o quórum "3/5" foi tratado como errado no preliminar de BH; não conferi a LO de BH |

---

## 2. Sem gabarito confirmado: NÃO USAR COMO MODELO DE LETRA

| Prova (link) | Q | Assunto | Por que não entrou |
|---|---|---|---|
| [Itumbiara/GO 2025 · ACI](https://arquivos.qconcursos.com/prova/arquivo_prova/144657/instituto-consulplan-2025-camara-de-itumbiara-go-analista-de-controle-interno-prova.pdf) | 25 | Adicional por tempo de serviço na LO (lacunas: triênio × quinquênio, fração, anos) | **Anulada** no definitivo |
| [Itumbiara/GO 2025 · Procurador](https://arquivos.qconcursos.com/prova/arquivo_prova/144656/instituto-consulplan-2025-camara-de-itumbiara-go-procurador-do-legislativo-prova.pdf) | 35, 39, 40 | Receita não tributária (EXCETO); operação de crédito para folha; medidas contra excesso de pessoal (extinção de cargos, redução de valores, redução de jornada), tema gêmeo da LO 137-A | Fora da faixa do gabarito transcrito (só abri as Q01–30) |
| [Araraquara/SP 2025 · Analista em Gestão de Pessoas](https://mapastatic.s3.amazonaws.com/67dd5c3de0fe763ab610093b/instituto-consulplan-2025-camara-de-araraquara-sp-analista-em-gestao-de-pessoas-prova.pdf) | Leg. Municipal | LO: contas à disposição por 60 dias; parecer do TCE afastado por maioria absoluta (banca.md, 17/11) | Sem gabarito em domínio aberto (banca.md, 19/11) |
| [Caratinga/MG 2024 · Controlador Interno](https://arquivos.qconcursos.com/prova/arquivo_prova/107842/instituto-consulplan-2024-camara-municipal-de-caratinga-mg-controlador-interno-prova.pdf) | Leg. Municipal (5) | Mesa (mandato, recondução, destituição por 2/3) | Nenhum gabarito de Caratinga achado (arquivo do RI) |

---

## 3. Frequência e conclusões

**FATOS** (nas 26 questões com gabarito):
- **Competência** (privativa × comum; privativa da Câmara × lei com sanção; ato do Prefeito que dispensa autorização) aparece em **6**: Cotia ASP 22 e 25, Cotia Proc 13, BH TL II 38, Itumbiara Proc 06, Itumbiara ACI 24. É o tema mais cobrado, e é exatamente o bloco sem questão em Cristalina (arts. 13, 15, 16, 89, 98, 100).
- **Processo legislativo** (iniciativa, veto, emenda à LO, espécies normativas): **8** (Cotia ASP 21 e 24, Cotia Contábil 29, BH TL II 36 e 46, BH Coord 24, 29 e 37). Em Cristalina esse bloco já está coberto (arts. 43–54), fora desta ordem.
- **Vereador** (inviolabilidade, perda de mandato, vedações, licença): **6** (Cotia ASP 25, Cotia Contábil 21 e 22, Itumbiara Proc 07, 08 e 09). Também já coberto em Cristalina.
- **Participação popular e fiscalização:** 3 (Cotia Contábil 23, BH Coord 34 e 36).
- **Tributos municipais:** 1 (Cotia ASP 23). **Bens públicos:** 1 (Cotia Proc 29). **Número de vereadores:** 1 (BH TL II 44).
- **Formatos:** "correta" 9 · I–III/I–IV/I–V 8 · caso com personagens ou cenário 7 (Cotia ASP 24, Contábil 22 e 29, Itumbiara Proc 06 e 08, BH TL II 36, BH Coord 24 e 29) · EXCETO 2 (Cotia Proc 13 e 14) · V/F 2 (Itumbiara Proc 07, BH Coord 36) · etapas 1 (BH Coord 37).
- **Câmaras de GO usam 4 alternativas (A–D):** Itumbiara 2025, como Cristalina.
- **Não achei** questão real da Consulplan sobre servidores na LO (concurso, acumulação), administração indireta, publicação de balancetes, orçamento ou despesa com pessoal **na LO**. Esses temas só têm candidatas (Itumbiara Proc 40) ou modelos de formato.

**INFERÊNCIAS:**
- A pegadinha nº 1 da banca na LO é **mover uma competência de gaveta**: comum → privativa (Cotia ASP 22, Cotia Proc 13), lei com sanção → privativa da Câmara (BH TL II 38, Itumbiara Proc 09-II), ato que depende de autorização → ato livre do Prefeito (Itumbiara Proc 06).
- A pegadinha nº 2 é o **número vizinho**: 1% × 2% × 5% (Cotia ASP 24), 1/4 × 1/3 (Cotia Contábil 22), 2/3 × maioria × 2/5 (BH TL II 36), 30 dias × 30 dias úteis (Cotia ASP 21).
- A pegadinha nº 3 é a **exceção apagada ou absolutizada**: cláusulas uniformes (Cotia Contábil 22), circunscrição × "todo o território" (Cotia ASP 25, Contábil 21, Itumbiara Proc 09-I), "exclusivamente", "em qualquer hipótese".
- Em casos práticos, a Consulplan põe **três personagens** e pergunta quem sofre a consequência. A resposta "nenhum" é aceitável (Cotia Contábil 22 = A).

## 4. Como a Consulplan cobra este item (quadro)

| Bloco | Como aparece | Pegadinha típica | Prova-modelo (com gabarito) |
|---|---|---|---|
| Competências do Município | I–IV ou EXCETO, separando privativa e comum | Item de competência comum (CF 23) no meio das privativas | Cotia ASP 22; Cotia Proc 13 |
| Câmara × Prefeito | I–V "privativa da Câmara"; caso "qual ato dispensa autorização" | Matéria de lei com sanção posta como privativa; ato do Prefeito que exige lei | BH TL II 38 (prelim.); Itumbiara Proc 06 |
| Espécies e matérias de LC | I–III "exige lei complementar" | Plano setorial no meio de Plano Diretor e Código de Posturas | Itumbiara ACI 24 |
| Processo legislativo | "correta" com prazos; caso com etapas | Prazo ou quórum trocado; veto de palavra | Cotia ASP 21, 24; Cotia Contábil 29; BH Coord 24, 29 |
| Vereador | Caso com 3 vereadores; V/F | 1/4 × 1/3; exceção apagada; diplomação × posse | Cotia Contábil 22; Itumbiara Proc 07 |
| Tributos | "qual é municipal" | Imposto de outro ente com nome parecido (ITCMD × ITBI) | Cotia ASP 23 |
| Bens públicos | I–IV sobre uso de bem | Cassação × caducidade; instrumento trocado | Cotia Proc 29 |
| Participação popular | "correta" | Percentual, legitimado ou restrição de matéria trocados | Cotia Contábil 23; BH Coord 36 |

---

## 5. Moldes para o Elaborador × artigos da LO de Cristalina AINDA SEM questão

Os artigos-alvo são os 35 prioritários da ordem (`ordens.json`, slug "legislacao"). O texto de cada um foi lido em `fontes/leis.json["lo"]`. "Modelo" = questão real com gabarito (# da seção 1). "Formato" = só inspiração. Todos em 4 alternativas (A–D).

| # | Formato | Regra (LO de Cristalina) e pegadinha | Modelo | Artigo-alvo |
|---|---|---|---|---|
| 1 | I–IV "são competências **privativas**" | Privativas: lixo domiciliar e hospitalar (13, VI), publicidade (13, VII). Comuns: moradias e saneamento (15, IX), impedir a destruição de obras de arte (15, IV). Resposta: só as do art. 13 | #2 Cotia ASP 22 | **Art. 13** × **Art. 15** |
| 2 | EXCETO "atribuição privativa do Município" | O intruso é "política de educação para a segurança do trânsito" (15, XII, comum). Os demais vêm dos incisos do art. 13 (vias e logradouros, poder de polícia, leilão de apreendidos, plano local) | #10 Cotia Proc 13 | **Art. 13** (× 15, XII) |
| 3 | "correta" sobre competência comum | Art. 15: comum "observada a **lei complementar federal**". Pegadinha: "lei ordinária municipal", "privativa", "exclusiva da União" | #2 (formato) | **Art. 15** |
| 4 | "correta" sobre competência **suplementar** | Suplementa a legislação federal e estadual "no que couber" e no peculiar interesse, para adaptá-la à realidade local. Pegadinha: "pode contrariar a lei federal se houver interesse local"; "suplementar só a lei estadual" | #10 (formato); Cotia Proc 20 (apoio) | **Art. 16** (com 13, II) |
| 5 | I–IV sobre a organização do Município | Unidade do território de **Goiás**; autonomia político-administrativa e **financeira**; Legislativo e Executivo independentes e harmônicos; **delegação vedada**, salvo exceções da LO; Sede, Distritos e **Povoações**; distrito criado por **lei municipal**. Pegadinha: "Judiciário municipal"; "delegação livre"; "distrito por decreto" ou "por lei estadual" | #21 BH TL II 46 (prelim., formato I–IV) | **Art. 1º, Art. 4º, Art. 5º** |
| 6 | "correta" sobre bens do Município | São do Município os que lhe pertencem e os que lhe forem atribuídos, e as coisas no território **não pertencentes** à União, ao Estado e a particulares. Pegadinha: "todos os bens situados no território" | #12 Cotia Proc 29 (formato) | **Art. 12** |
| 7 | caso "qual ato o Prefeito pratica **sem** autorização da Câmara" | Correta: decreto de utilidade pública para desapropriação (89, I, e) ou permissão de uso por decreto (100, § 3º). Distratores: compra de imóvel (98: autorização legislativa); concessão de bem de uso comum (100, § 2º); concessão de direito real de uso (97) | #14 Itumbiara Proc 06 | **Art. 89, Art. 98, Art. 100** (97) |
| 8 | "respectivamente": decreto × portaria × contrato | Regulamentar lei e fixar preços → **decreto**; lotação e abertura de sindicância → **portaria**; admissão temporária (81, IX) → **contrato**. Pegadinha: "provimento de cargo por decreto"; "permissão de uso por portaria" | #22 BH Coord 24 (caso); Itumbiara Proc 13 (formato correspondência, Gab. A) | **Art. 89** |
| 9 | INCORRETA sobre atos do Prefeito | Parágrafo único: só os atos dos itens **II e III** (portaria e contrato) podem ser **delegados**. Pegadinha: "os decretos podem ser delegados ao Secretário" | #11 Cotia Proc 14 (formato) | **Art. 89** (parágrafo único) |
| 10 | caso: banca de jornal na praça | É proibido doar, vender ou conceder fração de praça, **salvo** pequenos espaços para jornais, revistas ou refrigerantes; permissão de uso a título precário, por decreto. Pegadinha: "vedação absoluta"; "concessão por portaria" | #14 Itumbiara Proc 06 (caso) | **Art. 99, Art. 100 § 3º** |
| 11 | I–III sobre uso de bens por terceiros | Concessão de bem de uso especial e dominical: **lei + concorrência + contrato**, sob pena de nulidade. De uso comum: só para fim **escolar, assistencial ou turístico**, com autorização legislativa. Permissão: qualquer bem, precária. Pegadinha: "fim esportivo"; "dispensa contrato" | #12 Cotia Proc 29 | **Art. 100** |
| 12 | "correta" sobre alienação de imóveis | Preferência pela **concessão de direito real de uso** sobre venda e doação, com autorização legislativa e concorrência; a concorrência pode ser dispensada **por lei** (concessionária, entidade assistencial, interesse público); venda de área remanescente dispensa licitação. Perguntar "segundo a LO" | #14 (formato) | **Art. 97** |
| 13 | caso de compra/permuta de imóvel | Depende de **prévia avaliação e autorização legislativa**. Pegadinha: "a permuta dispensa avaliação"; "basta decreto" | #22 BH Coord 24 (caso) | **Art. 98** |
| 14 | "correta" sobre administração e inventário dos bens | Prefeito administra, respeitada a competência da Câmara sobre os bens dos **seus** serviços; classificação por natureza e por serviço; conferência **anual**; inventário na prestação de contas. Pegadinha: "Câmara administra todos os bens"; "conferência quinquenal" | #19 BH TL II 38 (lógica "seus serviços") | **Art. 93, Art. 95** |
| 15 | V/F sobre concurso e cargos | Validade de **até 2 anos, prorrogável uma vez** por igual período; aprovado tem prioridade sobre novos concursados; função de confiança **só para efetivo**; direção, chefia e assessoramento. Pegadinha: "4 anos"; "prorrogável duas vezes"; "função de confiança para qualquer pessoa" | #15 Itumbiara Proc 07 (V/F) | **Art. 81** (II, III, IV, V) |
| 16 | caso com 3 servidores: quem pode acumular | Professor + técnico ou científico: pode; dois cargos de saúde regulamentados: pode; dois cargos administrativos: não. A proibição alcança autarquias, estatais e fundações (XVII). Pegadinha: acumulação "sem compatibilidade de horários" | #7 Cotia Contábil 22 (3 personagens) | **Art. 81** (XVI, XVII) |
| 17 | INCORRETA sobre regras da administração | Vencimentos do Legislativo **não superiores** aos do Executivo (XII); vedada a vinculação (XIII); acréscimos não acumulam (XIV); empresa pública por **lei específica** (XIX); subsidiária com autorização legislativa (XX); publicidade sem promoção pessoal (§ 1º). Pegadinha: inverter o XII | #11 Cotia Proc 14 (formato) | **Art. 81** (XII–XX, § 1º) |
| 18 | "correta" sobre a guarda municipal | Força **auxiliar** para proteger bens, serviços e instalações, criada por **lei complementar**, com investidura por **concurso**. Pegadinha: "lei ordinária"; "nomeação em comissão"; "policiamento ostensivo" | Cotia Proc 22 (Gab. A, apoio) e #10 | **Art. 84** |
| 19 | "respectivamente" ou INCORRETA: entidades da administração indireta | Autarquia (serviço autônomo, personalidade, gestão descentralizada); empresa pública (capital do Município); sociedade de economia mista (S.A., maioria das ações com voto ao Município); fundação (direito **privado** na LO, personalidade com a inscrição da escritura). Pegadinha: trocar a definição; fundação "de direito público" | #6 (I–III); Cotia Contábil 28 (INCORRETA de estrutura, Gab. B) | **Art. 85** |
| 20 | lacunas: o que o Prefeito publica e quando | Balancete **mensal**; tributos arrecadados **mensais**; contas anuais até **15 de março**, pelo órgão oficial do Estado. Pegadinha: "trimestral"; "31 de janeiro"; "15 de abril" | #4 Cotia ASP 24 (número); formato: Itumbiara ACI 25 (anulada, só formato) | **Art. 87** |
| 21 | "correta" sobre o Executivo e seus auxiliares | Exercido pelo Prefeito, **auxiliado** pelos Secretários; atribuições dos auxiliares por **lei**; o Prefeito responde pela organização e planejamento. Pegadinha: "Executivo colegiado"; "atribuições por decreto" | #1 Cotia ASP 21 | **Art. 57, Art. 68, Art. 74** (58 como distrator: eleição pela CF art. 29 e pela CE art. 73) |
| 22 | EXCETO: atribuições do Subprefeito | Competência limitada ao **distrito**; cumprir leis, fiscalizar os serviços distritais, encaminhar reclamações, indicar providências, prestar contas ao **Prefeito**, mensalmente. Distrator: "prestar contas à Câmara anualmente" | #11 Cotia Proc 14 (EXCETO) | **Art. 78** |
| 23 | caso: livros de registro de servidores | Abertos, rubricados e encerrados pelo **Prefeito ou pelo Presidente da Câmara**, conforme o caso, ou por funcionário designado; podem ser fichas ou sistemas autenticados. Pegadinha: "só o Prefeito"; "vedado substituir por sistema" | #22 (caso) | **Art. 88** |
| 24 | "correta" sobre o débito com a seguridade | Empresa em débito com a seguridade social **não contrata** nem recebe benefício fiscal ou creditício. Pegadinha: "pode contratar se o débito for parcelado ou inferior a X" | #8 Cotia Contábil 23 | **Art. 91** (com 17: vedada subvenção a propaganda político-partidária) |
| 25 | "qual tributo ou taxa" / INCORRETA | Taxa só **por lei**, pelo **poder de polícia** ou por serviço **específico e divisível**, prestado ou posto à disposição. Pegadinha: "taxa por decreto"; "serviço geral e indivisível (iluminação)" | #3 Cotia ASP 23 | **Art. 114** |
| 26 | caso: Prefeito no fim do mandato | Vedado, nos **últimos dois quadrimestres**, contrair obrigação que não possa ser paga no mandato sem caixa suficiente; nenhuma despesa sem crédito, salvo crédito extraordinário. Pegadinha: "últimos 180 dias" (é o prazo do art. 138, § 3º); "salvo crédito especial" | #22/#23 BH Coord 24/29 (caso) | **Art. 123** |
| 27 | EXCETO: vedações orçamentárias | Programa fora da LOA; crédito ilimitado; fundo sem autorização; transposição sem autorização; operação de crédito acima das despesas de capital, ressalvada a aprovação por **maioria absoluta**. Distrator: "abertura de crédito extraordinário para calamidade" (permitida, § 3º) | #10 Cotia Proc 13 (EXCETO) | **Art. 136** |
| 28 | "correta" sobre vigência de créditos | Créditos especiais e extraordinários valem no exercício, **salvo** se autorizados nos **últimos quatro meses**: aí são reabertos no exercício seguinte. Pegadinha: "últimos 2 meses"; "créditos suplementares" | Itumbiara ACI 31 (tema; gabarito não transcrito, só formato) e #1 | **Art. 136, § 2º** (com 134: orçamento uno) |
| 29 | caso: excesso de pessoal no Legislativo | Eliminar o excesso em **2 quadrimestres**, pelo menos **1/3 no 1º**; pode extinguir cargos ou reduzir valores; pode reduzir a jornada com ajuste dos vencimentos. Sem redução: não recebe transferências voluntárias, não obtém garantia, não contrata crédito. Aplicação imediata no 1º quadrimestre do último ano do mandato. Pegadinha: "metade no 1º"; "3 quadrimestres" | #4 Cotia ASP 24 (caso + número); inspiração: Itumbiara Proc 40 | **Art. 137-A** |
| 30 | caso: aumento de despesa com pessoal | Nulo o ato que aumenta a despesa com pessoal nos **180 dias** anteriores ao fim do mandato; vantagens e admissões só com **prévia dotação** suficiente. Pegadinha: "120 dias"; "basta autorização na LDO" (a LO exige dotação orçamentária) | #23 BH Coord 29 (caso com datas) | **Art. 138** |
| 31 | lacuna percentual | Ensino: **nunca menos de 25%** da receita de impostos, compreendidas as transferências. Pegadinha: 15% (saúde), 18%, "receita corrente líquida" | #4 Cotia ASP 24 (percentual vizinho) | **Art. 165** |
| 32 | "correta" sobre aposentadoria no RPPS | Idades mínimas dos servidores **da União** (CF 40, § 1º, III, EC 103/2019), com redução para professor; demais regras por **lei complementar**. Pegadinha: "idades do Estado de Goiás"; "lei ordinária" | #13 Itumbiara ACI 24 (LC × lei) | **Art. 83-A** |

**Cobertura:** a ordem fala em "35", mas a lista dela tem **34 artigos**. Os 32 moldes alcançam todos os 34 (1º, 4º, 5º, 12, 13, 15, 16, 17, 57, 58, 68, 74, 78, 81, 83-A, 84, 85, 87, 88, 89, 91, 93, 95, 97, 98, 99, 100, 114, 123, 134, 136, 137-A, 138, 165). Dois deles aparecem só como apoio: o **Art. 17**, no molde 24, e o **Art. 58**, como distrator no molde 21. Se faltar questão, cada um pode virar gabarito de uma "correta" simples.

**Pesos sugeridos (pela ordem e pela frequência real):** competência 13/15/16 (moldes 1–4) · Câmara × Prefeito e atos (7–10) · bens 93–100 (10–14) · servidores 81/83-A/84 (15–18, 32) · Prefeito 57/68/74/78 (21–22) · pessoal 137-A/138 (29–30) · orçamento (26–28, 31). Casos práticos: 7, 10, 13, 16, 23, 26, 29, 30. EXCETO/INCORRETA: 2, 9, 17, 22, 27.

**Cuidados (da ordem e do texto):**
- **Art. 81:** usar só os incisos lidos acima (I–XXI, §§ 1º–5º), conforme `leis.json`. O § 4º diz "impossibilidade administrativa" (erro do texto oficial, onde se esperaria "improbidade"). **Não cobrar o § 4º.**
- **Art. 89:** o texto tem letras duplicadas ("a) a)", "j) k)") e "créditos especiais suplementares". Não cobrar a alínea d nem a letra "k". Usar e, g, a, II e III.
- **Art. 97 e Art. 100, § 1º** ("concorrência"): sempre perguntar **"segundo a Lei Orgânica"**, com o mesmo cuidado do LO 96/105 × Lei 14.133.
- **Art. 137-A, § 5º:** a redação é truncada ("ao final da LRF art. 22"). Usar só o fim ("ao final de cada quadrimestre"), ou não usar.
- Não usar os artigos vetados (25, 41, 42, 96, 113 III, 127 § 2º III, 129), os já cobertos (`estado.json`) nem os 127/131/132.

## 6. Não consegui abrir / lacunas
- **Caderno do Técnico do Legislativo de Itumbiara 2025** (nível médio, GO): não apareceu em duas buscas. O gabarito definitivo tem as letras (T1: 21 D, 22 A, 23 D, 24 B, 25 B), mas sem o caderno não há assunto.
- **Gabarito de Itumbiara em fonte oficial** (site da Câmara ou da Consulplan): não apareceu. Usei a cópia do Estratégia CJ.
- **Gabarito definitivo de BH 2024:** continua só o preliminar (ver banca.md).
- **Araraquara 2025 e Caratinga 2024:** sem gabarito, como antes. Não repeti as tentativas.
- Poços de Caldas 2024: o caderno de Analista Legislativo apareceu na busca, mas não abri por limite de esforço. O edital de Poços é forte em Direito, e não há indicação de LO.
