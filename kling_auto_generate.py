#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI资讯视频 - 可灵API全自动生成合成
使用用户提供的API密钥
"""

import urllib.request
import urllib.error
import json
import time
import os
import sys
from datetime import datetime

# ============================================
# 可灵API配置 (用户提供的密钥)
# ============================================
ACCESS_KEY = "AgMpC9FaBPKEgd9baMMQMyyHTDCJerPy"
SECRET_KEY = "rMLp8fEDEm4bCK3b9JGt4JkTAQpkEgTC"
BASE_URL = "https://api.klingai.com"

# ============================================
# 7个镜头的Prompt配置 (针对可灵1.5优化)
# ============================================
SHOTS = [
    {
        "id": 1,
        "name": "片头标题",
        "filename": "01_intro",
        "duration": 5,  # 可灵最小5秒
        "prompt": "Professional tech news intro. Dark background with glowing cyan particles. Large 3D text 'AI WEEKLY' and '04.01-04.08' in center, neon cyan outline #00D4FF, spring bounce animation, cinematic motion graphics, high quality."
    },
    {
        "id": 2,
        "name": "新闻1-小鹏X-World",
        "filename": "02_xworld",
        "duration": 5,
        "prompt": "Tech news scene. Dark background, vertical cyan timeline on left with glowing node. 3D car icon with data streams on right, title text about X-World AI model, subtitle about autonomous driving, source text, car flies in from right, text slides from left, cyan accent #00D4FF, professional motion graphics."
    },
    {
        "id": 3,
        "name": "新闻2-OpenClaw多Agent",
        "filename": "03_openclaw",
        "duration": 5,
        "prompt": "Tech news scene. Dark background, vertical cyan timeline with second glowing node. Multiple robot icons in coordination formation, data lines flowing between them. Title about multi-agent workflow, subtitle about 7 robots and Feishu integration, cyan accent #00D4FF, corporate tech style."
    },
    {
        "id": 4,
        "name": "新闻3-GPT-5.2升级",
        "filename": "04_gpt52",
        "duration": 5,
        "prompt": "Tech news scene. Dark background, timeline with third glowing node. 3D brain with pulsing neural network connections, large '40%' number in cyan #00D4FF prominently displayed. Title about GPT-5.2 multimodal upgrade, subtitle about latency reduction, brain breathing effect, data visualization style."
    },
    {
        "id": 5,
        "name": "新闻4-IRON机器人",
        "filename": "05_iron",
        "duration": 5,
        "prompt": "Tech news scene. Dark industrial background, timeline with fourth glowing node. Full-body humanoid robot with metallic joints and cyan glowing parts walks from right to center, demonstrating synchronized mirror gait. Title about IRON robot mass production, subtitle about 70% tech from automotive, industrial tech style."
    },
    {
        "id": 6,
        "name": "新闻5-AI编程份额",
        "filename": "06_aicode",
        "duration": 5,
        "prompt": "Tech news scene. Dark code editor aesthetic, timeline with fifth glowing node. Large '50%' number in cyan #00D4FF at center, code lines auto-typing in background. Title about AI coding market share, subtitle about 35% efficiency boost, progress bar animation, developer tools style."
    },
    {
        "id": 7,
        "name": "片尾CTA",
        "filename": "07_outro",
        "duration": 5,
        "prompt": "Professional outro animation. Dark background with subtle floating particles. Center text '关注获取更多' and 'AI前沿资讯' in cyan #00D4FF. Breathing pulse animation, scale and opacity changes, smooth looping, cinematic quality, minimal elegant style."
    }
]

# ============================================
# API调用函数
# ============================================

def get_token():
    """获取可灵API访问令牌"""
    url = f"{BASE_URL}/v1/token"
    headers = {"Content-Type": "application/json"}
    data = {"accessKey": ACCESS_KEY, "secretKey": SECRET_KEY}
    
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(data).encode('utf-8'),
            headers=headers,
            method='POST'
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get("code") == 200:
                token = result["data"]["token"]
                print(f"✅ Token获取成功: {token[:20]}...")
                return token
            else:
                print(f"❌ Token获取失败: {result}")
                return None
    except Exception as e:
        print(f"❌ Token请求错误: {e}")
        return None

def submit_video_task(token, prompt, duration=5, aspect_ratio="16:9"):
    """提交视频生成任务"""
    url = f"{BASE_URL}/v1/videos/text2video"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }
    
    data = {
        "prompt": prompt,
        "duration": duration,
        "aspect_ratio": aspect_ratio,
        "model": "kling-v1-5"
    }
    
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(data).encode('utf-8'),
            headers=headers,
            method='POST'
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get("code") == 200:
                task_id = result["data"]["task_id"]
                print(f"✅ 任务提交成功: {task_id}")
                return task_id
            else:
                print(f"❌ 任务提交失败: {result}")
                return None
    except Exception as e:
        print(f"❌ 提交任务错误: {e}")
        return None

def check_task_status(token, task_id):
    """检查任务状态"""
    url = f"{BASE_URL}/v1/videos/status/{task_id}"
    headers = {"Authorization": f"Bearer {token}"}
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result
    except Exception as e:
        print(f"❌ 查询状态错误: {e}")
        return None

def download_video(url, filepath):
    """下载视频文件"""
    try:
        urllib.request.urlretrieve(url, filepath)
        return True
    except Exception as e:
        print(f"❌ 下载失败: {e}")
        return False

# ============================================
# 主流程
# ============================================

def main():
    print("=" * 70)
    print("🎬 AI Weekly视频 - 可灵API全自动生成")
    print("=" * 70)
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"预计总时长: 35-45分钟 (7个镜头 × 5分钟)")
    print("=" * 70)
    
    # 获取token
    print("\n🔑 正在连接可灵API...")
    token = get_token()
    if not token:
        print("❌ API连接失败，请检查密钥配置")
        return
    
    # 创建输出目录
    output_dir = "ai_weekly_video_output"
    os.makedirs(output_dir, exist_ok=True)
    os.chdir(output_dir)
    
    print(f"📁 输出目录: {os.path.abspath('.')}")
    
    # 提交所有任务
    print("\n📤 正在提交7个视频生成任务到可灵...\n")
    tasks = []
    
    for shot in SHOTS:
        print(f"[{shot['id']}/7] 提交: {shot['name']}...")
        task_id = submit_video_task(token, shot["prompt"], shot["duration"])
        if task_id:
            tasks.append({
                "shot": shot,
                "task_id": task_id,
                "status": "pending",
                "filepath": None
            })
            print(f"      ✅ 任务ID: {task_id[:25]}...")
        else:
            print(f"      ❌ 提交失败")
        time.sleep(2)  # 避免请求过快
    
    if not tasks:
        print("\n❌ 没有成功提交的任务")
        return
    
    print(f"\n✅ 成功提交 {len(tasks)}/7 个任务")
    print("\n⏳ 等待视频生成完成...")
    print("(可灵视频生成通常需要3-8分钟/个)")
    print("按Ctrl+C可以中断，已生成的会保存\n")
    
    # 等待所有任务完成
    check_interval = 30  # 每30秒检查一次
    completed_count = 0
    failed_count = 0
    
    try:
        while completed_count + failed_count < len(tasks):
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 检查任务状态...")
            print(f"进度: {completed_count}完成 / {failed_count}失败 / {len(tasks)}总计\n")
            
            for task in tasks:
                if task["status"] in ["completed", "failed"]:
                    continue
                
                result = check_task_status(token, task["task_id"])
                if not result or result.get("code") != 200:
                    print(f"  ⚠️ 查询任务 {task['shot']['id']} 状态失败")
                    continue
                
                data = result.get("data", {})
                status = data.get("status")
                
                if status == "completed":
                    video_url = data.get("video_url")
                    if video_url:
                        filepath = f"{task['shot']['filename']}.mp4"
                        print(f"  ✅ [{task['shot']['id']}/7] {task['shot']['name']} 完成，下载中...")
                        
                        if download_video(video_url, filepath):
                            task["status"] = "completed"
                            task["filepath"] = filepath
                            completed_count += 1
                            print(f"     已保存: {filepath}")
                        else:
                            task["status"] = "failed"
                            failed_count += 1
                    else:
                        print(f"  ⚠️ [{task['shot']['id']}] 完成但无视频URL")
                        task["status"] = "failed"
                        failed_count += 1
                        
                elif status == "failed":
                    print(f"  ❌ [{task['shot']['id']}/7] {task['shot']['name']} 生成失败")
                    task["status"] = "failed"
                    failed_count += 1
                    
                elif status in ["pending", "processing"]:
                    print(f"  ⏳ [{task['shot']['id']}/7] {task['shot']['name']} - {status}")
                
                time.sleep(0.5)  # 避免查询过快
            
            if completed_count + failed_count < len(tasks):
                print(f"\n{check_interval}秒后再次检查...")
                time.sleep(check_interval)
    
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
        print("已生成的视频已保存")
        return
    
    # 结果汇总
    print("\n" + "=" * 70)
    print("📊 生成结果汇总")
    print("=" * 70)
    print(f"成功: {completed_count}/{len(tasks)}")
    print(f"失败: {failed_count}/{len(tasks)}\n")
    
    for task in tasks:
        icon = "✅" if task["status"] == "completed" else "❌"
        print(f"{icon} [{task['shot']['id']}] {task['shot']['name']}")
        if task["filepath"]:
            print(f"    文件: {task['filepath']}")
    
    # 创建合成脚本
    print("\n" + "=" * 70)
    print("🎞️ 创建视频合成脚本...")
    print("=" * 70)
    
    create_merge_scripts()
    
    if completed_count == len(tasks):
        print("\n✅ 所有镜头生成成功！")
        print("请查看当前目录下的合成脚本：")
        print("  - merge_ffmpeg.bat (使用FFmpeg自动合成)")
        print("  - import_to_jianying.txt (剪映导入说明)")
    else:
        print(f"\n⚠️ 只有 {completed_count}/{len(tasks)} 个镜头成功")
        print("请检查失败的镜头，然后使用合成脚本手动合成")

def create_merge_scripts():
    """创建合成脚本"""
    # FFmpeg批处理脚本
    ffmpeg_bat = '''@echo off
chcp 65001 >nul
echo ================================================
echo 🎬 AI Weekly视频自动合成
echo ================================================
echo.
echo 此脚本将使用FFmpeg自动合成7个镜头
echo.

:: 检查FFmpeg
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到FFmpeg，请先安装FFmpeg
    echo 下载地址: https://ffmpeg.org/download.html
    pause
    exit /b 1
)

echo ✅ FFmpeg已检测到
echo.

:: 检查视频文件
echo 📂 检查视频文件...
'''
    
    for shot in SHOTS:
        ffmpeg_bat += f'if not exist "{shot["filename"]}.mp4" (\n'
        ffmpeg_bat += f'  echo ❌ 缺少文件: {shot["filename"]}.mp4\n'
        ffmpeg_bat += f'  pause\n'
        ffmpeg_bat += f'  exit /b 1\n'
        ffmpeg_bat += f')\n'
    
    ffmpeg_bat += '''
echo ✅ 所有视频文件已找到
echo.
echo 🎞️ 开始合成视频...
echo.

:: 创建文件列表
echo file '01_intro.mp4' > file_list.txt
echo file '02_xworld.mp4' >> file_list.txt
echo file '03_openclaw.mp4' >> file_list.txt
echo file '04_gpt52.mp4' >> file_list.txt
echo file '05_iron.mp4' >> file_list.txt
echo file '06_aicode.mp4' >> file_list.txt
echo file '07_outro.mp4' >> file_list.txt

:: 使用FFmpeg合成
ffmpeg -f concat -safe 0 -i file_list.txt -c copy "AI_Weekly_2026-04-08_Final.mp4"

if %errorlevel% == 0 (
    echo.
    echo ✅ 合成成功！
    echo 📁 输出文件: AI_Weekly_2026-04-08_Final.mp4
    echo.
    echo 🎉 视频制作完成！
) else (
    echo.
    echo ❌ 合成失败
    echo 请检查FFmpeg配置或视频文件
)

echo.
pause
'''
    
    with open("merge_ffmpeg.bat", "w", encoding="utf-8") as f:
        f.write(ffmpeg_bat)
    
    # 剪映导入说明
    jianying_txt = """剪映合成说明
================

1. 打开剪映专业版
2. 新建项目: 1920x1080, 30fps
3. 按顺序导入以下7个视频文件:

   01. 01_intro.mp4      (片头)
   02. 02_xworld.mp4     (小鹏X-World)
   03. 03_openclaw.mp4   (OpenClaw多Agent)
   04. 04_gpt52.mp4      (GPT-5.2升级)
   05. 05_iron.mp4       (IRON机器人)
   06. 06_aicode.mp4     (AI编程份额)
   07. 07_outro.mp4      (片尾CTA)

4. 排列在时间线上(顺序不要错)
5. 添加转场效果(推荐: 闪白/光效)
6. 添加BGM(搜索: 科技/upbeat)
7. 导出视频: MP4, 1920x1080, 30fps

总时长: 约35秒 (可灵最小5秒×7)

================
"""
    
    with open("import_to_jianying.txt", "w", encoding="utf-8") as f:
        f.write(jianying_txt)
    
    print("✅ 合成脚本已创建:")
    print("  - merge_ffmpeg.bat (FFmpeg自动合成)")
    print("  - import_to_jianying.txt (剪映导入说明)")

if __name__ == "__main__":
    main()
