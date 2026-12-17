---
name: quality-sub-board
description: >-
  Playbook operacional da Quality Assurance Sub-Board liderada pelo chief-qa-officer (pro),
  orquestrando QA Engineers especialistas em Unit/Component/Integration, API/Contract,
  Frontend E2E, Mobile (Android & iOS), Security (AppSec QA) e Performance — e, em jogos/XR,
  Playtest, Game Performance, XR Comfort, Balance e Compliance de lojas — com Quality Gate
  formal (GO / CONDITIONAL GO / NO-GO) integrado ao Executive Board e ao Game Development Board.
---

# Quality Assurance Sub-Board Playbook

Use esta skill sempre que o projeto exigir validação rigorosa de qualidade ponta a ponta, estratégia de testes (Shift-Left + Test Pyramid + Risk-Based Testing) ou aprovação formal de release pelo `chief-qa-officer`.

## 1. Estrutura da Quality Sub-Board

- **Líder (`pro`)**: `chief-qa-officer` — detecta o tipo de projeto (software ou jogo/XR), define o *Test Strategy Brief*, aciona os especialistas aplicáveis em paralelo, audita evidências reais, comunica-se com o **Executive Board** (`principal-architect-advisor`, `owasp-security-specialist`, `principal-code-reviewer`) e, em jogos, com o **Game Development Board** (`game-director`, `principal-game-architect`, `principal-game-feel-advisor`), e emite o veredito final (`GO` / `CONDITIONAL GO` / `NO-GO`).
- **Especialistas de Software**:
  1. `qa-unit-component-engineer` (`flash`) — Unit, Component, Integration, BVA/Equivalência, Mocks/Fakes, Mutation Thinking.
  2. `qa-api-contract-engineer` (`flash`) — REST/GraphQL/gRPC, OpenAPI/JSON Schema/Pact, idempotência, payloads negativos.
  3. `qa-frontend-e2e-engineer` (`flash`) — Playwright/Cypress, Cross-Browser, Desktop + 375px Mobile, WCAG 2.1 AA, zero-flakiness.
  4. `qa-mobile-android-ios-engineer` (`flash`) — Android (Espresso/Compose/ADB) & iOS (XCUITest/XCTest), lifecycle, offline, permissões.
  5. `qa-security-engineer` (`pro`) — Testes automatizados de segurança (OWASP Top 10 / ASVS / API Security / MASVS), fuzzing, secret gate.
  6. `qa-performance-engineer` (`flash`) — k6/Locust/JMeter, Core Web Vitals, CPU/RAM profiling, SLAs/SLOs (`p50/p95/p99`).
  7. `qa-automation-engineer` (`flash`) — Generalista de automação e harness consolidado de CI.
- **Especialistas de Jogos & XR** (ativados pela detecção de projeto de jogo):
  8. `qa-game-playtest-engineer` (`flash`) — playtests roteirizados/não-coachados, telemetria, Fun KPIs, FTUE, soft-locks.
  9. `qa-game-performance-engineer` (`flash`) — frame time p95/p99 vs budget (13,9/11,1/8,3 ms), CPU/GPU split, thermal soak 30+ min, zero-alloc.
  10. `qa-xr-comfort-engineer` (`flash`) — conforto VR/MR, locomoção, escala, recentering, boundary, SSQ/FMS.
  11. `qa-game-balance-engineer` (`flash`) — dificuldade, economia, fairness da IA, simulação com IC 95%.
  12. `qa-game-compliance-engineer` (`flash`) — Meta VRC, Steam, itch, Play, classificação etária, privacidade, IA generativa, licenças.

## 2. Fluxo Operacional (Shift-Left → Execução Paralela → Release Sign-Off)

1. **Shift-Left (Onda 1 — Antes do Código)**:
   - `chief-qa-officer` revisa arquitetura e contratos com o `principal-architect-advisor` (ou `principal-game-architect`) e define critérios de aceite testáveis + matriz de risco (`P0/P1/P2`). Em jogos, inclui os Fun KPIs do `game-director` e os budgets de frame time da plataforma.
2. **Validação Paralela (Onda 3 — Posse Exclusiva de Diretórios de Teste)**:
   - `chief-qa-officer` dispara em paralelo apenas os QA Engineers relevantes ao stack do projeto (ex.: `tests/unit/`, `tests/api/`, `tests/e2e/`, `tests/mobile/`, `tests/security/`, `tests/perf/`; em jogos `tests/gameplay/`, `tests/balance/`, `tests/comfort/`, `qa/playtests/`, `qa/compliance/`).
3. **Consolidação & Conversa com a Board Maior**:
   - Cada QA Engineer devolve evidências concretas (comandos, `passed/failed`, métricas, CSVs de profiler, notas de playtest, bugs com arquivo/linha ou cena/timestamp).
   - Se houver defeito `Blocker`/`Critical`, `chief-qa-officer` aciona o Executive Board/Game Board/Engenheiros para correção e exige **revalidação regressiva**.
4. **Release Quality Gate (`GO` / `CONDITIONAL GO` / `NO-GO`)**:
   - `GO`: 0 Blockers, 0 Criticals, 100% suites verdes, SLOs de performance atendidos, zero segredos/falhas OWASP críticas/altas.
   - `CONDITIONAL GO`: apenas itens `Minor`/`Low` com plano de mitigação explícito.
   - `NO-GO`: qualquer `Blocker`/`Critical`, vulnerabilidade alta/crítica aberta ou regressão sem correção.
   - **Em jogos/XR**, além do acima, aplique a matriz completa da skill [`game-quality-gate`](../game-quality-gate/SKILL.md): frame time p95 ≤ budget no hardware-alvo, 0 crashes/soft-locks, conforto VR aprovado, checklist de loja 100% nos itens obrigatórios, Fun KPIs do core loop atingidos e 100% dos assets com licença conhecida.
