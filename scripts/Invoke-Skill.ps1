<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-technical-crawl-index-audit.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-technical-crawl-index-audit'
)

$ErrorActionPreference = 'Stop'
$SkillId = '303'
$SkillSlug = 'seo-technical-crawl-index-audit'
$RepoUrl = 'https://github.com/vbc-official/seo-technical-crawl-index-audit.git'

$RequiredInputs = @(
    @{ Field = 'Site Domain & Crawl Export'; Detail = 'Screaming Frog, Sitebulb, or Ahrefs crawl CSV covering status codes, directives, canonicals, and depth.' },
    @{ Field = 'Search Console Indexation Data'; Detail = 'Page Indexing report breakdown (Indexed, Discovered - currently not indexed, Crawled - currently not indexed, Excluded).' },
    @{ Field = 'Robots.txt & XML Sitemaps'; Detail = 'Current `robots.txt` contents and URLs of all active XML sitemap index and child files.' },
    @{ Field = 'Tech Stack & Rendering Mode'; Detail = 'Framework details (SSR, SSG, CSR/SPA, Next.js, WordPress, Shopify) and CDN/reverse-proxy configuration.' }
)
$Checklist = @(
    'Prioritized Technical SEO Audit report segmented into Critical (P0), High (P1), and Medium (P2) engineering tickets.',
    'Clean `robots.txt` and XML sitemap specification ready for deployment.',
    'Redirect and canonical fix sheet with exact source-to-target URL mappings.',
    'Post-fix verification plan covering Search Console re-crawl and log/status re-check.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit'
            Category = 'SEO, Content & Copywriting'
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
