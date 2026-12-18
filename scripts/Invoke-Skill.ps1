<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-typography-hierarchy-pairing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-typography-hierarchy-pairing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '277'
$SkillSlug = 'uxd-typography-hierarchy-pairing'
$RepoUrl = 'https://github.com/vbc-official/uxd-typography-hierarchy-pairing.git'

$RequiredInputs = @(
    @{ Field = 'Product Context'; Detail = 'Primary domain (content-heavy editorial, dense B2B SaaS, marketing landing, or mobile app).' },
    @{ Field = 'Brand Typefaces'; Detail = 'Selected display, body, and monospace font families with available weights and variable axes.' },
    @{ Field = 'Viewport Range'; Detail = 'Minimum mobile width (e.g., 360px) and maximum desktop container width (e.g., 1440px).' },
    @{ Field = 'Localization Needs'; Detail = 'Scripts supported (Latin, Vietnamese diacritics, CJK, RTL) affecting ascender/descender clearance.' }
)
$Checklist = @(
    'Complete semantic type scale table (role, font-family, size, weight, line-height, letter-spacing).',
    'CSS clamp() tokens and utility classes ready for theme integration.',
    'Font loading strategy (woff2 subsetting, font-display: swap, fallback metric overrides) minimizing CLS.',
    'Readability audit confirming 200% zoom pass, diacritic clearance, and tabular numerals on numeric UI.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Modular Type Scales, Line-Height Ratios, and Readability Pairing'
            Category = 'UI/UX & Design Systems'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
