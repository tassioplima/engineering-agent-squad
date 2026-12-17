#!/usr/bin/env bash
# Installs or updates the Engineering Agent Squad plugin (idempotent).
#   ./install.sh                 -> Google Antigravity only (default, same as v2)
#   ./install.sh --claude-code   -> Antigravity + Claude Code (marketplace + plugin)
#   ./install.sh --claude-only   -> Claude Code only
# Env: SQUAD_MARKETPLACE_SOURCE (default: tassioplima/engineering-agent-squad; may be a local path)
set -euo pipefail

TARGET_DIR="${HOME}/.gemini/config/plugins/engineering-agent-squad"
REPO_URL="https://github.com/tassioplima/engineering-agent-squad.git"
MARKETPLACE_SOURCE="${SQUAD_MARKETPLACE_SOURCE:-tassioplima/engineering-agent-squad}"
PLUGIN_ID="engineering-agent-squad@engineering-agent-squad"

do_antigravity=1
do_claude=0
for arg in "$@"; do
  case "$arg" in
    --claude-code) do_claude=1 ;;
    --claude-only) do_claude=1; do_antigravity=0 ;;
    -h|--help) sed -n '2,7p' "$0"; exit 0 ;;
    *) echo "Unknown option: $arg" >&2; exit 2 ;;
  esac
done

if [ "$do_antigravity" -eq 1 ]; then
  if [ -d "${TARGET_DIR}/.git" ]; then
    echo "Updating existing Engineering Agent Squad plugin (Antigravity)..."
    git -C "${TARGET_DIR}" pull --ff-only
  else
    mkdir -p "$(dirname "${TARGET_DIR}")"
    echo "Installing Engineering Agent Squad plugin to ${TARGET_DIR}..."
    git clone "${REPO_URL}" "${TARGET_DIR}"
  fi
  echo "Antigravity: confirm 'Engineering Agent Squad' is enabled in Plugins/Customizations."
fi

if [ "$do_claude" -eq 1 ]; then
  if ! command -v claude >/dev/null 2>&1; then
    echo "Claude Code CLI ('claude') not found on PATH. Inside Claude Code run:"
    echo "  /plugin marketplace add ${MARKETPLACE_SOURCE}"
    echo "  /plugin install ${PLUGIN_ID}"
    exit 0
  fi
  if claude plugin marketplace list 2>/dev/null | grep -q "engineering-agent-squad"; then
    echo "Updating Claude Code marketplace 'engineering-agent-squad'..."
    claude plugin marketplace update engineering-agent-squad
  else
    echo "Adding Claude Code marketplace from ${MARKETPLACE_SOURCE}..."
    claude plugin marketplace add "${MARKETPLACE_SOURCE}"
  fi
  if claude plugin list 2>/dev/null | grep -q "${PLUGIN_ID}"; then
    echo "Updating Claude Code plugin ${PLUGIN_ID}..."
    claude plugin update "${PLUGIN_ID}"
  else
    echo "Installing Claude Code plugin ${PLUGIN_ID}..."
    claude plugin install "${PLUGIN_ID}"
  fi
  echo "Claude Code: restart the session to load the agents and skills."
fi

echo "Done!"
