#!/usr/bin/env python3
"""Validação estrutural do plugin (sem dependências externas). Sai com código 1 em qualquer erro.

Checa: frontmatter de agents/*.md e skills/*/SKILL.md, nome == arquivo/pasta, descrição e tier,
ferramentas Antigravity conhecidas, JSONs, sincronia dos agentes Claude Code, contagem de agentes
citada no README, sanidade dos blocos mermaid, encoding (UTF-8 sem mojibake) e varredura de segredos.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_claude_agents import parse_frontmatter, tier_of  # noqa: E402

ANTIGRAVITY_TOOLS = {
    "read_file", "write_file", "edit_file", "run_command", "invoke_subagent",
    "send_message", "search_web", "manage_task",
}
SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),                                  # AWS access key
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"),                        # GitHub token
    re.compile(r"sk-[A-Za-z0-9_-]{32,}"),                             # API keys estilo sk-
    re.compile(r"AIza[0-9A-Za-z_-]{35}"),                             # Google API key
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),                      # Slack
    re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),                       # IPv4 literal
    re.compile(r"\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b"),          # MAC
]
MOJIBAKE = re.compile("[ÃÂ][\u0080-¿‘-›€]|â€")

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def check_agents() -> int:
    count = 0
    for p in sorted((ROOT / "agents").glob("*.md")):
        count += 1
        try:
            data, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            err(f"{p.name}: {e}")
            continue
        if data.get("name") != p.stem:
            err(f"{p.name}: name '{data.get('name')}' != nome do arquivo")
        if not data.get("description"):
            err(f"{p.name}: description ausente")
        else:
            try:
                tier_of(data["description"])
            except ValueError as e:
                err(f"{p.name}: {e}")
        tools = data.get("tools")
        if not isinstance(tools, list) or not tools:
            err(f"{p.name}: tools ausente/vazio (Antigravity cairia no default somente-leitura)")
        else:
            unknown = set(tools) - ANTIGRAVITY_TOOLS
            if unknown:
                err(f"{p.name}: ferramentas desconhecidas {sorted(unknown)}")
        if data.get("subagent") != "true" or data.get("mainAgent") != "false":
            err(f"{p.name}: esperado subagent: true / mainAgent: false")
        if len(body.strip()) < 200:
            err(f"{p.name}: corpo muito curto")
    return count


def check_skills() -> int:
    count = 0
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        count += 1
        text = p.read_text(encoding="utf-8")
        m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not m:
            err(f"{p}: frontmatter ausente")
            continue
        fm = m.group(1)
        name = re.search(r"^name:\s*(\S+)", fm, re.M)
        if not name or name.group(1) != p.parent.name:
            err(f"{p}: name não bate com a pasta '{p.parent.name}'")
        if not re.search(r"^description:\s*(>-\s*\n\s+\S|\S)", fm, re.M):
            err(f"{p}: description ausente")
    return count


def check_json() -> None:
    for p in [ROOT / "plugin.json", *sorted((ROOT / ".claude-plugin").glob("*.json"))]:
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            err(f"{p.relative_to(ROOT)}: JSON inválido ({e})")
    versions = {
        "plugin.json": json.loads((ROOT / "plugin.json").read_text(encoding="utf-8")).get("version"),
        ".claude-plugin/plugin.json": json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8")).get("version"),
    }
    mk = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    versions["marketplace.json"] = mk["plugins"][0].get("version")
    if len(set(versions.values())) != 1:
        err(f"versões divergentes: {versions}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    v = versions["plugin.json"]
    if f"v{v}" not in readme:
        err(f"README.md não menciona v{v}")


def check_claude_sync() -> None:
    r = subprocess.run([sys.executable, str(ROOT / "scripts/build_claude_agents.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        err("claude-code/agents desatualizado:\n" + r.stdout + r.stderr)


def check_counts(n_agents: int) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for m in re.finditer(r"\b(\d+) (?:Permanent Specialist Agents|agentes especialistas)", readme):
        if int(m.group(1)) != n_agents:
            err(f"README cita {m.group(1)} agentes, existem {n_agents}")


def check_mermaid() -> None:
    for p in [ROOT / "README.md", *ROOT.glob("docs/*.md")]:
        text = p.read_text(encoding="utf-8")
        for block in re.findall(r"```mermaid\n(.*?)```", text, re.S):
            lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
            if not re.match(r"^(flowchart|graph) (TD|TB|LR|RL|BT)$", lines[0]):
                err(f"{p.name}: mermaid deve começar com 'flowchart TD/LR'")
            opens = sum(1 for l in lines if l.startswith("subgraph "))
            ends = sum(1 for l in lines if l == "end")
            if opens != ends:
                err(f"{p.name}: mermaid com {opens} subgraph e {ends} end")
            if block.count('"') % 2:
                err(f"{p.name}: mermaid com aspas desbalanceadas")
            defined = set(re.findall(r"^\s*([A-Za-z_][\w]*)\s*[\[\(]", block, re.M))
            for a, b in re.findall(r"([A-Za-z_]\w*)\s*(?:<-->|-->|-\.->|==>)\s*([A-Za-z_]\w*)", block):
                for node in (a, b):
                    if node not in defined and not re.search(rf"subgraph {node}\b", block):
                        err(f"{p.name}: mermaid referencia nó indefinido '{node}'")


def check_docs_explorer() -> None:
    """docs/index.html deve listar exatamente os agentes de agents/ com as mesmas ferramentas."""
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    if re.search(r"<script[^>]+src=", html):
        err("docs/index.html: deve ser autocontido (sem <script src>)")
    entries = re.findall(r"slug: '([\w-]+)'.*?tools: \[([^\]]*)\]", html, re.S)
    found = {slug: re.findall(r"'([\w]+)'", tools) for slug, tools in entries}
    for p in sorted((ROOT / "agents").glob("*.md")):
        data, _ = parse_frontmatter(p.read_text(encoding="utf-8"))
        if p.stem not in found:
            err(f"docs/index.html: agente '{p.stem}' ausente")
        elif found[p.stem] != data.get("tools"):
            err(f"docs/index.html: tools de '{p.stem}' divergem de agents/{p.name}")
    extra = set(found) - {p.stem for p in (ROOT / "agents").glob("*.md")}
    if extra:
        err(f"docs/index.html: agentes inexistentes {sorted(extra)}")


def tracked_files() -> list[Path]:
    r = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True)
    return [ROOT / f for f in r.stdout.splitlines() if f]


def check_text_hygiene() -> None:
    for p in tracked_files():
        if p.suffix.lower() not in {".md", ".json", ".html", ".ps1", ".sh", ".py", ".yml", ".yaml", ""} or not p.is_file():
            continue
        raw = p.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            err(f"{p.relative_to(ROOT)}: não é UTF-8")
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel == "scripts/validate.py":
            continue
        if MOJIBAKE.search(text):
            err(f"{rel}: possível mojibake (UTF-8 decodificado duas vezes)")
        for pat in SECRET_PATTERNS:
            for m in pat.finditer(text):
                val = m.group(0)
                if pat.pattern.startswith(r"\b(?:\d") and (val.startswith(("0.", "1.", "2.", "3.")) and val.count(".") == 3 and all(int(x) < 10 for x in val.split("."))):
                    continue  # números de versão tipo 1.2.3.4
                err(f"{rel}: possível segredo/identificador sensível '{val[:12]}…'")


def main() -> int:
    n_agents = check_agents()
    n_skills = check_skills()
    check_json()
    check_claude_sync()
    check_counts(n_agents)
    check_mermaid()
    check_docs_explorer()
    check_text_hygiene()
    if errors:
        print(f"FALHOU ({len(errors)} erro(s)):")
        for e in errors:
            print("  -", e)
        return 1
    print(f"OK: {n_agents} agentes, {n_skills} skills, JSONs válidos, Claude Code em sincronia, mermaid ok, sem segredos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
