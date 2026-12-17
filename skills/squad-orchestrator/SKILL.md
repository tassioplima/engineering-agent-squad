---
name: squad-orchestrator
description: >-
  Orquestra o time permanente de agentes especialistas (Executive Board pro, Engineering Board flash/flash_lite
  e Quality Assurance Sub-Board liderada pelo chief-qa-officer) em ondas sem conflito, consultando e atualizando
  a memória evolutiva de projetos em references/memory.md.
---

# Squad Orchestrator Playbook (v2.0)

Use este playbook para coordenar o **Executive Board**, o **Engineering Execution Board** e a **Quality Assurance Sub-Board** em qualquer projeto.

## 1. Consulte a Memória Antes de Começar
Leia [references/memory.md](./references/memory.md) para reaproveitar padrões de arquitetura, hardening OWASP, estratégias de QA e lições aprendidas de projetos anteriores.

## 2. Escolha o Modelo Certo por Papel
- **Executive Board (`pro`)**: `principal-architect-advisor`, `principal-ui-ux-advisor`, `owasp-security-specialist`, `principal-code-reviewer`, `chief-qa-officer`.
- **Engineering Board (`flash` / `flash_lite`)**: `backend-engineer`, `frontend-engineer`, `android-engineer`, `browser` (`flash`); `forensic-ops-analyst` (`flash_lite`).
- **Quality Sub-Board (reporta ao `chief-qa-officer`)**: `qa-security-engineer` (`pro`); `qa-unit-component-engineer`, `qa-api-contract-engineer`, `qa-frontend-e2e-engineer`, `qa-mobile-android-ios-engineer`, `qa-performance-engineer`, `qa-automation-engineer` (`flash`).

## 3. Orquestração em Ondas (Zero Conflito + Shift-Left QA)
- **Onda 1 (Descoberta, Arquitetura & Shift-Left)**: Advisors `pro` geram especificações em `scratch/` + `chief-qa-officer` (`pro`) define a matriz de risco e estratégia de testes + `forensic-ops-analyst` (`flash_lite`) coleta logs/estado.
- **Onda 2 (Execução Paralela)**: Engenheiros `flash` + Ops `flash_lite` implementam em paralelo com **posse exclusiva de arquivos**.
- **Onda 3 (Integração, Quality Sub-Board & Release Gate)**: Integrador (`flash`) liga módulos -> `chief-qa-officer` (`pro`) aciona em paralelo os QA Engineers aplicáveis (Unit/Component, API, Frontend E2E, Mobile Android/iOS, Security, Performance) -> `owasp-security-specialist` + `principal-code-reviewer` (`pro`) -> `chief-qa-officer` consolida evidências e emite `GO` / `CONDITIONAL GO` / `NO-GO`.

## 4. Atualize a Memória ao Encerrar
Adicione novas lições genéricas e reutilizáveis (NUNCA segredos ou dados pessoais) em [references/memory.md](./references/memory.md).
