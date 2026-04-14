@echo off
chcp 65001 >nul
echo ================================================
echo 🎬 AI Weekly视频全自动生成工具
echo ================================================
echo.
echo 此工具将自动:
echo  1. 使用可灵API生成7个视频镜头
echo  2. 自动下载所有生成的视频
echo  3. 使用FFmpeg自动合成为完整视频
echo.
echo 预计耗时: 20-30分钟
echo.

cd /d "%~dp0"

:: 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未检测到Python，请先安装Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python已检测到
echo.
echo 🚀 开始全自动生成流程...
echo 按Ctrl+C可随时中断
echo.

python auto_generate_video.py

echo.
echo ================================================
echo 执行完成!
echo ================================================
pause
