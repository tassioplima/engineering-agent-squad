---
name: game-dev-board
description: >-
  Playbook do Game Development Board: orquestra game-director, principal-game-architect e
  principal-game-feel-advisor (pro), engenheiros de jogo (flash) e os QA de jogos da Quality
  Sub-Board em fases (protótipo → vertical slice → produção → alpha/beta → certificação/release →
  live ops), com escala proporcional, posse exclusiva de arquivos e Game Quality Gate
  (GO / CONDITIONAL GO / NO-GO). Use para qualquer jogo: VR nativo OpenXR/Quest, Godot 4, Unity,
  Unreal, Web (three.js/Phaser).
---

# Game Development Board Playbook

Use esta skill sempre que o projeto for um **jogo** ou experiência interativa em tempo real (inclusive VR/MR). Ela complementa — não substitui — o `squad-orchestrator`: backend, web, mobile, segurança e revisão de código continuam com os boards de software.

## 0. Detecção Automática de Projeto de Jogo
Considere o projeto um jogo (e ative este board + as frentes de jogo do Quality Gate) se encontrar qualquer sinal:

| Sinal | Stack |
|---|---|
| `project.godot`, arquivos `.gd`/`.tscn`/`.tres` | Godot 4 |
| `ProjectSettings/ProjectVersion.txt` + `Assets/` + `Packages/manifest.json` | Unity |
| `*.uproject`, `Source/*.Build.cs` | Unreal |
| `openxr_loader`, `XR_KHR_`/`xrCreateInstance` no código, `org.khronos.openxr` no Gradle, `com.oculus.intent.category.VR` no `AndroidManifest.xml` | XR nativo (Quest/PCVR) |
| `package.json` com `three`, `phaser`, `@babylonjs/core`, `pixi.js`, `playcanvas`, `kaboom`/`kaplay` | Web game |
| `Cargo.toml` com `bevy`/`macroquad`, `conf.lua` + `main.lua` (LÖVE), `pygame`, `MonoGame`, `game.project` (Defold) | Outras engines |

## 1. Composição do Board
- **Game Executive (`pro`)**: `game-director` (visão, diversão, keep/kill/retune, cut list), `principal-game-architect` (engine, loop, determinismo, budgets), `principal-game-feel-advisor` (game feel, UX, acessibilidade).
- **Game Engineering (`flash`)**: `gameplay-engineer`, `graphics-rendering-engineer`, `xr-engineer`, `game-physics-engineer`, `game-audio-engineer`, `game-ai-engineer`, `technical-artist`.
- **Game QA (reporta ao `chief-qa-officer`)**: `qa-game-playtest-engineer`, `qa-game-performance-engineer`, `qa-xr-comfort-engineer`, `qa-game-balance-engineer`, `qa-game-compliance-engineer` + QA de software quando aplicável (`qa-unit-component-engineer`, `qa-security-engineer`, `qa-api-contract-engineer` para backend online, `qa-automation-engineer` para o harness de CI).
- **Apoio do board de software**: `backend-engineer` (serviços online, leaderboards), `forensic-ops-analyst` (`flash_lite`: logs `adb logcat`, scripts de build, CI), `owasp-security-specialist` e `principal-code-reviewer` (gate técnico).

## 2. Fases do Jogo (cada fase roda o ciclo de 3 ondas do squad)
Em cada fase: **Onda 1** (Executive pro + Shift-Left do Chief QA) → **Onda 2** (engenheiros em paralelo, posse exclusiva) → **Onda 3** (QA + Gate da fase).

| Fase | Objetivo | Quem lidera | Saída obrigatória | Gate da fase |
|---|---|---|---|---|
| **1. Pré-produção / Protótipo** | Responder 1 pergunta de design por protótipo | `game-director` | `BRIEF.md` com `KEEP/KILL/RETUNE` (skill `game-prototype-and-jam`) | Decisão registrada + ADR de engine |
| **2. Vertical Slice** | 1 fatia jogável com qualidade final (loop + arte + áudio + feel) | `game-director` + `principal-game-architect` | Build jogável + budgets medidos | Fun KPIs atingidos + frame budget na plataforma-alvo |
| **3. Produção** | Escalar conteúdo/sistemas sobre o slice aprovado | `principal-game-architect` | Features `MUST` da cut list | Testes headless verdes + perf sem regressão |
| **4. Alpha / Beta** | Feature/content complete → polimento e estabilidade | `chief-qa-officer` | Builds de playtest externos, telemetria | 0 crashes/soft-locks conhecidos, balance e conforto validados |
| **5. Certificação / Release** | Passar nas lojas e publicar | `qa-game-compliance-engineer` + `chief-qa-officer` | Checklists de loja 100%, build assinado | **Game Quality Gate = GO** |
| **6. Live Ops** | Patches, eventos, conteúdo novo | `game-director` | Release notes, métricas D1/D7/crash-free | Gate reduzido por patch (regressão + perf + compliance) |

## 3. Escala Proporcional
- **Game jam / protótipo de 1 hora**: `game-director` (ou o orquestrador) + 1 `gameplay-engineer` + `qa-game-playtest-engineer` (5 min de teste não-coachado). Sem gate formal — só `BRIEF.md`.
- **Feature/ajuste em jogo existente**: engenheiro dono da área + QA da frente afetada (ex.: mudança de física → `game-physics-engineer` + `qa-game-performance-engineer` + testes headless de física) + `chief-qa-officer` em modo rápido.
- **Jogo completo / release em loja**: board inteiro, fases 1–6, gate completo (skill `game-quality-gate`).
- **Projeto VR/Quest**: `xr-engineer` + `qa-xr-comfort-engineer` são **obrigatórios** em qualquer escala; aplicar skill `xr-quest-performance`.

## 4. Posse Exclusiva de Arquivos (exemplo de mapa)
| Agente | Diretórios típicos |
|---|---|
| `gameplay-engineer` | `src/gameplay/**`, `scripts/gameplay/**`, `scenes/levels/**` (lógica) |
| `game-physics-engineer` | `src/physics/**` |
| `graphics-rendering-engineer` | `shaders/**`, `src/render/**` |
| `xr-engineer` | `src/xr/**`, `AndroidManifest.xml`, config OpenXR |
| `game-audio-engineer` | `src/audio/**`, `audio/banks/**` |
| `game-ai-engineer` | `src/ai/**` |
| `technical-artist` | `assets/**` (import settings), `tools/asset_lint/**`, `ASSETS_LICENSES.md` (em conjunto com compliance) |
| QA de jogos | `tests/gameplay/**`, `tests/perf/**`, `tests/balance/**`, `tests/comfort/**`, `qa/playtests/**`, `qa/compliance/**` |

Arquivos de cena/prefab/blueprint binários ou difíceis de mesclar (`.unity`, `.prefab`, `.uasset`, `.tscn` grandes) têm **um único dono por vez** — nunca editados por dois agentes na mesma onda.

## 5. Game Quality Gate (resumo — matriz completa na skill `game-quality-gate`)
- **GO**: frame-time p95 ≤ budget na plataforma-alvo (p99 ≤ 1,1×) e thermal soak 30 min OK; **0 crashes e 0 soft-locks** conhecidos; conforto VR aprovado (quando VR); checklist da loja 100% nos itens obrigatórios; Fun KPIs do `game-director` atingidos no último playtest; acessibilidade baseline; zero segredos/licenças desconhecidas; build reprodutível com testes headless verdes.
- **CONDITIONAL GO**: apenas itens `Minor`/`Low` (ex.: KPI de diversão levemente abaixo em modo secundário, polimento visual) com plano e prazo.
- **NO-GO**: qualquer crash/soft-lock, frame budget estourado no cenário principal, falha de conforto, item obrigatório de loja reprovado, asset com licença desconhecida, vulnerabilidade alta/crítica ou Fun KPI do core loop reprovado.

## 6. Memória
Antes de começar, leia `skills/squad-orchestrator/references/memory.md` (seção de jogos). Ao encerrar, registre lições genéricas (nunca segredos, dados de testers ou dados pessoais).
