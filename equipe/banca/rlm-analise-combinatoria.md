# Como a Consulplan cobra ANÁLISE COMBINATÓRIA E PROBABILIDADE (levantamento de 03/12/2026)

Ordem: slug `rlm` · Raciocínio Lógico Matemático (`mmat_34`) · tópico `ttop_384` "Análise combinatória e probabilidade" · comum aos dois cargos (Quadros II e III).

**Resumo honesto:** achei **5 questões reais do Instituto Consulplan de 2025** (Prefeituras de João Ramalho/SP e Vermelho Novo/MG, nível médio, caderno Tipo 1 Branca, **4 alternativas A–D**, igual a Cristalina). São 3 de contagem (comissão com "pelo menos", anagrama com letra repetida, anagrama com vogais e consoantes alternadas) e 2 de probabilidade (duas retiradas sem reposição; comissão com "pelo menos um"), as duas com resposta em **faixa percentual**.

**Gabarito oficial: NENHUM conferido nesta rodada.** Os gabaritos definitivos de João Ramalho (arquivo "medico-gabarito", 137259) e de Vermelho Novo (arquivo "vigia-gabarito", 136767) foram abertos em rodadas anteriores e estão citados em `rlm-conjuntos-numericos.md`, mas as letras das questões abaixo **não foram transcritas** naquela época. Hoje os dois PDFs **não apareceram em 3 buscas**, e eu não abro URL que não veio da busca. Por isso, as 5 questões ficam como **"não usar como modelo com gabarito oficial"**. A letra indicada é **cálculo meu (INFERÊNCIA)**. A conta de cada uma é fechada e só uma alternativa bate (exceto a #2, ver nota). O Elaborador pode usar formato e pegadinha, e a explanation **não** cita "gabarito oficial". **Ação para quem tiver acesso:** conferir as letras abaixo nas colunas Tipo 1 desses dois gabaritos. Isso promove as 5 questões a modelo com gabarito.

**Método:** WebSearch + WebFetch, cerca de 13 buscas e aberturas para RLM. Só abri links vindos da busca. Os enunciados estão parafraseados.

## Questões reais encontradas (FATO: existem nos links; letra = INFERÊNCIA por cálculo)

| # | Prova (link) | Letra calculada | Regra cobrada | Formato | Pegadinha |
|---|---|---|---|---|---|
| 1 | [Pref. João Ramalho/SP 2025 · Fiscal Municipal · Q11 (Tipo 1, A–D)](https://arquivos.qconcursos.com/prova/arquivo_prova/137290/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-fiscal-municipal-prova.pdf) | **B** (72) | Anagramas de RAMALHO com vogais e consoantes **alternadas**. São 4 consoantes distintas e 3 vogais (A, A, O). O padrão tem de ser C V C V C V C. Conta: 4! × 3!/2! = 24 × 3 | caso direto, número | Esquecer a repetição do A dá 144 (C). Achar que o padrão pode começar por vogal dobra para 144 ou 288 (D). Esquecer uma das permutações dá 36 (A) |
| 2 | [Pref. João Ramalho/SP 2025 · Secretário do Paço Municipal · Q12 (Tipo 1, A–D)](https://arquivos.qconcursos.com/prova/arquivo_prova/137286/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-secretario-do-paco-municipal-prova.pdf) (o mesmo bloco está no caderno de [Tesoureiro](https://arquivos.qconcursos.com/prova/arquivo_prova/137287/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-tesoureiro-prova.pdf)) | **C** (2.121), com ressalva | Comissão de 5 numa bancada de vereadores (9 homens e 6 mulheres) com **pelo menos 2 mulheres**: total − (0 mulher) − (1 mulher) = C(15,5) − C(9,5) − 6·C(9,4) = 3003 − 126 − 756 | caso prático legislativo ("quantas formações") | Comissão = **combinação** (ordem não importa). "Pelo menos" se resolve pelo complementar. **Nota (FATO no caderno, segundo a leitura do PDF):** o enunciado diz "14 vereadores", mas 9 + 6 = 15. Com 15 a conta dá 2.121 (C). Com 14, nenhuma alternativa bate. **Pode ter sido anulada.** Só serve como formato; no molde, os números têm de fechar |
| 3 | [Pref. Vermelho Novo/MG 2025 · Agente Administrativo · Q12 (Tipo 1, A–D)](https://arquivos.qconcursos.com/prova/arquivo_prova/136760/instituto-consulplan-2025-prefeitura-de-vermelho-novo-mg-agente-administrativo-prova.pdf) | **A** (20.160) | Anagramas de VERMELHO (8 letras, E repetido 2 vezes): 8!/2! | direto, número | **B = 40.320 = 8!**: esqueceu a repetição. C (50.400) e D (60.480) são números grandes e vizinhos |
| 4 | [Pref. João Ramalho/SP 2025 · Assistente Administrativo · Q13 (Tipo 1, A–D)](https://arquivos.qconcursos.com/prova/arquivo_prova/137280/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-assistente-administrativo-prova.pdf) | **D** (≈ 51,4%) | 15 cones (9 laranja e 6 amarelos), 2 retirados **sem reposição**. P(cores diferentes) = 2 · (9/15) · (6/14) = 108/210 | caso prático; resposta em **faixa** (1–10% / 10,1–25% / 25,1–50,1% / 50–75%, como extraído) | **Com reposição** a conta dá 2·(9/15)·(6/15) = 48%, que cai na faixa C. Esquecer o fator 2 (ordem laranja-amarela ou amarela-laranja) dá ≈ 25,7%, também C. A leitura automática do PDF errou exatamente assim: deu 48% → C. As faixas C e D parecem se sobrepor em 50,0–50,1% (conferir no PDF) |
| 5 | [Pref. Vermelho Novo/MG 2025 · Recepcionista · Q13 (Tipo 1, A–D)](https://arquivos.qconcursos.com/prova/arquivo_prova/136766/instituto-consulplan-2025-prefeitura-de-vermelho-novo-mg-recepcionista-prova.pdf) | **D** (≈ 64,3%) | 8 servidores (3 engenheiros, 2 arquitetos, 3 administradores); comissão de 2 ao acaso; P(pelo menos 1 engenheiro) = 1 − C(5,2)/C(8,2) = 1 − 10/28 = 18/28 | caso prático; faixa (1–15 / 15,1–25 / 25,1–60 / 60,1–99,9) | Complementar. Quem calcula "exatamente 1" acha 15/28 ≈ 53,6% (C). Quem faz 3/8 ≈ 37,5% também cai em C |

**Cadernos abertos sem o item:** [João Ramalho Agente de Apoio Escolar](https://arquivos.qconcursos.com/prova/arquivo_prova/137273/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-agente-de-apoio-escolar-prova.pdf) (nível fundamental, 10 de RLM: sequência, calendário, fila e parentesco; nada de combinatória). **Registrado antes, não reaberto hoje:** [Câm. Itumbiara/GO 2025 · Analista de Controle Interno](https://arquivos.qconcursos.com/prova/arquivo_prova/144657/instituto-consulplan-2025-camara-de-itumbiara-go-analista-de-controle-interno-prova.pdf) tem 1 questão de combinatória entre as 5 de RLM (segundo `rlm-regra-de-tres.md`). É a única de **Câmara** e de **Goiás**; vale abrir na próxima rodada.

## Frequência e conclusões
- **Fato:** nos 6 cadernos de nível médio com 5 questões de RLM abertos aqui e nas rodadas anteriores (João Ramalho AA, Secretário, Tesoureiro, Fiscal; Vermelho Novo AA, Recepcionista), **todos** têm 1 questão de combinatória **ou** probabilidade. Nenhum tem as duas.
- **Fato:** as probabilidades vêm em **faixas percentuais** (#4, #5), e as contagens em **número exato** (#1, #2, #3).
- **Fato:** os contextos são de serviço público: cones de trânsito, bancada de vereadores, comissão de servidores. O nome do município entra no anagrama (RAMALHO, VERMELHO).
- **Inferência:** para Cristalina, espere 1 questão do item. Candidatos fortes: anagrama de **CRISTALINA** (10 letras, I e A repetidos 2 vezes: 10!/(2!·2!) = 907.200), comissão de vereadores com "pelo menos", ou probabilidade sem reposição em faixa.
- **Inferência:** as pegadinhas preferidas são (1) **esquecer a repetição** no anagrama; (2) **com × sem reposição**; (3) **"pelo menos" × "exatamente"** e o complementar; (4) **ordem importa × não importa** (comissão = combinação; cargos distintos = arranjo).
- **Cuidado (fato da #2):** a banca já publicou enunciado com números que não fecham. O Elaborador deve conferir que as partes somam o todo.

## Como a Consulplan cobra este item
1. **Anagrama com o nome do município** ou de órgão: com letra repetida (n!/k!) ou com restrição (alternar vogais e consoantes, começar por vogal). Resposta é número exato.
2. **Comissão com restrição** ("pelo menos 2 mulheres"): combinação mais complementar ou soma de casos. Contexto de bancada ou servidores.
3. **Probabilidade de duas retiradas sem reposição** (cores diferentes), resposta em faixa de %.
4. **Probabilidade de "pelo menos um"** numa comissão sorteada, pelo complementar, em faixa de %.
5. Os distratores são o valor sem dividir pela repetição (n!), o valor com reposição, o "exatamente um" e o dobro/metade por erro de ordem.

## 24 moldes para o Elaborador (4 alternativas; base `conta`)
Modelo = questão real da tabela (#). Como nenhuma tem gabarito oficial conferido, o `modelo` serve só de formato e a explanation não cita "gabarito oficial". Confira sempre que a conta dá o 1º número da correta e de nenhuma errada, e que nenhum erro previsível cai na mesma faixa da correta.

| # | Formato | Situação / pegadinha | Modelo | expr | Resultado | Distrator-chave |
|---|---|---|---|---|---|---|
| 1 | direto | anagramas de CRISTALINA (I e A repetidos) | #3 | `10*9*8*7*6*5*4*3*2*1/(2*2)` | 907200 | 3628800 (10!) |
| 2 | direto | anagramas de CAMARA (A 3 vezes) | #3 | `6*5*4*3*2*1/(3*2*1)` | 120 | 720 |
| 3 | direto | anagramas de PAPEL (P 2 vezes) | #3 | `5*4*3*2*1/(2*1)` | 60 | 120 |
| 4 | restrição | anagramas de SENADO (letras distintas) que começam por vogal | #1 | `3*5*4*3*2*1` | 360 | 720 |
| 5 | restrição | anagramas de LIMPEZA (4 consoantes e 3 vogais, todas distintas) alternando vogais e consoantes | #1 | `4*3*2*1*3*2*1` | 144 | 288 (começar por vogal) |
| 6 | PFC | senhas de 4 dígitos distintos | — (formato #1) | `10*9*8*7` | 5040 | 10000 (com repetição) |
| 7 | PFC | placas/códigos: 2 letras (26) e 3 algarismos, com repetição | — | `26*26*10*10*10` | 676000 | 468000 (sem repetição) |
| 8 | PFC | rotas: 3 caminhos A→B e 4 B→C, ida e volta sem repetir caminho | — | `3*4*3*2` | 72 | 144 |
| 9 | PFC | uniformes: 4 camisas, 3 calças, 2 sapatos | — | `4*3*2` | 24 | 9 (somar) |
| 10 | PFC | números de 3 algarismos distintos com 1–9 que são pares | — | `4*8*7` | 224 | 504 |
| 11 | arranjo | presidente, vice e secretário entre 8 vereadores | #2 (formato) | `8*7*6` | 336 | 56 (combinação) |
| 12 | combinação | comissão de 3 entre 9 vereadores | #2 | `9*8*7/(3*2*1)` | 84 | 504 (arranjo) |
| 13 | combinação com "pelo menos" | 6 homens e 4 mulheres, comissão de 4 com pelo menos 1 mulher | #2 | `10*9*8*7/(4*3*2*1)-6*5*4*3/(4*3*2*1)` | 195 | 210 (total) |
| 14 | combinação por casos | comissão de 3 com exatamente 2 mulheres (5 M, 7 H) | #2 | `5*4/2*7` | 70 | 140 |
| 15 | assertivas I–IV | comissão = combinação; pódio = arranjo; anagrama com repetição divide; pódio (ouro, prata, bronze) entre 7 = 210 | #1–#3 | `7*6*5` | 210 | 35 (combinação) |
| 16 | permutação | fila de 5 servidores com 2 sempre juntos | — | `4*3*2*1*2` | 48 | 24 (esquecer troca interna) |
| 17 | probabilidade simples | sortear 1 processo entre 12, 3 urgentes | — | `3/12` | 0.25 | 0.33 |
| 18 | complementar | dado lançado 2 vezes, pelo menos um 6 | #5 | `1-(5/6)*(5/6)` | 0.3056 | 0.3333 (1/6+1/6) |
| 19 | sem reposição, faixa | 10 fichas (6 azuis, 4 brancas), 2 retiradas, cores diferentes | #4 | `2*(6/10)*(4/9)` | 0.5333 | 0.48 (com reposição) — pôr em faixas distintas |
| 20 | sem reposição | 2 retiradas, ambas brancas (5 brancas em 12) | #4 | `(5/12)*(4/11)` | 0.1515 | 0.1736 (com reposição) |
| 21 | "pelo menos um", faixa | comissão de 2 entre 9 (4 engenheiros), pelo menos 1 engenheiro | #5 | `1-(5*4/2)/(9*8/2)` | 0.7222 | 0.5556 (exatamente 1) |
| 22 | independentes | 2 servidores faltam com prob. 0,1 e 0,2; nenhum falta | — | `0.9*0.8` | 0.72 | 0.7 (1−0,1−0,2) |
| 23 | condicional | 30 servidores: 18 mulheres, 12 delas com pós; sorteada uma mulher, prob. de ter pós | — | `12/18` | 0.6667 | 0.4 (12/30) |
| 24 | condicional (tabela) | 40 processos, 25 de RH; 10 urgentes, 6 deles de RH; sorteado um urgente, prob. de ser de RH | — | `6/10` | 0.6 | 0.24 (6/25) |

Notas: conferir as letras de cada palavra antes de usar (repetições mudam a conta). Para faixas (19, 21), deixar o valor com reposição e o "exatamente um" **fora** da faixa da correta.

## Já usado no app (não repetir)
Comissão de 3 entre 7 servidores; presidente e secretário entre 6 candidatos; moeda 3 vezes, pelo menos uma cara.

## Bloqueios
- O caderno de João Ramalho AA e o de Vermelho Novo AA, tirados dos arquivos da equipe, foram **recusados por falta de procedência** na 1ª tentativa. Abriram depois, quando apareceram na busca.
- Gabaritos definitivos de João Ramalho 2025 e Vermelho Novo 2025: **não apareceram em 3 buscas** (por nome do arquivo, por nº e por cargo). Não montei URL.
