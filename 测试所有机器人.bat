@echo off
chcp 65001 >nul
echo ========================================
echo 🤖 飞书机器人批量测试工具
echo ========================================
echo.
echo 正在测试7个机器人的连接状态...
echo.

python "%~dp0send_feishu_bot.py" --test

echo.
echo 测试完成！按任意键退出...
pause >nul
