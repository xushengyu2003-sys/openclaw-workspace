# 10 个必须知道的 OpenClaw 命令

> 掌握这些核心命令，让你的 AI 助手效率翻倍

---

## 前言

OpenClaw 不仅是一个 AI 助手框架，更是一个强大的命令行工具集。通过掌握这些核心命令，你可以更精细地控制 AI 的行为、管理工作流、调试问题。本文整理了 10 个最实用的 OpenClaw 命令，从基础到进阶，帮你成为 OpenClaw 高手。

---

## 1. `openclaw status` - 查看系统状态

最基础的命令，用于查看 OpenClaw 的运行状态和配置信息。

**用法**：
```bash
openclaw status
```

**输出示例**：
```
Runtime: agent=main | host=大圣的win11
OS: Windows_NT 10.0.26200 (x64)
Node: v24.14.0
Model: kimi-for-coding/kimi-for-coding
Channel: feishu
```

**场景**：
- 快速查看当前配置
- 排查连接问题
- 确认模型和渠道设置

---

## 2. `openclaw gateway` - 管理 Gateway 服务

Gateway 是 OpenClaw 的核心服务，负责消息路由和外部连接。

**常用子命令**：
```bash
openclaw gateway status    # 查看服务状态
openclaw gateway start     # 启动服务
openclaw gateway stop      # 停止服务
openclaw gateway restart   # 重启服务
```

**场景**：
- 首次安装后启动服务
- 修改配置后重启生效
- 排查连接问题时重置服务

---

## 3. `openclaw sessions list` - 管理会话

查看和管理所有活跃的会话，包括主会话和子代理会话。

**用法**：
```bash
openclaw sessions list              # 列出所有会话
openclaw sessions list --active     # 仅显示活跃会话
```

**输出示例**：
```
SESSION KEY                           | KIND    | STATUS  | LAST MESSAGE
--------------------------------------|---------|---------|-------------
agent:main:cron:aa74d412              | cron    | active  | 2m ago
agent:main:default                    | main    | active  | 1h ago
```

**场景**：
- 查看正在运行的子代理
- 检查 Cron 任务状态
- 监控会话资源占用

---

## 4. `openclaw sessions send` - 向会话发送消息

向指定的会话发送消息，用于跨会话通信或调试。

**用法**：
```bash
openclaw sessions send --session-key <key> --message "你的消息"
```

**示例**：
```bash
openclaw sessions send \
  --session-key agent:main:cron:aa74d412 \
  --message "检查备份状态"
```

**场景**：
- 与子代理通信
- 手动触发定时任务检查
- 测试会话连接

---

## 5. `openclaw sessions spawn` - 创建子代理

启动一个新的子代理会话，用于并行处理任务。

**用法**：
```bash
openclaw sessions spawn --task "任务描述" --mode run
```

**常用参数**：
```bash
--mode run          # 一次性任务，完成后退出
--mode session      # 持续会话，保持运行
--thread            # 绑定到线程（Discord 等群组场景）
--timeout 300       # 设置超时时间（秒）
```

**示例**：
```bash
openclaw sessions spawn \
  --task "搜索小鹏汽车最新新闻" \
  --mode run \
  --timeout 180
```

**场景**：
- 并行执行多个搜索任务
- 隔离长运行任务
- 在群组中创建专属线程

---

## 6. `openclaw subagents` - 管理子代理

查看和管理所有子代理任务。

**用法**：
```bash
openclaw subagents list         # 列出所有子代理
openclaw subagents steer <id>   # 向子代理发送指令
openclaw subagents kill <id>    # 终止子代理
```

**示例**：
```bash
# 列出最近运行的子代理
openclaw subagents list --recent 30

# 向指定子代理发送指令
openclaw subagents steer agent:main:cron:xxx \
  --message "更新任务状态"
```

**场景**：
- 监控子代理执行情况
- 干预卡住的子代理
- 批量管理后台任务

---

## 7. `openclaw config` - 配置管理

查看和修改 OpenClaw 的配置。

**用法**：
```bash
openclaw config get <key>       # 获取配置项
openclaw config set <key> <value>  # 设置配置项
openclaw config list            # 列出所有配置
```

**示例**：
```bash
# 查看当前模型设置
openclaw config get model.default

# 切换模型
openclaw config set model.default openai/gpt-4o

# 查看所有渠道配置
openclaw config get channels
```

**场景**：
- 切换 AI 模型
- 修改渠道设置
- 调整系统参数

---

## 8. `openclaw channels` - 渠道管理

管理 OpenClaw 的消息渠道（微信、Telegram、Discord 等）。

**用法**：
```bash
openclaw channels list          # 列出所有渠道
openclaw channels add <name>    # 添加新渠道
openclaw channels remove <name> # 移除渠道
openclaw channels test <name>   # 测试渠道连接
```

**示例**：
```bash
# 测试飞书连接
openclaw channels test feishu

# 查看所有渠道状态
openclaw channels list --verbose
```

**场景**：
- 配置新渠道
- 排查消息发送问题
- 测试渠道连通性

---

## 9. `openclaw skills` - 技能管理

查看和管理 OpenClaw 的技能（Skills）。

**用法**：
```bash
openclaw skills list            # 列出所有技能
openclaw skills info <name>     # 查看技能详情
openclaw skills install <path>  # 安装新技能
openclaw skills reload          # 重新加载技能
```

**示例**：
```bash
# 查看所有可用技能
openclaw skills list

# 查看天气技能详情
openclaw skills info weather

# 重新加载技能（开发时使用）
openclaw skills reload
```

**场景**：
- 探索可用技能
- 开发新技能时热重载
- 管理技能依赖

---

## 10. `openclaw memory` - 记忆管理

直接操作 OpenClaw 的记忆系统。

**用法**：
```bash
openclaw memory search <query>  # 搜索记忆
openclaw memory store <content> # 存储新记忆
openclaw memory get <id>        # 获取指定记忆
openclaw memory delete <id>     # 删除记忆
```

**示例**：
```bash
# 搜索关于备份的记忆
openclaw memory search "backup"

# 存储重要信息
openclaw memory store "服务器密码: xxxxxx" \
  --tags "密码,服务器" \
  --source "管理员"

# 查看最近的记忆
openclaw memory list --limit 10
```

**场景**：
- 快速查找历史信息
- 手动存储重要数据
- 清理过期记忆

---

## 进阶技巧

### 组合命令使用

```bash
# 查看状态并筛选关键信息
openclaw status | grep -E "(Runtime|Model|Channel)"

# 批量终止卡住的子代理
openclaw subagents list | grep "stuck" | xargs -I {} openclaw subagents kill {}
```

### 调试模式

```bash
# 开启详细日志
openclaw --verbose gateway start

# 仅测试不执行
openclaw --dry-run sessions spawn --task "测试任务"
```

### 配置别名

在 shell 配置中添加常用别名：

```bash
# ~/.bashrc 或 ~/.zshrc
alias ocs='openclaw status'
alias ocg='openclaw gateway'
alias ocsess='openclaw sessions list'
alias ocspawn='openclaw sessions spawn'
```

---

## 命令速查表

| 命令 | 用途 | 频率 |
|------|------|------|
| `status` | 查看状态 | ⭐⭐⭐ 每天 |
| `gateway start/stop` | 管理服务 | ⭐⭐ 每周 |
| `sessions list` | 查看会话 | ⭐⭐⭐ 每天 |
| `sessions spawn` | 创建子代理 | ⭐⭐ 经常 |
| `subagents list` | 管理子代理 | ⭐⭐ 经常 |
| `config get/set` | 配置管理 | ⭐ 偶尔 |
| `channels list` | 渠道管理 | ⭐ 偶尔 |
| `skills list` | 技能管理 | ⭐⭐ 经常 |
| `memory search` | 搜索记忆 | ⭐⭐⭐ 每天 |

---

## 结语

掌握这 10 个核心命令，你就能高效地管理和使用 OpenClaw。建议将这些命令整理成自己的 Cheat Sheet，贴在手边随时查阅。

**新手建议学习顺序**：
1. `status` → 了解系统
2. `gateway start` → 启动服务
3. `sessions list` → 查看会话
4. `skills list` → 探索能力
5. `memory search` → 管理记忆

**进阶用户重点**：
- 熟练使用 `sessions spawn` 进行任务分发
- 掌握 `subagents` 管理后台任务
- 善用 `config` 快速切换配置

---

*本文基于 OpenClaw 最新版本整理，部分命令可能因版本差异略有不同。建议运行 `openclaw help` 获取最新命令列表。*

**延伸阅读**：
- 完整命令文档：https://docs.openclaw.ai/cli
- 高级配置指南：https://docs.openclaw.ai/config
- 社区讨论：https://discord.com/invite/clawd
