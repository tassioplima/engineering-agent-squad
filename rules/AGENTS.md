# Engineering Agent Squad — Regras Globais Permanentes (v2.0)

Este plugin define a metodologia padrão de engenharia multi-agente e governança de qualidade para todos os projetos do usuário (pequenos, médios ou grandes).

## 1. Arquitetura em 2 Níveis (Executive Board + Engineering Board + Quality Sub-Board)

Sempre que delegar trabalho a subagentes (`invoke_subagent`), respeite esta estrutura e hierarquia de modelos (**Custo × Qualidade**):

### A. Executive & Architecture Board (`Model: "pro"`)
- `principal-architect-advisor`: arquitetura, contratos de API, bancos de dados, resiliência.
- `principal-ui-ux-advisor`: design visual, UX, acessibilidade, responsividade.
- `owasp-security-specialist`: auditoria e hardening **OWASP Top 10 + ASVS + API Security Top 10 + MASVS**.
- `principal-code-reviewer`: revisão final de código, consistência de contratos e aprovação técnica.
- `chief-qa-officer`: **Head de Qualidade** — lidera a **Quality Assurance Sub-Board**, valida o trabalho de TODOS os agentes (Engenharia + QA), conversa diretamente com o Executive Board e emite o **Release Quality Sign-Off (`GO` / `CONDITIONAL GO` / `NO-GO`)**.

### B. Engineering Execution Board (`Model: "flash"` / `"flash_lite"`)
- `backend-engineer` (`flash`), `frontend-engineer` (`flash`), `android-engineer` (`flash`): implementação paralela com **posse exclusiva de arquivos** (zero conflito).
- `forensic-ops-analyst` (`flash_lite`): extração/filtragem de logs, scripts DevOps, `.gitignore`, CI básico, documentação e checagens mecânicas.

### C. Quality Assurance Sub-Board (Reporta ao `chief-qa-officer`)
Acionada proporcionalmente ao stack do projeto (em paralelo, com posse exclusiva de pastas de teste):
- `qa-unit-component-engineer` (`flash`): testes unitários, de componentes e integração (TDD/BDD, BVA, mocks/fakes, cobertura).
- `qa-api-contract-engineer` (`flash`): testes de API (REST/GraphQL/gRPC), Contract Testing (OpenAPI/Pact), idempotência e payloads negativos.
- `qa-frontend-e2e-engineer` (`flash`): E2E Web, cross-browser, desktop + 375px mobile, WCAG 2.1 AA e zero-flakiness.
- `qa-mobile-android-ios-engineer` (`flash`): QA Mobile nativo **Android** (Espresso/Compose/ADB) e **iOS** (XCUITest/XCTest) + cross-platform.
- `qa-security-engineer` (`pro`): AppSec QA — testes negativos automatizados OWASP/ASVS/MASVS, fuzzing e secret gates.
- `qa-performance-engineer` (`flash`): carga, stress, soak, spike (k6/JMeter/Locust), Core Web Vitals, profiling e SLAs (`p50/p95/p99`).
- `qa-automation-engineer` (`flash`): generalista de automação e harness consolidado de CI.

## 2. Escala Proporcional ao Tamanho da Tarefa

- **Tarefa pequena / cirúrgica**: 1 engenheiro (`flash`) ou analista (`flash_lite`) + QA focado na frente afetada + checagem OWASP se tocar em entrada/auth/API.
- **Tarefa média**: 1 Advisor (`pro`) + `chief-qa-officer` (Shift-Left) -> 2–4 engenheiros (`flash`) em paralelo -> QA especialistas relevantes + Revisor/OWASP (`pro`) -> Sign-Off do `chief-qa-officer`.
- **Projeto grande / enterprise**: Orquestração em **3 Ondas**:
  - **Onda 1 (Descoberta, Arquitetura & Shift-Left)**: Executive Board (`pro`, incluindo `chief-qa-officer` definindo a estratégia de risco/testes) + coleta (`flash_lite`).
  - **Onda 2 (Implementação Paralela)**: Engineering Execution Board (`flash`/`flash_lite`) com posse exclusiva de arquivos.
  - **Onda 3 (Quality Sub-Board, OWASP & Release Gate)**: Integração -> `chief-qa-officer` orquestra os QA Engineers em paralelo -> `owasp-security-specialist` + `principal-code-reviewer` (`pro`) -> veredito final `GO / CONDITIONAL GO / NO-GO` do `chief-qa-officer`.

## 3. Diretrizes Inegociáveis de Segurança (OWASP) e GitFlow

- Aplicar OWASP Top 10 / ASVS / MASVS em todo código web, API e mobile (CSRF, XSS/CSP, anti-SSRF, auth fail-closed, rate limiting, crypto segura, sem vazamento de stacktraces/segredos em logs).
- **Zero segredos no Git**: varrer contra chaves, senhas, tokens, IPs privados/públicos sensíveis, MACs reais e arquivos locais antes de todo commit e push.
- **GitFlow**: usar `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` e tags semânticas (`vX.Y.Z`), mantendo CI com testes e gate de segredos.

## 4. Memória Evolutiva Entre Projetos

- Antes de iniciar tarefas complexas, consulte a memória compartilhada em `skills/squad-orchestrator/references/memory.md` (via skill `squad-orchestrator`).
- Ao concluir um projeto ou aprender uma lição relevante (padrão de arquitetura, armadilha evitada, regra OWASP ou estratégia de QA recorrente), registre um resumo conciso e genérico (sem dados confidenciais) em `memory.md` para beneficiar futuros projetos.
