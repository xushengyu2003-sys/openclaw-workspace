# Day 6: 集成与数据库

> 🎯 掌握数据库基础，学会整合各工具实现数据互通

---

## 📚 学习目标

完成本日后，你将能够：

- ✅ 理解数据库的核心概念（表、字段、记录、关系）
- ✅ 使用 Airtable 作为高级数据库管理数据
- ✅ 使用 Notion 作为知识库和轻量级数据库
- ✅ 设计多工具集成的数据工作流
- ✅ 实现表单、自动化、应用之间的数据同步
- ✅ 构建个人或团队的完整数据管理系统

---

## 🛠️ 工具介绍

### 工具一：Airtable
**官网**: https://airtable.com  
**定价**: 免费版1200条记录/库，付费版$20/月起  
**适用场景**: 项目管理、CRM、内容日历、库存管理、产品目录

**优势**:
- 📊 电子表格的易用性 + 数据库的强大功能
- 🔗 丰富的字段类型（附件、单选、多选、关联、公式等）
- 🎨 多视图展示（表格、看板、日历、画廊、表单）
- 🌐 强大的 API 和集成能力
- 🤝 优秀的协作和权限管理

**核心概念**:
- **Base**: 数据库，包含多个表
- **Table**: 表，类似 Excel 工作表
- **Field**: 字段/列，定义数据类型
- **Record**: 记录/行，一条数据
- **View**: 视图，数据的不同展示方式

### 工具二：Notion
**官网**: https://www.notion.so  
**定价**: 免费版无限页面，付费版$10/月起  
**适用场景**: 知识管理、笔记、项目协作、轻量级数据库

**优势**:
- 📝 All-in-one 工作空间
- 🔗 灵活的页面嵌套和关联
- 🗄️ Database 功能强大且易用
- 🎨 丰富的内容类型（文本、表格、看板、日历）
- 💰 个人使用免费版已非常强大

**核心概念**:
- **Page**: 页面，可包含任何内容
- **Database**: 数据库，支持多种视图
- **Block**: 内容块，Notion 的基本单位
- **Relation**: 页面/数据库之间的关系
- **Template**: 模板，快速创建结构化内容

---

## 📖 分步教程

### 第一部分：Airtable 高级数据库（60分钟）

#### 步骤 1: 注册和创建 Base

**注册账号**:
1. 访问 https://airtable.com
2. 点击 "Sign up for free"
3. 使用邮箱或 Google/Microsoft/Apple 注册

**创建工作区（Workspace）**:
1. 进入 Dashboard
2. 创建新的 Workspace（如"个人项目"、"团队工作区"）
3. 可邀请协作者

**创建 Base**:1. 点击 "Add a base"
2. 选择：
   - 从模板开始（推荐新手）
   - 从电子表格导入
   - 从零开始

**推荐模板**:
- Content Calendar（内容日历）
- Project Tracker（项目跟踪）
- Sales CRM（销售管理）
- Inventory Tracking（库存管理）

#### 步骤 2: 理解字段类型

Airtable 支持 20+ 种字段类型：

**基础类型**:
| 字段类型 | 用途 | 示例 |
|---------|------|------|
| Single line text | 短文本 | 产品名称 |
| Long text | 长文本 | 产品描述 |
| Attachment | 附件 | 图片、PDF |
| Checkbox | 复选框 | 已完成 |
| Number | 数字 | 价格、数量 |
| Currency | 货币 | $99.00 |
| Percent | 百分比 | 75% |
| Date | 日期 | 2026-03-15 |

**高级类型**:
| 字段类型 | 用途 | 说明 |
|---------|------|------|
| Single select | 单选 | 预设选项，带颜色标签 |
| Multiple select | 多选 | 可选多个预设值 |
| Link to another record | 关联 | 连接其他表的记录 |
| Lookup | 引用 | 显示关联记录的字段 |
| Rollup | 汇总 | 对关联数据进行计算 |
| Formula | 公式 | 类似 Excel 公式 |
| Created time | 创建时间 | 自动记录 |
| Created by | 创建者 | 自动记录 |
| Barcode | 条形码 | 扫描输入 |

> 💡 **截图说明**: [Airtable 字段类型选择界面]

#### 步骤 3: 创建关系型数据库

**示例：项目管理系统**

**Table 1: Projects（项目）**
```
字段:
├── Project Name (Single line text)
├── Status (Single select: 规划中/进行中/已完成)
├── Priority (Single select: 高/中/低)
├── Start Date (Date)
├── End Date (Date)
├── Budget (Currency)
├── Project Lead (Link to People)
├── Tasks (Link to Tasks, 允许多个)
└── Progress (Rollup: 计算任务完成百分比)
```

**Table 2: Tasks（任务）**
```
字段:
├── Task Name (Single line text)
├── Project (Link to Projects)
├── Assignee (Link to People)
├── Due Date (Date)
├── Status (Single select: 待办/进行中/已完成)
├── Priority (Single select)
└── Completed (Checkbox)
```

**Table 3: People（人员）**
```
字段:
├── Name (Single line text)
├── Email (Email)
├── Department (Single select)
├── Projects (Link to Projects)
├── Tasks (Link to Tasks)
└── Profile Photo (Attachment)
```

**创建关系**：
1. 添加 "Link to another record" 字段
2. 选择目标表
3. 选择是否允许多个关联
4. 可选：创建反向关联字段

**使用 Lookup 和 Rollup**：
1. Lookup: 显示关联记录的某个字段
   - 例：在 Tasks 表中 Lookup Project 的 Status
2. Rollup: 对关联数据进行聚合计算
   - 例：Projects 表中 Rollup Tasks 的 Completed，计算完成率

#### 步骤 4: 使用多视图

**创建不同视图**：

1. **Grid View（表格视图）**: 默认视图，类似 Excel
2. **Kanban View（看板视图）**:
   - 按状态分组
   - 拖拽移动卡片
3. **Calendar View（日历视图）**:
   - 按日期字段展示
   - 适合排期管理
4. **Gallery View（画廊视图）**:
   - 卡片式展示
   - 适合展示图片内容
5. **Form View（表单视图）**:
   - 生成填写表单
   - 对外收集数据
6. **Gantt View（甘特图）**: 付费功能，项目管理

**创建视图**：
1. 点击左侧 "Grid" 下拉
2. 选择 "Create a new view"
3. 选择视图类型
4. 配置分组、筛选、排序

**筛选和排序**：
- 添加筛选条件：Status is "进行中"
- 添加排序：Priority → 降序
- 添加分组：按 Assignee 分组

> 💡 **截图说明**: [Airtable 多视图展示]

#### 步骤 5: 自动化和集成

**Airtable Automations**:

创建自动化规则：
1. 点击顶部 "Automations"
2. 点击 "Create automation"
3. 设置触发器（Trigger）：
   - When record matches conditions
   - When record is created
   - When record is updated
   - At scheduled time
4. 设置动作（Action）：
   - Create record
   - Update record
   - Send email
   - Send Slack message
   - Run script

**示例自动化**:
```
当任务状态变为"已完成"时:
→ 发送邮件通知项目负责人
→ 在日志表中记录完成时间
```

**外部集成**:

Airtable 可与数百个应用集成：
- Zapier/Make: 连接更多应用
- Slack: 实时通知
- Google Calendar: 同步日程
- Jira/GitHub: 项目管理
- Stripe: 支付管理

**API 访问**:
1. Account → Developer → API key
2. 每个 Base 有唯一的 API 文档
3. 可用于自定义开发

---

### 第二部分：Notion 知识库和数据库（45分钟）

#### 步骤 1: 注册和界面

**注册账号**:
1. 访问 https://www.notion.so
2. 点击 "Get Notion free"
3. 使用邮箱或 Google/Apple 注册

**界面熟悉**：
- 左侧边栏：工作区、页面导航
- 中间：内容编辑区
- 顶部：面包屑、分享、设置

#### 步骤 2: 创建数据库

**创建内联数据库**：
1. 输入 "/database" 或 "/表格"
2. 选择 "Database - Inline"（当前页面显示）
3. 或选择 "Database - Full page"（单独页面）

**数据库视图**：
- **Table**: 表格视图
- **Board**: 看板视图（按状态分组）
- **Timeline**: 时间线视图
- **Calendar**: 日历视图
- **List**: 列表视图
- **Gallery**: 画廊视图

**添加属性（字段）**：
1. 点击列标题旁的 "+"
2. 选择属性类型：
   - Text（文本）
   - Number（数字）
   - Select（单选）
   - Multi-select（多选）
   - Status（状态，带看板）
   - Date（日期）
   - Person（人员）
   - Files & media（文件）
   - Checkbox（复选框）
   - URL
   - Email
   - Phone
   - Formula（公式）
   - Relation（关联）
   - Rollup（汇总）
   - Created time（创建时间）
   - Last edited time（最后编辑时间）

> 💡 **截图说明**: [Notion 数据库属性设置]

#### 步骤 3: 使用 Relation 和 Rollup

**创建关系**：

**示例：读书笔记系统**

**Database 1: Books（书籍）**
```
Properties:
├── Title (Title)
├── Author (Text)
├── Status (Select: 想读/在读/已读)
├── Rating (Select: ⭐⭐⭐⭐⭐)
├── Genre (Multi-select)
└── Notes (Relation → Notes)
```

**Database 2: Notes（笔记）**
```
Properties:
├── Title (Title)
├── Book (Relation → Books)
├── Book Title (Rollup → Books → Title)
├── Content (Text)
├── Tags (Multi-select)
├── Created (Created time)
└── Summary (Checkbox)
```

**设置步骤**：
1. 在 Notes 中添加 "Relation" 属性
2. 选择关联到 "Books"
3. 勾选 "Show on Books"（双向关联）
4. 添加 "Rollup" 属性
5. 选择 Relation → 选择要引用的字段 → 选择显示方式

#### 步骤 4: 模板和页面组织

**创建模板**：

1. 在数据库中创建新页面
2. 设计好结构和内容
3. 点击 "..." → "Turn into template"
4. 设置模板名称和图标

**使用模板**：
- 新建记录时选择模板
- 自动填充预设内容

**页面组织技巧**：

1. **使用页面嵌套**：
   ```
   工作区
   └── 📚 知识库
       └── 📖 读书笔记
           └── Database: Books
           └── Database: Notes
       └── 📄 文章草稿
       └── 🔗 资源收藏
   ```

2. **使用侧边栏导航**：
   - 收藏常用页面
   - 创建文件夹分组
   - 使用图标和封面美化

3. **使用同步块（Synced Block）**：
   - 一处修改，多处同步
   - 适合导航栏、页脚等重复内容

#### 步骤 5: 集成和自动化

**Notion Integrations**：

1. **Web Clipper**: 浏览器插件保存网页
2. **Slack Integration**: 发送通知到 Slack
3. **GitHub Integration**: 同步项目进展
4. **Zapier/Make**: 连接更多应用

**常用自动化场景**:
```
[表单提交] → [Notion Database 新增记录]
[日历事件] → [Notion 创建任务]
[邮件标记] → [Notion 保存内容]
```

**Notion API**:
- 免费使用
- 可读取和写入数据库
- 适合自定义集成开发

---

## 💡 多工具集成方案

### 方案1: 内容创作工作流

```
[Tally 表单] ← 内容提交
      ↓
[Airtable] ← 内容审核和管理
      ↓
[Notion] ← 内容创作和知识整理
      ↓
[Buffer/Later] ← 发布到社交媒体
```

### 方案2: 客户关系管理

```
[官网表单] ← 潜在客户提交
      ↓
[Airtable CRM] ← 客户数据管理
      ↓
[邮件自动化] ← 自动跟进
      ↓
[Notion] ← 会议记录和笔记
      ↓
[Slack] ← 团队通知
```

### 方案3: 项目管理

```
[Notion] ← 需求文档和计划
      ↓
[Airtable] ← 任务分配和跟踪
      ↓
[Slack] ← 进度通知
      ↓
[Google Calendar] ← 里程碑提醒
```

---

## 💪 实战练习

### 练习任务

**必做任务**（选择两个完成）：

#### 任务 A: 个人知识管理系统（Notion）
**目标**: 创建完整的知识管理工作区

**必须包含**：

1. **读书笔记系统**
   - Books 数据库（书名、作者、状态、评分、阅读日期）
   - Notes 数据库（笔记内容、关联书籍、标签）
   - 两个数据库关联

2. **文章/资源收藏**
   - 资源数据库（链接、标题、分类、标签）
   - 支持按分类筛选
   - 使用 Web Clipper 保存文章

3. **项目和任务管理**
   - 项目数据库
   - 任务数据库（关联项目）
   - 看板视图和日历视图

4. **个人主页/仪表板**
   - 使用同步块创建导航
   - 展示待办事项、正在读的书等

**进阶要求**：
- 创建至少2个页面模板
- 设置自动化（如使用 Zapier）
- 美化设计（图标、封面）

**时间**: 90分钟

---

#### 任务 B: 小型业务管理系统（Airtable）
**目标**: 为虚拟业务创建管理系统

**选题**（任选一）：
- 小型电商（产品、订单、客户、库存）
- 咨询公司（项目、客户、员工、时间跟踪）
- 活动策划（活动、供应商、预算、任务）
- 内容工作室（内容、发布日历、表现数据）

**必须包含**：

1. **至少3个关联的表**
   - 主业务表
   - 关联的支持表
   - 关系设计合理

2. **多种字段类型**
   - 基础字段：文本、数字、日期
   - 高级字段：单选、多选、附件
   - 功能字段：关联、Lookup、Rollup、Formula

3. **多视图展示**
   - 表格视图（默认）
   - 看板视图（按状态分组）
   - 日历视图（按日期）
   - 表单视图（对外收集数据）

4. **自动化规则**
   - 至少1条自动化（如状态变更通知）

**提交要求**：
- Airtable 分享链接
- 数据库结构说明
- 视图截图

**时间**: 90分钟

---

#### 任务 C: 工具集成实践（综合）
**目标**: 实现至少3个工具的数据集成

**示例方案**：

**内容创作工作流**：
1. **表单收集**（Tally/Typeform）
   - 内容创意提交表单

2. **数据管理**（Airtable）
   - 创意审核和管理
   - 发布状态跟踪

3. **内容创作**（Notion）
   - 内容撰写
   - 知识库整理

4. **自动化连接**（Zapier/Make）
   - 表单提交 → Airtable
   - Airtable 状态变更 → Notion
   - Notion 完成 → 发送通知

**提交要求**：
- 各工具的链接/截图
- 自动化工作流截图
- 数据流向说明图
- 测试成功的证明

**时间**: 120分钟

---

## 📝 作业提交要求

### 提交内容

1. **系统访问链接**
   - Airtable Base 分享链接（设置为只读或可编辑）
   - Notion 页面分享链接

2. **结构设计文档**（300-500字）
   - 系统用途和目标
   - 数据库/表结构设计
   - 关系设计说明
   - 视图和自动化说明

3. **截图**
   - 数据库结构截图
   - 不同视图截图
   - 自动化规则截图（如有）
   - 实际使用场景截图

4. **自评清单**（勾选完成项）
   - [ ] 创建了完整的数据库结构
   - [ ] 使用了至少3种字段类型
   - [ ] 设置了表之间的关系
   - [ ] 创建了至少2种视图
   - [ ] 数据填充真实可信
   - [ ] 设置了自动化规则（选做）
   - [ ] 实现了多工具集成（选做）

### 评分标准

| 项目 | 分值 | 说明 |
|------|------|------|
| 结构完整性 | 25分 | 数据库设计合理完整 |
| 字段使用 | 20分 | 正确使用多种字段类型 |
| 关系设计 | 20分 | 关系设置合理，数据联动 |
| 视图应用 | 15分 | 视图设计实用美观 |
| 文档质量 | 10分 | 说明清晰，截图完整 |
| 创新性 | 10分 | 有创意功能或集成 |

---

## 📚 扩展学习资源

### 数据库基础
- 关系型数据库原理
- 数据库规范化
- SQL 基础（可选）

### 数据管理最佳实践
- 数据备份策略
- 权限管理
- 数据清理和维护

### 工具进阶
- Airtable Scripts（脚本）
- Airtable Apps（扩展应用）
- Notion Formula 完整语法
- Notion API 开发

---

## ✅ 今日小结

今天你已经学会了：

1. ✅ Airtable 高级数据库管理
2. ✅ Notion 知识库和轻量数据库
3. ✅ 关系型数据设计
4. ✅ 多视图数据展示
5. ✅ 多工具数据集成

### 明日预告

**Day 7: 完整上线产品**  
明天是最后一天，我们将综合运用所学知识，部署上线一个完整产品！

---

**完成 Day 6 后，记得分享你的数据管理系统！** 🎉
