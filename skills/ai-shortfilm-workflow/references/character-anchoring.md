# 形象锚定参考指南

## 什么是形象锚定？

**定义**：为角色建立一套可复用的视觉描述体系，确保AI生成时人物形象保持一致。

**核心价值**：
- 避免"每镜换人"的尴尬
- 建立观众对角色的视觉记忆
- 降低AI生成的不确定性

## 角色描述矩阵

### 基础维度

| 维度 | 选项 | AI提示词关键词 |
|------|------|----------------|
| **性别** | 男/女/中性 | male/female/androgynous |
| **年龄** | 少年/青年/中年/老年 | teenage/young adult/middle-aged/elderly |
| **体型** | 瘦弱/标准/健壮/肥胖 | slim/average/athletic/heavyset |
| **身高** | 矮/中/高 | short/average height/tall |

### 面部特征

| 维度 | 选项示例 | 描述技巧 |
|------|----------|----------|
| **脸型** | 瓜子脸/圆脸/方脸/鹅蛋脸 | oval face/round face/square face/heart-shaped |
| **肤色** | 白皙/小麦/健康/深色 | pale/fair/tanned/dark skin |
| **眼睛** | 大小+形状+颜色 | large almond-shaped brown eyes |
| **鼻子** | 高挺/小巧/微翘 | straight nose/small nose/turned-up nose |
| **嘴唇** | 薄/适中/丰满 | thin lips/medium lips/full lips |
| **眉毛** | 粗细+形状 | thick straight eyebrows/thin arched eyebrows |
| **发型** | 长度+质地+颜色 | long wavy black hair/short curly blonde hair |
| **特征标记** | 痣/疤痕/酒窝 | beauty mark on left cheek/scar on forehead |

### 气质关键词库

| 气质类型 | 关键词 | 适用角色 |
|----------|--------|----------|
| 清冷 | cold, distant, ethereal, aloof | 仙侠女主、高冷总裁 |
| 甜美 | sweet, innocent, bubbly, cheerful | 甜宠女主、邻家女孩 |
| 霸气 | dominant, commanding, fierce, powerful | 大女主、反派BOSS |
| 儒雅 | elegant, refined, scholarly, gentle | 古装男主、教授 |
| 痞帅 | rebellious, charming, playful, roguish | 校霸、混混男主 |
| 神秘 | mysterious, enigmatic, brooding | 悬疑角色、神秘人 |
| 纯真 | pure, naive, wide-eyed, innocent | 初恋、少年角色 |
| 颓废 | disheveled, tired, melancholic | 落魄角色、文艺青年 |

### 服装风格标签

#### 现代剧
| 风格 | 关键词 | 适用场景 |
|------|--------|----------|
| 职场精英 | tailored suit, crisp white shirt, designer watch | 总裁、律师 |
| 休闲街头 | oversized hoodie, ripped jeans, sneakers | 大学生、程序员 |
| 文艺复古 | vintage dress, cardigan, leather satchel | 作家、艺术家 |
| 运动阳光 | athletic wear, basketball jersey, sweatband | 运动员、校草 |
| 暗黑系 | all black, leather jacket, combat boots | 反派、摇滚青年 |

#### 古装剧
| 风格 | 关键词 | 适用场景 |
|------|--------|----------|
| 仙侠飘逸 | flowing white robes, wide sleeves, jade hairpin | 仙人、修士 |
| 宫廷华贵 | elaborate silk gown, phoenix crown, embroidery | 皇后、贵妃 |
| 武侠利落 | fitted black outfit, sash, sword at waist | 侠客、刺客 |
| 书生儒雅 | blue scholar robe, simple hairpin, folding fan | 书生、谋士 |
| 异域风情 | vibrant colors, jewelry, veils | 西域角色、异族 |

## 角色锚定卡片模板

### 模板格式

```markdown
## 角色名称：[姓名]

### 基础信息
- 性别：
- 年龄：
- 体型：
- 身高：

### 面部特征
- 脸型：
- 肤色：
- 眼睛：
- 鼻子：
- 嘴唇：
- 眉毛：
- 发型：
- 特征标记：

### 气质定位
- 主气质：
- 次气质：
- 表情习惯：

### 服装标志
- 主造型：
- 配色：
- 标志性配饰：

### AI复用Prompt
[整合以上信息的英文Prompt，可直接用于AI生成]
```

### 示例：仙侠女主

```markdown
## 角色名称：云瑶

### 基础信息
- 性别：女
- 年龄：青年（约20岁）
- 体型：纤细修长
- 身高：中等偏高

### 面部特征
- 脸型：鹅蛋脸
- 肤色：白皙通透
- 眼睛：大而清澈，杏眼，眼梢微挑
- 鼻子：小巧挺直
- 嘴唇：薄而淡粉
- 眉毛：细长柳叶眉
- 发型：乌黑长发，半挽发髻，其余垂落及腰
- 特征标记：眉心一点朱砂痣

### 气质定位
- 主气质：清冷仙气
- 次气质：坚韧内敛
- 表情习惯：淡然微笑，蹙眉时惹人怜惜

### 服装标志
- 主造型：月白色广袖流仙裙
- 配色：白、银、淡蓝
- 标志性配饰：白玉发簪、流苏耳坠

### AI复用Prompt
beautiful young woman, ethereal and cold temperament,
oval face, pale translucent skin, large clear almond-shaped eyes,
small straight nose, thin pink lips, long willow-leaf eyebrows,
long black hair half up in jade hairpin, waist-length flowing locks,
red cinnabar dot between eyebrows, wearing flowing white immortal robes
with wide sleeves, silver and light blue accents, jade accessories,
exquisite beauty, otherworldly aura, xianxia style, 8k, ultra detailed
```

## 参考图Prompt提取法

当你有一张参考图时，按以下维度提取描述：

### 步骤1：整体印象（3个词）
描述你第一眼看到的感觉，如：
- "清纯校花" → innocent, school beauty, fresh
- "霸道总裁" → dominant, CEO, commanding

### 步骤2：拆解特征
按以下顺序观察并记录：
1. **头面部**：发型、发色、脸型、五官特点
2. **上半身**：服装款式、颜色、材质
3. **配饰**：首饰、眼镜、手表等
4. **姿态**：站姿、手势、表情
5. **环境光**：光源方向、氛围

### 步骤3：转化为Prompt
将上述特征组织成英文描述：
```
[年龄] [性别] with [发型] [发色], [脸型] face, [眼睛描述],
[鼻子描述], [嘴唇描述], wearing [服装描述], [配饰],
[姿势], [光线描述], [风格关键词], [画质要求]
```

## 一致性保持技巧

### 技巧1：关键词固化
将角色描述中最关键的5-8个词固定下来，每次生成必用：
```
核心词：long black hair, oval face, cold temperament, white robes
可变词：动作、场景、光线
```

### 技巧2：种子图引用
如果某次生成效果理想，保存该图作为后续参考：
```
"参照附件图片中的女性形象，保持发型和面部特征一致，
 改变服装为[新服装描述]，场景为[新场景]"
```

### 技巧3：分层描述
将描述分为固定层和可变层：
```
固定层（每次不变）：
- 面部特征
- 基础发型
- 标志性配饰

可变层（根据场景调整）：
- 服装款式
- 表情状态
- 光线氛围
```
