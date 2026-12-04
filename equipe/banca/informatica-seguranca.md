# Como a Consulplan cobra SEGURANÇA DA INFORMAÇÃO (levantamento de 04/12/2026, Analista A2)

Item do edital (Quadros II e III, ambos os cargos): "Segurança da informação: noções de malware; aplicativos para segurança (antivírus, firewall, anti-spyware etc.)." Tópico do app: ttop_402 (4 questões no app).

**Resumo honesto:** nos cadernos de nível médio da Consulplan abertos nesta rodada e nas anteriores, o item aparece **pouco e de forma lateral**. Com caderno identificado, achei **2 questões reais**. Ambas usam um aplicativo de segurança como **distrator** dentro de uma questão de hardware ou de suporte, e nenhuma tem letra conferida em gabarito oficial nesta rodada (letra = INFERÊNCIA). Achei também **3 questões de segurança "pura"** da Consulplan 2025 no Estude Grátis (smishing, força bruta, BitLocker), mas a página **não informa órgão nem cargo**. Pela ordem, essas não servem de modelo. Uma delas (BitLocker) é a mesma registrada em `informatica-windows.md` #10 como Câmara de Araraquara/SP 2025, via Qconcursos, o que sugere que o lote 11035xx seja de Araraquara (INFERÊNCIA).

**Consequência:** as 24 questões do Elaborador serão **"gêmeas de formato"**:
- o modelo dá o formato (4 alternativas; afirmativa correta/INCORRETA; caso prático de servidor);
- a regra vem **só** da Cartilha do CERT.br ou da Microsoft (seção "Fontes oficiais").

A explanation não diz "a banca cobrou ransomware/worm".

**Cadernos abertos hoje sem nenhuma questão do item:**
- João Ramalho/SP 2025, Assistente Administrativo (Q16–20: prompt, periféricos, Word, Excel);
- Vermelho Novo/MG 2025, Agente Administrativo e Fiscal (Q16–20: Word, Excel, RAM, LAN, roteador/switch);
- Câmara de Cotia/SP 2024, Assistente de Serviço de Pessoal (Q31 intranet, Q32 navegadores, Q33 AutoRecuperação) e Agente Contábil (Q31–33: Word, Excel, aba anônima do Chrome);
- Câmara de Itumbiara/GO 2025, Analista de Controle Interno (sem Informática).

**Bloqueios:** o caderno de Secretário do Paço (JR) e os PDFs de gabarito (JR 137259, VN 136767) foram recusados hoje por falta de procedência do link. Não insisti.

## A. Questões reais com caderno identificado (SEM gabarito conferido: não usar a letra como "gabarito oficial")

| # | Prova (link) | Q | Regra cobrada | Formato | Pegadinha | Letra (INFERÊNCIA) |
|---|---|---|---|---|---|---|
| 1 | [Pref. João Ramalho/SP 2025 · Fiscal Municipal (Tipo 1)](https://arquivos.qconcursos.com/prova/arquivo_prova/137290/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-fiscal-municipal-prova.pdf) | 20 | Periféricos. O **nobreak** dá proteção **elétrica**, não protege contra malware | Afirmativas sobre dispositivos; a falsa é a de segurança | "Nobreak protege contra vírus e trojans" (troca de função entre equipamento elétrico e aplicativo de segurança) | B (a afirmativa falsa) |
| 2 | [Pref. João Ramalho/SP 2025 · Tesoureiro](https://arquivos.qconcursos.com/prova/arquivo_prova/137287/instituto-consulplan-2025-prefeitura-de-joao-ramalho-sp-tesoureiro-prova.pdf) | 20 | Computador lento: a ação inicial é verificar RAM, disco e programas da inicialização | Caso prático (servidora da recepção) | Distrator: "instalar **um segundo antivírus sem remover o atual** para reforçar a proteção". A Microsoft diz que o Defender se desativa quando outro antivírus é ativado (F2) | C |

## B. Não usar como modelo (órgão/cargo não identificados)

| Fonte | ID | Assunto | Alternativas | Motivo |
|---|---|---|---|---|
| [Estude Grátis, Informática, Consulplan, pág. 4](https://www.estudegratis.com.br/questoes-de-concurso/materia/nocoes-de-informatica/banca/instituto-consulplan?pag=4) | Q1103590 (2025) | golpe por SMS = **smishing** | Vishing / Smishing / Pharming / Spear phishing / Phishing por e-mail (5 alt.) | Sem órgão e sem gabarito. Provável Araraquara (INFERÊNCIA) |
| idem | Q1103588 (2025) | tentativa de todas as senhas = **força bruta** | DDoS / Phishing / Keylogger / Brute Force / MITM | idem |
| idem | Q1103589 (2025) | recurso só do Windows 11 Pro = BitLocker | Windows Hello / Modo de segurança / Firewall e proteção de rede / Controle dos pais / BitLocker | Já está em `informatica-windows.md` #10 (Araraquara, via Qconcursos). Mostra que **Firewall e proteção de rede** aparece como distrator de "recurso que o Home também tem" |

INFERÊNCIA útil: mesmo sem órgão, essas três questões mostram que a Consulplan de 2025 cobra **nomes de golpes e ataques** em formato "qual é o nome do ataque descrito", com distratores do mesmo campo semântico.

## Fontes oficiais abertas (base para o campo `regra`)

**F1. Cartilha de Segurança para Internet 4.0 (CERT.br/NIC.br, livro em PDF):** https://cartilha.cert.br/livro/cartilha-seguranca-internet.pdf. Aberta hoje em duas partes. Trechos devolvidos pela ferramenta, curtos:

*Capítulo 4, Códigos maliciosos:*
- p. 23, **malware**: "programas especificamente desenvolvidos para executar ações danosas".
- p. 24, **vírus**: "programa ou parte de um programa de computador, normalmente malicioso". A Tabela 4.1 (p. 31) diz que ele depende da execução do arquivo hospedeiro e insere cópias de si em arquivos.
- p. 25, **worm**: "capaz de se propagar automaticamente pelas redes". Envia cópias de si mesmo e explora vulnerabilidades, sem hospedeiro.
- p. 26, **bot**: "dispõe de mecanismos de comunicação com o invasor". **Botnet**: "rede formada por centenas ou milhares de computadores zumbis".
- p. 27, **spyware**: "projetado para monitorar as atividades de um sistema". **Keylogger**: captura "as teclas digitadas". **Screenlogger**: "a posição do cursor e a tela". **Adware**: "apresentar propagandas".
- p. 28, **backdoor**: "permite o retorno de um invasor a um computador comprometido". **Cavalo de troia**: além das funções aparentes, executa outras, maliciosas, sem o conhecimento do usuário.
- p. 29, **rootkit**: "esconder e assegurar a presença de um invasor".

*Capítulo 2, Golpes na Internet:*
- p. 9, **phishing**: fraude para "obter dados pessoais e financeiros".
- p. 11, **pharming**: "tipo específico de phishing" com redireção para sites falsos.
- **Engenharia social**: só mencionada (p. 5; p. 60, persuadir a vítima a "entregá-la voluntariamente"), sem definição formal no trecho lido.

*Capítulo 7, Mecanismos de segurança:*
- 7.5, **backup** (p. 51–53): protege contra falha de disco, exclusão acidental e ação de malware. Recomenda manter "backups redundantes".
- 7.7, **antimalware** (p. 55): ferramentas que "procuram detectar e, então, anular ou remover os códigos maliciosos". "Antivírus, antispyware, antirootkit e antitrojan são exemplos". Os antivírus "passaram também a englobar as funcionalidades dos demais". p. 56: manter o antimalware atualizado.
- 7.8, **firewall pessoal** (p. 57): protege o computador contra acesso não autorizado. Os antimalware "não são capazes de impedir que um atacante tente explorar, via rede, alguma vulnerabilidade". O firewall serve para "bloquear as tentativas de invasão" e "evitar que um código malicioso já instalado seja capaz de se propagar". O firewall complementa o antimalware, não o substitui.
- Glossário (p. 115, registrado em `informatica-redes-internet.md`): firewall pessoal, "Programa usado para proteger um computador contra acessos não autorizados".
- **Ransomware não aparece** no livro 4.0 (é de 2012). Para ransomware há a página da Cartilha https://cartilha.cert.br/ransomware/ (o PDF de slides https://cartilha.cert.br/ransomware/ransomware-slides.pdf apareceu na busca). **Não abri nenhum dos dois**: o Elaborador deve abrir antes de usar ransomware como regra.
- O fascículo "Códigos maliciosos" (https://cartilha.cert.br/guardiao/fasciculo-codigos-maliciosos-egc.pdf) apareceu na busca e **não foi aberto**.

**F2. Microsoft Suporte pt-BR, "Visão geral do aplicativo Segurança do Windows":** https://support.microsoft.com/pt-br/Windows/Security/windows-security/windows-security-app-overview (aberta hoje):
- é "uma solução de segurança abrangente integrada ao Windows" e "inclui um programa antivírus chamado Microsoft Defender Antivírus";
- áreas: Proteção contra vírus e ameaças (verificações rápida, completa e personalizada; proteção em tempo real), Firewall e proteção de rede, Controle de aplicativos e do navegador (proteção contra "aplicativos, arquivos, sites e downloads potencialmente perigosos"), Segurança do dispositivo (isolamento de núcleo, TPM, inicialização segura), Proteção de conta (Windows Hello, bloqueio dinâmico) e Opções da família;
- **se outro antivírus for instalado e ativado, o Defender se desativa automaticamente** e volta quando o outro é desinstalado;
- a página **não diz** que é gratuito e não fala de ransomware nem de acesso controlado a pastas.

**F3. Microsoft Suporte pt-BR, "Firewall e proteção de rede na aplicação Segurança do Windows":** https://support.microsoft.com/pt-br/help/4028544/windows-10-turn-windows-defender-firewall-on-or-off (aberta hoje):
- o firewall atua "filtrando o tráfego de rede e bloqueando o acesso não autorizado";
- perfis: rede de domínio, privada e pública (a pública é a mais restritiva);
- liga e desliga em Segurança do Windows > Firewall e proteção de rede > Microsoft Defender Firewall;
- desativar "pode tornar seu dispositivo mais vulnerável a acessos não autorizados";
- se um app estiver bloqueado, deve-se permiti-lo pelo firewall "em vez de desativar o firewall" ("Permitir um aplicativo através do firewall").

**Já registrada em `informatica-navegadores.md` (rodada anterior): SmartScreen do Edge.** Compara sites com uma lista de phishing e malware e verifica downloads.

## Como a Consulplan cobra este item

| Aspecto | O que vi | FATO/INFERÊNCIA |
|---|---|---|
| Frequência no nível médio de Prefeituras e Câmaras | Baixa: 0 questão pura nos 7 cadernos identificados; 2 com aplicativo de segurança como distrator | FATO |
| Formato | Afirmativas sobre equipamentos/aplicativos (achar a falsa); caso prático de servidor com problema no PC; "qual o nome do ataque" | FATO (A) / INFERÊNCIA (B) |
| Pegadinha-mãe | **Trocar a função**: nobreak contra vírus; dois antivírus "reforçam" a proteção; firewall como antivírus | FATO (#1, #2) |
| Terminologia | Nomes em inglês nas alternativas (Smishing, Brute Force, Spear phishing) | INFERÊNCIA (B, sem órgão) |
| Windows | "Firewall e proteção de rede" citado como recurso do Windows 11, comum ao Home e ao Pro | FATO lateral (`informatica-windows.md` #10) |

## Moldes para o Elaborador (24)

`base` de regra com a URL F1, F2 ou F3. O modelo de formato é JR Fiscal Q20 (#1) ou JR Tesoureiro Q20 (#2).

| # | Formato | Regra (fonte) | Pegadinha / distratores | Modelo |
|---|---|---|---|---|
| 1 | direta | vírus depende da execução do hospedeiro e se anexa a arquivos (F1 p. 24/31) | worm, bot, adware | #1 |
| 2 | direta | worm se propaga sozinho pela rede, enviando cópias de si (F1 p. 25) | "precisa ser executado pelo usuário" | #1 |
| 3 | caso prático | servidor instala "jogo grátis" que também rouba dados → cavalo de troia (F1 p. 28) | vírus, worm, rootkit | #2 |
| 4 | direta | keylogger captura teclas; screenlogger, a tela e o cursor (F1 p. 27) | trocar os dois | #1 |
| 5 | direta | adware exibe propaganda (F1 p. 27) | spyware, backdoor | #1 |
| 6 | caso prático | invasor volta ao PC comprometido → backdoor (F1 p. 28) | bot, adware | #2 |
| 7 | direta | rootkit esconde e assegura a presença do invasor (F1 p. 29) | trojan, worm | #1 |
| 8 | direta | bot se comunica com o invasor; botnet é rede de zumbis (F1 p. 26) | "botnet = antivírus em rede" | #1 |
| 9 | INCORRETA | spyware monitora atividades (F1 p. 27); a falsa: "spyware se replica pela rede" | worm × spyware | #1 |
| 10 | assertivas I–IV | vírus, worm, bot, trojan (F1 Tabela 4.1) | duas trocas sutis | #1 |
| 11 | direta | ransomware: **só depois de o Elaborador abrir cartilha.cert.br/ransomware** | — | #1 |
| 12 | direta | phishing obtém dados pessoais e financeiros (F1 p. 9) | spam, pharming | #2 |
| 13 | caso prático | endereço digitado certo leva a site falso → pharming (F1 p. 11) | phishing "comum", worm | #2 |
| 14 | caso prático | ligação pedindo a senha "do suporte" → engenharia social (F1 p. 60) | firewall resolveria | #2 |
| 15 | INCORRETA | phishing × pharming × spam (F1 p. 9, 11; spam p. 33) | trocar definições | #1 |
| 16 | direta | antimalware detecta e anula ou remove código malicioso; antivírus, antispyware, antirootkit e antitrojan são exemplos (F1 p. 55) | "antivírus impede acesso pela rede" | #1 |
| 17 | INCORRETA | firewall pessoal bloqueia acessos não autorizados e a propagação de malware já instalado, mas **não substitui** o antimalware (F1 p. 57) | "firewall remove vírus de arquivos" | #1 |
| 18 | caso prático | segundo antivírus: o Defender se desativa sozinho quando outro é ativado (F2) | "dois antivírus juntos reforçam" | #2 |
| 19 | direta | áreas do app Segurança do Windows (F2) | "Firewall fica no Painel de Impressão"; "Defender é pago à parte" (NÃO usar "gratuito" como correta: F2 não diz) | #1 |
| 20 | caso prático | app bloqueado: permitir pelo firewall em vez de desligá-lo (F3) | "desativar o firewall" | #2 |
| 21 | direta | perfis de rede: domínio, privada, pública (F3) | "perfil doméstico/corporativo/internet" | #1 |
| 22 | caso prático | SmartScreen avisa sobre site de phishing ou download malicioso (`informatica-navegadores.md`) | firewall, bloqueador de pop-ups | #2 |
| 23 | direta | backup protege contra malware e exclusão acidental; manter cópias redundantes (F1 p. 52–53) | "backup no mesmo disco basta" | #2 |
| 24 | INCORRETA | manter o antimalware atualizado (F1 p. 56); a falsa: "nobreak/antivírus dispensa atualização" | gêmea da troca de função do #1 | #1 |
