#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书机器人消息发送工具 - 无依赖版（使用内置urllib）
使用方法：
  python send_feishu_bot_simple.py "mini-码农" "消息内容"
  python send_feishu_bot_simple.py --test
"""

import urllib.request
import urllib.error
import json
import sys

# ============================================
# 7个机器人配置（已预配置）
# ============================================
BOTS = {
    "mini-码农": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/35712017-c341-4be3-aa95-cab73d5104ac",
        "role": "代码开发助手"
    },
    "mini-文案": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/98da44f8-54d1-4978-83f6-492f98a0aa32",
        "role": "文案创作助手"
    },
    "mini-运营": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/22d5bbce-d63a-4613-97fe-71e6205cd345",
        "role": "运营助手"
    },
    "mini-设计": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/c726fbf4-010b-401c-b03f-ed0a0bc386ce",
        "role": "设计助手"
    },
    "mini-研判": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/95a016dc-ce32-4fbb-acd1-542210ebd6c0",
        "role": "研究分析助手"
    },
    "mini-规划": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/1944995c-e5bc-442c-ad3e-36242751ef93",
        "role": "规划助手"
    },
    "mini-管家": {
        "webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/fe072fa4-7470-4b9b-95c3-3104e2716568",
        "role": "综合助手"
    }
}

def send_message(bot_name, message):
    """发送文本消息到飞书机器人"""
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
        data = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        headers = {
            'Content-Type': 'application/json; charset=utf-8'
        }
        
        req = urllib.request.Request(webhook, data=data, headers=headers, method='POST')
        
        with urllib.request.urlopen(req, timeout=10) as response:
            result = json.loads(response.read().decode('utf-8'))
            
            if result.get("code") == 0:
                print(f"✅ [{bot_name}] 发送成功")
                return True
            else:
                print(f"❌ [{bot_name}] 发送失败: {result.get('msg')}")
                return False
                
    except urllib.error.HTTPError as e:
        print(f"❌ [{bot_name}] HTTP错误: {e.code}")
        return False
    except urllib.error.URLError as e:
        print(f"❌ [{bot_name}] 网络错误: {e.reason}")
        return False
    except Exception as e:
        print(f"❌ [{bot_name}] 错误: {e}")
        return False

def test_all_bots():
    """测试所有机器人连接"""
    print("=" * 60)
    print("🤖 飞书机器人连接测试")
    print("=" * 60)
    print(f"测试时间：2026-04-08")
    print(f"机器人数量：{len(BOTS)}个")
    print("=" * 60)
    
    success = 0
    for bot_name, config in BOTS.items():
        print(f"\n[{list(BOTS.keys()).index(bot_name) + 1}/{len(BOTS)}] 测试 {bot_name}")
        print(f"    角色：{config['role']}")
        
        # 发送测试消息
        test_msg = f"🤖 系统测试\n机器人：{bot_name}\n状态：连接测试\n时间：2026-04-08"
        if send_message(bot_name, test_msg):
            success += 1
    
    print("\n" + "=" * 60)
    print(f"📊 测试结果：{success}/{len(BOTS)} 个机器人正常")
    if success == len(BOTS):
        print("✅ 所有机器人配置成功！")
    elif success > 0:
        print("⚠️ 部分机器人需要检查配置")
    else:
        print("❌ 所有机器人连接失败，请检查网络或webhook地址")
    print("=" * 60)
    
    return success

def list_bots():
    """列出所有机器人"""
    print("=" * 60)
    print("📋 已配置的飞书机器人列表")
    print("=" * 60)
    print(f"{'序号':<6}{'名称':<12}{'角色':<20}")
    print("-" * 60)
    
    for i, (name, config) in enumerate(BOTS.items(), 1):
        print(f"{i:<6}{name:<12}{config['role']:<20}")
    
    print("=" * 60)
    print(f"总计：{len(BOTS)}个机器人")
    print("=" * 60)

def show_help():
    """显示帮助"""
    print("""
========================================
🤖 飞书机器人消息发送工具
========================================

【测试所有机器人】
  python send_feishu_bot_simple.py --test

【查看机器人列表】
  python send_feishu_bot_simple.py --list

【发送消息】
  python send_feishu_bot_simple.py "mini-码农" "你好，这是测试消息"

【广播消息】
  python send_feishu_bot_simple.py --all "广播消息内容"

----------------------------------------
可用机器人：
""")
    for name, config in BOTS.items():
        print(f"  • {name:12s} - {config['role']}")
    print("\n========================================")

def send_to_all(message):
    """广播到所有机器人"""
    print(f"📢 广播消息到所有机器人 ({len(BOTS)}个)\n")
    success = 0
    for bot_name in BOTS.keys():
        if send_message(bot_name, message):
            success += 1
    print(f"\n📊 完成：{success}/{len(BOTS)} 个机器人成功接收")
    return success

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ["-h", "--help", "help"]:
        show_help()
        return
    
    command = sys.argv[1]
    
    if command == "--test":
        test_all_bots()
    elif command == "--list":
        list_bots()
    elif command == "--all":
        if len(sys.argv) < 3:
            print("❌ 请提供广播消息内容")
            return
        send_to_all(sys.argv[2])
    else:
        # 发送消息到指定机器人
        bot_name = command
        message = sys.argv[2] if len(sys.argv) > 2 else "测试消息"
        send_message(bot_name, message)

if __name__ == "__main__":
    main()
