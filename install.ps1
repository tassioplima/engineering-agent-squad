<#
.SYNOPSIS
Installs or updates the Engineering Agent Squad plugin on Windows (idempotent).

.DESCRIPTION
  .\install.ps1                -> Google Antigravity only (default, same as v2)
  .\install.ps1 -ClaudeCode    -> Antigravity + Claude Code (marketplace + plugin)
  .\install.ps1 -ClaudeOnly    -> Claude Code only
  -MarketplaceSource defaults to tassioplima/engineering-agent-squad (may be a local path).
#>
param(
    [switch]$ClaudeCode,
    [switch]$ClaudeOnly,
    [string]$MarketplaceSource = "tassioplima/engineering-agent-squad"
)
$ErrorActionPreference = "Stop"
$targetDir = Join-Path $env:USERPROFILE ".gemini\config\plugins\engineering-agent-squad"
$repoUrl = "https://github.com/tassioplima/engineering-agent-squad.git"
$pluginId = "engineering-agent-squad@engineering-agent-squad"

function Invoke-Checked([string]$exe, [string[]]$arguments) {
    & $exe @arguments
    if ($LASTEXITCODE -ne 0) { throw "$exe $($arguments -join ' ') failed with exit code $LASTEXITCODE" }
}

if (-not $ClaudeOnly) {
    if (Test-Path (Join-Path $targetDir ".git")) {
        Write-Host "Updating existing Engineering Agent Squad plugin (Antigravity)..." -ForegroundColor Cyan
        Invoke-Checked git @("-C", $targetDir, "pull", "--ff-only")
    } else {
        New-Item -ItemType Directory -Force -Path (Split-Path $targetDir -Parent) | Out-Null
        Write-Host "Installing Engineering Agent Squad plugin to $targetDir..." -ForegroundColor Cyan
        Invoke-Checked git @("clone", $repoUrl, $targetDir)
    }
    Write-Host "Antigravity: confirm 'Engineering Agent Squad' is enabled in Plugins/Customizations." -ForegroundColor Green
}

if ($ClaudeCode -or $ClaudeOnly) {
    if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
        Write-Host "Claude Code CLI ('claude') not found on PATH. Inside Claude Code run:" -ForegroundColor Yellow
        Write-Host "  /plugin marketplace add $MarketplaceSource"
        Write-Host "  /plugin install $pluginId"
        return
    }
    $markets = (& claude plugin marketplace list 2>$null) -join "`n"
    if ($markets -match "engineering-agent-squad") {
        Write-Host "Updating Claude Code marketplace 'engineering-agent-squad'..." -ForegroundColor Cyan
        Invoke-Checked claude @("plugin", "marketplace", "update", "engineering-agent-squad")
    } else {
        Write-Host "Adding Claude Code marketplace from $MarketplaceSource..." -ForegroundColor Cyan
        Invoke-Checked claude @("plugin", "marketplace", "add", $MarketplaceSource)
    }
    $plugins = (& claude plugin list 2>$null) -join "`n"
    if ($plugins -match [regex]::Escape($pluginId)) {
        Write-Host "Updating Claude Code plugin $pluginId..." -ForegroundColor Cyan
        Invoke-Checked claude @("plugin", "update", $pluginId)
    } else {
        Write-Host "Installing Claude Code plugin $pluginId..." -ForegroundColor Cyan
        Invoke-Checked claude @("plugin", "install", $pluginId)
    }
    Write-Host "Claude Code: restart the session to load the agents and skills." -ForegroundColor Green
}

Write-Host "Done!" -ForegroundColor Green
