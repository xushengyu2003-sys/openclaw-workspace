@echo off
chcp 65001 >nul
echo ================================================
echo 🎬 可灵API视频生成工具
echo ================================================
echo.
echo 使用您的API密钥:
echo Access Key: AgMpC9FaBPKEgd9baMMQMyyHTDCJerPy
echo.

set "ACCESS_KEY=AgMpC9FaBPKEgd9baMMQMyyHTDCJerPy"
set "SECRET_KEY=rMLp8fEDEm4bCK3b9JGt4JkTAQpkEgTC"
set "BASE_URL=https://api.klingai.com"

cd /d "%~dp0"

:: 创建输出目录
if not exist "kling_videos" mkdir "kling_videos"
cd "kling_videos"

echo 📁 视频将保存到: %cd%
echo.

:: 步骤1: 获取Token
echo 🔑 正在获取API Token...

curl -s -X POST "%BASE_URL%/v1/token" ^
  -H "Content-Type: application/json" ^
  -d "{\"accessKey\":\"%ACCESS_KEY%\",\"secretKey\":\"%SECRET_KEY%\"}" ^
  -o token_response.json

if not exist "token_response.json" (
    echo ❌ 请求失败，请检查网络连接
    pause
    exit /b 1
)

:: 解析Token（简单方式）
for /f "tokens=*" %%a in ('findstr "\"token\"" token_response.json') do (
    set "TOKEN_LINE=%%a"
)

:: 提取token值（去掉前后缀）
set "TOKEN=%TOKEN_LINE:}"=""
set "TOKEN=%TOKEN:{"token":"=%"
set "TOKEN=%TOKEN:"=%"

if "%TOKEN%"=="" (
    echo ❌ 获取Token失败，响应内容:
    type token_response.json
    pause
    exit /b 1
)

echo ✅ Token获取成功: %TOKEN:~0,30%...
echo.

:: 步骤2: 提交7个视频生成任务
echo 📤 正在提交7个视频生成任务...
echo.

:: 镜头1: 片头
echo [1/7] 提交片头视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Professional tech news intro. Dark background with glowing cyan particles. Large 3D text 'AI WEEKLY' and '04.01-04.08' in center, neon cyan outline #00D4FF, spring bounce animation, cinematic motion graphics, high quality.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_01.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_01.json') do (
    set "TASK1=%%a"
)
echo      任务ID: %TASK1:~0,50%
echo.

:: 镜头2: 小鹏X-World
echo [2/7] 提交小鹏X-World视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Tech news scene. Dark background, vertical cyan timeline on left with glowing node. 3D car icon with data streams on right, title text about X-World AI model, subtitle about autonomous driving, source text, car flies in from right, text slides from left, cyan accent #00D4FF, professional motion graphics.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_02.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_02.json') do (
    set "TASK2=%%a"
)
echo      任务ID: %TASK2:~0,50%
echo.

:: 镜头3: OpenClaw多Agent
echo [3/7] 提交OpenClaw多Agent视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Tech news scene. Dark background, vertical cyan timeline with second glowing node. Multiple robot icons in coordination formation, data lines flowing between them. Title about multi-agent workflow, subtitle about 7 robots and Feishu integration, cyan accent #00D4FF, corporate tech style.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_03.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_03.json') do (
    set "TASK3=%%a"
)
echo      任务ID: %TASK3:~0,50%
echo.

:: 镜头4: GPT-5.2升级
echo [4/7] 提交GPT-5.2升级视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Tech news scene. Dark background, timeline with third glowing node. 3D brain with pulsing neural network connections, large '40%25' number in cyan #00D4FF prominently displayed. Title about GPT-5.2 multimodal upgrade, subtitle about latency reduction, brain breathing effect, data visualization style.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_04.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_04.json') do (
    set "TASK4=%%a"
)
echo      任务ID: %TASK4:~0,50%
echo.

:: 镜头5: IRON机器人
echo [5/7] 提交IRON机器人视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Tech news scene. Dark industrial background, timeline with fourth glowing node. Full-body humanoid robot with metallic joints and cyan glowing parts walks from right to center, demonstrating synchronized mirror gait. Title about IRON robot mass production, subtitle about 70%25 tech from automotive, industrial tech style.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_05.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_05.json') do (
    set "TASK5=%%a"
)
echo      任务ID: %TASK5:~0,50%
echo.

:: 镜头6: AI编程份额
echo [6/7] 提交AI编程份额视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Tech news scene. Dark code editor aesthetic, timeline with fifth glowing node. Large '50%25' number in cyan #00D4FF at center, code lines auto-typing in background. Title about AI coding market share, subtitle about 35%25 efficiency boost, progress bar animation, developer tools style.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_06.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_06.json') do (
    set "TASK6=%%a"
)
echo      任务ID: %TASK6:~0,50%
echo.

:: 镜头7: 片尾CTA
echo [7/7] 提交片尾CTA视频...
curl -s -X POST "%BASE_URL%/v1/videos/text2video" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer %TOKEN%" ^
  -d "{\"prompt\":\"Professional outro animation. Dark background with subtle floating particles. Center text 'Follow for More' and 'AI News' in cyan #00D4FF. Breathing pulse animation, scale and opacity changes, smooth looping, cinematic quality, minimal elegant style.\",\"duration\":5,\"aspect_ratio\":\"16:9\",\"model\":\"kling-v1-5\"}" ^
  -o task_07.json

for /f "tokens=*" %%a in ('findstr "\"task_id\"" task_07.json') do (
    set "TASK7=%%a"
)
echo      任务ID: %TASK7:~0,50%
echo.

echo ✅ 7个任务全部提交成功！
echo.

:: 保存任务ID到文件
echo %TASK1% > task_ids.txt
echo %TASK2% >> task_ids.txt
echo %TASK3% >> task_ids.txt
echo %TASK4% >> task_ids.txt
echo %TASK5% >> task_ids.txt
echo %TASK6% >> task_ids.txt
echo %TASK7% >> task_ids.txt

echo 📋 任务ID已保存到 task_ids.txt
echo.
echo ⏳ 可灵视频生成通常需要3-8分钟/个
echo 请运行 检查并下载视频.bat 来获取完成的视频
echo.

pause
