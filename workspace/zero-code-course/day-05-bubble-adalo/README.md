# Day 5: 小程序/轻应用 + H5页面

> 🎯 学会构建功能性应用，包括数据库和用户系统

---

## 📚 学习目标

完成本日后，你将能够：

- ✅ 理解应用开发的基本概念（数据库、用户系统、工作流）
- ✅ 使用 Bubble 创建复杂的 Web 应用
- ✅ 使用 Adalo 创建移动端友好的应用
- ✅ 设计数据库结构和数据关系
- ✅ 实现用户注册、登录、权限管理
- ✅ 创建基本的数据增删改查功能

---

## 🛠️ 工具介绍

### 工具一：Bubble
**官网**: https://bubble.io  
**定价**: 免费版可开发和学习，付费版$29/月起  
**适用场景**: 复杂 Web 应用、SaaS 产品、市场平台、社交网络

**优势**:
- 💪 功能最全面的零代码平台
- 🗄️ 强大的数据库和工作流系统
- 🔐 完善的用户管理和权限系统
- 🔌 丰富的插件生态
- 🌐 可导出代码（付费功能）

**核心概念**:
- **Data**: 数据库，存储应用数据
- **Design**: 界面设计
- **Workflow**: 工作流，定义交互逻辑
- **Plugins**: 插件，扩展功能

### 工具二：Adalo
**官网**: https://www.adalo.com  
**定价**: 免费版可创建应用，付费版$52/月起  
**适用场景**: 移动应用、简单 Web 应用、MVP 快速验证

**优势**:
- 📱 原生移动应用体验
- 🚀 开发速度快，模板丰富
- 📦 内置组件丰富（列表、表单、地图等）
- 🔄 支持 PWA（渐进式 Web 应用）
- 🎨 视觉化配置，易于上手

**核心概念**:
- **Collections**: 数据库集合
- **Screens**: 应用页面
- **Components**: 界面组件
- **Actions**: 用户操作触发的事件

---

## 📖 分步教程

### 第一部分：Bubble 完整指南（90分钟）

#### 步骤 1: 注册和界面熟悉

**注册账号**:
1. 访问 https://bubble.io
2. 点击 "Get started"
3. 使用邮箱注册，验证邮箱
4. 选择 "Start building" 跳过引导

**界面导览**:
```
┌─────────────────────────────────────────────┐
│  顶部工具栏 (预览、设置、部署)               │
├────────┬────────────────────────────────────┤
│        │                                    │
│ 元素   │         画布                        │
│ 面板   │         (可视化编辑)                 │
│        │                                    │
├────────┤                                    │
│ 页面   ├────────────────────────────────────┤
│ 导航   │  属性检查器 (选中元素的属性设置)      │
└────────┴────────────────────────────────────┘
```

**主要工作区**:
- **Design**: 设计界面
- **Workflow**: 设置交互逻辑
- **Data**: 管理数据库
- **Plugins**: 安装插件
- **Settings**: 应用设置

#### 步骤 2: 创建数据库

**进入 Data 标签**:

**创建数据类型（Data Types）**:
1. 点击 "New type" 创建用户自定义数据类型

**示例 - 任务管理应用**:

创建 "Task" 数据类型：
```
Task 字段:
├── Title (text) - 任务标题
├── Description (text) - 任务描述
├── Due Date (date) - 截止日期
├── Priority (option set) - 优先级
│   └── 选项: 高、中、低
├── Status (option set) - 状态
│   └── 选项: 待办、进行中、已完成
├── Assigned To (User) - 分配给的用户
└── Created By (User) - 创建者
```

创建 "Project" 数据类型：
```
Project 字段:
├── Name (text) - 项目名称
├── Description (text) - 项目描述
├── Tasks (List of Tasks) - 关联的任务列表
└── Members (List of Users) - 项目成员
```

**字段类型说明**:
- **Text**: 文本
- **Number**: 数字
- **Date**: 日期时间
- **Yes/No**: 布尔值
- **User**: 系统用户类型
- **File**: 文件
- **Geographic address**: 地理地址
- **Option set**: 预定义选项
- **Custom type**: 其他自定义类型

> 💡 **截图说明**: [Bubble 数据库设置界面]

#### 步骤 3: 设计界面

**创建页面**:
1. 切换到 Design 标签
2. 在左侧 Pages 面板点击 "+" 添加页面
3. 常用页面：
   - index (首页)
   - signup (注册)
   - login (登录)
   - dashboard (仪表盘)
   - task-detail (任务详情)

**添加元素**:
从左侧元素面板拖拽到画布：
- **Containers**: 容器（组、重复组、弹出层）
- **Input forms**: 输入表单（文本框、多行文本、下拉框、日期选择）
- **Visual elements**: 视觉元素（文本、图片、图标）
- **Input**: 按钮、复选框、单选按钮

**创建任务列表页面**:

1. **添加标题**:
   - 拖拽 Text 元素
   - 内容："我的任务"
   - 设置字体大小、颜色

2. **添加任务列表**:
   - 拖拽 "Repeating Group"
   - Type of content: Task
   - Data source: `Do a search for Tasks`
   - Layout: 垂直列表
   - 在重复组内添加：
     - 任务标题（Text）
     - 截止日期（Text，格式化日期）
     - 状态标签（Shape + Text）
     - 优先级指示器

3. **添加筛选和搜索**:
   - 添加输入框用于搜索
   - 添加下拉框筛选状态
   - 设置重复组的 Data source：
     ```
     Do a search for Tasks
     └── Constraint: Title contains Input Search's value
     └── Constraint: Status = Dropdown Status's value
     ```

4. **添加新建任务按钮**:
   - 添加 Button
   - 文字："+ 新建任务"
   - 样式：主按钮风格

> 💡 **截图说明**: [Bubble 设计界面，标注元素和属性面板]

#### 步骤 4: 设置工作流

**切换到 Workflow 标签**:

**创建新建任务流程**:

1. **创建弹出层（Popup）**:
   - 在 Design 中添加 Popup 元素
   - 在 Popup 内添加表单字段

2. **打开弹出层**:
   - 选中"新建任务"按钮
   - Workflow → "Click" → "Element Actions" → "Show"
   - Element: 选择 Popup

3. **保存任务**:
   - 在 Popup 中添加"保存"按钮
   - Workflow → "Click" → "Data (Things)" → "Create a new thing"
   - Type: Task
   - 设置字段值：
     ```
     Title = Input Title's value
     Description = Input Description's value
     Due Date = Date/Time Picker's value
     Priority = Dropdown Priority's value
     Status = "待办" (默认值)
     Created By = Current User
     ```

4. **关闭弹出层并刷新列表**:
   - 添加 Action: "Hide" Popup
   - 添加 Action: "Reset inputs"

**创建编辑和删除功能**:

编辑任务：
1. 在任务列表每项添加"编辑"按钮
2. 点击时："Display data" 将任务数据传给 Popup
3. Popup 内表单显示任务数据
4. 保存时："Make changes to a thing" 更新数据

删除任务：
1. 添加"删除"按钮
2. 添加确认提示
3. "Delete a thing" 删除当前任务

#### 步骤 5: 用户认证和权限

**用户注册**:

1. 创建注册页面 (signup)
2. 添加表单：邮箱、密码、确认密码、用户名
3. 注册按钮工作流：
   ```
   Sign the user up
   ├── Email = Input Email's value
   ├── Password = Input Password's value
   └── (可选) Set field: Username = Input Username's value
   
   → Navigate to dashboard
   ```

**用户登录**:

1. 创建登录页面 (login)
2. 添加表单：邮箱、密码
3. 登录按钮工作流：
   ```
   Log the user in
   ├── Email = Input Email's value
   └── Password = Input Password's value
   
   → Navigate to dashboard
   ```

**权限设置**:

1. 进入 Data → Privacy
2. 为每个数据类型设置权限：
   ```
   Task:
   ├── "When: Current User is This Task's Created By"
   │   └── 权限: 查看、编辑、删除
   └── "Everyone else (default permissions)"
       └── 权限: 无
   ```

3. 页面访问权限：
   - 选中页面 → Property 检查器
   - "Page is accessible by": 选择 "Logged in users"

#### 步骤 6: 部署应用

**预览和测试**:
1. 点击顶部 "Preview" 按钮
2. 在不同页面测试所有功能
3. 检查移动端显示效果

**部署到生产环境**:
1. 点击 "Deploy" → "Deploy to Live"
2. Bubble 提供 .bubbleapps.io 子域名
3. 付费版可绑定自定义域名

---

### 第二部分：Adalo 移动应用（60分钟）

#### 步骤 1: 注册和创建应用

**注册账号**:
1. 访问 https://www.adalo.com
2. 点击 "Start Building Free"
3. 使用邮箱注册

**创建新应用**:
1. Dashboard → "Create New App"
2. 选择模板或空白应用
3. 推荐模板：Task Manager、Simple CRM、Booking

#### 步骤 2: 设计数据库

**进入 Database 面板**:

**创建 Collections**:

示例 - 简单任务管理：

**Collection: Tasks**
```
Properties:
├── title (Text)
├── description (Text)
├── dueDate (Date)
├── completed (True/False)
├── priority (Number: 1=高, 2=中, 3=低)
└── user (Relationship → Users)
```

**Collection: Categories** (可选)
```
Properties:
├── name (Text)
├── color (Text - 存储颜色代码)
└── tasks (Relationship → Tasks, 一对多)
```

**关系设置**:
- 选择关系类型：一对一、一对多、多对多
- 设置双向关系

#### 步骤 3: 设计界面

**添加 Screens**:

常见屏幕：
1. **Home**: 任务列表
2. **Task Detail**: 任务详情
3. **Add Task**: 新建任务
4. **Edit Task**: 编辑任务
5. **Profile**: 个人资料

**Home 屏幕设计**:

1. 添加列表组件：
   - 选择 "Lists" → "Card List" 或 "Simple List"
   - 连接 Collection: Tasks
   - 设置筛选：
     - `user = Logged In User`
     - `completed = false` (显示未完成任务)

2. 列表项布局：
   - 标题：{`Current Task > title`}
   - 副标题：{`Current Task > dueDate`}
   - 右箭头链接到详情页

3. 添加顶部组件：
   - 标题栏：应用名称
   - 筛选按钮：切换显示全部/未完成

4. 添加新建按钮：
   - Floating Button（悬浮按钮）
   - 链接到 "Add Task" 屏幕

> 💡 **截图说明**: [Adalo 设计界面，组件列表和预览]

#### 步骤 4: 添加交互

**新建任务**:

1. 创建 "Add Task" 屏幕
2. 添加表单组件：
   - Form → Text Input (标题)
   - Form → Multi-line Input (描述)
   - Form → Date Picker (截止日期)
   - Form → Dropdown (优先级)

3. 添加保存按钮：
   - 点击按钮 → "Click Actions"
   - 选择 "Create" → "Tasks"
   - 映射字段：
     ```
     title = Title Input's value
     description = Description Input's value
     dueDate = Date Picker's value
     priority = Dropdown's selected value
     user = Logged In User
     completed = false
     ```
   - 添加 "Navigate" → 返回 Home

**标记完成**:

1. 在 Task Detail 屏幕
2. 添加 Toggle 开关
3. 连接属性：`Current Task > completed`
4. 开启时自动保存

**删除任务**:

1. 添加 "删除" 按钮
2. 点击动作：
   - "Delete" → "Current Task"
   - "Navigate" → 返回 Home

#### 步骤 5: 用户系统

**启用用户认证**:

1. Settings → App Settings → User Authentication
2. 选择登录方式：
   - Email & Password
   - Google Sign-In
   - Apple Sign-In

3. Adalo 自动生成登录/注册界面

**自定义用户字段**:

在 Users Collection 添加：
- fullName (Text)
- avatar (Image)
- phone (Phone Number)

#### 步骤 6: 预览和发布

**预览应用**:
1. 点击顶部 "Preview"
2. 选择预览模式：
   - Web (PWA)
   - iOS (需 Adalo 原生应用)
   - Android (需 Adalo 原生应用)

**发布**:
1. 免费版：发布为 PWA，获得链接
2. 付费版：
   - 提交到 App Store / Google Play
   - 绑定自定义域名（Web）
   - 下载 APK（Android）

---

## 🎨 应用设计最佳实践

### 数据库设计原则

1. **规范化**: 避免数据冗余，合理使用关系
2. **命名规范**: 使用清晰的英文命名
3. **数据类型**: 选择合适的数据类型
4. **权限**: 严格设置数据访问权限

### 用户体验原则

1. **简洁**: 每页只做一件事
2. **反馈**: 操作后给用户明确反馈
3. **容错**: 重要操作添加确认提示
4. **加载**: 数据加载时显示状态

### 性能优化

1. **数据筛选**: 只加载必要的数据
2. **图片优化**: 压缩图片尺寸
3. **工作流优化**: 减少不必要的数据库操作

---

## 💪 实战练习

### 练习任务

**必做任务**（选择一个完成）：

#### 任务 A: 个人任务管理应用（Bubble 或 Adalo）
**目标**: 创建完整的任务管理应用

**功能要求**：
1. **用户系统**
   - 用户注册/登录
   - 个人资料管理

2. **任务管理**
   - 创建任务（标题、描述、截止日期、优先级）
   - 任务列表（支持筛选：全部/待办/已完成）
   - 编辑和删除任务
   - 标记完成/未完成

3. **高级功能**（选做）
   - 任务分类/标签
   - 任务搜索
   - 截止日期提醒
   - 数据统计（今日完成数、待办数）

**技术要求**：
- 合理的数据库设计
- 用户权限设置
- 响应式界面（移动端友好）

**交付物**：
- 应用链接（可访问预览）
- 数据库结构截图
- 功能演示说明

**时间**: 120分钟

---

#### 任务 B: 简单预约系统（Bubble）
**目标**: 创建服务预约应用

**功能要求**：
1. **用户角色**
   - 客户：查看服务、预约时间
   - 商家：管理服务、查看预约

2. **功能模块**
   - 服务列表展示
   - 可预约时间段选择
   - 预约表单（姓名、电话、备注）
   - 预约管理和状态跟踪
   - 预约确认通知

3. **数据实体**
   - Services（服务）
   - Bookings（预约）
   - Time Slots（时间段）
   - Users（用户，分角色）

**时间**: 150分钟

---

#### 任务 C: 内容收藏应用（Adalo）
**目标**: 创建类似 Pinterest 的收藏应用

**功能要求**：
1. **核心功能**
   - 添加收藏（链接、标题、描述、图片）
   - 创建收藏夹/分类
   - 列表/网格视图切换
   - 搜索和筛选

2. **社交功能**（选做）
   - 公开/私有收藏夹
   - 查看他人公开收藏
   - 点赞功能

**技术要求**：
- 使用 Adalo 的关系功能
- 图片自动抓取（使用外部 API）
- 移动端优先设计

**时间**: 120分钟

---

## 📝 作业提交要求

### 提交内容

1. **应用访问链接**
   - Bubble: 预览链接或已部署链接
   - Adalo: PWA 链接或预览链接

2. **功能演示视频**（推荐）
   - 展示完整功能流程
   - 2-5分钟，可配音或加字幕

3. **技术文档**（300-500字）
   - 应用功能说明
   - 数据库结构设计
   - 主要工作流说明
   - 遇到的挑战和解决方案

4. **截图**
   - 数据库结构
   - 关键页面设计
   - 工作流设置

5. **自评清单**（勾选完成项）
   - [ ] 应用可正常运行访问
   - [ ] 实现了用户注册/登录
   - [ ] 实现了数据增删改查
   - [ ] 数据库设计合理
   - [ ] 界面美观、用户体验良好
   - [ ] 实现了至少一个复杂功能
   - [ ] 应用已发布/可预览

### 评分标准

| 项目 | 分值 | 说明 |
|------|------|------|
| 功能完整 | 30分 | 核心功能都能正常使用 |
| 数据库设计 | 20分 | 结构合理，关系清晰 |
| 用户体验 | 20分 | 界面友好，流程顺畅 |
| 技术实现 | 20分 | 正确使用工具功能 |
| 文档质量 | 10分 | 说明清晰，截图完整 |

---

## 📚 扩展学习资源

### 数据库基础
- 关系型数据库基础概念
- 数据建模方法
- NoSQL 数据库简介

### 应用架构
- MVC 架构模式
- RESTful API 设计
- 前后端分离概念

### 进阶功能
- 支付集成（Stripe、PayPal）
- 实时通知（WebSocket）
- 第三方登录（OAuth）
- 文件上传和存储

---

## ✅ 今日小结

今天你已经学会了：

1. ✅ Bubble 创建复杂 Web 应用
2. ✅ Adalo 创建移动优先应用
3. ✅ 数据库设计和数据关系
4. ✅ 用户认证和权限管理
5. ✅ 工作流设计和交互实现

### 明日预告

**Day 6: 集成与数据库**  
明天我们将学习使用 Airtable 和 Notion 作为数据库，实现多工具数据集成。

---

**完成 Day 5 后，记得分享你的应用链接！** 🎉
