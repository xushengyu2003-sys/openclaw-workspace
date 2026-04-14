@echo off
chcp 65001 >nul
echo ======================================
echo  MemOS 一键部署脚本
echo ======================================
echo.

:: 检查 OpenClaw 是否安装
echo [1/4] 检查 OpenClaw...
openclaw --version >nul 2>&1
if errorlevel 1 (
    echo ❌ OpenClaw 未安装，请先安装
    echo npm install -g openclaw
    pause
    exit /b 1
)
echo ✅ OpenClaw 已安装

:: 创建配置目录
echo [2/4] 创建配置...
if not exist "%USERPROFILE%\.openclaw" mkdir "%USERPROFILE%\.openclaw"

:: 复制配置文件
copy /Y "%~dp0openclaw-memos-config.json" "%USERPROFILE%\.openclaw\openclaw.json" >nul
echo ✅ 配置文件已复制

:: 安装插件
echo [3/4] 安装 MemOS 插件...
echo 正在安装，请稍等...
openclaw plugins install @memtensor/memos-lite-openclaw-plugin
if errorlevel 1 (
    echo ❌ 插件安装失败
    pause
    exit /b 1
)
echo ✅ 插件安装成功

:: 启动 Gateway
echo [4/4] 启动 Gateway...
echo.
echo 正在启动 OpenClaw Gateway...
echo 启动后请访问: http://127.0.0.1:18799
echo.
echo 按任意键启动...
pause >nul

start "" "http://127.0.0.1:18799"
openclaw gateway start

pause
