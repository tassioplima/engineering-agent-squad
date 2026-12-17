#!/usr/bin/env python3
"""Gera os agentes no formato Claude Code a partir da fonte canônica (agents/*.md, formato Antigravity).

Por quê: o campo `tools` do frontmatter tem nomes diferentes em cada runtime
(Antigravity: read_file, edit_file, run_command...; Claude Code: Read, Edit, Bash...).
Nomes desconhecidos são ignorados pelo Claude Code e um agente cujas ferramentas não
resolvem para nada não pode ser invocado; no Antigravity, omitir `tools` reduz o agente a
um conjunto mínimo somente-leitura. Por isso mantemos uma única fonte (agents/) e geramos
claude-code/agents/ com as ferramentas e o modelo mapeados.

Uso:
  python scripts/build_claude_agents.py          # (re)gera claude-code/agents/ e .claude-plugin/plugin.json["agents"]
  python scripts/build_claude_agents.py --check  # falha (exit 1) se algo estiver desatualizado (CI)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "agents"
OUT = ROOT / "claude-code" / "agents"
MANIFEST = ROOT / ".claude-plugin" / "plugin.json"

# Antigravity tool -> Claude Code tools
TOOL_MAP = {
    "read_file": ["Read", "Grep", "Glob"],
    "write_file": ["Write"],
    "edit_file": ["Edit"],
    "run_command": ["Bash"],
    "invoke_subagent": ["Agent"],
    "send_message": ["SendMessage"],
    "search_web": ["WebSearch", "WebFetch"],
}
# Tier Antigravity -> modelo Claude Code
MODEL_MAP = {"pro": "opus", "flash": "sonnet", "flash_lite": "haiku"}

FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.S)


def parse_frontmatter(text: str) -> tuple[dict, str]:
    m = FM_RE.match(text)
    if not m:
        raise ValueError("frontmatter ausente")
    raw, body = m.group(1), m.group(2)
    data: dict = {}
    key = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  - ") and key:
            data.setdefault(key, []).append(line[4:].strip())
            continue
        k, sep, v = line.partition(":")
        if not sep:
            raise ValueError(f"linha inválida no frontmatter: {line!r}")
        key = k.strip()
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1]
        data[key] = v if v else []
    return data, body


def tier_of(description: str) -> str:
    m = re.search(r"Model '(pro|flash_lite|flash)'", description)
    if not m:
        raise ValueError("descrição não declara Model 'pro'|'flash'|'flash_lite'")
    return m.group(1)


def render(name: str, data: dict, body: str) -> str:
    tools: list[str] = []
    for t in data.get("tools", []):
        for mapped in TOOL_MAP.get(t, []):
            if mapped not in tools:
                tools.append(mapped)
    if not tools:
        raise ValueError(f"{name}: nenhuma ferramenta mapeável para Claude Code")
    tier = tier_of(data["description"])
    desc = data["description"].replace('"', "'")
    header = (
        "---\n"
        f"name: {name}\n"
        f'description: "{desc}"\n'
        f"tools: {', '.join(tools)}\n"
        f"model: {MODEL_MAP[tier]}\n"
        "---\n\n"
        f"<!-- GERADO por scripts/build_claude_agents.py a partir de agents/{name}.md (tier '{tier}'). "
        "Não edite aqui: edite a fonte e rode o script. -->\n"
        "> Runtime Claude Code: delegue a outros especialistas com a ferramenta `Agent` "
        "(`subagent_type: engineering-agent-squad:<nome-do-agente>`). "
        "Onde o texto citar `invoke_subagent`/`send_message`/`run_command`, use `Agent`/`SendMessage`/`Bash`.\n\n"
    )
    return header + body.lstrip("\r\n").replace("\r\n", "\n")


def main() -> int:
    check = "--check" in sys.argv
    expected: dict[str, str] = {}
    for src in sorted(SRC.glob("*.md")):
        data, body = parse_frontmatter(src.read_text(encoding="utf-8"))
        name = data.get("name")
        if name != src.stem:
            raise SystemExit(f"{src.name}: name '{name}' difere do arquivo")
        expected[f"{name}.md"] = render(name, data, body)

    stale: list[str] = []
    OUT.mkdir(parents=True, exist_ok=True)
    existing = {p.name for p in OUT.glob("*.md")}
    for fname, content in expected.items():
        target = OUT / fname
        current = target.read_text(encoding="utf-8").replace("\r\n", "\n") if target.exists() else None
        if current != content:
            stale.append(f"claude-code/agents/{fname}")
            if not check:
                target.write_text(content, encoding="utf-8", newline="\n")
    for orphan in sorted(existing - set(expected)):
        stale.append(f"claude-code/agents/{orphan} (órfão)")
        if not check:
            (OUT / orphan).unlink()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    agent_paths = [f"./claude-code/agents/{f}" for f in sorted(expected)]
    if manifest.get("agents") != agent_paths:
        stale.append(".claude-plugin/plugin.json (agents)")
        if not check:
            manifest["agents"] = agent_paths
            MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    if check and stale:
        print("Desatualizado — rode: python scripts/build_claude_agents.py")
        for s in stale:
            print("  -", s)
        return 1
    print(f"{len(expected)} agentes Claude Code {'verificados' if check else 'gerados'}; alterados: {len(stale)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
