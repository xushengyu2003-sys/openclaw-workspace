#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI资讯动画视频 - 字幕生成器
使用方法: python generate_news_subtitles.py --input news-data.json --output subtitles.srt
"""

import json
import argparse
from datetime import datetime, timedelta

def format_srt_time(seconds):
    """将秒数转换为SRT时间格式"""
    td = timedelta(seconds=seconds)
    total_seconds = int(td.total_seconds())
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    secs = total_seconds % 60
    milliseconds = int((seconds - total_seconds) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"

def generate_srt(news_data, output_file):
    """生成SRT字幕文件"""
    srt_content = []
    counter = 1
    
    week = news_data.get('week', '本周')
    news_list = news_data.get('news', [])
    
    # 片头 0-2s
    srt_content.append(f"{counter}")
    srt_content.append(f"{format_srt_time(0)} --> {format_srt_time(2)}")
    srt_content.append("AI Weekly")
    srt_content.append(f"{week}")
    srt_content.append("")
    counter += 1
    
    # 新闻 每条3s
    for i, news in enumerate(news_list):
        start_time = 2 + i * 3
        end_time = start_time + 3
        
        title = news.get('title', '')
        subtitle = news.get('subtitle', '')
        source = news.get('source', '')
        date = news.get('date', '')
        
        srt_content.append(f"{counter}")
        srt_content.append(f"{format_srt_time(start_time)} --> {format_srt_time(end_time)}")
        srt_content.append(f"{news.get('icon', '🔹')} {title}")
        if subtitle:
            srt_content.append(subtitle)
        srt_content.append(f"{source} · {date}")
        srt_content.append("")
        counter += 1
    
    # 片尾 17-20s
    srt_content.append(f"{counter}")
    srt_content.append(f"{format_srt_time(17)} --> {format_srt_time(20)}")
    srt_content.append("关注获取更多")
    srt_content.append("AI前沿资讯")
    
    # 写入文件
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(srt_content))
    
    print(f"✅ 字幕文件已生成: {output_file}")
    print(f"📊 包含: 片头 + {len(news_list)}条新闻 + 片尾")

def generate_kling_prompt(news_data):
    """生成Kling AI视频生成Prompt"""
    week = news_data.get('week', '本周')
    news_list = news_data.get('news', [])
    
    prompt = f"""Create a 20-second AI news digest video with dark tech aesthetic.

Background: Deep blue-black gradient (#0A0A0F) with subtle glowing cyan particles floating, futuristic motion graphics style.

0-2s: Title card "AI Weekly {week}" springs in from top with elastic animation, glowing cyan outline (#00D4FF), white text.

"""
    
    for i, news in enumerate(news_list):
        start = 2 + i * 3
        end = start + 3
        icon = news.get('icon', '🔹')
        title = news.get('title', '')
        subtitle = news.get('subtitle', '')
        
        prompt += f"""{start}-{end}s: News item {i+1} - {icon} icon scales up from right with bounce effect, 
\"{title}\" text slides in from left, \"{subtitle}\" fades in from bottom, 
timeline node lights up cyan (#00D4FF).

"""
    
    prompt += """17-20s: End card "关注获取更多 / Follow for More" with breathing pulse animation, 
glowing cyan text on dark background.

Style: Minimalist tech, fast-paced information display, high density, 
cyan (#00D4FF) accents on dark background (#0A0A0F), motion graphics, 4K quality.

Camera: Static shots with smooth text and icon animations, 
vertical timeline connecting all news items.

Lighting: Subtle ambient glow from timeline nodes, cyan rim light on text.
"""
    
    return prompt

def main():
    parser = argparse.ArgumentParser(description='AI资讯动画视频字幕生成器')
    parser.add_argument('--input', '-i', default='news-data.json', 
                        help='输入的JSON新闻数据文件')
    parser.add_argument('--output', '-o', default='subtitles.srt',
                        help='输出的SRT字幕文件')
    parser.add_argument('--prompt', '-p', action='store_true',
                        help='同时生成Kling AI Prompt')
    
    args = parser.parse_args()
    
    # 读取新闻数据
    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            news_data = json.load(f)
    except FileNotFoundError:
        print(f"❌ 错误: 找不到文件 {args.input}")
        print("请确保新闻数据文件存在，或使用默认模板创建...")
        create_template(args.input)
        return
    except json.JSONDecodeError:
        print(f"❌ 错误: JSON格式不正确")
        return
    
    # 生成字幕
    generate_srt(news_data, args.output)
    
    # 生成Kling Prompt
    if args.prompt:
        prompt = generate_kling_prompt(news_data)
        prompt_file = args.output.replace('.srt', '-kling-prompt.txt')
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(prompt)
        print(f"✅ Kling Prompt已生成: {prompt_file}")
    
    print("\n🎬 下一步:")
    print("  1. 将字幕文件导入剪映")
    print("  2. 或使用Kling Prompt生成AI视频")

def create_template(filename):
    """创建示例新闻数据模板"""
    template = {
        "week": "04.01-04.08",
        "news": [
            {
                "id": 1,
                "title": "示例新闻标题",
                "subtitle": "这是一句简短的描述",
                "source": "来源名称",
                "date": "04.01",
                "icon": "🔹",
                "keywords": ["关键词1", "关键词2"]
            },
            {
                "id": 2,
                "title": "第二条新闻",
                "subtitle": "描述文字不超过15个字",
                "source": "科技媒体",
                "date": "04.02",
                "icon": "🤖",
                "keywords": ["AI", "机器人"]
            }
        ]
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(template, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 已创建模板文件: {filename}")
    print("请编辑该文件添加您的新闻内容，然后重新运行脚本。")

if __name__ == "__main__":
    main()
