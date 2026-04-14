# OpenClaw 技能学习与应用指南
# 基于三篇文章的实战总结
# 生成时间: 2026-03-22

---

## 📌 已学习的三篇文章

1. **Skywork PPT Skill 教程** - 专业PPT自动生成
2. **微信接入OpenClaw** - 微信官方ClawBot插件
3. **AI写小说实战** - 用OpenClaw写网络小说

---

## 🎯 第一部分：Skywork 办公技能套件

### 技能清单
| 技能名 | 功能 | ClawHub地址 |
|--------|------|-------------|
| skywork-ppt | 专业PPT生成 | clawhub.ai/gxcun17/skywork-ppt |
| skywork-design | 设计配图 | clawhub.ai/gxcun17/skywork-design |
| skywork-excel | Excel图表 | clawhub.ai/gxcun17/skywork-excel |
| skywork-document | 文档撰写 | clawhub.ai/gxcun17/skywork-document |
| skywork-search | 研究搜索 | clawhub.ai/gxcun17/skywork-search |

### 核心Prompt模板（万能公式）

```
帮我做一份关于[主题]的PPT，[N]页。
风格参考[McKinsey咨询报告/苹果极简风/科技发布会风]，配色使用[深蓝+白+浅灰]。
请先用Deep Research搜索最新的[行业]数据，引用具体数字和来源。
每页不超过[5]个要点，标题[28]号，正文[16]号，
每页必须有一张配图或图表，留白不少于30%。
```

### Prompt四要素
1. **主题+页数** - 明确内容范围
2. **风格方向** - McKinsey/苹果/科技风等
3. **真实数据** - 要求Deep Research搜索
4. **排版约束** - 字数、字号、配图、留白

### 安装命令
```bash
cd C:\Users\Think\.openclaw\workspace\skills
npx clawhub@latest install skywork-ppt --force
npx clawhub@latest install skywork-design --force
npx clawhub@latest install skywork-excel --force
npx clawhub@latest install skywork-document --force
npx clawhub@latest install skywork-search --force
```

### 使用技巧
- **工作流协同**: Design出配图 → Excel做图表 → Document写正文 → PPT组装
- **自动化**: 设置定时任务，每周自动生成周报PPT
- **云端优势**: SkyClaw是云端环境，7×24运行，手机可监工

---

## 💬 第二部分：微信接入OpenClaw

### 接入步骤

**第一步：启用微信插件**
1. 更新微信到最新版本
2. 进入「我→设置→插件」
3. 找到「ClawBot」插件并启用

**第二步：安装微信通道**
```bash
npx -y @tencent-weixin/openclaw-weixin-cli@latest install
```

**第三步：扫码绑定**
- 根据插件指引扫描二维码
- 完成账号绑定

### 使用限制
- ✅ 支持个人单聊
- ❌ 不支持微信群
- ❌ 不会自动化操作用户微信
- 🔒 权限谨慎开放，降低安全风险

### 腾讯龙虾生态
| 产品 | 接入路径 |
|------|----------|
| 腾讯云Lighthouse | 控制台→实例→应用管理→微信通道→扫码 |
| WorkBuddy | 桌面端→头像→Claw设置→微信通道→扫码 |
| QClaw | 桌面端(v0.1.15+)→弹窗→扫码 |

---

## 📖 第三部分：AI写小说

### 实战案例
- **类型**: 穿越种田文
- **成果**: 生成10+章节
- **发布**: 番茄小说网（已签约审核）
- **工具**: 开源OpenClaw + 自定义Prompt

### 小说写作Prompt建议

**角色设定阶段：**
```
请帮我设计一个穿越种田小说的主角：
- 穿越前的身份背景
- 穿越后的初始处境
- 性格特点和能力优势
- 金手指设定（若有）
要求：人物立体，有成长空间，符合种田文读者喜好
```

**大纲规划阶段：**
```
基于主角设定，请帮我规划小说大纲：
- 第一卷（1-30章）：穿越适应，建立基础
- 第二卷（31-80章）：发展壮大，解决冲突
- 第三卷（81-150章）：巅峰对决，圆满结局
每卷列出5-8个关键事件节点
```

**章节生成阶段：**
```
请写第X章，标题自拟，要求：
- 本章目标：推进[具体剧情]
- 包含元素：[场景描写][人物对话][心理活动]
- 字数：3000字左右
- 结尾留悬念或过渡
- 语言风格：轻松幽默，符合种田文调性
```

### 注意事项
1. **质量控制**：每生成3-5章回顾一次，确保不偏离主线
2. **AI检测**：适当人工润色，避免被平台检测为AI文
3. **连贯性**：让AI记住前文关键事件，保持人物一致性
4. **节奏把控**：种田文要慢热，避免前期进度太快

---

## 🚀 立即行动清单

### 今天可以做的：
- [ ] 运行 `install-skywork-skills.bat` 安装技能
- [ ] 用Prompt模板试做一份PPT
- [ ] 微信更新到最新版，启用ClawBot插件

### 本周可以做的：
- [ ] 尝试用OpenClaw写一个短篇故事
- [ ] 设置定时任务自动生成周报
- [ ] 探索skywork-design做配图

### 长期规划：
- [ ] 建立个人Prompt库
- [ ] 形成自己的工作流SOP
- [ ] 考虑是否需要SkyClaw云端环境

---

## 📚 相关链接汇总

### Skywork
- SkyClaw（免费5小时）: https://skywork.ai/home_agent/skyclaw
- Skywork PPT: https://clawhub.ai/gxcun17/skywork-ppt
- Skywork Design: https://clawhub.ai/gxcun17/skywork-design
- Skywork Excel: https://clawhub.ai/gxcun17/skywork-excel
- Skywork Document: https://clawhub.ai/gxcun17/skywork-document
- Skywork Search: https://clawhub.ai/gxcun17/skywork-search

### 微信接入
- 安装命令: `npx -y @tencent-weixin/openclaw-weixin-cli@latest install`

### 小说平台
- 番茄小说网: fanqienovel.com

---

## 💡 核心心法

> "Prompt不是咒语，是你给AI的设计brief。"
> 
> "风格、数据、排版——想清楚这三件事再按发送，比跑十次碰运气强一百倍。"
>
> "你跟AI沟通的清晰度，直接决定了输出的质量。"

---

*文档位置: C:\Users\Think\.openclaw\workspace\openclaw-skills-guide.md*
