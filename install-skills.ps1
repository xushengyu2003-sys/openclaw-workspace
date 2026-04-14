$ErrorActionPreference = "Stop"

$skillsSource = "C:\Users\Think\.openclaw\openclaw-skills"
$skillsTarget = "C:\Users\Think\AppData\Roaming\npm\node_modules\openclaw\skills"
$extensionsSource = "C:\Users\Think\.openclaw\openclaw-skills\extensions"
$extensionsTarget = "C:\Users\Think\AppData\Roaming\npm\node_modules\openclaw\extensions"

Write-Host "Deploying OpenClaw skills..." -ForegroundColor Cyan

New-Item -ItemType Directory -Force -Path $skillsTarget | Out-Null
New-Item -ItemType Directory -Force -Path $extensionsTarget | Out-Null

Write-Host "Copying core skills..." -ForegroundColor Yellow
$coreSkills = @("coding-agent", "weather", "healthcheck", "skill-creator")
foreach ($skill in $coreSkills) {
    $sourcePath = Join-Path $skillsSource "skills\$skill"
    if (Test-Path $sourcePath) {
        Copy-Item -Recurse -Force $sourcePath "$skillsTarget\$skill"
        Write-Host "  OK: $skill" -ForegroundColor Green
    } else {
        Write-Host "  FAIL: $skill (not found)" -ForegroundColor Red
    }
}

Write-Host "Copying extensions..." -ForegroundColor Yellow
$extensions = @("open-prose")
foreach ($ext in $extensions) {
    $sourcePath = Join-Path $extensionsSource "$ext"
    if (Test-Path $sourcePath) {
        Copy-Item -Recurse -Force $sourcePath "$extensionsTarget\$ext"
        Write-Host "  OK: $ext" -ForegroundColor Green
    } else {
        Write-Host "  FAIL: $ext (not found)" -ForegroundColor Red
    }
}

Write-Host "Copying Feishu skills..." -ForegroundColor Yellow
$feishuSkills = @("feishu-doc", "feishu-drive", "feishu-wiki", "feishu-perm", "feishu-chat")
$feishuSource = Join-Path $extensionsSource "feishu\skills"
foreach ($skill in $feishuSkills) {
    $sourcePath = Join-Path $feishuSource $skill
    if (Test-Path $sourcePath) {
        Copy-Item -Recurse -Force $sourcePath "$skillsTarget\$skill"
        Write-Host "  OK: $skill" -ForegroundColor Green
    } else {
        Write-Host "  FAIL: $skill (not found)" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "SUCCESS! Installed skills:" -ForegroundColor Green
Get-ChildItem $skillsTarget -Directory | Select-Object Name
