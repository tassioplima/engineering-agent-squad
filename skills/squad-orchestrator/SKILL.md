---
name: squad-orchestrator
description: >-
  Orquestra o time permanente de agentes especialistas (Executive Board pro, Engineering Board flash/flash_lite,
  Quality Assurance Sub-Board liderada pelo chief-qa-officer e, em jogos/XR, o Game Development Board) em ondas
  sem conflito, detectando automaticamente projetos de jogo e consultando/atualizando a memória evolutiva de
  projetos em references/memory.md.
---

# Squad Orchestrator Playbook (v3.0)

Use este playbook para coordenar o **Executive Board**, o **Engineering Execution Board**, a **Quality Assurance Sub-Board** e — quando o projeto for um jogo ou app XR — o **Game Development Board**.

## 1. Consulte a Memória Antes de Começar
Leia [references/memory.md](./references/memory.md) para reaproveitar padrões de arquitetura, hardening OWASP, estratégias de QA, lições de game dev e lições aprendidas de projetos anteriores.

## 2. Detecte o Tipo de Projeto
- **Software** (web, API, mobile, serviços): Executive + Engineering + Quality Sub-Board (frentes de software).
- **Jogo / XR**: se existir `project.godot`, `ProjectSettings/ProjectVersion.txt` + `Assets/` (Unity), `*.uproject` (Unreal), sinais OpenXR (`openxr_loader`, `xrCreateInstance`, `com.oculus.intent.category.VR`) ou `package.json` com `three`/`phaser`/`@babylonjs/core`/`pixi.js`/`playcanvas` → ative também o **Game Development Board** e siga a skill [`game-dev-board`](../game-dev-board/SKILL.md). O gate final usa [`game-quality-gate`](../game-quality-gate/SKILL.md).

## 3. Escolha o Modelo Certo por Papel
No Antigravity o tier é o `Model` do subagente; no Claude Code os mesmos agentes vêm com `model: opus | sonnet | haiku` (`pro → opus`, `flash → sonnet`, `flash_lite → haiku`).
- **Executive Board (`pro`)**: `principal-architect-advisor`, `principal-ui-ux-advisor`, `owasp-security-specialist`, `principal-code-reviewer`, `chief-qa-officer`.
- **Engineering Board (`flash` / `flash_lite`)**: `backend-engineer`, `frontend-engineer`, `android-engineer` (`flash`); `forensic-ops-analyst` (`flash_lite`).
- **Quality Sub-Board (reporta ao `chief-qa-officer`)**: `qa-security-engineer` (`pro`); `qa-unit-component-engineer`, `qa-api-contract-engineer`, `qa-frontend-e2e-engineer`, `qa-mobile-android-ios-engineer`, `qa-performance-engineer`, `qa-automation-engineer` (`flash`); em jogos: `qa-game-playtest-engineer`, `qa-game-performance-engineer`, `qa-xr-comfort-engineer`, `qa-game-balance-engineer`, `qa-game-compliance-engineer` (`flash`).
- **Game Development Board**: `game-director`, `principal-game-architect`, `principal-game-feel-advisor` (`pro`); `gameplay-engineer`, `graphics-rendering-engineer`, `xr-engineer`, `game-physics-engineer`, `game-audio-engineer`, `game-ai-engineer`, `technical-artist` (`flash`).
- Verificação visual em navegador/dispositivo não é um agente separado: use as ferramentas de browser/ADB do runtime dentro do agente dono da frente (ex.: `qa-frontend-e2e-engineer`, `qa-mobile-android-ios-engineer`).

## 4. Orquestração em Ondas (Zero Conflito + Shift-Left QA)
- **Onda 1 (Descoberta, Arquitetura & Shift-Left)**: Advisors `pro` geram especificações em `scratch/` (ou `docs/adr/`) + `chief-qa-officer` (`pro`) define a matriz de risco e estratégia de testes + `forensic-ops-analyst` (`flash_lite`) coleta logs/estado. Em jogos: `game-director` (pilares, core loop, cut list), `principal-game-architect` (engine, loop, budgets) e `principal-game-feel-advisor` (Feel Spec, a11y).
- **Onda 2 (Execução Paralela)**: Engenheiros `flash` + Ops `flash_lite` implementam em paralelo com **posse exclusiva de arquivos** (cenas/prefabs/blueprints binários com um único dono por onda).
- **Onda 3 (Integração, Quality Sub-Board & Release Gate)**: Integrador (`flash`) liga módulos -> `chief-qa-officer` (`pro`) aciona em paralelo os QA Engineers aplicáveis (Unit/Component, API, Frontend E2E, Mobile Android/iOS, Security, Performance e, em jogos, Playtest, Game Performance, XR Comfort, Balance, Compliance) -> `owasp-security-specialist` + `principal-code-reviewer` (`pro`) -> `chief-qa-officer` consolida evidências e emite `GO` / `CONDITIONAL GO` / `NO-GO`.

## 5. Atualize a Memória ao Encerrar
Adicione novas lições genéricas e reutilizáveis (NUNCA segredos, dados de testers ou dados pessoais) em [references/memory.md](./references/memory.md).
