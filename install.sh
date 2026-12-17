#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${HOME}/.gemini/config/plugins/engineering-agent-squad"
REPO_URL="https://github.com/tassioplima/engineering-agent-squad.git"

if [ -d "${TARGET_DIR}/.git" ]; then
  echo "Updating existing Engineering Agent Squad plugin..."
  git -C "${TARGET_DIR}" pull --ff-only
else
  mkdir -p "$(dirname "${TARGET_DIR}")"
  echo "Installing Engineering Agent Squad plugin to ${TARGET_DIR}..."
  git clone "${REPO_URL}" "${TARGET_DIR}"
fi

echo "Done! Confirm 'Engineering Agent Squad' is enabled in Antigravity Plugins/Customizations."
