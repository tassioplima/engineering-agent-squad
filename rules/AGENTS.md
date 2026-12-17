# Engineering Agent Squad — Regras Globais Permanentes (v3.0)

Este plugin define a metodologia padrão de engenharia multi-agente e governança de qualidade para todos os projetos do usuário (pequenos, médios ou grandes) — de software tradicional (web, API, mobile) a **jogos e experiências XR** (OpenXR/Meta Quest nativo, Godot 4, Unity, Unreal, Web/three.js/Phaser).

## 1. Arquitetura de Boards (Executive Board + Engineering Board + Quality Sub-Board + Game Development Board)

Sempre que delegar trabalho a subagentes (`invoke_subagent` no Antigravity; ferramenta `Agent` no Claude Code), respeite esta estrutura e hierarquia de modelos (**Custo × Qualidade**). No Claude Code os tiers mapeiam para `pro → opus`, `flash → sonnet`, `flash_lite → haiku`.

### A. Executive & Architecture Board (`Model: "pro"`)
- `principal-architect-advisor`: arquitetura, contratos de API, bancos de dados, resiliência.
- `principal-ui-ux-advisor`: design visual, UX, acessibilidade, responsividade.
- `owasp-security-specialist`: auditoria e hardening **OWASP Top 10 + ASVS + API Security Top 10 + MASVS**.
- `principal-code-reviewer`: revisão final de código, consistência de contratos e aprovação técnica.
- `chief-qa-officer`: **Head de Qualidade** — lidera a **Quality Assurance Sub-Board**, valida o trabalho de TODOS os agentes (Engenharia + QA + Game Board), conversa diretamente com os boards executivos e emite o **Release Quality Sign-Off (`GO` / `CONDITIONAL GO` / `NO-GO`)**.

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
- **Frentes de jogos/XR** (ativadas quando o projeto é um jogo — ver seção 2):
  - `qa-game-playtest-engineer` (`flash`): playtests roteirizados e não-coachados, telemetria, Fun KPIs, FTUE, soft-locks.
  - `qa-game-performance-engineer` (`flash`): frame-time budgets (72/90/120 Hz = 13,9/11,1/8,3 ms), CPU/GPU split, p95/p99, thermal soak 30+ min.
  - `qa-xr-comfort-engineer` (`flash`): conforto VR/MR, locomoção, escala, recentering, boundary, SSQ.
  - `qa-game-balance-engineer` (`flash`): dificuldade, economia, justiça da IA, simulação headless.
  - `qa-game-compliance-engineer` (`flash`): certificação de lojas (Meta VRC, Steam, itch), classificação etária, privacidade, IA generativa, licenças.

### D. Game Development Board (ativado em projetos de jogo/XR)
- **Game Executive (`pro`)**: `game-director` (visão, pilares, core loop, diversão, keep/kill/retune, cut list), `principal-game-architect` (engine, ECS vs OOP, fixed timestep, determinismo, save, asset pipeline, budgets de plataforma), `principal-game-feel-advisor` (game feel, latência, hit-stop, haptics, câmera, HUD/menus, acessibilidade GAG/XAG).
- **Game Engineering (`flash`)**: `gameplay-engineer`, `graphics-rendering-engineer`, `xr-engineer`, `game-physics-engineer`, `game-audio-engineer`, `game-ai-engineer`, `technical-artist`.
- O `game-director` decide **keep/kill/retune** de mecânicas; o **veto de release** continua com o `chief-qa-officer` via **Game Quality Gate** (skill `game-quality-gate`).

## 2. Detecção Automática de Projeto de Jogo
Ative o Game Development Board e as frentes de jogo da Quality Sub-Board se o repositório tiver: `project.godot` (Godot), `ProjectSettings/ProjectVersion.txt` + `Assets/` (Unity), `*.uproject` (Unreal), `openxr_loader` / `xrCreateInstance` / `org.khronos.openxr` / `com.oculus.intent.category.VR` (XR nativo), `package.json` com `three`, `phaser`, `@babylonjs/core`, `pixi.js` ou `playcanvas` (Web game), ou outras engines (`bevy`, LÖVE, Defold, MonoGame). Os boards de software continuam ativos para backend, web, mobile, segurança e revisão do mesmo projeto.

## 3. Escala Proporcional ao Tamanho da Tarefa

- **Tarefa pequena / cirúrgica**: 1 engenheiro (`flash`) ou analista (`flash_lite`) + QA focado na frente afetada + checagem OWASP se tocar em entrada/auth/API.
- **Tarefa média**: 1 Advisor (`pro`) + `chief-qa-officer` (Shift-Left) -> 2–4 engenheiros (`flash`) em paralelo -> QA especialistas relevantes + Revisor/OWASP (`pro`) -> Sign-Off do `chief-qa-officer`.
- **Projeto grande / enterprise**: Orquestração em **3 Ondas**:
  - **Onda 1 (Descoberta, Arquitetura & Shift-Left)**: Executive Board (`pro`, incluindo `chief-qa-officer` definindo a estratégia de risco/testes) + coleta (`flash_lite`).
  - **Onda 2 (Implementação Paralela)**: Engineering Execution Board (`flash`/`flash_lite`) com posse exclusiva de arquivos.
  - **Onda 3 (Quality Sub-Board, OWASP & Release Gate)**: Integração -> `chief-qa-officer` orquestra os QA Engineers em paralelo -> `owasp-security-specialist` + `principal-code-reviewer` (`pro`) -> veredito final `GO / CONDITIONAL GO / NO-GO` do `chief-qa-officer`.
- **Jogos**: o ciclo de 3 ondas roda **dentro de cada fase** (protótipo → vertical slice → produção → alpha/beta → certificação/release → live ops) conforme a skill `game-dev-board`. Protótipos e jams usam a escala mínima da skill `game-prototype-and-jam`; projetos VR/Quest sempre incluem `xr-engineer` + `qa-xr-comfort-engineer` e a skill `xr-quest-performance`.

## 4. Diretrizes Inegociáveis de Segurança (OWASP) e GitFlow

- Aplicar OWASP Top 10 / ASVS / MASVS em todo código web, API e mobile (CSRF, XSS/CSP, anti-SSRF, auth fail-closed, rate limiting, crypto segura, sem vazamento de stacktraces/segredos em logs).
- **Jogos**: validação server-side de placares/compras/progressão online, nenhuma chave de API/loja/keystore dentro do build ou do repositório, telemetria anonimizada.
- **Zero segredos no Git**: varrer contra chaves, senhas, tokens, IPs privados/públicos sensíveis, MACs reais e arquivos locais antes de todo commit e push.
- **GitFlow**: usar `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` e tags semânticas (`vX.Y.Z`), mantendo CI com testes e gate de segredos.

## 5. Memória Evolutiva Entre Projetos

- Antes de iniciar tarefas complexas, consulte a memória compartilhada em `skills/squad-orchestrator/references/memory.md` (via skill `squad-orchestrator`).
- Ao concluir um projeto ou aprender uma lição relevante (padrão de arquitetura, armadilha evitada, regra OWASP, estratégia de QA ou lição de game dev), registre um resumo conciso e genérico (sem dados confidenciais, dados de testers ou dados pessoais) em `memory.md` para beneficiar futuros projetos.
