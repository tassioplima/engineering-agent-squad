<#
.SYNOPSIS
Installs or updates the Engineering Agent Squad plugin for Google Antigravity on Windows.
#>
$ErrorActionPreference = "Stop"
$targetDir = Join-Path $env:USERPROFILE ".gemini\config\plugins\engineering-agent-squad"
$repoUrl = "https://github.com/tassioplima/engineering-agent-squad.git"

if (Test-Path (Join-Path $targetDir ".git")) {
    Write-Host "Updating existing Engineering Agent Squad plugin..." -ForegroundColor Cyan
    git -C $targetDir pull --ff-only
} else {
    New-Item -ItemType Directory -Force -Path (Split-Path $targetDir -Parent) | Out-Null
    Write-Host "Installing Engineering Agent Squad plugin to $targetDir..." -ForegroundColor Cyan
    git clone $repoUrl $targetDir
}

Write-Host "Done! Open Antigravity Plugins/Customizations to confirm 'Engineering Agent Squad' is enabled." -ForegroundColor Green
