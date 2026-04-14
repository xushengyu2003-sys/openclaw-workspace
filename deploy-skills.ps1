# OpenClaw 技能部署脚本
# 在代理配置完成后运行此脚本

$ErrorActionPreference = "Stop"

# 安装目录
$skillsSource = "C:\Users\Think\.openclaw\openclaw-skills"
$skillsTarget = "C:\Users\Think\AppData\Roaming\npm\node_modules\openclaw\skills"
$extensionsSource = "C:\Users\Think\.openclaw\openclaw-skills\extensions"
$extensionsTarget = "C:\Users\Think\AppData\Roaming\npm\node_modules\openclaw\extensions"

Write-Host "🚀 开始部署 OpenClaw 技能..." -ForegroundColor Cyan

# 检查源目录
if (-not (Test-Path $skillsSource)) {
    Write-Host "❌ 源目录不存在: $skillsSource" -ForegroundColor Red
    Write-Host "请先下载 OpenClaw 仓库到此目录" -ForegroundColor Yellow
    exit 1
}

# 创建目标目录
New-Item -ItemType Directory -Force -Path $skillsTarget | Out-Null
New-Item -ItemType Directory -Force -Path $extensionsTarget | Out-Null

# 复制核心技能
Write-Host "📦 复制核心技能..." -ForegroundColor Yellow
$coreSkills = @("coding-agent", "weather", "healthcheck", "skill-creator")
foreach ($skill in $coreSkills) {
    $sourcePath = Join-Path $skillsSource "skills\$skill"
    if (Test-Path $sourcePath) {
        Copy-Item -Recurse -Force $sourcePath "$skillsTarget\$skill"
        Write-Host "  ✓ $skill" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $skill (未找到)" -ForegroundColor Red
    }
}

# 复制扩展
Write-Host "📦 复制扩展..." -ForegroundColor Yellow
$extensions = @("open-prose")
foreach ($ext in $extensions) {
    $sourcePath = Join-Path $extensionsSource "$ext"
    if (Test-Path $sourcePath) {
        Copy-Item -Recurse -Force $sourcePath "$extensionsTarget\$ext"
        Write-Host "  ✓ $ext" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $ext (未找到)" -ForegroundColor Red
    }
}

# 复制飞书技能
Write-Host "📦 复制飞书技能..." -ForegroundColor Yellow
$feishuSkills = @("feishu-doc", "feishu-drive", "feishu-wiki", "feishu-perm", "feishu-chat")
$feishuSource = Join-Path $extensionsSource "feishu\skills"
foreach ($skill in $feishuSkills) {
    $sourcePath = Join-Path $feishuSource $skill
    if (Test-Path $sourcePath) {
        Copy-Item -Recurse -Force $sourcePath "$skillsTarget\$skill"
        Write-Host "  ✓ $skill" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $skill (未找到)" -ForegroundColor Red
    }
}

Write-Host "`n✅ 部署完成！" -ForegroundColor Green
Write-Host "技能列表：" -ForegroundColor Cyan
Get-ChildItem $skillsTarget -Directory | Select-Object Name
