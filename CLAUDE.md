# CLAUDE.md — Engineering Agent Squad

As regras globais do squad (boards, tiers de modelo, escala proporcional, detecção de jogos, OWASP, GitFlow e memória) estão em `rules/AGENTS.md` e valem para o Claude Code exatamente como para o Antigravity:

@rules/AGENTS.md

## Mapeamento de runtime (Claude Code)
- Subagentes: ferramenta `Agent` com `subagent_type: engineering-agent-squad:<nome>` (ex.: `engineering-agent-squad:chief-qa-officer`).
- Tiers: `pro → opus`, `flash → sonnet`, `flash_lite → haiku` (já definidos no frontmatter de `claude-code/agents/*.md`).
- Skills: `skills/*/SKILL.md` são carregadas como `engineering-agent-squad:<skill>` (ex.: `game-dev-board`, `game-quality-gate`, `xr-quest-performance`).

## Convenções para quem edita este repositório
- Conteúdo em pt-BR com títulos em inglês; agentes com regras obrigatórias, métricas concretas e formato de entrega ao board.
- **Fonte canônica dos agentes: `agents/*.md`** (frontmatter Antigravity: `name`, `description` com `Model '<tier>'`, `tools`, `mainAgent`, `subagent`). Nunca edite `claude-code/agents/` à mão — rode `python scripts/build_claude_agents.py` após alterar qualquer agente.
- Antes de commitar: `python scripts/validate.py` (frontmatter, JSON, sincronia dos agentes Claude Code, mermaid e varredura de segredos).
- Nunca grave segredos, dados de testers ou dados pessoais em `skills/squad-orchestrator/references/memory.md`.
