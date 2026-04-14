@echo off
chcp 65001 >nul
echo ================================================
echo 🎬 AI Weekly视频全自动生成工具
echo ================================================
echo.
echo 使用您的可灵API自动生成7个视频镜头
echo.

:: 查找Python
set "PYTHON_CMD="

:: 尝试不同位置的Python
if exist "C:\Users\Think\AppData\Local\Microsoft\WindowsApps\python.exe" (
    set "PYTHON_CMD=C:\Users\Think\AppData\Local\Microsoft\WindowsApps\python.exe"
)

if "%PYTHON_CMD%"=="" (
    where python >nul 2>&1
    if %errorlevel% == 0 (
        for /f "tokens=*" %%a in ('where python') do (
            set "PYTHON_CMD=%%a"
            goto :found
        )
    )
)

:found
if "%PYTHON_CMD%"=="" (
    echo ❌ 未找到Python，请安装Python 3.8+
    echo 访问: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ 找到Python: %PYTHON_CMD%
echo.

:: 执行生成脚本
echo 🚀 启动全自动视频生成...
echo 预计耗时: 35-45分钟
echo 按Ctrl+C可随时中断
echo.

cd /d "%~dp0"
"%PYTHON_CMD%" kling_auto_generate.py

echo.
echo ================================================
echo 执行结束
echo ================================================
pause
