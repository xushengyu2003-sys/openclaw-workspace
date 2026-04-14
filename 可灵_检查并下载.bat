@echo off
chcp 65001 >nul
echo ================================================
echo 📥 可灵视频检查和下载工具
echo ================================================
echo.

set "ACCESS_KEY=AgMpC9FaBPKEgd9baMMQMyyHTDCJerPy"
set "SECRET_KEY=rMLp8fEDEm4bCK3b9JGt4JkTAQpkEgTC"
set "BASE_URL=https://api.klingai.com"

cd /d "%~dp0"
cd "kling_videos" 2>nul

echo 📁 当前目录: %cd%
echo.

:: 获取Token
echo 🔑 获取API Token...
curl -s -X POST "%BASE_URL%/v1/token" ^
  -H "Content-Type: application/json" ^
  -d "{\"accessKey\":\"%ACCESS_KEY%\",\"secretKey\":\"%SECRET_KEY%\"}" ^
  -o token.json

for /f "tokens=*" %%a in ('findstr "\"token\"" token.json') do set "TOKEN_LINE=%%a"
set "TOKEN=%TOKEN_LINE:{"token":"=%"
set "TOKEN=%TOKEN:"=%"
set "TOKEN=%TOKEN:}=%"

echo ✅ Token获取成功
echo.

:: 检查每个任务
echo 🔍 检查视频生成状态...
echo.

:: 定义任务ID和文件名
call :check_and_download "task_01.json" "01_intro.mp4" "片头"
call :check_and_download "task_02.json" "02_xworld.mp4" "小鹏X-World"
call :check_and_download "task_03.json" "03_openclaw.mp4" "OpenClaw多Agent"
call :check_and_download "task_04.json" "04_gpt52.mp4" "GPT-5.2升级"
call :check_and_download "task_05.json" "05_iron.mp4" "IRON机器人"
call :check_and_download "task_06.json" "06_aicode.mp4" "AI编程份额"
call :check_and_download "task_07.json" "07_outro.mp4" "片尾CTA"

echo.
echo ================================================
echo 📊 下载完成！
echo ================================================
echo.
echo 视频文件列表:
for %%f in (*.mp4) do (
    echo   - %%f
)
echo.
pause
exit /b

:check_and_download
set "TASK_FILE=%~1"
set "OUTPUT_FILE=%~2"
set "NAME=%~3"

if not exist "%TASK_FILE%" (
    echo ⏭️ 跳过 %NAME% - 未找到任务文件
    goto :eof
)

:: 提取task_id
for /f "tokens=*" %%a in ('findstr "\"task_id\"" %TASK_FILE%') do (
    set "TASK_ID_LINE=%%a"
)
set "TASK_ID=%TASK_ID_LINE:{"data":{"task_id":"=%"
set "TASK_ID=%TASK_ID:"=%"
set "TASK_ID=%TASK_ID:}=%"

echo [%NAME%]
echo   任务ID: %TASK_ID%

:: 检查状态
curl -s "%BASE_URL%/v1/videos/status/%TASK_ID%" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -o status_%OUTPUT_FILE:.mp4=%.json

:: 解析状态
for /f "tokens=*" %%a in ('findstr "\"status\"" status_%OUTPUT_FILE:.mp4=%.json') do (
    set "STATUS_LINE=%%a"
)
set "STATUS=%STATUS_LINE:{"data":{"status":"=%"
set "STATUS=%STATUS:"=%"

if "%STATUS%"=="completed" (
    echo   状态: ✅ 完成，准备下载...
    
    :: 提取视频URL
    for /f "tokens=*" %%a in ('findstr "\"video_url\"" status_%OUTPUT_FILE:.mp4=%.json') do (
        set "URL_LINE=%%a"
    )
    set "URL=%URL_LINE:{"data":{"video_url":"=%"
    set "URL=%URL:"=%"
    
    :: 下载视频
    echo   下载中...
    curl -s -L "%URL%" -o "%OUTPUT_FILE%"
    
    if exist "%OUTPUT_FILE%" (
        for %%F in ("%OUTPUT_FILE%") do set "SIZE=%%~zF"
        echo   ✅ 已保存: %OUTPUT_FILE% (%SIZE% bytes)
    ) else (
        echo   ❌ 下载失败
    )
) else if "%STATUS%"=="failed" (
    echo   状态: ❌ 生成失败
) else (
    echo   状态: ⏳ %STATUS% (仍在生成中)
)

echo.
goto :eof
