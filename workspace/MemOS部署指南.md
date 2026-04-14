# MemOS 部署指南

## 📋 部署前检查清单

### 1. 确认 OpenClaw 已安装
```powershell
# 检查 OpenClaw 版本
openclaw --version

# 如果未安装，先安装
npm install -g openclaw
```

### 2. 安装 MemOS 插件

```bash
# 安装插件
openclaw plugins install @memtensor/memos-lite-openclaw-plugin

# 验证安装
openclaw plugins list
```

---

## ⚙️ 配置 openclaw.json

在 `~/.openclaw/` 目录下创建或编辑 `openclaw.json`：

```json
{
  "plugins": {
    "slots": {
      "memory": "memos-lite"
    },
    "entries": {
      "memos-lite": {
        "config": {
          "embedding": {
            "provider": "openai_compatible",
            "model": "bge-m3",
            "endpoint": "https://api.z.ai/api/paas/v4",
            "apiKey": "YOUR_ZAI_API_KEY"
          },
          "summarizer": {
            "provider": "openai_compatible",
            "model": "glm-4.7-flash",
            "endpoint": "https://api.z.ai/api/paas/v4",
            "apiKey": "YOUR_ZAI_API_KEY"
          },
          "skillEvolution": {
            "summarizer": {
              "provider": "openai_compatible",
              "model": "glm-4.7-flash",
              "endpoint": "https://api.z.ai/api/paas/v4",
              "apiKey": "YOUR_ZAI_API_KEY"
            }
          }
        }
      }
    }
  }
}
```

### 配置说明：
- **Embedding 模型**：`bge-m3`（向量嵌入，用于记忆检索）
- **Summarizer**：`glm-4.7-flash`（对话总结，智谱免费模型）
- **Skill Evolution**：`glm-4.7-flash`（技能进化）
- **API Key**：替换为你的智谱 API Key

> 💡 使用智谱的免费模型 `glm-4.7-flash` 即可，无需额外付费

---

## 🚀 启动 MemOS

### 1. 启动 OpenClaw Gateway

```bash
# 启动网关
openclaw gateway start

# 或者后台运行
openclaw gateway start --daemon
```

### 2. 访问 Memory Viewer

打开浏览器访问：
```
http://127.0.0.1:18799
```

首次访问需要设置密码。

---

## 📝 使用 MemOS

### 与 OpenClaw 对话时自动记录记忆

安装完成后，每次与 OpenClaw 的对话都会自动：
1. **提取关键信息** → 存入 Memories
2. **总结任务经验** → 归档到 Tasks  
3. **沉淀可复用技能** → 生成 Skills
4. **积累团队知识** → 同步到 Hub（如配置）

### Memory Viewer 六大功能页面

| 页面 | 功能 |
|------|------|
| **Memories** | 时间线浏览，语义搜索记忆 |
| **Tasks** | 任务列表，结构化总结归档 |
| **Skills** | 技能管理，版本历史追溯 |
| **Analytics** | 读写统计，活跃度图表 |
| **Logs** | 工具调用日志，排查问题 |
| **Settings** | 在线配置，模型切换 |

---

## 🔧 常见问题

### Q1: 无法安装插件？
```bash
# 检查 OpenClaw 版本（需要最新版）
openclaw --version

# 更新 OpenClaw
npm update -g openclaw
```

### Q2: Gateway 启动失败？
```bash
# 检查端口是否被占用
netstat -ano | findstr 18799

# 检查配置文件格式
openclaw config validate
```

### Q3: 内存占用过高？
MemOS 使用本地 SQLite 存储，默认路径：
```
~/.openclaw/memos-local/memos.db
```

可以定期清理旧记忆或调整保留策略。

### Q4: 如何迁移原有 OpenClaw 记忆？
在 Memory Viewer 的 Import 页面：
1. 点击"一键迁移原生记忆"
2. 选择历史对话范围
3. 等待智能去重和断点续传
4. 迁移完成后可自动生成任务摘要和技能沉淀

---

## 🎯 验证部署成功

1. ✅ Gateway 启动无报错
2. ✅ 能访问 http://127.0.0.1:18799
3. ✅ 能正常登录 Memory Viewer
4. ✅ 与 OpenClaw 对话后，Memory Viewer 能看到新记忆

---

## 📚 参考链接

- **GitHub**: https://github.com/MemTensor/MemOS
- **官网**: https://memos.openmem.net
- **插件**: https://memos-claw.openmem.net

---

*部署时间：约 60 秒（不含下载依赖时间）*
