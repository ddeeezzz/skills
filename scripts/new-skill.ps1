param(
  [Parameter(Mandatory=$true)]
  [string]$Name
)

$repoRoot = Split-Path -Parent $PSScriptRoot
$target = Join-Path $repoRoot "skills\$Name"

if(Test-Path -LiteralPath $target){
  Write-Host "Skill 已存在：$target"
  exit 0
}

New-Item -ItemType Directory -Path $target -Force | Out-Null
$template = Join-Path $repoRoot "templates\skill-template\SKILL.md"
Copy-Item -LiteralPath $template -Destination (Join-Path $target 'SKILL.md') -Force

# 替换模板名
(Get-Content -LiteralPath (Join-Path $target 'SKILL.md') -Raw).Replace('your-skill-name', $Name) |
  Set-Content -LiteralPath (Join-Path $target 'SKILL.md') -Encoding UTF8

Write-Host "已创建 skill：$target"
