#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书机器人消息发送工具 - 批量管理版
使用方法：
  1. 发送文本：python send_feishu_bot.py "mini-码农" "消息内容"
  2. 发送富文本：python send_feishu_bot.py --rich "mini-码农" "标题" "内容行1" "内容行2"
  3. 批量发送：python send_feishu_bot.py --all "广播消息"
  4. 测试所有：python send_feishu_bot.py --test
"""

import requests
import json
import sys
import os

# ============================================
# 机器人配置（已预配置）
# ============================================
BOTS = {
    "mini-码农": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/35712017-c341-4be3-aa95-cab73d5104ac",
        "role": "代码开发助手",
        "color": "blue"
    },
    "mini-文案": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/98da44f8-54d1-4978-83f6-492f98a0aa32",
        "role": "文案创作助手",
        "color": "green"
    },
    "mini-运营": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/22d5bbce-d63a-4613-97fe-71e6205cd345",
        "role": "运营助手",
        "color": "orange"
    },
    "mini-设计": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/c726fbf4-010b-401c-b03f-ed0a0bc386ce",
        "role": "设计助手",
        "color": "purple"
    },
    "mini-研判": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/95a016dc-ce32-4fbb-acd1-542210ebd6c0",
        "role": "研究分析助手",
        "color": "red"
    },
    "mini-规划": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/1944995c-e5bc-442c-ad3e-36242751ef93",
        "role": "规划助手",
        "color": "turquoise"
    },
    "mini-管家": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/fe072fa4-7470-4b9b-95c3-3104e2716568",
        "role": "综合助手",
        "color": "grey"
    }
}

def send_text_message(bot_name, message):
    """发送纯文本消息"""
    if bot_name not in BOTS:
        print(f"❌ 错误：找不到机器人「{bot_name}」")
        print(f"可用机器人：{', '.join(BOTS.keys())}")
        return False
    
    webhook = BOTS[bot_name]["webhook"]
    
    payload = {
        "msg_type": "text",
        "content": {
            "text": message
        }
    }
    
    try:
        response = requests.post(webhook, json=payload, timeout=10)
        result = response.json()
        
        if result.get("code") == 0:
            print(f"✅ [{bot_name}] 发送成功")
            return True
        else:
            print(f"❌ [{bot_name}] 发送失败: {result.get('msg')}")
            return False
    except Exception as e:
        print(f"❌ [{bot_name}] 网络错误: {e}")
        return False

def send_rich_message(bot_name, title, contents, note=""):
    """发送富文本消息（带格式）"""
    if bot_name not in BOTS:
        print(f"❌ 错误：找不到机器人「{bot_name}」")
        return False
    
    webhook = BOTS[bot_name]["webhook"]
    color = BOTS[bot_name].get("color", "blue")
    
    # 构建内容元素
    elements = []
    for content in contents:
        elements.append({
            "tag": "div",
            "text": {
                "content": content,
                "tag": "lark_md"
            }
        })
    
    # 添加备注
    if note:
        elements.append({
            "tag": "note",
            "elements": [{"tag": "plain_text", "content": note}]
        })
    
    payload = {
        "msg_type": "interactive",
        "card": {
            "config": {"wide_screen_mode": True},
            "header": {
                "title": {
                    "content": title,
                    "tag": "plain_text"
                },
                "template": color
            },
            "elements": elements
        }
    }
    
    try:
        response = requests.post(webhook, json=payload, timeout=10)
        result = response.json()
        
        if result.get("code") == 0:
            print(f"✅ [{bot_name}] 富文本发送成功")
            return True
        else:
            print(f"❌ [{bot_name}] 发送失败: {result.get('msg')}")
            return False
    except Exception as e:
        print(f"❌ [{bot_name}] 网络错误: {e}")
        return False

def send_to_all(message):
    """广播消息到所有机器人"""
    print(f"📢 广播消息到所有机器人 ({len(BOTS)}个)\n")
    success = 0
    for bot_name in BOTS.keys():
        if send_text_message(bot_name, message):
            success += 1
    
    print(f"\n📊 完成：{success}/{len(BOTS)} 个机器人成功接收")
    return success

def test_all_bots():
    """测试所有机器人"""
    print("=" * 50)
    print("🤖 飞书机器人连接测试")
    print("=" * 50)
    
    success = 0
    for bot_name, config in BOTS.items():
        print(f"\n测试 [{bot_name}] - {config['role']}")
        if send_text_message(bot_name, "🤖 系统测试\n机器人连接正常，可以开始工作！"):
            success += 1
    
    print("\n" + "=" * 50)
    print(f"✅ 测试结果：{success}/{len(BOTS)} 个机器人正常")
    print("=" * 50)
    return success

def show_help():
    """显示帮助信息"""
    help_text = """
========================================
🤖 飞书机器人消息发送工具
========================================

【发送文本消息】
  python send_feishu_bot.py "mini-码农" "你好，这是测试消息"

【发送富文本消息】
  python send_feishu_bot.py --rich "mini-运营" "今日数据" "访问：1000" "转化：5%"

【广播到所有机器人】
  python send_feishu_bot.py --all "系统维护通知：今晚23:00-24:00"

【测试所有机器人】
  python send_feishu_bot.py --test

【查看所有机器人】
  python send_feishu_bot.py --list

----------------------------------------
可用机器人列表：
"""
    print(help_text)
    for name, config in BOTS.items():
        print(f"  • {name:12s} - {config['role']}")
    print("\n========================================")

def list_bots():
    """列出所有机器人"""
    print("=" * 60)
    print("🤖 已配置的飞书机器人")
    print("=" * 60)
    print(f"{'名称':<12} {'角色':<20} {'状态':<10}")
    print("-" * 60)
    
    for name, config in BOTS.items():
        # 简单测试连接
        try:
            response = requests.post(
                config["webhook"], 
                json={"msg_type": "text", "content": {"text": "test"}},
                timeout=5
            )
            result = response.json()
            status = "✅ 正常" if result.get("code") == 0 else "⚠️ 异常"
        except:
            status = "❌ 错误"
        
        print(f"{name:<12} {config['role']:<20} {status:<10}")
    
    print("=" * 60)

def main():
    # 检查参数
    if len(sys.argv) < 2 or sys.argv[1] in ["-h", "--help", "help"]:
        show_help()
        return
    
    # 列出所有机器人
    if sys.argv[1] == "--list":
        list_bots()
        return
    
    # 测试所有机器人
    if sys.argv[1] == "--test":
        test_all_bots()
        return
    
    # 广播消息
    if sys.argv[1] == "--all":
        if len(sys.argv) < 3:
            print("❌ 请提供广播消息内容")
            print('示例：python send_feishu_bot.py --all "广播内容"')
            return
        send_to_all(sys.argv[2])
        return
    
    # 发送富文本消息
    if sys.argv[1] == "--rich":
        if len(sys.argv) < 5:
            print("❌ 富文本消息格式：")
            print('python send_feishu_bot.py --rich "机器人名" "标题" "内容1" "内容2" ...')
            return
        bot_name = sys.argv[2]
        title = sys.argv[3]
        contents = sys.argv[4:]
        send_rich_message(bot_name, title, contents)
        return
    
    # 发送普通文本消息
    bot_name = sys.argv[1]
    message = sys.argv[2] if len(sys.argv) > 2 else "测试消息"
    send_text_message(bot_name, message)

if __name__ == "__main__":
    main()
