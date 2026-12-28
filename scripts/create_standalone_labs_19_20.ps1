# Creates standalone Lab 19 and Lab 20 repositories from the reviewed central staging prototypes.
# Run in PowerShell 7+ after installing Git, Python 3 and GitHub CLI (gh).
# Example: .\scripts\create_standalone_labs_19_20.ps1 -Visibility public

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('public', 'private')]
    [string]$Visibility
)

$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ge 7) {
    $PSNativeCommandUseErrorActionPreference = $false
}

function Invoke-Native {
    param([string]$File, [string[]]$Arguments)
    & $File @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$File failed with exit code $LASTEXITCODE"
    }
}

foreach ($command in @('git', 'gh', 'python')) {
    if (-not (Get-Command $command -ErrorAction SilentlyContinue)) {
        throw "Required command not found: $command"
    }
}

Invoke-Native -File 'gh' -Arguments @('auth', 'status')

$owner = 'tr-yann'
$centralUrl = 'https://github.com/tr-yann/tr-yann.git'
$tempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("portfolio-labs19-20-" + [guid]::NewGuid().ToString('N'))
$visibilityFlag = if ($Visibility -eq 'public') { '--public' } else { '--private' }

$labs = @(
    @{
        Repo = 'lab19-ma-corporate-development'
        Description = 'Advanced M&A, corporate development, cross-border due diligence, valuation and post-merger integration laboratory.'
        Staging = 'proposed-labs/lab19-ma-corporate-development'
        Spec = 'docs/proposed-labs/LAB19_MA_CORPORATE_DEVELOPMENT_SPEC_EN.md'
    },
    @{
        Repo = 'lab20-geopolitical-country-risk'
        Description = 'Advanced geopolitical and country-risk intelligence, scenario analysis, international investment and resilience laboratory.'
        Staging = 'proposed-labs/lab20-geopolitical-country-risk'
        Spec = 'docs/proposed-labs/LAB20_GEOPOLITICAL_COUNTRY_RISK_SPEC_EN.md'
    }
)

try {
    Invoke-Native -File 'git' -Arguments @('clone', '--depth', '1', $centralUrl, $tempRoot)

    foreach ($lab in $labs) {
        $fullName = "$owner/$($lab.Repo)"
        $destination = Join-Path $tempRoot $lab.Repo

        # Do not overwrite or modify an existing repository.
        & gh repo view $fullName --json name 2>$null | Out-Null
        if ($LASTEXITCODE -eq 0) {
            throw "Repository already exists: $fullName. No changes were made to it."
        }

        New-Item -ItemType Directory -Path $destination | Out-Null
        Copy-Item -Path (Join-Path $tempRoot (Join-Path 'tr-yann' $lab.Staging) '*') -Destination $destination -Recurse -Force

        $docs = Join-Path $destination 'docs'
        New-Item -ItemType Directory -Path $docs -Force | Out-Null
        Copy-Item -Path (Join-Path $tempRoot (Join-Path 'tr-yann' $lab.Spec)) -Destination (Join-Path $docs 'advanced-specification.md')
        Copy-Item -Path (Join-Path $tempRoot 'tr-yann/docs/ADVANCED_20_LAB_DEVELOPMENT_PROGRAMME_EN.md') -Destination $docs
        Copy-Item -Path (Join-Path $tempRoot 'tr-yann/docs/PORTFOLIO_PATHWAY_MATRIX_EN_FR.md') -Destination $docs

        Push-Location $destination
        try {
            Invoke-Native -File 'python' -Arguments @('-m', 'unittest', 'discover', '-s', '.', '-p', 'test_*.py', '-v')
            Invoke-Native -File 'git' -Arguments @('init', '-b', 'main')
            Invoke-Native -File 'git' -Arguments @('add', '--all')
            Invoke-Native -File 'git' -Arguments @('commit', '-m', "Initial advanced delivery for $($lab.Repo)")
            Invoke-Native -File 'gh' -Arguments @('repo', 'create', $fullName, $visibilityFlag, '--description', $lab.Description, '--source', '.', '--remote', 'origin', '--push')
        }
        finally {
            Pop-Location
        }
        Write-Host "Created and pushed $fullName"
    }
}
finally {
    if (Test-Path $tempRoot) {
        Remove-Item -Path $tempRoot -Recurse -Force
    }
}

Write-Host 'Both standalone repositories were created and pushed. Configure branch protection, required checks, Dependabot and secret scanning before treating them as production-ready.'
