# AI资讯动画视频工作流 - 快速开始
# AI Weekly News Video Workflow

---

## 🎯 这是什么？

专门为**AI新闻速递视频**设计的制作工作流，特点：
- ✅ 20秒高信息密度
- ✅ 深色科技风格
- ✅ 时间线串联动画
- ✅ 一键生成字幕和Prompt

---

## 📦 已生成的文件

| 文件 | 位置 | 说明 |
|------|------|------|
| `ai-weekly-04-08.srt` | 工作区根目录 | **字幕文件**（直接导入剪映） |
| `ai-weekly-04-08-kling-prompt.txt` | 工作区根目录 | **Kling AI生成Prompt** |
| `news-video-workflow/SKILL.md` | skills/目录 | 完整工作流文档 |
| `news-video-workflow/news-data.json` | skills/目录 | 新闻数据源 |

---

## 🚀 三种制作方案

### 方案一：AI直接生成完整视频（推荐）

使用 **Kling AI** 一键生成20秒完整视频：

```powershell
# 执行命令
powershell -ExecutionPolicy Bypass -File "skills/kling-video/scripts/generate.ps1" -Mode text -Input1 "[见ai-weekly-04-08-kling-prompt.txt中的完整Prompt]" -Duration 20 -AspectRatio "16:9"
```

**步骤：**
1. 打开 `ai-weekly-04-08-kling-prompt.txt`
2. 复制完整Prompt
3. 前往 Kling AI 网站 (klingai.com) 粘贴生成
4. 等待2-5分钟下载视频

---

### 方案二：剪映后期制作（精细控制）

**步骤1：导入素材**
- 打开剪映 → 新建项目 (1920x1080, 30fps)
- 导入 `ai-weekly-04-08.srt` 字幕文件

**步骤2：设置样式**
```
主标题: 48px, Bold, #00D4FF (青色)
副标题: 28px, Regular, #FFFFFF (白色)
来源: 20px, Regular, #888888 (灰色)
背景: #0A0A0F (深黑蓝)
```

**步骤3：添加动画**
- 片头标题：spring弹入
- 新闻标题：从左侧滑入
- 图标：从右侧放大
- 片尾：呼吸动画

**步骤4：导出**
- 格式：MP4, 1920x1080, 30fps

---

### 方案三：混合制作（AI+后期）

1. **Kling生成背景**：只生成动态背景（10秒）
2. **剪映添加内容**：导入背景，叠加字幕和图标
3. **优势**：既有AI视觉效果，又有精确的文字控制

---

## 📋 5条新闻内容

| # | 图标 | 标题 | 时间 |
|---|------|------|------|
| 1 | 🚗 | 小鹏X-World世界模型发布 | 04.01 |
| 2 | 🤖 | OpenClaw多Agent协同工作流 | 04.02 |
| 3 | 🧠 | GPT-5.2多模态升级 | 04.03 |
| 4 | 🦾 | 人形机器人IRON量产加速 | 04.05 |
| 5 | 💻 | AI编程首超50%市场份额 | 04.06 |

---

## 🎨 视觉规范

### 配色
```
背景:     #0A0A0F (深黑蓝)
主文字:   #FFFFFF (白色)
高亮:     #00D4FF (青色)
次要文字: #888888 (灰色)
时间线:   #00D4FF (青色)
```

### 动画时间
```
片头:       0-2s    (spring弹入)
新闻1:      2-5s    (3秒)
新闻2:      5-8s    (3秒)
新闻3:      8-11s   (3秒)
新闻4:      11-14s  (3秒)
新闻5:      14-17s  (3秒)
片尾:       17-20s  (呼吸动画)
```

---

## 🛠️ 自定义修改

### 修改新闻内容

编辑文件：`skills/news-video-workflow/news-data.json`

```json
{
  "week": "04.01-04.08",
  "news": [
    {
      "title": "您的新闻标题",
      "subtitle": "描述文字",
      "source": "来源",
      "date": "04.01",
      "icon": "🔹"
    }
  ]
}
```

### 重新生成字幕

双击运行：`skills/news-video-workflow/run-workflow.bat`
选择选项1：生成字幕文件

---

## 📤 导出设置

| 参数 | 推荐值 |
|------|--------|
| 格式 | MP4 |
| 分辨率 | 1920x1080 |
| 帧率 | 30fps |
| 码率 | 8-12 Mbps |
| 编码 | H.264 |

---

## ✅ 质量检查

导出前确认：
- [ ] 总时长正好20秒
- [ ] 5条新闻全部显示
- [ ] 时间线节点同步亮起
- [ ] 文字清晰可读
- [ ] BGM音量适中
- [ ] 片尾CTA可见

---

## 📞 帮助

**查看完整文档：**
```
skills/news-video-workflow/SKILL.md
```

**一键运行工具：**
```
skills/news-video-workflow/run-workflow.bat
```

---

## 🎉 完成！

制作完成后可用于：
- 抖音/快手短视频
- B站动态
- 视频号
- 小红书
- 飞书/微信群分享

*预计制作时间：*
- AI生成方案：5分钟（等待AI生成）
- 剪映方案：15-25分钟
- 混合方案：10-15分钟

---

*工作流版本: 1.0*
*创建时间: 2026-04-08*
