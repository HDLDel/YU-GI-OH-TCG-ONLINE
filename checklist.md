# Visual Refactoring Checklist - EDOPro

> **Objetivo**: Modernizar a interface do EDOPro passando de visual "arcaico" a um design contemporâneo, com refatoração de código e não apenas skins.

---

## 📊 **Fase 1: Mapeamento e Análise**

### 1.1 **Inventário Visual**
- [ ] Capturar screenshots de todas as telas do jogo
- [ ] Listar cada janela/menus visível
- [ ] Identificar todos os componentes GUI em uso
- [ ] Fotographar telas críticas para comparação futura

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
- [ ] Paleta de cores atual (valores existentes)
- [ ] Fontes utilizadas
- [ ] Ícones e texturas atuais
- [ ] Componentes Irrlicht em uso (`CGUI*`, `CXMLRegistry`)

---

## 🎨 **Fase 2: Design System**

### 2.1 **Paleta de Cores**
- [ ] Definir 6 cores principais
- [ ] 2 cores de destaque/accent
- [ ] Cores de fundo para diferentes estados
- [ ] Cores para texto (principal, secundário, desabilitado)
- [ ] Cores para sucesso/erro/aviso

### 2.2 **Tipografia**
- [ ] Selecionar fonte(s) para UI (não monospace)
- [ ] Tamanhos de texto (headings, body, captions)
- [ ] Altura de linha (line height)
- [ ] Suporte a caracteres especiais de Yu-Gi-Oh

### 2.3 **Componentes Padrão**
- [ ] Botão (estados: normal, hover, pressionado, disabled)
- [ ] Janela/título bar (com arrastar)
- [ ] ComboBox (com busca se possível)
- [ ] Checkbox e Radio Buttons
- [ ] Progress Bar
- [ ] Lista de rolagem (scroll)
- [ ] Campo de texto

### 2.4 **Espaçamento e Layout**
- [ ] Sistema de grid ou spacing consistente
- [ ] Padding interno dos componentes
- [ ] Margem entre elementos
- [ ] Altura mínima/ Máxima de janelas

---

## 🛠️ **Fase 3: Refatoração de Código**

### 3.1 **Componentes GUI Base**

#### 3.1.1 **CGUISkinSystem** (Coração do sistema)
- [ ] Reestruturar `CConfigMap`, `CGUIProgressBar`, `CGUIProgressBar`
- [ ] Refatorar `CImageGUISkin` (system de skins)
- [ ] Atualizar `CXMLRegistry` (registro de elementos)
- [ ] Modernizar `CGUISkinSystem.cpp` (lógica principal)

#### 3.1.2 **Componentes Individuais**
- [ ] `CGUICustomCheckBox` - checkbox moderno
- [ ] `CGUICustomComboBox` - combobox com busca
- [ ] `CGUICustomContextMenu` - menu de contexto
- [ ] `CGUICustomTabControl` - abas renovadas
- [ ] `CGUICustomTable` - tabela de cartas
- [ ] `CGUICustomText` - campos de texto
- [ ] `CGUIFileSelectListBox` - seletor de arquivos
- [ ] `CGUIImageButton` - botões com ícones
- [ ] `CGUITTFont` - renderização de fonte

#### 3.1.3 **Novos Componentes**
- [ ] Botão com estados visuais completos
- [ ] Componente de notificação/toast
- [ ] Indicador de conexão/estado
- [ ] Barra de progresso de duel

### 3.2 **Redesenho de Telas Existentes**

#### 3.2.1 **menu_handler.cpp/h**
- [ ] Modernizar main menu
- [ ] Atualizar submenus
- [ ] Novos ícones e layout

#### 3.2.4 **single_mode.cpp/h**
- [ ] Renovar tela single player
- [ ] Atualizar seleção de modos de jogo
- [ ] Novos botões de ação

#### 3.2.3 **server_lobby.cpp/h**
- [ ] Modernizar lista de salas
- [ ] Atualizar filtros e busca
- [ ] Renovar informações do room (lado direito)
- [ ] Novo design para criação de room

#### 3.2.4 **settings_window.cpp/h**
- [ ] Layout mais organizado
- [ ] Agrupamento lógico de opções
- [ ] Toggles e checkboxes visuais
- [ ] Seções colapsáveis se necessário

#### 3.2.5 **windbot.cpp/h**
- [ ] Modernizar painel WindBot
- [ ] Atalhos visuais
- [ ] Design limpo para ferramentas

### 3.3 **Nova Estrutura de Dados Visuais**
- [ ] Definir `z-index` para camadas
- [ ] Sistema de foco (focus management)
- [ ] Estados de interação (hover, active, disabled)
- [ ] Animações simples (fade, slide) - opcional

### 3.4 **Compatibilidade**
- [ ] Manter leitura de banlists `.conf`
- [ ] Manter rede multiplayer funcional
- [ ] Manter salvamento de configurações
- [ ] Manter compatibilidade com Windows/Linux/Mac

---

## 🧪 **Fase 4: Testes e Validação**

### 4.1 **Testes Visuais**
- [ ] Testar em resolução HD (1280x720)
- [ ] Testar em FullHD (1920x1080)
- [ ] Testar em 4K (se suportado)
- [ ] Verificar escalabilidade dos elementos

### 4.2 **Funcionalidade**
- [ ] Criar deck ainda funciona
- [ ] Lobby multiplayer ainda conecta
- [ ] Banlists carregam corretamente
- [ ] Salvamento de configurações persiste
- [ ] Atalhos de teclado ainda funcionam

### 4.3 **Usabilidade**
- [ ] Novos jogadores conseguem navegar
- [ ] Textos são legíveis
- [ ] Cores têm contraste adequado
- [ ] Componentes são intuitivos

---

## 📝 **Fase 5: Documentação**

### 5.1 **Design System Documentado**
- [ ] Paleta de cores com valores HEX/RGB
- [ ] Especificações de tipografia
- [ ] Componentes com exemplos visual
- [ ] Guidelines de uso

### 5.2 **Código Documentado**
- [ ] Comments atualizados nos arquivos refatorados
- [ ] Documentação de como adicionar novos componentes
- [ ] Guia de como criar novas skins no futuro
- [ ] README atualizado com mudanças visuais

### 5.3 **Roadmap**
- [ ] Prioridades da refatoração
- [ ] Versões planejadas (v4.1, v5.0, etc.)
- [ ] Próximos passos após esta fase

---

## ⚡ **Quick Start: Primeiro Componente**

### **Para começar agora:**

1. **Abra** `gframe/CGUISkinSystem/CGUISkinSystem.cpp`
2. **Identifique** a função que desenha um botão
3. **Mude** uma cor ou propriedade visual
4. **Compile** e teste no jogo
5. **Itere** até ficar satisfeito

**Arquivo de teste:** Comece por `CGUICustomCheckBox/` - é o componente mais simples e usado.

---

## 🏷️ **Tags/Prioridades**

- `🔴 CRÍTICO`: Quebra de funcionalidade se não fizer
- `🟡 ALTA`: Impacto visual significativo
- `🟢 MEDIA`: Melhora estética
- `🟢 BAIXA`: Detalhes finos, polimento

---

> **Nota**: Este checklist é um documento vivo. Marque itens conforme avança e adicione novos conforme descobre áreas que precisam de refatoração.