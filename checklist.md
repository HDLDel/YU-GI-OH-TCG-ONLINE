# Visual Refactoring Checklist - EDOPro

> **Objetivo**: Modernizar a interface do EDOPro passando de visual "arcaico" a um design contemporâneo, com refatoração de código e não apenas skins.

---

## 📊 **Fase 1: Mapeamento e Análise**

### 1.1 **Inventário Visual**
- [ ] Capturar screenshots de todas as telas do jogo
- [ ] Listar cada janela/menus visível
- [ ] Identificar todos os componentes GUI em uso
- [ ] **Fotographar telas críticas para futura referência e comparação posterior**

> **⚠️ Observação Importante:** Como o assistente atual não consegue visualizar imagens, screenshots devem ser descritas em texto para análise dos itens abaixo. Exemplo: "Print da tela principal: fundo preto, fonte Arial 12pt, botão Novo Jogo em destaque".

### 1.2 **Componentes Identificados**
- [ ] Menu principal (`menu_handler`)
- [ ] Modo single player (`single_mode`)
- [ ] Lobby multiplayer (`server_lobby`)
- [ ] Construção de deck (`deck_manager`, `deck_builder`)
- [ ] Tela de batalha/campo de jogo
- [ ] Janelas de configurações (`settings_window`)
- [ ] WindBot panel (`windbot`)
- [ ] Discord Rich Presence (`discord_wrapper`)

### 1.3 **Estado Atual Documentado**
- [ ] Paleta de cores atual (valores existentes ou HEX/RGB se conhecidos)
- [ ] Fontes utilizadas (nome, tamanho, estilo)
- [ ] Ícones e texturas atuais (quantidade e localização)
- [ ] Componentes Irrlicht em uso (`CGUI*`, `CXMLRegistry`)

---

## 🎨 **Fase 2: Design System**

### 2.1 **Paleta de Cores**
- [ ] Definir 6 cores principais (com valores HEX/RGB se possível)
- [ ] 2 cores de destaque/accent
- [ ] Cores de fundo para diferentes estados (normal, hover, selected)
- [ ] Cores para texto (principal, secundário, desabilitado)
- [ ] Cores para sucesso/erro/aviso

### 2.2 **Tipografia**
- [ ] Selecionar fonte(s) para UI (não monospace, legível em pequenos tamanhos)
- [ ] Tamanhos de texto (headings, body, captions - em pixels ou pontos)
- [ ] Altura de linha (line height) adequada para leitura
- [ ] Suporte a caracteres especiais de Yu-Gi-Oh (pontos de interrogação, setas, símbolos)

### 2.3 **Componentes Padrão**
- [ ] Botão (estados: normal, hover, pressionado, disabled - com descrição visual)
- [ ] Janela/título bar (com arrastar, botão de fechar/minimizar)
- [ ] ComboBox (com busca se possível, lista rolável)
- [ ] Checkbox e Radio Buttons (estados claro/selecionado)
- [ ] Progress Bar (valor mínimo, máximo, atual)
- [ ] Lista de rolagem (scroll) com indicador de posição
- [ ] Campo de texto (borda, placeholder, limite de caracteres)

### 2.4 **Espaçamento e Layout**
- [ ] Sistema de grid ou spacing consistente entre elementos
- [ ] Padding interno dos componentes (espaço entre conteúdo e borda)
- [ ] Margem entre elementos e entre janelas
- [ ] Altura mínima/ Máxima de janelas (para evitar sobreposição)

---

## 🛠️ **Fase 3: Refatoração de Código**

### 3.1 **Componentes GUI Base**

#### 3.1.1 **CGUISkinSystem** (Coração do sistema)
- [ ] Reestruturar `CConfigMap`, `CGUIProgressBar` (verificar se há duplicata)
- [ ] Refatorar `CImageGUISkin` (system de skins - deixar consistente naming)
- [ ] Atualizar `CXMLRegistry` (registro de elementos - garantir que todos estejam listados)
- [ ] Modernizar `CGUISkinSystem.cpp` (lógica principal - remover código legado)

#### 3.1.2 **Componentes Individuais**
- [ ] `CGUICustomCheckBox` - checkbox moderno com estados visuais
- [ ] `CGUICustomComboBox` - combobox com busca (se possível) e lista rolável
- [ ] `CGUICustomContextMenu` - menu de contexto com atalhos
- [ ] `CGUICustomTabControl` - abas renovadas com indicador de ativação
- [ ] `CGUICustomTable` - tabela de cartas com linhas alternadas
- [ ] `CGUICustomText` - campos de texto com validação
- [ ] `CGUIFileSelectListBox` - seletor de arquivos com preview
- [ ] `CGUIImageButton` - botões com ícones consistentes
- [ ] `CGUITTFont` - renderização de fonte TrueType/Outline

#### 3.1.3 **Novos Componentes**
- [ ] Botão com estados visuais completos (normal/hover/pressed/disabled com imagens ou desenho)
- [ ] Componente de notificação/toast (temporário, auto-dismiss)
- [ ] Indicador de conexão/estado (online/offline, conectando, desconectado)
- [ ] Barra de progresso de duel (tempo restante, vida de monstros)

### 3.2 **Redesenho de Telas Existentes**

#### 3.2.1 **menu_handler.cpp/h**
- [ ] Modernizar main menu (layout limpo, sem sobreposição de elementos)
- [ ] Atualizar submenus (hierarquia clara, navegação intuitiva)
- [ ] Novos ícones e layout (consistente com design system)

#### 3.2.4 **single_mode.cpp/h**
- [ ] Renovar tela single player (fundo, botões, seleção de modo)
- [ ] Atualizar seleção de modos de jogo ( checkboxes/radios claros)
- [ ] Novos botões de ação (with Estados visuais)

#### 3.2.3 **server_lobby.cpp/h**
- [ ] Modernizar lista de salas (colunas responsivas, filtros)
- [ ] Atualizar filtros e busca (campo de texto com debounce)
- [ ] Renovar informações do room (lado direito - ping, players, mapa)
- [ ] Novo design para criação de room (formulário organizado)

#### 3.2.4 **settings_window.cpp/h**
- [ ] Layout mais organizado (agrupamento por categorias)
- [ ] Agrupamento lógico de opções (tabs ou fieldsets)
- [ ] Toggles e checkboxes visuais (estados claros)
- [ ] Seções colapsáveis se necessário (acordeon pattern)

#### 3.2.5 **windbot.cpp/h**
- [ ] Modernizar painel WindBot (limpeza, organização)
- [ ] Atalhos visuais (ícones ao lado de comandos)
- [ ] Design limpo para ferramentas (sem bagun visual)

### 3.3 **Nova Estrutura de Dados Visuais**
- [ ] Definir `z-index` para camadas (header > content > footer, ou hierarquia similar)
- [ ] Sistema de foco (focus management - quale elemento tem foco ativo)
- [ ] Estados de interação (hover, active, disabled - com mudanças visuais consistentes)
- [ ] Animações simples (fade, slide) - opcional, mas devem ser leves

### 3.4 **Compatibilidade**
- [ ] Manter leitura de banlists `.conf` (formato antigo e novo)
- [ ] Manter rede multiplayer funcional (não quebrar conexões)
- [ ] Manter salvamento de configurações (preferences .conf ou .json)
- [ ] Manter compatibilidade com Windows/Linux/Mac (fontes disponíveis, tamanhos)

---

## 🧪 **Fase 4: Testes e Validação**

### 4.1 **Testes Visuais**
- [ ] Testar em resolução HD (1280x720) - itens críticos visíveis
- [ ] Testar em FullHD (1920x1080) - padrão recomendado
- [ ] Testar em 4K (se suportado - itens escalam corretamente)
- [ ] Verificar escalabilidade dos elementos (texto e ícones não ficam borrados)

### 4.2 **Funcionalidade**
- [ ] Criar deck ainda funciona (testar com diversas quantidades de cartas)
- [ ] Lobby multiplayer ainda conecta (testar host e join)
- [ ] Banlists carregam corretamente (formato .conf, .json)
- [ ] Salvamento de configurações persiste (arquivo não corrompe)
- [ ] Atalhos de teclado ainda funcionam (todos os atalhos mapeados)

### 4.3 **Usabilidade**
- [ ] Novos jogadores conseguem navegar sem tutorial extensivo (intuitividade)
- [ ] Textos são legíveis em todas as resoluções testadas
- [ ] Cores têm contraste adequado (ração mínima 4.5:1 para texto)
- [ ] Componentes são intuitivos (ícone + texto ou tooltip explicativo)

---

## 📝 **Fase 5: Documentação**

### 5.1 **Design System Documentado**
- [ ] Paleta de cores com valores HEX/RGB (documento separado ou sezione no checklist)
- [ ] Especificações de tipografia (fonte, tamanho, linha height, weight)
- [ ] Componentes com exemplos visual (prints ou descrições detalhadas)
- [ ] Guidelines de uso (quando usar cada componente, variações permitidas)

### 5.2 **Código Documentado**
- [ ] Comments atualizados nos arquivos refatorados (explicando mudanças visuais)
- [ ] Documentação de como adicionar novos componentes (guia passo a passo)
- [ ] Guia de como criar novas skins no futuro (estrutura de pastas, naming)
- [ ] README atualizado com mudanças visuais (screenshots antes/depois)

### 5.3 **Roadmap**
- [ ] Prioridades da refatoração (o que vem primeiro, o que pode esperar)
- [ ] Versões planejadas (v4.1, v5.0, roadmap público ou interno)
- [ ] Próximos passos após esta fase (backlog de itens)

---

## ⚡ **Quick Start: Primeiro Componente**

### **Para começar agora:**

1. **Abra** `gframe/CGUISkinSystem/CGUISkinSystem.cpp`
2. **Identifique** a função que desenha um botão (buscar `CGUIButton` ou similar)
3. **Mude** uma cor ou propriedade visual (cor de fundo, border, sombra)
4. **Compile** e teste no jogo ( `meson setup/build/ninja` ou build system do projeto)
5. **Itere** até ficar satisfeito (registre mudanças no checklist)

**Arquivo de teste:** Comece por `CGUICustomCheckBox/` - é o componente mais simples e usado (checkbox simples com 3 estados).

> **Dica:** Comece por componentes que mais aparecem no jogo: botões de menu, checkboxes de opções, e campos de texto.

---

## 🏷️ **Tags/Prioridades**

- `🔴 CRÍTICO`: Quebra de funcionalidade se não fizer (jogo quebra, não abre, salva errado)
- `🟡 ALTA`: Impacto visual significativo (tela principal, uso diário)
- `🟢 MEDIA`: Melhora estética (componentes secundários, detalhes)
- `🟢 BAIXA`: Detalhes finos, polimento (ânimações, efeitos opcionais)

---

> **Nota**: Este checklist é um documento vivo. Marque itens conforme avança e adicione novos conforme descobre áreas que precisam de refatoração.
> **Fluxo de trabalho:** Descreva screenshots em texto → Marque items correspondentes → Atualize prioridades → Documente mudanças no README.

---

## 📸 **Como Usar Com Screenshots (Fluxo de Trabalho)**

Como o assistente não visualiza imagens automaticamente, siga este fluxo:

1. **Tire prints** de todas as telas do EDOPro
2. **Descreva em texto** o que vê em cada print (use o formato do item 1.1)
3. **Envie as descrições** para o assistente analisar e marcar items do checklist
4. **O assistente atribui prioridades** (CRÍCIO/ALTA/MEDIA/BAIXA) baseando-se nas descrições
5. **Registre observações** no checklist ou em documento separado

**Exemplo de descrição:**
```
# Tela Principal (menu_handler)

O que viu:
- Fundo: gradiente de azul escuro para preto (#0b0b0b -> #000000)
- Fonte do título: "Yu-Gi-Oh TCG-ONLINE", branco, tamanho 24px, negrito
- Botões: 3 botoes ("Jogar Online", "Single Player", "Configurações"), centralizados
- Ícones: 4 ícones de cartas pequenas no topo esquerdo
- Barra de status: barra inferior preta com informações de versão

Observações:
- Fonte muito pequena para resolução 1920x1080 (néessita aumento)
- Cores contrastam bem, mas ícones estão slightly desalinhados (2px deslocamento)
```

Com essas descrições, eu consigo ajudar a marcar os items corretamente! 👍