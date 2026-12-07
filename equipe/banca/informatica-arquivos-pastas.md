# Como a Consulplan cobra ARQUIVOS, PASTAS E PROGRAMAS (levantamento de 07/12/2026)

Item do edital: "Conceitos de organização e de gerenciamento de informações, arquivos, pastas e programas." (Quadros II e III) · Informática Básica (`mmat_35`) · tópico `ttop_401` "Arquivos, pastas e programas" · comum aos dois cargos.

**Resumo honesto:** não fiz nova busca de provas. Pela ordem, **reaproveitei `equipe/banca/informatica-windows.md`** (levantamento de 26/11/2026), que tem as questões Consulplan sobre Explorador e arquivos. Resultado: **0 questões reais com gabarito oficial confirmado** e 3 questões reais do item, só como formato. Nesta rodada abri 3 páginas e fiz 3 buscas atrás de páginas oficiais da Microsoft em pt-BR. Só **1 página pt-BR nova abriu** (aplicativos). A de compactação abriu apenas em **inglês**. A página de atalhos (P1), aberta na rodada de 26/11, continua sendo a base principal para Explorador e Lixeira.

## 1. Questões reais do item (de `informatica-windows.md`; gabarito oficial NÃO localizado → "não usar como modelo de gabarito")
| # | Prova (link) | Q | Regra cobrada | Formato | Pegadinha | Letra pela regra (inferência) |
|---|---|---|---|---|---|---|
| 1 | [CISBAF/RJ 2025 · Apoio Administrativo (Tipo 1, 4 alt.)](https://arquivos.qconcursos.com/prova/arquivo_prova/133192/instituto-consulplan-2025-cisbaf-rj-apoio-administrativo-prova.pdf) | 20 | o Explorador de Arquivos abre e extrai um .ZIP sem programa de terceiros (Windows 11 23H2) | caso prático: o colega não tem WinRAR | recursos do sistema sem relação: Atualizações, antivírus, reprodutor de mídia | B (Explorador). A regra agora tem fonte, mas só em inglês (F2 abaixo) |
| 2 | [Pref. Divinópolis/MG 2024 · Calculista Judicial/Digitador (manhã, Tipo 1, 4 alt.)](https://arquivos.qconcursos.com/prova/arquivo_prova/121315/instituto-consulplan-2024-prefeitura-de-divinopolis-mg-calculista-judicial-digitador-prova.pdf) | 23 | "Fixar na barra de tarefas" mantém o atalho do programa | caso prático, pede o **nome do recurso** | nomes inventados parecidos ("Inicializar na barra", "Auto Inicialização", "Favoritos") | C |
| 3 | mesma prova | 22 | Alt+Tab alterna entre programas abertos | caso prático com 4 programas | Ctrl+Tab (abas), Alt+seta | A |

Na mesma família, [CISBAF/RJ 2025 · Assist. Administrativo V](https://arquivos.qconcursos.com/prova/arquivo_prova/134752/instituto-consulplan-2025-cisbaf-rj-assistente-administrativo-v-prova.pdf), Q19, traz lacunas com "gerenciador de arquivos" e "processo". Q15 e Q16 do CISBAF Apoio Adm cobram copy/dir do MS-DOS, fora do recorte.

**FATO:** a Consulplan cobra este item em **caso prático com personagem** e em **nome de recurso nativo × programa de terceiros**, sempre com 4 alternativas e com a versão do Windows no enunciado.
**INFERÊNCIA:** em Cristalina, esperar 1 questão de arquivos e pastas, provavelmente atalho do Explorador (F2, Ctrl+Shift+N, Shift+Delete) ou recurso nativo (.zip, Lixeira).

## 2. Fontes oficiais que abriram
### P1 (aberta em 26/11, não reaberta hoje) · Atalhos de teclado no Windows · pt-BR
- URL final: https://support.microsoft.com/pt-br/accessibility/windows/keyboard-shortcuts-in-windows. Parte do texto está em pt-PT ("Reciclagem", "ecrã").
- O que diz, com as palavras da página, na seção Explorador de Arquivos:
  - F2: "Renomeie o item selecionado."
  - F3: "Procure um arquivo ou pasta."
  - Ctrl+D / Delete: "Apagar o item selecionado e movê-lo para a Lixeira."
  - Shift+Delete: "Eliminar permanentemente o item selecionado sem movê-lo para a Reciclagem."
  - Ctrl+Shift+N: "Crie uma nova pasta."
  - Alt+Enter: "Mostrar as propriedades do item selecionado."
  - Alt+P: painel de visualização · Alt+Shift+P: painel de detalhes.
  - Alt+seta para cima: "Mover-se um nível acima no caminho da pasta."
  - Alt+D: "Selecione a barra de endereços."
  - Ctrl+F: "Selecione a caixa de pesquisa."
  - Win+E: "Abra o Explorador de Arquivos."
  - Ctrl+C, Ctrl+X, Ctrl+V, Ctrl+Z, Ctrl+Y e Ctrl+A (ver `informatica-windows.md`, seção 3, P1).
- **Serve de base para:** renomear, nova pasta, Lixeira × exclusão permanente, propriedades, caminho/endereço, pesquisa, copiar/recortar/colar.

### P4 (aberta hoje) · Reparar aplicativos e programas em Windows · **pt-BR**
- URL: https://support.microsoft.com/pt-BR/Windows/Apps/repair-apps-and-programs-in-windows (canônica: https://support.microsoft.com/pt-br/windows/apps/repair-apps-and-programs-in-windows). Título: "Reparar aplicativos e programas em Windows".
- O que diz (resumo da ferramenta, conferir o texto literal antes de citar):
  - No Windows 11, o caminho é Iniciar > Configurações > **Aplicativos** > aplicativos **instalados**. Ao lado do app, o ícone "mais" leva a **"Opções avançadas"**, que nem todos os apps têm.
  - Lá se usa **"Reparar"**. Se não houver ou não resolver, usa-se **"Redefinir"**.
  - Pelo **Painel de Controle**: Programas > **Programas e Recursos**, botão direito no programa > "Reparar". Se essa opção não aparecer, "Alterar".
  - **Desinstalar** não tem passo próprio nesta página: ela só remete a outro artigo ("remover aplicativos ou programas"), que **não** apareceu na busca nem foi aberto.
- **Serve de base para:** onde ficam os programas instalados (Configurações > Aplicativos; Painel de Controle > Programas e Recursos) e Reparar × Redefinir. **Não** serve para "desinstalar".

### F2 (aberta hoje) · Zip and unzip files · **só em inglês (en-US), NÃO é pt-BR**
- URL aberta: https://support.microsoft.com/help/14200 (canônica: https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/zip-and-unzip-files). A versão pt-BR não apareceu na busca. Também apareceram versões cs-CZ, ro-RO, sv-SE e en-CA.
- O que diz:
  - Para compactar, botão direito no arquivo ou pasta > "Show more options" > "Send to" > "Compressed (zipped) folder". A pasta zipada é criada **no mesmo local e com o mesmo nome**.
  - Para extrair tudo, botão direito > "Extract All…". Para extrair um item, basta arrastá-lo para fora.
  - Arquivos já compactados, como JPEG, quase não diminuem.
  - O Windows 11 24H2 suporta ZIP, RAR, 7z e TAR.
  - Para arquivos compactados **criptografados**, a página sugere apps de terceiros (7-Zip, WinRAR).
- **Uso:** a regra está confirmada, mas a fonte não é pt-BR. O Elaborador pode usá-la como base se o revisor aceitar uma URL em inglês. Senão, as ~2 questões de .zip ficam sem base pt-BR. Nomes de menu traduzidos ("Enviar para > Pasta compactada") **não** foram vistos em página pt-BR.

### Apareceu na busca, mas não foi aberta
- https://support.microsoft.com/pt-BR/windows/experience/backup-recovery/backup-and-restore-with-file-history ("Fazer backup e restaurar com o Histórico de Arquivos"), fora do recorte da ordem.
- https://support.microsoft.com/pt-br/help/17588/windows-fix-problems-that-block-programs-being-installed-or-removed (solução de problemas de instalar/remover; o título apareceu em inglês).

### Não achei página oficial pt-BR (o Elaborador NÃO pode usar como base)
- Visão geral do Explorador de Arquivos (Acesso rápido/Início, exibição e ordenação).
- **Copiar × mover ao arrastar** (mesma unidade × outra unidade; Ctrl/Shift).
- **Lixeira**: restaurar, esvaziar, tamanho máximo. A regra Delete → Lixeira × Shift+Delete → permanente está na P1.
- **Extensões de nome de arquivo** e "mostrar extensões".
- **Desinstalar** apps.
- Atributos somente leitura/oculto.
- OneDrive Arquivos Sob Demanda.
- As buscas trouxeram só sites de terceiros (Acer, Canaltech, Tecnoblog, HP, AVG etc.), que não servem de base.

## 3. Como a Consulplan cobra este item
1. **Caso prático com personagem** que precisa fazer X no Explorador, perguntando o recurso ou atalho. Os distratores são atalhos vizinhos.
2. **Recurso nativo × programa de terceiros**: o Explorador abre .zip sem WinRAR.
3. **Nome do recurso**, com distratores de nomes plausíveis inventados.
4. **Conceitos** (gerenciador de arquivos, processo, programa em execução) em lacunas ou na afirmativa correta.

## 4. Moldes para o Elaborador (22)
Modelos: **CIS-A** = CISBAF 2025 Apoio Adm Q20; **DIV-M** = Divinópolis 2024 Calculista/Digitador Q22–23; **CIS-V** = CISBAF 2025 Assist. Adm V Q19. Todos sem gabarito oficial, só como formato. Base: P1, P4 ou F2.

| # | Formato | Regra (fonte) | Pegadinha | Modelo |
|---|---|---|---|---|
| 1 | caso prático | F2 renomeia (P1) | F3, F5, F11 | DIV-M |
| 2 | caso prático | Ctrl+Shift+N cria nova pasta (P1) | Ctrl+N, Ctrl+Shift+Esc, Alt+Enter | DIV-M |
| 3 | caso prático | Delete / Ctrl+D enviam à Lixeira (P1) | Shift+Delete (permanente) | DIV-M |
| 4 | INCORRETA | Shift+Delete exclui **sem** passar pela Lixeira (P1) | afirmar que vai para a Lixeira. O atalho já está no app: mudar o ângulo | DIV-M |
| 5 | "atalho descrito corretamente" | Alt+Enter mostra as propriedades do item (P1) | Alt+P × Alt+Shift+P | DIV-M |
| 6 | caso prático (caminho) | Alt+D seleciona a barra de endereços; Alt+seta para cima sobe um nível (P1) | Alt+seta para a esquerda (voltar) | DIV-M |
| 7 | caso prático (pesquisa) | Ctrl+F / F3 vão para a pesquisa (P1) | Ctrl+E (não confirmado em P1), Ctrl+P | DIV-M |
| 8 | lacunas | Ctrl+X recorta, Ctrl+C copia, Ctrl+V cola (P1) | recortar × copiar invertidos | CIS-V |
| 9 | caso prático | Ctrl+Z desfaz / Ctrl+Y refaz após mover por engano (P1) | Ctrl+Y × Ctrl+Z | DIV-M |
| 10 | caso prático | Win+E abre o Explorador (P1) | Win+R, Win+X | DIV-M |
| 11 | caso prático | Ctrl+A seleciona todos os itens da pasta (P1) | Ctrl+S, Shift+A | DIV-M |
| 12 | recurso nativo × terceiros | o Windows cria e extrai .zip pelo próprio Explorador (F2, en-US) | "só com WinRAR"; antivírus | CIS-A |
| 13 | afirmativa correta (.zip) | a pasta zipada é criada no mesmo local e com o mesmo nome; "Extrair Tudo" (F2) | "substitui o original"; "fica na Lixeira" | CIS-A |
| 14 | INCORRETA (.zip) | JPEG quase não reduz ao zipar (F2) | "toda compactação reduz pela metade" | CIS-A |
| 15 | caso prático (programas) | apps instalados ficam em Configurações > Aplicativos (P4) | "Configurações > Sistema > Armazenamento"; "Personalização" | DIV-M |
| 16 | afirmativa correta | "Reparar" e, se não resolver, "Redefinir" em Opções avançadas (P4) | inverter a ordem; "formatar" | CIS-V |
| 17 | caso prático | Painel de Controle > Programas > Programas e Recursos > Reparar/Alterar (P4) | "Sistema e Segurança > Backup" | DIV-M |
| 18 | conceito: arquivo × pasta × programa | o "gerenciador de arquivos" organiza arquivos e pastas; programa em execução = processo (formato CIS-V; base P1 só para Explorador) | trocar processo × pasta | CIS-V |
| 19 | caso prático | Ctrl+roda do mouse muda o tamanho dos ícones (exibição) (P1) | Alt+roda, Ctrl+mais | DIV-M |
| 20 | caso prático | Ctrl+Shift+E expande as pastas no painel de navegação (P1) | Ctrl+E | DIV-M |
| 21 | "nome do recurso" | Fixar na barra de tarefas (formato DIV-M Q23; já está no app em Windows: só como distrator) | "Inicializar na barra" | DIV-M |
| 22 | INCORRETA (mistura) | F2, F3, Ctrl+Shift+N e Alt+Enter, com uma função trocada (P1) | uma função trocada | DIV-M |

**Lacunas para a distribuição da ordem:**
- **Extensões** (~5): sem página pt-BR aberta. Só podem entrar se o Elaborador ou o revisor achar uma fonte oficial.
- **Copiar × mover ao arrastar entre unidades:** sem fonte.
- **Desinstalar:** sem fonte. Usar P4 para "onde ficam os apps" e "Reparar/Redefinir".
- **Inferência:** com P1, P4 e F2 dá para chegar a cerca de 20 questões, com peso maior no Explorador.

## 5. Não consegui
- As páginas pt-BR da Microsoft sobre Explorador, Lixeira, extensões, compactação e desinstalar **não apareceram** nas 3 buscas desta rodada. Não montei URLs de outro idioma para chegar ao pt-BR.

## Já usado
(vazio)
