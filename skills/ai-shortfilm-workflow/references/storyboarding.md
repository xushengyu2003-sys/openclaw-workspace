# 分镜处理参考指南

## 什么是分镜？

**定义**：将剧本转化为一系列连续画面的规划文档，是剧本到成片的桥梁。

**短剧分镜特点**：
- 镜头数：1-3分钟约15-30个镜头
- 平均时长：3-6秒/镜
- 信息密度：每个镜头必须有明确目的

## 分镜表标准格式

```markdown
| 镜号 | 景别 | 机位 | 运动 | 画面内容 | 时长 | Prompt关键词 |
|------|------|------|------|----------|------|--------------|
| 1A | 远景 | 平视 | 固定 | ... | 5s | ... |
```

## 景别系统

### 景别分类（5级）

| 景别 | 画面范围 | 功能 | 时长建议 | AI关键词 |
|------|----------|------|----------|----------|
| **大远景** | 人物<5%画面 | 建立环境、渲染气氛 | 3-5s | extreme wide shot, establishing shot |
| **远景** | 人物全身+环境 | 交代人物与环境关系 | 3-5s | wide shot, long shot |
| **全景** | 人物全身 | 完整动作、服装展示 | 3-5s | full shot, long shot |
| **中景** | 膝部以上 | 对话场景、肢体语言 | 4-7s | medium shot, waist up |
| **近景** | 胸部以上 | 表情、情绪传达 | 3-5s | medium close-up |
| **特写** | 肩部以上/局部 | 强调细节、情绪爆发 | 2-4s | close-up |
| **大特写** | 单一部位 | 象征、悬念 | 1-3s | extreme close-up |

### 景别选择决策树

```
要交代什么？
├── 环境氛围 → 大远景/远景
├── 人物全貌 → 全景
├── 人物互动 → 中景
├── 情绪表情 → 近景/特写
└── 关键细节 → 特写/大特写
```

## 机位角度

### 垂直角度

| 角度 | 心理效果 | 适用场景 | AI关键词 |
|------|----------|----------|----------|
| **俯视** | 弱化、无助、被审视 | 受害者、弱势群体 | high angle, looking down, bird's eye view |
| **平视** | 平等、自然、客观 | 正常对话、中立叙述 | eye level, neutral angle |
| **仰视** | 强化、威严、压迫 | 强者、建筑、权威 | low angle, looking up, heroic angle |

### 水平角度

| 角度 | 效果 | AI关键词 |
|------|------|----------|
| **正面** | 直接、坦诚、冲击力 | front view, facing camera |
| **侧面** | 轮廓、动感、神秘 | side view, profile |
| **45°侧** | 立体、经典肖像 | three-quarter view |
| **背面** | 神秘、跟随、悬念 | back view, from behind |

### 角度组合示例

| 想要的效果 | 角度组合 |
|------------|----------|
| 霸气登场 | 仰视 + 正面 |
| 暗中观察 | 俯视 + 侧面 |
| 深情凝视 | 平视 + 45°侧 |
| 逃跑追逐 | 背面跟拍 + 平视 |

## 镜头运动

### 运动类型

| 运动 | 定义 | 情绪效果 | 时长建议 | AI关键词 |
|------|------|----------|----------|----------|
| **固定** | 机位不动 | 稳定、客观、庄重 | 任意 | static shot, locked off |
| **推** | 镜头靠近主体 | 强调、进入情绪 | 3-5s | push in, dolly in, zoom in |
| **拉** | 镜头远离主体 | 揭示、疏离、结束 | 3-5s | pull out, dolly out, zoom out |
| **摇** | 机位固定，镜头转动 | 环顾、搜索 | 2-4s | pan left/right |
| **移** | 机位平行移动 | 跟随、展现 | 4-6s | truck left/right, dolly track |
| **跟** | 跟随主体移动 | 参与感、紧张 | 任意 | follow shot, tracking shot |
| **升** | 机位上升 | 升华、离去 | 4-6s | crane up, rise up |
| **降** | 机位下降 | 进入、压迫 | 4-6s | crane down, descend |
| **手持** | 手持拍摄晃动 | 真实、紧张、纪实 | 任意 | handheld, shaky cam |

### 运动组合技巧

**经典开场**：
```
远景固定（3s）→ 缓慢推镜（5s）→ 中景人物入画
```

**紧张追逐**：
```
手持跟拍（持续）+ 快速横摇（切换目标）
```

**情绪升华**：
```
特写固定（2s）→ 升镜拉远（4s）→ 大远景离去
```

## 分镜序列设计

### 经典序列模板

#### 序列A：人物登场
```
镜1：大远景，环境交代（5s）
镜2：远景/全景，人物入画（4s）
镜3：中景，人物走近（4s）
镜4：近景，表情特写（3s）
```

#### 序列B：对话场景
```
镜1：中景双人，建立关系（5s）
镜2：近景A，听/说（4s）
镜3：近景B，反应（3s）
镜4：特写，关键道具/表情（2s）
镜5：回到中景，关系变化（4s）
```

#### 序列C：动作场景
```
镜1：全景，动作全貌（3s）
镜2：中景，动作中段（2s）
镜3：特写，关键瞬间（1s）
镜4：近景，反应/结果（2s）
[重复或变化]
```

### 时长分配原则

**1分钟短剧建议分配**：
```
开场钩子：5-10秒（1-2镜）
建立场景：10-15秒（3-4镜）
情节展开：20-30秒（6-10镜）
高潮段落：10-15秒（3-5镜）
结尾定格：5秒（1-2镜）
```

## 转场方式

| 转场 | 效果 | AI提示词 |
|------|------|----------|
| **硬切** | 直接、节奏快 | cut to, jump cut |
| **叠化** | 时间流逝、回忆 | dissolve, crossfade |
| **淡入淡出** | 章节分隔、柔和 | fade in/out |
| **划像** | 活泼、现代 | wipe transition |
| **匹配剪辑** | 流畅、专业 | match cut, graphic match |

## AI生成Prompt示例

### 单镜Prompt结构
```
[景别], [机位], [运动], [主体动作], [环境], [光线], [风格], [画质]
```

### 示例分镜表

**场景**：古风仙侠，主角山巅练剑

| 镜号 | 景别 | 机位 | 运动 | 画面内容 | 时长 | Prompt |
|------|------|------|------|----------|------|--------|
| 1 | 大远景 | 平视 | 缓慢推 | 云雾缭绕的山峰，主角在悬崖边渺小身影 | 5s | extreme wide shot, misty mountain peak, tiny figure standing on cliff edge, slowly pushing in, ethereal atmosphere, wuxia style, golden hour lighting |
| 2 | 全景 | 平视 | 固定 | 主角持剑站立，衣袂飘飘 | 4s | full shot, warrior standing with sword, white robes flowing in wind, cliff edge background, clouds below, xianxia aesthetic |
| 3 | 中景 | 45°侧 | 固定 | 主角起势，剑尖指天 | 4s | medium shot, three-quarter view, warrior raising sword pointing to sky, determined expression, flowing sleeves, dramatic side lighting |
| 4 | 近景 | 平视 | 缓慢推 | 主角眼神坚定，开始舞剑 | 4s | medium close-up, push in slowly, intense focused eyes, beginning sword dance, dynamic movement, shallow depth of field |
| 5 | 特写 | 平视 | 跟随 | 剑身反光，剑花飞舞 | 3s | close-up, sword blade gleaming, intricate sword movements, tracking the blade, metallic reflections, fast motion blur |

## 常见错误避免

| 错误 | 后果 | 修正 |
|------|------|------|
| 景别跳跃过大 | 视觉断裂 | 景别变化逐级进行 |
| 机位角度重复 | 单调乏味 | 每镜变化角度≥30° |
| 运动过多 | 眩晕感 | 动-静交替，每3镜至少1个固定 |
| 镜头过长 | 节奏拖沓 | 短剧单镜≤7秒 |
| 忽略视线方向 | 空间混乱 | 注意180°规则 |
