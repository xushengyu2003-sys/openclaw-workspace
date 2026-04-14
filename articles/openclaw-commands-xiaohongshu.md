# 10 个必须知道的 OpenClaw 命令 ⚡

姐妹们！今天分享 OpenClaw 最实用的 10 个命令～
学会这些，你的 AI 助手效率直接起飞 🚀

---

## 1️⃣ `openclaw status` - 查状态 🔍

最基础的命令，查看系统运行情况：

```bash
openclaw status
```

输出包括：
✅ 当前模型
✅ 连接渠道（微信/飞书等）
✅ 系统版本

**使用场景**：每次开电脑先看一眼，确认一切正常～

---

## 2️⃣ `openclaw gateway` - 管服务 🔌

Gateway 是 OpenClaw 的"心脏"，控制服务的启停：

```bash
openclaw gateway start     # 启动
openclaw gateway stop      # 停止
openclaw gateway restart   # 重启
openclaw gateway status    # 看状态
```

**小贴士**：修改配置后要 restart 才生效哦！

---

## 3️⃣ `sessions list` - 看会话 📋

查看所有正在运行的 AI 会话：

```bash
openclaw sessions list
```

可以看到：
- 主会话（你聊天的那个）
- 子代理（后台任务）
- Cron 定时任务

**使用场景**：看看 AI 在后台忙什么～

---

## 4️⃣ `sessions send` - 发消息 💬

给指定的会话发消息：

```bash
openclaw sessions send \
  --session-key <会话ID> \
  --message "检查任务进度"
```

**使用场景**：
- 跟后台的子代理对话
- 手动触发定时任务检查
- 测试新配置

---

## 5️⃣ `sessions spawn` - 开分身 👥

创建一个新的子代理来并行干活：

```bash
openclaw sessions spawn \
  --task "搜索今天的 AI 新闻" \
  --mode run \
  --timeout 180
```

**参数说明**：
- `--mode run`：干完活就退出
- `--mode session`：一直运行
- `--timeout 180`：3分钟后超时

**使用场景**：
让子代理去搜资料，主代理继续陪你聊天～

---

## 6️⃣ `subagents` - 管分身 🎮

管理所有子代理任务：

```bash
openclaw subagents list              # 列出所有
openclaw subagents kill <ID>         # 终止任务
openclaw subagents steer <ID>        # 发送指令
```

**小贴士**：子代理卡住时，用 kill 直接结束它！

---

## 7️⃣ `config` - 改配置 ⚙️

查看和修改系统配置：

```bash
openclaw config get model.default     # 看当前模型
openclaw config set model.default openai/gpt-4o  # 换模型
openclaw config list                  # 看所有配置
```

**常用配置**：
- 切换 AI 模型（GPT-4 / Claude / Kimi）
- 修改默认渠道
- 调整超时时间

---

## 8️⃣ `channels` - 渠道管理 📱

管理消息渠道（微信/Telegram/Discord/飞书）：

```bash
openclaw channels list       # 看所有渠道
openclaw channels test feishu  # 测试飞书连接
```

**使用场景**：
- 排查消息发不出去的问题
- 测试新添加的渠道

---

## 9️⃣ `skills` - 技能管理 🛠️

查看和管理技能插件：

```bash
openclaw skills list         # 看所有技能
openclaw skills info weather # 看天气技能详情
openclaw skills reload       # 重新加载（开发用）
```

**推荐技能**：
🌤️ weather - 查天气
🌐 web-content-fetcher - 抓网页
🔒 healthcheck - 系统检测

---

## 🔟 `memory` - 记忆管理 🧠

直接操作 AI 的记忆库：

```bash
openclaw memory search "密码"     # 搜索记忆
openclaw memory store "重要事项"  # 存新记忆
openclaw memory list --limit 10   # 看最近10条
```

**使用场景**：
- 快速查找之前记的东西
- 手动存重要信息
- 清理过期的记忆

---

## 💡 进阶小技巧

### 设置别名（Aliases）

在 `.bashrc` 或 `.zshrc` 中添加：

```bash
alias ocs='openclaw status'
alias ocg='openclaw gateway'
alias ocsess='openclaw sessions list'
alias ocspawn='openclaw sessions spawn --mode run'
```

以后直接打 `ocs` 就能看状态，超方便！

---

### 组合命令

```bash
# 看状态 + 只看关键行
openclaw status | grep -E "(Runtime|Model)"

# 批量结束卡住的子代理
openclaw subagents list | grep stuck | \
  xargs -I {} openclaw subagents kill {}
```

---

## 📊 使用频率指南

| 命令 | 频率 | 重要性 |
|------|------|--------|
| `status` | 每天 | ⭐⭐⭐ |
| `sessions list` | 每天 | ⭐⭐⭐ |
| `sessions spawn` | 经常 | ⭐⭐ |
| `memory search` | 经常 | ⭐⭐⭐ |
| `skills list` | 偶尔 | ⭐⭐ |
| `config set` | 偶尔 | ⭐ |
| `gateway restart` | 偶尔 | ⭐⭐ |

---

## 🎯 新手学习路线

**第 1 天**：学会 `status` 和 `gateway start`
**第 2 天**：熟悉 `sessions list` 和 `memory search`
**第 3 天**：尝试 `sessions spawn` 创建子代理
**第 1 周**：探索 `skills` 和 `config`
**第 2 周**：熟练使用所有命令

---

## ✨ 写在最后

掌握这 10 个命令，你就能像指挥家一样驾驭 OpenClaw 了！

记得多练习，熟练了真的超级爽～

💬 **互动话题**：
你最常用哪个命令？
A. status 查状态
B. spawn 开分身
C. memory 搜记忆
D. 其他（评论区告诉我）

---

📌 **相关资源**：
- 官方文档：docs.openclaw.ai
- GitHub：github.com/openclaw/openclaw
- 完整命令列表：`openclaw help`

---

#OpenClaw #AI助手 #命令行 #效率工具 #编程入门 #开发者工具 #生产力

P.S. 建议收藏这篇，用的时候随时翻！⭐
