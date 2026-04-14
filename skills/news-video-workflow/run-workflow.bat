@echo off
chcp 65001 >nul
echo ================================================
echo 🤖 AI资讯动画视频 - 一键生成工具
echo ================================================
echo.

set WORKFLOW_DIR=%~dp0
set WORKSPACE_DIR=C:\Users\Think\.openclaw\workspace

echo 选择操作:
echo 1. 生成字幕文件 (SRT)
echo 2. 生成Kling AI Prompt
echo 3. 执行Kling视频生成
echo 4. 查看项目文件
echo 5. 打开使用指南
echo.

set /p choice=请输入选项 (1-5): 

if "%choice%"=="1" goto generate_srt
if "%choice%"=="2" goto generate_prompt
if "%choice%"=="3" goto kling_generate
if "%choice%"=="4" goto open_files
if "%choice%"=="5" goto open_guide
goto end

:generate_srt
echo.
echo 📝 正在生成字幕文件...
echo.
python "%WORKFLOW_DIR%scripts\generate_news_subtitles.py" --input "%WORKFLOW_DIR%news-data.json" --output "%WORKSPACE_DIR%\ai-weekly-output.srt"
echo.
pause
goto end

:generate_prompt
echo.
echo 🎬 正在生成Kling AI Prompt...
echo.
python "%WORKFLOW_DIR%scripts\generate_news_subtitles.py" --input "%WORKFLOW_DIR%news-data.json" --output "%WORKSPACE_DIR%\ai-weekly-output.srt" --prompt
echo.
echo ✅ Prompt已生成!
echo 文件位置: %WORKSPACE_DIR%\ai-weekly-output-kling-prompt.txt
echo.
pause
goto end

:kling_generate
echo.
echo 🚀 启动Kling AI视频生成...
echo.
echo 请确保已阅读 ai-weekly-04-08-kling-prompt.txt 中的Prompt
echo.
powershell -ExecutionPolicy Bypass -File "%WORKFLOW_DIR%..\kling-video\scripts\generate.ps1" -Mode text -Input1 "AI Weekly news digest video, dark tech style, 20 seconds" -Duration 20 -AspectRatio "16:9"
echo.
pause
goto end

:open_files
echo.
echo 📂 打开项目文件夹...
explorer "%WORKSPACE_DIR%"
goto end

:open_guide
echo.
echo 📖 打开使用指南...
notepad "%WORKFLOW_DIR%SKILL.md"
goto end

:end
echo.
echo ================================================
echo 操作完成!
echo ================================================
