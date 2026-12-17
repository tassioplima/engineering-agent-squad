# Engineering Agent Squad (v2.0.0)

> **Multi-Agent Software Engineering & Quality Assurance Governance Plugin for Google Antigravity**
> *(Arquitetura permanente de 16 agentes especialistas com Executive Board, Engineering Board e Quality Assurance Sub-Board liderada pelo Chief QA Officer)*

---

## Macro Architecture / Arquitetura Macro

```mermaid
flowchart TD
    ORCH["Main Orchestrator (3-Wave Zero-Conflict Execution)"]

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

    subgraph QSB["3. Quality Assurance Sub-Board (Reports to Chief QA)"]
        QU["qa-unit-component-engineer"]
        QA["qa-api-contract-engineer"]
        QF["qa-frontend-e2e-engineer"]
        QM["qa-mobile-android-ios-engineer"]
        QS["qa-security-engineer (pro)"]
        QP["qa-performance-engineer"]
        QAUTO["qa-automation-engineer"]
    end

    ORCH --> EXEC
    ORCH --> ENG
    ORCH --> CQA
    CQA <--> EXEC
    CQA --> QSB
```

---

## 16 Permanent Specialist Agents

### A. Executive & Architecture Board (`Model: "pro"`)
| Agent | Focus |
|---|---|
| `principal-architect-advisor` | System architecture, API/JSON contracts, databases, resilience |
| `principal-ui-ux-advisor` | Visual systems, UX, accessibility, responsive layouts (Desktop + 375px) |
| `owasp-security-specialist` | Offensive & defensive audits (OWASP Top 10, ASVS, API Security, MASVS) |
| `principal-code-reviewer` | Final code review, API-UI contract integrity, GitFlow & release readiness |
| `chief-qa-officer` | Head of Quality: Shift-Left strategy, orchestrates Quality Sub-Board, validates all agents, issues `GO / CONDITIONAL GO / NO-GO` |

### B. Engineering Execution Board (`Model: "flash"` / `"flash_lite"`)
| Agent | Focus | Model |
|---|---|---|
| `backend-engineer` | Backend modules, APIs, resilient persistence & integrations | `flash` |
| `frontend-engineer` | Modern, responsive, zero-XSS UI implementation | `flash` |
| `android-engineer` | Native Android / Jetpack Compose / OpenXR / ADB apps | `flash` |
| `forensic-ops-analyst` | Log forensics, DevOps scripts, `.gitignore`, CI, documentation | `flash_lite` |

### C. Quality Assurance Sub-Board (Reports to `chief-qa-officer`)
| Agent | Quality Discipline | Model |
|---|---|---|
| `qa-unit-component-engineer` | Unit, Component & Integration tests, TDD/BDD, BVA, mocks/fakes, mutation thinking | `flash` |
| `qa-api-contract-engineer` | REST/GraphQL/gRPC, OpenAPI/JSON Schema/Pact, idempotency, negative payloads | `flash` |
| `qa-frontend-e2e-engineer` | Playwright/Cypress E2E, cross-browser, 375px mobile, WCAG 2.1 AA, zero-flakiness | `flash` |
| `qa-mobile-android-ios-engineer` | Android (Espresso/Compose/ADB) + iOS (XCUITest/XCTest) + Maestro/Appium | `flash` |
| `qa-security-engineer` | Automated negative security tests (OWASP/ASVS/MASVS), fuzzing, secret gates | `pro` |
| `qa-performance-engineer` | Load/Stress/Soak/Spike (k6/JMeter/Locust), Core Web Vitals, CPU/RAM/GPU SLAs (`p95/p99`) | `flash` |
| `qa-automation-engineer` | Generalist QA automation & consolidated CI test harness | `flash` |

---

## 3-Wave Orchestration & Non-Negotiable Guardrails

1. **Wave 1 — Discovery, Architecture & Shift-Left**: Executive Board (`pro`) produces specs + `chief-qa-officer` defines risk matrix (`P0/P1/P2`) and testable acceptance criteria.
2. **Wave 2 — Parallel Execution**: Engineering Board (`flash`/`flash_lite`) implements in parallel with **strict exclusive file ownership** (zero merge conflicts).
3. **Wave 3 — Quality Sub-Board, OWASP & Release Gate**: `chief-qa-officer` fans out specialized QA Engineers -> `owasp-security-specialist` + `principal-code-reviewer` audit -> `chief-qa-officer` issues formal **`GO` / `CONDITIONAL GO` / `NO-GO`** sign-off.
4. **Evolutionary Cross-Project Memory**: Reusable architectural patterns, security lessons, and QA strategies are persisted in `skills/squad-orchestrator/references/memory.md` (zero secrets or PII).

---

## Install on Any Machine (1 Command)

### Windows (PowerShell)
```powershell
git clone https://github.com/tassioplima/engineering-agent-squad.git "$env:USERPROFILE\.gemini\config\plugins\engineering-agent-squad"
```
Or update an existing install:
```powershell
git -C "$env:USERPROFILE\.gemini\config\plugins\engineering-agent-squad" pull
```

### macOS / Linux
```bash
git clone https://github.com/tassioplima/engineering-agent-squad.git "$HOME/.gemini/config/plugins/engineering-agent-squad"
```

After cloning, enable **Engineering Agent Squad** in Antigravity's **Plugins / Customizations** panel (or restart Antigravity if newly added).
