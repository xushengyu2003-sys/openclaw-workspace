# 这 10 个 OpenClaw 命令，真的还有人不会吗？

![封面图：命令行界面，代码飞入屏幕的效果]

用了 OpenClaw 几个月，我发现很多人还停留在"聊天"阶段。

其实 OpenClaw 是一个完整的命令行工具集。掌握这些命令，你能做的事情翻倍。

今天分享 10 个我每天都在用的命令，建议收藏。

---

## 1. `/status` —— 先看一眼系统状态

每次开机或排查问题，先执行这个：

```
/status
```

一眼就知道：当前用的什么模型、接了什么渠道、系统版本对不对。

**使用场景**：
- 每天开机看一眼
- 模型切换后确认
- 出问题时先查状态

---

## 2. `/gateway` —— 服务启停

Gateway 是 OpenClaw 的心脏，管所有消息路由。

常用操作：
```
/gateway status    # 看服务在不在跑
/gateway start     # 启动
/gateway stop      # 停止
/gateway restart   # 重启
```

**什么时候用**：
- 刚安装完，start 启动服务
- 改了配置，restart 生效
- 消息发不出去，restart 试试

---

## 3. `/sessions` —— 查看谁在跑

想知道 AI 后台在忙什么？

```
/sessions              # 列出所有会话
/sessions --active     # 只看活跃的
```

你会看到：
- 主会话（你聊天的那个）
- 子代理（后台任务）
- Cron 定时任务

**使用场景**：
- 看看有多少后台任务在跑
- 检查定时任务状态
- 排查资源占用

---

## 4. `/send` —— 给指定会话发消息

有时候想跟后台的子代理说句话：

```
/send --session-key agent:main:cron:aa74d412 --message "检查备份状态"
```

**实际用途**：
- 手动触发定时任务检查
- 跟子代理通信
- 测试会话连接

---

## 5. `/spawn` —— 开分身干活

这是我最常用的命令之一。复杂任务开子代理并行处理：

```
/spawn --task "搜索小鹏汽车最新新闻" --mode run --timeout 180
```

**参数说明**：
- `--mode run`：干完活就退出
- `--mode session`：一直运行
- `--timeout 180`：3分钟超时

**典型场景**：
- 让子代理去搜资料，主代理继续陪你聊天
- 并行处理多个搜索任务
- 隔离耗时任务，不卡主线程

---

## 6. `/subagents` —— 管理子代理

开了子代理，还得会管理：

```
/subagents              # 列出所有
/subagents kill <ID>    # 终止任务
/subagents steer <ID>   # 发送指令
```

**什么时候用**：
- 子代理卡住了，kill 掉
- 批量查看最近任务
- 向运行中的子代理发指令

---

## 7. `/config` —— 改配置

切换模型、改参数，用这个：

```
# 看当前模型
/config get model.default

# 切换到 GPT-4
/config set model.default openai/gpt-4o

# 看所有配置
/config list
```

**常用场景**：
- 不同任务用不同模型
- 调整默认渠道
- 修改超时时间

---

## 8. `/channels` —— 渠道管理

管理消息渠道（微信/Telegram/飞书等）：

```
/channels              # 看所有渠道
/channels test feishu  # 测试飞书连接
```

**什么时候用**：
- 排查消息发不出去的问题
- 测试新配置
- 检查渠道状态

---

## 9. `/skills` —— 技能管理

查看和管理技能：

```
/skills              # 看所有技能
/skills info weather # 看天气技能详情
/skills reload       # 重新加载
```

**开发技能时常用**：
- 改完技能代码，reload 热加载
- 查看技能文档
- 检查依赖

---

## 10. `/memory` —— 记忆管理

直接操作 AI 的记忆库：

```
# 搜索记忆
/memory search "backup"

# 存新记忆
/memory store "服务器密码: xxxxxx" --tags "密码,服务器"

# 看最近10条
/memory list --limit 10
```

**什么时候用**：
- 快速查找之前记的东西
- 手动存重要信息
- 清理过期记忆

---

## 进阶：设置别名省时间

在 `.bashrc` 或 `.zshrc` 里加这些：

```bash
alias ocs='/status'
alias ocg='/gateway'
alias ocsess='/sessions'
alias ocspawn='/spawn --mode run'
```

以后打 `ocs` 就能看状态，省不少事。

---

## 使用频率参考

| 命令 | 使用频率 | 重要性 |
|------|----------|--------|
| `/status` | 每天好几次 | ⭐⭐⭐ |
| `/sessions` | 每天 | ⭐⭐⭐ |
| `/spawn` | 经常 | ⭐⭐ |
| `/memory search` | 经常 | ⭐⭐⭐ |
| `/gateway restart` | 偶尔 | ⭐⭐ |
| `/config set` | 偶尔 | ⭐ |
| `/skills reload` | 开发时 | ⭐⭐ |

---

## 写在最后

掌握这 10 个命令，你就不再是"只会聊天"的用户了。

你能控制服务的启停、管理会话、切换配置、操作记忆... 这才是真正把 OpenClaw 用出价值。

**建议新手这么学**：
1. 第 1 天：学会 `/status` 和 `/gateway start`
2. 第 2 天：熟悉 `/sessions` 和 `/memory search`
3. 第 3 天：尝试 `/spawn`
4. 第 1 周：探索 `/skills` 和 `/config`

---

**延伸阅读**：
- 完整命令文档：https://docs.openclaw.ai/cli
- 社区讨论：https://discord.com/invite/clawd

---

*你最常用哪个命令？评论区聊聊。*
