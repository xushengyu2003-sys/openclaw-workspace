@echo off
chcp 65001 >nul
echo ============================================
echo 🤖 飞书机器人验证测试
echo ============================================
echo.
echo 正在测试7个机器人的连接状态...
echo.

"C:\Users\Think\AppData\Local\Microsoft\WindowsApps\python.exe" "%~dp0send_feishu_bot_simple.py" --test

echo.
echo ============================================
echo 测试完成！
echo ============================================
echo.
pause
