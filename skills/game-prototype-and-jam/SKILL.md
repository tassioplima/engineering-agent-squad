---
name: game-prototype-and-jam
description: >-
  Protótipos rápidos e game jams com o Game Development Board: protótipo descartável de ~1 hora que
  responde a uma pergunta e termina em BRIEF.md com KEEP/KILL/RETUNE, orçamento de escopo e cut list
  contra o relógio, testes headless de engine que saem com código não-zero em falha, e trilhas de
  publicação em Steam e itch.io. Integra os conceitos das skills prototype-fast, game-jam,
  steam-publish, itch-publish e godot-gdscript-headless-testing.
---

# Game Prototype & Jam Playbook

Esta skill condensa, com as palavras do squad, as ideias de cinco skills de game dev do ecossistema Claude Code: **`prototype-fast`**, **`game-jam`**, **`steam-publish`**, **`itch-publish`** e **`godot-gdscript-headless-testing`**. Se essas skills estiverem instaladas no runtime, consulte-as para o passo a passo detalhado; aqui está o fluxo integrado ao board.

## 1. Protótipo Rápido (inspirado em `prototype-fast`)
Objetivo: descobrir **se uma mecânica é divertida** gastando o mínimo possível.
1. **Uma pergunta**: escreva em `BRIEF.md` a pergunta única (ex.: "Rebater com spin em VR é satisfatório sem tutorial?"). Se tem duas perguntas, são dois protótipos.
2. **Timebox ~1 hora** (até meio dia para VR/física complexa). Código descartável: sem arquitetura, sem arte final, cubos e cápsulas; o que importa é o loop de input → feedback.
3. **Critério de sucesso antes de construir**: o que observar no playtest que significaria "sim" (ex.: 3 de 5 pessoas pedem para jogar de novo).
4. **Teste com 3–5 pessoas** sem explicar nada (ou com você mesmo, honestamente, se for o único disponível — registre isso como viés).
5. **Decisão obrigatória** registrada no `BRIEF.md`:
   - `KEEP` → vira candidata a vertical slice; o protótipo é **jogado fora** e reconstruído com a arquitetura do `principal-game-architect`.
   - `RETUNE` → uma hipótese de ajuste + novo timebox.
   - `KILL` → registrar o aprendizado e seguir.

Modelo de `BRIEF.md`:
```markdown
# BRIEF — <nome do protótipo>
Pergunta: <uma pergunta de design>
Critério de sucesso: <comportamento observável>
Timebox: <início–fim>
O que foi construído: <3–5 linhas>
Observações do playtest: <fatos, não opiniões>
Decisão: KEEP | KILL | RETUNE — <por quê>
Próximo passo: <ação + dono>
```

## 2. Game Jam (inspirado em `game-jam`)
1. **Leia as regras primeiro**: tema, prazo exato (fuso!), restrições (assets próprios? engine livre? tamanho de time?), plataforma de entrega e formato (HTML5 costuma receber mais jogadas).
2. **Orçamento de escopo contra o relógio**: divida o tempo total em ~40% core loop jogável, ~25% conteúdo, ~20% polimento/juice/áudio, **~15% reservado para build, upload e página** — esse último bloco é intocável.
3. **Cut list desde a hora zero** (`MUST` / `SHOULD` / `COULD`): um jogo pequeno e completo vence um jogo grande e quebrado. Ao passar da metade do prazo sem core loop jogável, corte até ter.
4. **Build cedo e sempre**: gere o build de entrega já no primeiro dia e teste-o fora do editor (navegador limpo, outra máquina). Bugs de exportação descobertos na última hora são a maior causa de entrega perdida.
5. **Checklist pré-envio**: build abre fora do editor, controles explicados na página, sem tela preta inicial, áudio inicia após gesto do usuário (Web), créditos/licenças de assets, screenshots/GIF, upload concluído **antes** do prazo final.

## 3. Testes Headless de Engine (inspirado em `godot-gdscript-headless-testing`)
Regra do squad: **todo runner de testes deve sair com código ≠ 0 em falha**, para que CI e o `chief-qa-officer` confiem no resultado.
- **Godot 4**: runner próprio estendendo `SceneTree` (ou GUT/gdUnit4) executado com `godot --headless --path . -s res://tests/run_tests.gd`; ao final, `quit(0)` se tudo passou e `quit(1)` caso contrário. Teste lógica desacoplada de nós visuais.
- **Unity**: `Unity -batchmode -nographics -projectPath . -runTests -testPlatform EditMode -testResults results.xml` (e `PlayMode` quando necessário); o processo retorna código ≠ 0 se houver falhas.
- **Unreal**: `UnrealEditor-Cmd <Projeto>.uproject -ExecCmds="Automation RunTests <Filtro>; Quit" -unattended -nullrhi -nosound` e verificar o relatório/código de saída.
- **Web (three.js/Phaser)**: lógica pura com Vitest/Jest; smoke test do canvas com Playwright (página carrega, sem erros de console, frame avança).
- **C++ nativo (OpenXR)**: GoogleTest/Catch2 via `ctest --output-on-failure` para física, regras e math, sem depender do headset.

## 4. Trilhas de Publicação
**itch.io (inspirado em `itch-publish`)** — ideal para jams e protótipos públicos:
- `butler push <pasta-do-build> <usuario>/<jogo>:<canal> --userversion <versão>` com canais por plataforma (`html5`, `windows`, `linux`, `mac`, `android`).
- HTML5: `index.html` na raiz do zip/pasta, dimensões do iframe configuradas, botão de fullscreen, SharedArrayBuffer só se a página estiver configurada para isso.
- CI: `BUTLER_API_KEY` como **segredo do CI**, nunca no repositório.

**Steam (inspirado em `steam-publish`)** — release comercial:
- App e depots no Steamworks; scripts `app_build_<appid>.vdf` / `depot_build_<depotid>.vdf` versionados **sem credenciais**; upload com `steamcmd +login <usuario> +run_app_build <script> +quit` (login/2FA feito pela pessoa responsável ou por conta de build dedicada com segredo no CI).
- Publicar em branch beta/privada primeiro, testar o download real, depois promover para `default`.
- Página **Coming Soon** publicada com antecedência (exigência de prazo da Valve), revisão da página e do build antes do lançamento, preenchimento do questionário de conteúdo (incluindo IA generativa).

Antes de qualquer publicação: `qa-game-compliance-engineer` valida licenças e divulgações, e o `chief-qa-officer` emite o gate proporcional (jam: checklist pré-envio; comercial: skill `game-quality-gate`).
