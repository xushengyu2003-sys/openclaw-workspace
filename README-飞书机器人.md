# 🤖 飞书机器人管理工具包

## 📦 文件说明

| 文件 | 用途 |
|------|------|
| `feishu_bots_config.json` | 机器人配置信息 |
| `send_feishu_bot.py` | 核心发送工具 |
| `测试所有机器人.bat` | 双击测试所有机器人连接 |
| `查看机器人列表.bat` | 双击查看机器人状态 |

---

## 🚀 快速开始

### 1. 测试所有机器人（推荐第一步）

**方法一：双击运行**
```
双击 "测试所有机器人.bat"
```

**方法二：命令行**
```powershell
cd C:\Users\Think\.openclaw\workspace
python send_feishu_bot.py --test
```

### 2. 发送消息示例

#### 发送文本消息
```powershell
python send_feishu_bot.py "mini-码农" "代码审查完成，无严重问题"
```

#### 发送富文本消息（带格式）
```powershell
python send_feishu_bot.py --rich "mini-运营" "今日数据简报" "访问量：1000" "转化率：5%" "新用户：50"
```

#### 广播消息到所有机器人
```powershell
python send_feishu_bot.py --all "🔔 系统通知：今晚23:00维护"
```

---

## 📋 7个机器人职责说明

| 机器人 | 主要职责 | 使用场景 |
|--------|----------|----------|
| **mini-码农** | 代码开发、技术问题 | 代码审查结果、技术方案、Bug修复通知 |
| **mini-文案** | 文案撰写、内容创作 | 文章完成、文案审核、创意提案 |
| **mini-运营** | 运营数据、活动策划 | 数据日报、活动进度、用户反馈 |
| **mini-设计** | 设计需求、视觉反馈 | 设计稿完成、视觉审核、素材更新 |
| **mini-研判** | 市场分析、行业研究 | 研报发布、市场动态、竞品分析 |
| **mini-规划** | 项目管理、计划制定 | 项目里程碑、计划变更、资源协调 |
| **mini-管家** | 日常提醒、综合事务 | 会议提醒、待办事项、综合通知 |

---

## 💡 进阶用法

### 定时发送消息（配合Windows任务计划）

**创建每日晨报任务：**
1. 打开「任务计划程序」
2. 创建基本任务 → 名称"每日晨报"
3. 触发器：每天 9:00
4. 操作：启动程序
5. 程序：`python`
6. 参数：`send_feishu_bot.py --rich "mini-运营" "晨报" "昨日数据" "今日计划"

### 批量发送不同内容

创建 `batch_send.py`：
```python
from send_feishu_bot import send_text_message

# 给不同机器人发送不同消息
messages = {
    "mini-码农": "代码已部署到测试环境",
    "mini-文案": "新文章已发布，请推广",
    "mini-运营": "今日活动数据已更新"
}

for bot, msg in messages.items():
    send_text_message(bot, msg)
```

---

## 🔧 故障排查

### 问题1：发送失败，提示"webhook 错误"
**解决：** 检查飞书群组中的机器人是否被删除或禁用了

### 问题2：Python 报错"找不到模块"
**解决：** 安装依赖
```powershell
pip install requests
```

### 问题3：中文显示乱码
**解决：** 确保使用 UTF-8 编码运行

---

## 📚 相关命令速查

```bash
# 查看帮助
python send_feishu_bot.py --help

# 查看所有机器人状态
python send_feishu_bot.py --list

# 测试所有机器人
python send_feishu_bot.py --test

# 广播消息
python send_feishu_bot.py --all "消息内容"

# 发送富文本
python send_feishu_bot.py --rich "机器人名" "标题" "内容1" "内容2"

# 发送纯文本
python send_feishu_bot.py "机器人名" "消息内容"
```

---

## 📞 支持

如有问题，请检查：
1. 飞书群组中的机器人是否正常
2. Webhook 地址是否正确
3. Python 和 requests 是否已安装

---

*配置时间：2026-04-08*
*机器人数量：7个*
