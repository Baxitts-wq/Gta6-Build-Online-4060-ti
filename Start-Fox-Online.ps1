# PowerShell 5, Start-Fox-Online.ps1 - Fox Hybrid / RC4 build profile for RTX 4060 Ti 8 GB.
# Portable: everything is relative to this script. Your own game files are required (not shipped here).
param(
    [int]$StreamBudgetMB = 3000,
    [int]$CardBudgetMB = 6200,
    [switch]$FrameGeneration2x = $true
)
$ErrorActionPreference = 'Stop'
if (Get-Process larp -ErrorAction SilentlyContinue) { throw 'A game session is already running.' }

$root = Join-Path $PSScriptRoot 'Larp'
$bin = Join-Path $root 'bin'
$gameDir = (Get-Content -LiteralPath (Join-Path $root 'game-dir.txt') -TotalCount 1).Trim()
$title = Join-Path $gameDir 'game_scarlett_master.exe'
if (-not (Test-Path -LiteralPath $title)) {
    Write-Host 'Game folder not found. Edit Larp\game-dir.txt: one line, the folder that contains game_scarlett_master.exe.'
    exit 1
}

$dataDir = Join-Path $PSScriptRoot 'PlayerData'
New-Item -ItemType Directory -Force -Path $dataDir | Out-Null

Get-ChildItem env:LARP_* -ErrorAction SilentlyContinue | ForEach-Object { Remove-Item "env:$($_.Name)" }
$env:LARP_CACHE_DIR        = Join-Path $root 'cache'
$env:LARP_DATA_DIR         = $dataDir
$env:LARP_DLSS_PATH        = Join-Path $bin 'dlss'
$env:LARP_FSR_PATH         = Join-Path $bin 'fsr'
$env:LARP_CONTROLS         = 'mnk'
$env:LARP_CONTROLS_INI     = Join-Path $root 'controls.ini'
$env:LARP_MOUSE_CAMERA     = 'direct'
$env:LARP_OPT_RELEASE_HELD = '1'
$env:LARP_KEYBOARD_DRIVING = '1'
$env:LARP_PROMPTS          = 'keys'
$env:LARP_FRAME_RATE       = '60'

$settings = Join-Path $dataDir '7952987A\settings.ini'
if (Test-Path -LiteralPath $settings) {
    $m = [regex]::Match((Get-Content -LiteralPath $settings -Raw), '(?m)^\s*resolution\s*=\s*(\d+x\d+)\s*$')
    if ($m.Success) { $env:LARP_RESOLUTION = $m.Groups[1].Value }
} else {
    $env:LARP_RESOLUTION = '1920x1080'
}

# Internal DLSS frame generation 2x (+ Ada MFG unlocker). Stack Lossless Scaling x2 in game with Ctrl+Alt+S.
if ($FrameGeneration2x) {
    $env:LARP_FRAME_GENERATION = '2x'
    $env:LARP_MFG_UNLOCKER     = '1'
} else {
    $env:LARP_FRAME_GENERATION = 'off'
}

# 8 GB VRAM profile: shared heap aliasing, no map reserve, no heap coalesce.
$env:LARP_RESIDENCY_ALIAS_POOL = '1'
$env:LARP_MAP_STREAM_RESERVE   = '0'
$env:LARP_HEAP_COALESCE        = '0'
$env:LARP_KEEP_WORLD_LOAD      = '1'

$args_ = @('run', "`"$title`"", '--execute', '--stream-budget', [string]$StreamBudgetMB, '--card-budget', [string]$CardBudgetMB, '--', '-skipToIIS')
$p = Start-Process -FilePath (Join-Path $bin 'larp.exe') -ArgumentList $args_ -WorkingDirectory $root -PassThru
Write-Output "Fox Hybrid - PID $($p.Id). Close this window to stop the script, not the game."



