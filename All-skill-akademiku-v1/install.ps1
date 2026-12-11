<#
.SYNOPSIS
    Installer lintas-agen untuk AI Research & Academic Writing Workflow (Suite Mother Skill).

.DESCRIPTION
    Memasang paket skill ai-research-workflow secara utuh (Mother Skill SKILL.md,
    Tahap 00-08, _shared/, _integrated_skills/, .claude-plugin/, dan requirements.txt)
    ke direktori skill proyek atau global milik agen AI pilihan Anda tanpa merusak
    tautan relatif antar-modul.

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
    throw "Berkas root SKILL.md tidak ditemukan di '$SourceRoot'. Jalankan skrip ini dari folder root repositori."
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
        { $_ -in @("codex", "opencode", "agents") } {
            if ($InstallScope -eq "global") { return Join-Path $homeDir ".agents\skills\$Name" }
            return Join-Path $ProjPath ".agents\skills\$Name"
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

Write-Host "Memasang '$SkillName' untuk agen '$Target' (cakupan $Scope)..." -ForegroundColor Cyan
Write-Host "  Sumber: $SourceRoot"
Write-Host "  Tujuan: $Destination"

if (Test-Path $Destination) {
    if (-not $Force) {
        throw "Direktori tujuan sudah ada: '$Destination'. Jalankan ulang dengan parameter -Force untuk menimpa."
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
        throw "Verifikasi gagal: '$rel' tidak ditemukan di '$Destination'."
    }
}

Write-Host "Instalasi selesai! $TotalCopied berkas berhasil disalin dan seluruh folder wajib terverifikasi." -ForegroundColor Green

if ($InstallPythonDeps) {
    $ReqFile = Join-Path $Destination "requirements.txt"
    if (Test-Path $ReqFile) {
        Write-Host "Memasang dependensi Python dari requirements.txt..." -ForegroundColor Cyan
        python -m pip install -r $ReqFile
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "pip install mengembalikan exit code $LASTEXITCODE. Pasang manual dengan: python -m pip install -r `"$ReqFile`""
        }
    }
}

Write-Host ""
Write-Host "Langkah berikutnya:" -ForegroundColor Yellow
Write-Host "  1. Panggil Mother Skill di agen Anda lewat '/ai-research-workflow' atau arahkan ke:"
Write-Host "     $Destination\SKILL.md"
Write-Host "  2. Jika paket Python untuk _shared/scripts/ belum terpasang:"
Write-Host "     python -m pip install -r `"$Destination\requirements.txt`""
