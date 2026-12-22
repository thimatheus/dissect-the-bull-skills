# Copies the Dissect the Bull skills from this clone into an agent's skill folder. No network, no credentials.
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][ValidateSet('project', 'user')][string]$Scope,
    [ValidateSet('claude', 'agents', 'all')][string]$Agent = 'all',
    [string]$Dir = '.',
    [string[]]$Skill,
    [switch]$Uninstall
)
$ErrorActionPreference = 'Stop'

$source = Join-Path (Split-Path -Parent $PSScriptRoot) 'skills'
$marker = '.installed-by-dissect-the-bull'

if ($Scope -eq 'project') {
    if (-not (Test-Path -LiteralPath $Dir -PathType Container)) { throw "Folder not found: $Dir" }
    $base = (Resolve-Path -LiteralPath $Dir).ProviderPath
} else {
    $base = $HOME
}
$folders = switch ($Agent) { 'claude' { @('.claude') } 'agents' { @('.agents') } 'all' { @('.claude', '.agents') } }
if (-not $Skill) { $Skill = Get-ChildItem -LiteralPath $source -Directory | ForEach-Object Name }
foreach ($name in $Skill) {
    if ($name -notmatch '^[a-z0-9-]+$' -or -not (Test-Path -LiteralPath (Join-Path (Join-Path $source $name) 'SKILL.md'))) {
        throw "Unknown skill: $name"
    }
}

$targets = foreach ($folder in $folders) {
    foreach ($name in $Skill) {
        [pscustomobject]@{ Name = $name; Root = Join-Path (Join-Path $base $folder) 'skills' }
    }
}

# Check everything before writing anything, so a conflict leaves no half install.
if (-not $Uninstall) {
    foreach ($t in $targets) {
        $path = Join-Path $t.Root $t.Name
        if ((Test-Path -LiteralPath $path) -and -not (Test-Path -LiteralPath (Join-Path $path $marker))) {
            throw "$path exists and was not installed by this script. Rename or remove it first."
        }
    }
}

foreach ($t in $targets) {
    $path = Join-Path $t.Root $t.Name
    $ours = Test-Path -LiteralPath (Join-Path $path $marker)
    if ($Uninstall) {
        if ($ours) { Remove-Item -LiteralPath $path -Recurse -Force; Write-Output "removed $path" }
    } else {
        New-Item -ItemType Directory -Force -Path $t.Root | Out-Null
        if ($ours) { Remove-Item -LiteralPath $path -Recurse -Force }
        Copy-Item -LiteralPath (Join-Path $source $t.Name) -Destination $path -Recurse
        New-Item -ItemType File -Path (Join-Path $path $marker) | Out-Null
        Write-Output "installed $path"
    }
}
