# Web Content Fetcher 安装说明

## 文件结构
```
~/.openclaw/workspace/skills/web-content-fetcher/
├── SKILL.md          # 技能说明
├── TOOLS.md          # 工具文档
└── fetcher.py        # 核心脚本
```

## 安装步骤

### 1. 确认 Python 安装
确保系统已安装 Python 3.7+：
```bash
python --version
```

### 2. 安装依赖（可选）
如果不安装依赖，脚本会使用基础抓取模式。

安装以获得最佳效果：
```bash
pip install scrapling html2text
```

### 3. 重启 OpenClaw Gateway
重启后 Skill 自动加载。

## 使用方法

### 触发词
- "抓取 https://example.com 的内容"
- "提取这个链接的文章"
- "总结 https://mp.weixin.qq.com/s/xxx"

### 支持的网站
- ✅ 微信公众号
- ✅ 知乎
- ✅ 飞书文档
- ✅ 小红书
- ✅ 一般网页

## 工作原理

1. **优先尝试 Jina AI**：输出干净的 Markdown，每天限 200 次
2. **备选基础抓取**：原生 Python 实现，无限制
3. **自动处理编码**：支持 UTF-8、GBK 等
4. **智能过滤**：自动移除广告、导航栏等垃圾内容