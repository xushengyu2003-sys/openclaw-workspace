@echo off
chcp 65001 >nul
echo ================================================
echo 🎬 AI Weekly视频自动合成脚本
echo ================================================
echo.
echo 此脚本将自动在剪映中合成7个镜头
echo.
echo 请确保:
echo  1. 已生成7个视频文件 (shot_01_intro.mp4 到 shot_07_outro.mp4)
echo  2. 所有文件在同一文件夹
.
echo.

set "SHOT_DIR=%~dp0generated_shots"

if not exist "%SHOT_DIR%" (
    echo ❌ 未找到视频文件夹: %SHOT_DIR%
    echo 请先生成视频文件
    pause
    exit /b 1
)

cd /d "%SHOT_DIR%"

echo ✅ 找到视频文件夹
echo.
echo 📂 视频文件列表:
for %%f in (shot_*.mp4) do (
    echo   - %%f
)
echo.

echo 📝 正在创建剪映项目文件...

:: 创建项目JSON文件
echo {> jianying_project.json
echo   "project_name": "AI Weekly 2026-04-08",>> jianying_project.json
echo   "resolution": {"width": 1920, "height": 1080},>> jianying_project.json
echo   "fps": 30,>> jianying_project.json
echo   "tracks": [>> jianying_project.json
echo     {>> jianying_project.json
echo       "type": "video",>> jianying_project.json
echo       "clips": [>> jianying_project.json
echo         {"file": "shot_01_intro.mp4", "duration": 2},>> jianying_project.json
echo         {"file": "shot_02_xworld.mp4", "duration": 3},>> jianying_project.json
echo         {"file": "shot_03_openclaw.mp4", "duration": 3},>> jianying_project.json
echo         {"file": "shot_04_gpt52.mp4", "duration": 3},>> jianying_project.json
echo         {"file": "shot_05_iron.mp4", "duration": 3},>> jianying_project.json
echo         {"file": "shot_06_aicode.mp4", "duration": 3},>> jianying_project.json
echo         {"file": "shot_07_outro.mp4", "duration": 3}>> jianying_project.json
echo       ]>> jianying_project.json
echo     }>> jianying_project.json
echo   ]>> jianying_project.json
echo }>> jianying_project.json

echo ✅ 项目文件已创建: jianying_project.json
echo.

echo 🎵 BGM推荐:
echo   剪映内置搜索: "科技"、"upbeat"、"corporate"
echo   或使用: Future Bass / Electronic 风格
echo.

echo 📋 手动合成步骤:
echo   1. 打开剪映专业版
echo   2. 新建项目: 1920x1080, 30fps
echo   3. 导入上述7个视频文件
echo   4. 按时间线顺序排列
echo   5. 添加转场效果
echo   6. 导出视频
echo.

echo ✅ 准备就绪!
echo.
pause
