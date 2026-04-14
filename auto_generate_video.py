#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI资讯视频 - 全自动生成合成工具
功能: 使用可灵API自动生成7个镜头并合成为完整视频
使用方法: python auto_generate_video.py
"""

import urllib.request
import urllib.error
import json
import time
import os
import sys
from datetime import datetime

# ============================================
# 可灵API配置
# ============================================
ACCESS_KEY = "ANtMF4RMAftaApDLP9EEFRf8LHPbHDAa"
SECRET_KEY = "PTCrRYrLKJbQTbK3Rtk8PYr9RKgtCNCk"
BASE_URL = "https://api.klingai.com"

# ============================================
# 7个镜头的Prompt配置
# ============================================
SHOTS = [
    {
        "id": 1,
        "name": "片头标题",
        "filename": "shot_01_intro",
        "duration": 2,
        "prompt": "Professional tech news intro animation. Dark background #0A0A0F with glowing cyan particles. Large 3D text 'AI WEEKLY' and '04.01-04.08' in center, neon cyan outline #00D4FF, spring bounce animation from top, cinematic motion graphics style, 4K quality."
    },
    {
        "id": 2,
        "name": "新闻1-小鹏X-World",
        "filename": "shot_02_xworld",
        "duration": 3,
        "prompt": "Tech news scene. Dark background #0A0A0F, vertical cyan timeline on left with glowing node. Right side: stylized 3D car icon with data streams, text '小鹏X-World世界模型发布' in white, subtitle '自研视频生成模型助力自动驾驶', source '小鹏汽车 · 04.01'. Car icon flies in from right with rotation, text slides from left, professional news graphics style, cyan accent #00D4FF."
    },
    {
        "id": 3,
        "name": "新闻2-OpenClaw多Agent",
        "filename": "shot_03_openclaw",
        "duration": 3,
        "prompt": "Tech news scene. Dark background, vertical cyan timeline with second node glowing. Multiple robot/AI agent icons arranged in coordination formation, data connection lines flowing between them. Text 'OpenClaw多Agent协同工作流', subtitle '7机器人并行，飞书深度集成', source 'OpenClaw社区 · 04.02'. Icons fly in sequentially from right, cyan accent #00D4FF, professional corporate tech style."
    },
    {
        "id": 4,
        "name": "新闻3-GPT-5.2升级",
        "filename": "shot_04_gpt52",
        "duration": 3,
        "prompt": "Tech news scene. Dark background, timeline with third node glowing. Central visualization: 3D brain with glowing neural network connections pulsing with light. Large '40%' number in cyan #00D4FF prominently displayed. Text 'GPT-5.2多模态升级', subtitle '延迟降40%，API性能大幅提升', source 'OpenAI · 04.03'. Brain pulses with breathing effect, neural connections light up sequentially."
    },
    {
        "id": 5,
        "name": "新闻4-IRON机器人",
        "filename": "shot_05_iron",
        "duration": 3,
        "prompt": "Tech news scene. Dark industrial background, timeline with fourth node glowing. Full-body humanoid robot with metallic joints and glowing cyan parts walks from right to center, demonstrating synchronized mirror gait. Text '人形机器人IRON量产加速', subtitle '70%技术源自汽车，镜像步态突破', source '小鹏汽车 · 04.05'. Robot has mechanical details, factory lighting atmosphere."
    },
    {
        "id": 6,
        "name": "新闻5-AI编程份额",
        "filename": "shot_06_aicode",
        "duration": 3,
        "prompt": "Tech news scene. Dark background with code editor aesthetic, timeline with fifth node glowing. Large '50%' number in cyan #00D4FF glows prominently at center. Code lines auto-typing on screen background. Text 'AI编程首超50%市场份额', subtitle '开发者效率提升35%', source 'GitHub报告 · 04.06'. Progress bar animation fills up, professional data visualization style."
    },
    {
        "id": 7,
        "name": "片尾CTA",
        "filename": "shot_07_outro",
        "duration": 3,
        "prompt": "Professional outro animation. Dark background #0A0A0F with subtle floating particles. Center text '关注获取更多' in white, subtitle 'AI前沿资讯' in cyan #00D4FF. Breathing pulse animation: scale 1.0 to 1.05, opacity 0.8 to 1.0, smooth looping. Soft glow effect on text, calm professional atmosphere, cinematic quality."
    }
]

# ============================================
# API调用函数
# ============================================

def get_token():
    """获取可灵API访问令牌"""
    url = f"{BASE_URL}/v1/token"
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "accessKey": ACCESS_KEY,
        "secretKey": SECRET_KEY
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
                return result["data"]["token"]
            else:
                print(f"❌ 获取token失败: {result}")
                return None
    except Exception as e:
        print(f"❌ Token请求错误: {e}")
        return None

def submit_video_task(token, prompt, duration, aspect_ratio="16:9"):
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
        "model": "kling-v1-5"  # 使用可灵1.5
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
                return result["data"]["task_id"]
            else:
                print(f"❌ 提交任务失败: {result}")
                return None
    except Exception as e:
        print(f"❌ 提交任务错误: {e}")
        return None

def check_task_status(token, task_id):
    """检查任务状态"""
    url = f"{BASE_URL}/v1/videos/status/{task_id}"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get("code") == 200:
                return result["data"]
            else:
                print(f"❌ 查询状态失败: {result}")
                return None
    except Exception as e:
        print(f"❌ 查询状态错误: {e}")
        return None

def download_video(url, filename):
    """下载视频文件"""
    try:
        filepath = f"{filename}.mp4"
        urllib.request.urlretrieve(url, filepath)
        return filepath
    except Exception as e:
        print(f"❌ 下载失败: {e}")
        return None

# ============================================
# 主流程
# ============================================

def main():
    print("=" * 60)
    print("🎬 AI资讯视频全自动生成工具")
    print("=" * 60)
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # 获取token
    print("\n🔑 正在获取API访问令牌...")
    token = get_token()
    if not token:
        print("❌ 无法获取API令牌，请检查配置")
        return
    print("✅ 令牌获取成功")
    
    # 创建输出目录
    output_dir = "generated_shots"
    os.makedirs(output_dir, exist_ok=True)
    os.chdir(output_dir)
    
    # 提交所有任务
    print("\n📤 正在提交7个视频生成任务...")
    tasks = []
    for shot in SHOTS:
        print(f"  提交 [{shot['id']}/7] {shot['name']}...", end=" ")
        task_id = submit_video_task(token, shot["prompt"], shot["duration"])
        if task_id:
            tasks.append({
                "shot": shot,
                "task_id": task_id,
                "status": "pending"
            })
            print(f"✅ 任务ID: {task_id[:20]}...")
        else:
            print("❌ 失败")
        time.sleep(1)  # 避免请求过快
    
    print(f"\n✅ 成功提交 {len(tasks)}/7 个任务")
    
    # 等待所有任务完成
    print("\n⏳ 等待视频生成完成 (预计15-25分钟)...")
    print("按Ctrl+C可以中断，已生成的视频会被保存\n")
    
    completed = 0
    while completed < len(tasks):
        for task in tasks:
            if task["status"] == "completed":
                continue
            
            status_data = check_task_status(token, task["task_id"])
            if not status_data:
                continue
            
            status = status_data.get("status")
            
            if status == "completed":
                video_url = status_data.get("video_url")
                if video_url:
                    print(f"✅ [{task['shot']['id']}/7] {task['shot']['name']} 完成，下载中...")
                    filepath = download_video(video_url, task["shot"]["filename"])
                    if filepath:
                        task["status"] = "completed"
                        task["filepath"] = filepath
                        completed += 1
                        print(f"   已保存: {filepath}")
            elif status == "failed":
                print(f"❌ [{task['shot']['id']}/7] {task['shot']['name']} 生成失败")
                task["status"] = "failed"
                completed += 1
            else:
                # 仍在处理中
                progress = status_data.get("progress", "unknown")
                print(f"⏳ [{task['shot']['id']}/7] {task['shot']['name']} - {status} ({progress}%)")
        
        if completed < len(tasks):
            print(f"\n进度: {completed}/{len(tasks)} 完成，60秒后再次检查...\n")
            time.sleep(60)
    
    print("\n" + "=" * 60)
    print("📊 生成结果汇总")
    print("=" * 60)
    
    success_count = sum(1 for t in tasks if t["status"] == "completed")
    print(f"成功: {success_count}/{len(tasks)}")
    
    for task in tasks:
        status_icon = "✅" if task["status"] == "completed" else "❌"
        print(f"{status_icon} [{task['shot']['id']}] {task['shot']['name']}")
    
    # 自动合成视频
    if success_count == len(tasks):
        print("\n🎞️ 所有镜头已生成，开始自动合成...")
        merge_videos()
    else:
        print(f"\n⚠️ 只有 {success_count}/{len(tasks)} 个镜头成功生成")
        print("请检查失败的镜头，然后手动合成")

def merge_videos():
    """使用FFmpeg自动合成视频"""
    print("\n" + "=" * 60)
    print("🎬 自动合成视频")
    print("=" * 60)
    
    # 检查FFmpeg是否安装
    ffmpeg_check = os.system("ffmpeg -version >nul 2>&1")
    if ffmpeg_check != 0:
        print("⚠️ 未检测到FFmpeg，将生成合成脚本供您手动执行")
        create_ffmpeg_script()
        return
    
    # 创建文件列表
    file_list = "file_list.txt"
    with open(file_list, "w", encoding="utf-8") as f:
        for shot in SHOTS:
            filename = f"{shot['filename']}.mp4"
            if os.path.exists(filename):
                f.write(f"file '{filename}'\n")
    
    # 合成命令
    output_file = "AI_Weekly_2026-04-08_Final.mp4"
    cmd = f'ffmpeg -f concat -safe 0 -i {file_list} -c copy {output_file}'
    
    print(f"执行: {cmd}")
    result = os.system(cmd)
    
    if result == 0 and os.path.exists(output_file):
        print(f"\n✅ 视频合成成功!")
        print(f"📁 输出文件: {output_file}")
        print(f"📂 文件位置: {os.path.abspath(output_file)}")
    else:
        print("\n❌ 合成失败，请检查FFmpeg配置")
        create_ffmpeg_script()

def create_ffmpeg_script():
    """创建FFmpeg合成脚本"""
    # 创建Windows批处理脚本
    bat_content = "@echo off\nchcp 65001 >nul\necho.\necho 🎬 AI Weekly视频合成脚本\necho ================================\necho.\necho 正在合成7个镜头...\n\n"
    
    for shot in SHOTS:
        bat_content += f'if not exist "{shot["filename"]}.mp4" (\n'
        bat_content += f'  echo 错误: 找不到 {shot["filename"]}.mp4\n'
        bat_content += f'  pause\n'
        bat_content += f'  exit\n'
        bat_content += f')\n\n'
    
    bat_content += '\necho 所有镜头文件已找到\necho 开始合成...\n\n'
    bat_content += 'ffmpeg -f concat -safe 0 -i file_list.txt -c copy "AI_Weekly_2026-04-08_Final.mp4"\n\n'
    bat_content += 'if %errorlevel% == 0 (\n'
    bat_content += '  echo.\n'
    bat_content += '  echo ✅ 合成成功!\n'
    bat_content += '  echo 输出文件: AI_Weekly_2026-04-08_Final.mp4\n'
    bat_content += ') else (\n'
    bat_content += '  echo.\n'
    bat_content += '  echo ❌ 合成失败，请检查FFmpeg是否安装\n'
    bat_content += ')\n\n'
    bat_content += 'pause\n'
    
    with open("merge_videos.bat", "w", encoding="utf-8") as f:
        f.write(bat_content)
    
    # 创建文件列表
    with open("file_list.txt", "w", encoding="utf-8") as f:
        for shot in SHOTS:
            f.write(f"file '{shot['filename']}.mp4'\n")
    
    print("\n📝 已创建合成脚本:")
    print("  - merge_videos.bat (双击运行)")
    print("  - file_list.txt (镜头列表)")
    print("\n💡 提示: 需要先安装FFmpeg才能自动合成")
    print("   或导入所有镜头到剪映手动合成")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断，已生成的视频已保存")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 程序错误: {e}")
        import traceback
        traceback.print_exc()
