<#
.SYNOPSIS
    Cross-agent installer for the AI Research & Academic Writing Workflow (Mother Skill Suite).

.DESCRIPTION
    Installs the complete ai-research-workflow skill package (Mother Skill SKILL.md,
    Stages 00-08, _shared/, _integrated_skills/, .claude-plugin/, and requirements.txt)
    into the target AI coding agent's project or global skills directory while preserving
    all relative cross-references.

.EXAMPLE
    .\install.ps1 -Target antigravity -Scope project
    .\install.ps1 -Target claude -Scope global -Force
    .\install.ps1 -Target codex -Scope global -InstallPythonDeps
#>
[CmdletBinding()]
param(
    [ValidateSet("antigravity", "claude", "codex", "opencode", "cursor", "gemini", "windsurf", "copilot", "agents")]
    [string]$Target = "antigravity",

    [ValidateSet("project", "global")]
    [string]$Scope = "project",

    [string]$ProjectPath = (Get-Location).Path,

    [string]$SkillName = "ai-research-workflow",

    [string]$CustomDestination = "",

    [switch]$Force,

    [switch]$InstallPythonDeps
)

$ErrorActionPreference = "Stop"

$SourceRoot = $PSScriptRoot
if (-not (Test-Path (Join-Path $SourceRoot "SKILL.md"))) {
    throw "Could not find root SKILL.md in '$SourceRoot'. Run this script from the repository root."
}

function Resolve-DestinationPath {
    param(
        [string]$Agent,
        [string]$InstallScope,
        [string]$ProjPath,
        [string]$Name,
        [string]$CustomDest
    )

    if (-not [string]::IsNullOrWhiteSpace($CustomDest)) {
        return $CustomDest
    }

    $homeDir = $env:USERPROFILE
    if ([string]::IsNullOrWhiteSpace($homeDir)) {
        $homeDir = $HOME
    }

    switch ($Agent) {
        "antigravity" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".gemini\config\skills\$Name" }
            return Join-Path $ProjPath ".agents\skills\$Name"
        }
        "claude" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".claude\skills\$Name" }
            return Join-Path $ProjPath ".claude\skills\$Name"
        }
        { $_ -in @("codex", "agents") } {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".agents\skills\$Name" }
            return Join-Path $ProjPath ".agents\skills\$Name"
        }
        "opencode" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".config\opencode\skills\$Name" }
            return Join-Path $ProjPath ".opencode\skills\$Name"
        }
        "cursor" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".cursor\skills\$Name" }
            return Join-Path $ProjPath ".cursor\skills\$Name"
        }
        "gemini" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".gemini\skills\$Name" }
            return Join-Path $ProjPath ".gemini\skills\$Name"
        }
        "windsurf" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".codeium\windsurf\skills\$Name" }
            return Join-Path $ProjPath ".windsurf\skills\$Name"
        }
        "copilot" {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".copilot\skills\$Name" }
            return Join-Path $ProjPath ".github\skills\$Name"
        }
    }
}

$Destination = Resolve-DestinationPath -Agent $Target -InstallScope $Scope -ProjPath $ProjectPath -Name $SkillName -CustomDest $CustomDestination

Write-Host "Installing '$SkillName' for target '$Target' ($Scope scope)..." -ForegroundColor Cyan
Write-Host "  Source:      $SourceRoot"
Write-Host "  Destination: $Destination"

if (Test-Path $Destination) {
    if (-not $Force) {
        throw "Destination already exists: '$Destination'. Re-run with -Force to replace the existing installation."
    }
    Remove-Item -Path $Destination -Recurse -Force
}

New-Item -ItemType Directory -Path $Destination -Force | Out-Null

$ExcludedDirs = @(".git", "__pycache__", ".venv", "venv", ".pytest_cache", "tmp_outputs")
$ExcludedFilePatterns = @("*.pyc", "*.pyo", ".DS_Store", "Thumbs.db", "*.tmp")

function Copy-FilteredTree {
    param(
        [string]$SrcDir,
        [string]$DstDir
    )

    $copiedFiles = 0
    $entries = Get-ChildItem -LiteralPath $SrcDir -Force
    foreach ($entry in $entries) {
        if ($entry.PSIsContainer) {
            if ($ExcludedDirs -contains $entry.Name -or $entry.Name -like "*_qc_out") {
                continue
            }
            $nextDst = Join-Path $DstDir $entry.Name
            if (-not (Test-Path $nextDst)) {
                New-Item -ItemType Directory -Path $nextDst -Force | Out-Null
            }
            $copiedFiles += Copy-FilteredTree -SrcDir $entry.FullName -DstDir $nextDst
        }
        else {
            $skip = $false
            foreach ($pat in $ExcludedFilePatterns) {
                if ($entry.Name -like $pat) {
                    $skip = $true
                    break
                }
            }
            if ($skip) { continue }
            Copy-Item -LiteralPath $entry.FullName -Destination (Join-Path $DstDir $entry.Name) -Force
            $copiedFiles++
        }
    }
    return $copiedFiles
}

$TotalCopied = Copy-FilteredTree -SrcDir $SourceRoot -DstDir $Destination

$RequiredPaths = @(
    "SKILL.md",
    "00-ai-research-orchestrator\SKILL.md",
    "01-research-discovery\SKILL.md",
    "02-research-feasibility\SKILL.md",
    "03-literature-review\SKILL.md",
    "04-research-planning\SKILL.md",
    "05-research-execution\SKILL.md",
    "06-data-analysis\SKILL.md",
    "07-academic-writing\SKILL.md",
    "08-quality-control-publication\SKILL.md",
    "_shared\scripts\verify_citations.py",
    "_shared\scripts\imrad_qc_check.py",
    "_integrated_skills"
)

foreach ($rel in $RequiredPaths) {
    $checkPath = Join-Path $Destination $rel
    if (-not (Test-Path $checkPath)) {
        throw "Verification failed: missing '$rel' in '$Destination'."
    }
}

Write-Host "Installation complete! Copied $TotalCopied files and verified all required skill folders." -ForegroundColor Green

if ($InstallPythonDeps) {
    $ReqFile = Join-Path $Destination "requirements.txt"
    if (Test-Path $ReqFile) {
        Write-Host "Installing Python dependencies from requirements.txt..." -ForegroundColor Cyan
        python -m pip install -r $ReqFile
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "pip install returned exit code $LASTEXITCODE. Install manually with: python -m pip install -r `"$ReqFile`""
        }
    }
}

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Invoke the Mother Skill in your agent via '/ai-research-workflow' or point it to:"
Write-Host "     $Destination\SKILL.md"
Write-Host "  2. If Python packages are not yet installed for _shared/scripts/:"
Write-Host "     python -m pip install -r `"$Destination\requirements.txt`""
