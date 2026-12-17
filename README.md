# Engineering Agent Squad (v3.0.0)

> **Multi-Agent Software Engineering, Game Development & Quality Assurance Governance Plugin for Google Antigravity and Claude Code**
> *(Arquitetura permanente de 31 agentes especialistas com Executive Board, Engineering Board, Quality Assurance Sub-Board liderada pelo Chief QA Officer e Game Development Board para jogos e XR — Godot 4, Unity, Unreal, C++/OpenXR (Meta Quest) e Web/three.js/Phaser)*

Explorador interativo da arquitetura: [`docs/index.html`](docs/index.html) (arquivo autocontido — abra no navegador).

---

## Macro Architecture / Arquitetura Macro

```mermaid
flowchart TD
    ORCH["Main Orchestrator (3-Wave Zero-Conflict Execution + Game Project Auto-Detection)"]

    subgraph EXEC["1. Executive & Architecture Board (pro)"]
        ARCH["principal-architect-advisor"]
        UIUX["principal-ui-ux-advisor"]
        OWASP["owasp-security-specialist"]
        REV["principal-code-reviewer"]
        CQA["chief-qa-officer (Release Gate: GO / NO-GO)"]
    end

    subgraph ENG["2. Engineering Execution Board (flash / flash_lite)"]
        BE["backend-engineer"]
        FE["frontend-engineer"]
        AND["android-engineer"]
        OPS["forensic-ops-analyst (flash_lite)"]
    end

    subgraph GEXEC["4. Game Development Board — Executive (pro)"]
        GDIR["game-director (fun, keep/kill/retune, cut list)"]
        GARCH["principal-game-architect"]
        GFEEL["principal-game-feel-advisor"]
    end

    subgraph GENG["5. Game Development Board — Engineering (flash)"]
        GP["gameplay-engineer"]
        GFX["graphics-rendering-engineer"]
        XR["xr-engineer (OpenXR / Quest)"]
        PHY["game-physics-engineer"]
        AUD["game-audio-engineer"]
        GAI["game-ai-engineer"]
        TA["technical-artist"]
    end

    subgraph QSB["3. Quality Assurance Sub-Board (Reports to Chief QA)"]
        QU["qa-unit-component-engineer"]
        QA["qa-api-contract-engineer"]
        QF["qa-frontend-e2e-engineer"]
        QM["qa-mobile-android-ios-engineer"]
        QS["qa-security-engineer (pro)"]
        QP["qa-performance-engineer"]
        QAUTO["qa-automation-engineer"]
        QGP["qa-game-playtest-engineer"]
        QGPERF["qa-game-performance-engineer"]
        QXR["qa-xr-comfort-engineer"]
        QBAL["qa-game-balance-engineer"]
        QCOMP["qa-game-compliance-engineer"]
    end

    ORCH --> EXEC
    ORCH --> ENG
    ORCH -->|"game / XR detected"| GEXEC
    GEXEC --> GENG
    ORCH --> CQA
    CQA <--> EXEC
    CQA <--> GEXEC
    CQA --> QSB
```

---

## 31 Permanent Specialist Agents

### A. Executive & Architecture Board (`Model: "pro"`)
| Agent | Focus |
|---|---|
| `principal-architect-advisor` | System architecture, API/JSON contracts, databases, resilience |
| `principal-ui-ux-advisor` | Visual systems, UX, accessibility, responsive layouts (Desktop + 375px) |
| `owasp-security-specialist` | Offensive & defensive audits (OWASP Top 10, ASVS, API Security, MASVS) |
| `principal-code-reviewer` | Final code review, API-UI contract integrity, GitFlow & release readiness |
| `chief-qa-officer` | Head of Quality: Shift-Left strategy, project-type detection, orchestrates the Quality Sub-Board, validates all agents, issues `GO / CONDITIONAL GO / NO-GO` (incl. Game Quality Gate) |

### B. Engineering Execution Board (`Model: "flash"` / `"flash_lite"`)
| Agent | Focus | Model |
|---|---|---|
| `backend-engineer` | Backend modules, APIs, resilient persistence & integrations | `flash` |
| `frontend-engineer` | Modern, responsive, zero-XSS UI implementation | `flash` |
| `android-engineer` | Native Android / Jetpack Compose / ADB apps (pairs with `xr-engineer` for OpenXR) | `flash` |
| `forensic-ops-analyst` | Log forensics, DevOps scripts, `.gitignore`, CI, documentation | `flash_lite` |

### C. Quality Assurance Sub-Board (Reports to `chief-qa-officer`)
| Agent | Quality Discipline | Model |
|---|---|---|
| `qa-unit-component-engineer` | Unit, Component & Integration tests, TDD/BDD, BVA, mocks/fakes, mutation thinking | `flash` |
| `qa-api-contract-engineer` | REST/GraphQL/gRPC, OpenAPI/JSON Schema/Pact, idempotency, negative payloads | `flash` |
| `qa-frontend-e2e-engineer` | Playwright/Cypress E2E, cross-browser, 375px mobile, WCAG 2.1 AA, zero-flakiness | `flash` |
| `qa-mobile-android-ios-engineer` | Android (Espresso/Compose/ADB) + iOS (XCUITest/XCTest) + Maestro/Appium | `flash` |
| `qa-security-engineer` | Automated negative security tests (OWASP/ASVS/MASVS), fuzzing, secret gates | `pro` |
| `qa-performance-engineer` | Load/Stress/Soak/Spike (k6/JMeter/Locust), Core Web Vitals, service SLOs (`p95/p99`) | `flash` |
| `qa-automation-engineer` | Generalist QA automation & consolidated CI test harness | `flash` |
| `qa-game-playtest-engineer` | Scripted + uncoached playtests, telemetry, Fun KPIs, FTUE, soft-lock bots | `flash` |
| `qa-game-performance-engineer` | Frame-time budgets (72/90/120 Hz = 13.9/11.1/8.3 ms), CPU/GPU split, p95/p99, thermal soak 30+ min, zero-alloc | `flash` |
| `qa-xr-comfort-engineer` | VR comfort: SSQ/FMS, locomotion, horizon, scale/IPD, seated/standing, boundary, recentering | `flash` |
| `qa-game-balance-engineer` | Difficulty curves, economy, AI fairness, simulation-based balance tests (95% CI) | `flash` |
| `qa-game-compliance-engineer` | Store certification (Meta VRC, Steam, itch, Play, console concepts), age ratings, privacy, gen-AI disclosure, asset/music/IP licensing | `flash` |

### D. Game Development Board (activated for games / XR)
| Agent | Focus | Model |
|---|---|---|
| `game-director` | Creative vision, pillars, core loop, fun validation, keep/kill/retune, scope & cut list | `pro` |
| `principal-game-architect` | Engine choice, ECS vs OOP, fixed-timestep loop, determinism, save system, asset pipeline, platform budgets | `pro` |
| `principal-game-feel-advisor` | Game feel/juice, input latency, hit-stop, haptics, camera, HUD/menu UX, accessibility (GAG / Xbox XAG) | `pro` |
| `gameplay-engineer` | Mechanics, rules, state machines, input, camera, progression | `flash` |
| `graphics-rendering-engineer` | Shaders, draw calls, batching, LOD, overdraw, tile-based mobile GPUs (Adreno), sRGB/linear | `flash` |
| `xr-engineer` | OpenXR, Meta Quest, multiview, foveation, refresh rates, hand tracking, recentering, VRC packaging | `flash` |
| `game-physics-engineer` | Fixed step, sub-stepping, CCD/anti-tunneling, spin/Magnus & drag, determinism | `flash` |
| `game-audio-engineer` | Low-latency audio, spatial/HRTF, adaptive music, voice limits, mixing & loudness (LUFS) | `flash` |
| `game-ai-engineer` | Opponent AI (FSM/BT/Utility), difficulty curves, humanized error, fairness, bounded rubber-banding | `flash` |
| `technical-artist` | Asset budgets, ASTC/ETC2/BCn/KTX2, LODs, procedural meshes, VFX overdraw, asset lint in CI | `flash` |

---

## Skills

| Skill | Purpose |
|---|---|
| `squad-orchestrator` | Main playbook: model tiers, project-type detection, 3-wave orchestration, evolutionary memory |
| `quality-sub-board` | Chief QA playbook: Shift-Left, parallel QA, `GO / CONDITIONAL GO / NO-GO` |
| `owasp-security-audit` | OWASP Top 10 / ASVS / API Security checklist + secret gate |
| `game-dev-board` | Game phases (prototype → vertical slice → production → alpha/beta → cert/release → live ops), proportional scaling, file ownership |
| `game-quality-gate` | Game Quality Gate matrices per front (Gameplay/Physics, Rendering/Perf, XR Comfort, Audio, UX/A11y, Balance, Compliance, Security/Privacy, Build/CI) |
| `game-prototype-and-jam` | 1-hour prototypes with `BRIEF.md` keep/kill/retune, jam scope & cut list, headless engine tests, itch.io/Steam publishing tracks |
| `xr-quest-performance` | Meta Quest checklist: frame budgets, OVR Metrics, FFR, multiview, MSAA, ASTC, thermals, `adb` commands, VRC must-haves |

---

## 3-Wave Orchestration & Non-Negotiable Guardrails

1. **Wave 1 — Discovery, Architecture & Shift-Left**: Executive Board (`pro`) produces specs + `chief-qa-officer` detects the project type and defines the risk matrix (`P0/P1/P2`) and testable acceptance criteria. For games, `game-director`, `principal-game-architect` and `principal-game-feel-advisor` define pillars, core loop, platform budgets and the Feel Spec.
2. **Wave 2 — Parallel Execution**: Engineering Board and Game Engineering (`flash`/`flash_lite`) implement in parallel with **strict exclusive file ownership** (zero merge conflicts; binary scenes/prefabs have a single owner per wave).
3. **Wave 3 — Quality Sub-Board, OWASP & Release Gate**: `chief-qa-officer` fans out the specialized QA Engineers -> `owasp-security-specialist` + `principal-code-reviewer` audit -> `chief-qa-officer` issues the formal **`GO` / `CONDITIONAL GO` / `NO-GO`** sign-off (Game Quality Gate for games).
4. **Games run the 3 waves inside each phase** (prototype → vertical slice → production → alpha/beta → certification/release → live ops) — see `skills/game-dev-board`.
5. **Evolutionary Cross-Project Memory**: reusable architecture patterns, security lessons, QA strategies and game-dev lessons are persisted in `skills/squad-orchestrator/references/memory.md` (zero secrets or PII).

---

## Install

### Google Antigravity — Windows (PowerShell)
```powershell
git clone https://github.com/tassioplima/engineering-agent-squad.git "$env:USERPROFILE\.gemini\config\plugins\engineering-agent-squad"
```
Update an existing install:
```powershell
git -C "$env:USERPROFILE\.gemini\config\plugins\engineering-agent-squad" pull --ff-only
```
Or use the idempotent installer (clone or update): `.\install.ps1`

### Google Antigravity — macOS / Linux
```bash
git clone https://github.com/tassioplima/engineering-agent-squad.git "$HOME/.gemini/config/plugins/engineering-agent-squad"
```
Or: `./install.sh` (clone or update).

After installing, enable **Engineering Agent Squad** in Antigravity's **Plugins / Customizations** panel (or restart Antigravity if newly added).

### Claude Code
Inside Claude Code:
```
/plugin marketplace add tassioplima/engineering-agent-squad
/plugin install engineering-agent-squad@engineering-agent-squad
```
From a terminal (idempotent — adds or updates the marketplace and installs or updates the plugin):
```bash
./install.sh --claude-code      # Antigravity + Claude Code
./install.sh --claude-only      # Claude Code only
```
```powershell
.\install.ps1 -ClaudeCode       # Antigravity + Claude Code
.\install.ps1 -ClaudeOnly       # Claude Code only
```
For local development of the plugin itself, load it for one session without installing:
```bash
claude --plugin-dir /path/to/engineering-agent-squad
```
Agents are namespaced (e.g. `engineering-agent-squad:chief-qa-officer`) and skills appear as `engineering-agent-squad:game-dev-board`, etc. Claude Code plugins do not load `rules/` automatically: the skills carry the playbooks, and you can import the global rules into your own `CLAUDE.md` with `@<plugin-path>/rules/AGENTS.md` if you want them always on.

---

## Dual-Runtime Design (Antigravity + Claude Code)

The `tools` frontmatter field uses different tool names in each runtime, and both runtimes treat it strictly:
- **Antigravity** uses `read_file`, `write_file`, `edit_file`, `run_command`, `invoke_subagent`, `send_message`; omitting `tools` falls back to a small read-only default set.
- **Claude Code** uses `Read`, `Grep`, `Glob`, `Write`, `Edit`, `Bash`, `Agent`, `SendMessage`; unknown names are ignored, and an agent whose tools resolve to nothing cannot be spawned.

So the repository keeps **one canonical source** and generates the other flavour:

| Path | Runtime | Notes |
|---|---|---|
| `plugin.json`, `agents/*.md`, `rules/AGENTS.md`, `skills/` | Antigravity | Canonical source — edit here |
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | Claude Code | `agents` points to the generated files; `skills/` is shared as-is |
| `claude-code/agents/*.md` | Claude Code | **Generated** by `python scripts/build_claude_agents.py` (tools mapped, `pro → opus`, `flash → sonnet`, `flash_lite → haiku`) |
| `CLAUDE.md` | Claude Code | Imports `rules/AGENTS.md` when working inside this repo |

Least-privilege is preserved in both runtimes (e.g. `principal-code-reviewer` stays read + run only).

## Contributing / Validation
```bash
python scripts/build_claude_agents.py   # regenerate Claude Code agents after editing agents/*.md
python scripts/validate.py              # frontmatter, JSON, sync, agent count, mermaid, mojibake, secrets
```
The same checks run in CI (`.github/workflows/validate.yml`).
