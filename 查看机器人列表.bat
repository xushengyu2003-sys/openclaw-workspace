@echo off
chcp 65001 >nul
echo ========================================
echo 📋 飞书机器人列表
echo ========================================
echo.

python "%~dp0send_feishu_bot.py" --list

echo.
echo 按任意键退出...
pause >nul
