@echo off
chcp 65001 >nul
:: ============================================================================
:: 小红书培训招生执行脚本 (Windows版) - 基于道枢推演法
:: ============================================================================
:: 目标：两周内招募30个学生
:: 预算：10,000元（可调整）
:: 平台：小红书
:: 地点：南京玄武区
:: ============================================================================

title 小红书招生执行脚本

echo.
echo ============================================================================
echo 小红书培训招生执行脚本 - 基于道枢推演法
echo ============================================================================
echo.

:: 创建工作目录
if not exist "xhs_enrollment_project" mkdir "xhs_enrollment_project"
cd "xhs_enrollment_project"

:menu
cls
echo.
echo ============================================================================
echo 小红书培训招生执行脚本 - 基于道枢推演法
echo ============================================================================
echo.
echo 请选择一个步骤执行：
echo.
echo   0) 步骤0: 哲学锚定 - 找到你的'道'
echo   1) 步骤1: 缘起盘点 - 分析市场矛盾与趋势
echo   2) 步骤2: 视角切换 - 多维度内容创作
echo   3) 步骤3: 多世界推演 - 对比不同策略路径
echo   4) 步骤4: 变量创造 - 设计行动方案
echo   5) 步骤5: 元迭代 - 复盘与优化
echo.
echo   a) 生成全部文档
echo   d) 生成每日检查清单
echo   c) 生成危机应对预案
echo.
echo   q) 退出
echo.

set /p choice="请输入选项 (0-5/a/d/c/q): "

if "%choice%"=="0" goto step0
if "%choice%"=="1" goto step1
if "%choice%"=="2" goto step2
if "%choice%"=="3" goto step3
if "%choice%"=="4" goto step4
if "%choice%"=="5" goto step5
if "%choice%"=="a" goto all
if "%choice%"=="d" goto daily
if "%choice%"=="c" goto crisis
if "%choice%"=="q" goto end

echo 无效选项，请重新输入
timeout /t 2 >nul
goto menu

:step0
echo.
echo ============================================================================
echo 步骤0: 哲学锚定 - 找到你的'道'
echo ============================================================================
echo.
echo 正在生成锚定分析文档...

(
echo # 项目哲学锚定分析
echo.
echo ## 1. 你的"道"是什么？
echo.
echo 请回答以下问题：
echo.
echo ### 1.1 核心使命（为什么做这个项目）
echo - [ ] 填补市场空白
echo - [ ] 解决特定痛点
echo - [ ] 传递某种价值观
echo - [ ] 其他：_________
echo.
echo ### 1.2 独特价值主张（与竞品的核心差异）
echo - [ ] 教学方法独特
echo - [ ] 师资力量强大
echo - [ ] 价格优势明显
echo - [ ] 服务体验更好
echo - [ ] 地理位置便利
echo - [ ] 其他：_________
echo.
echo ### 1.3 目标受众画像
echo - 年龄段：_______
echo - 职业/身份：_______
echo - 核心痛点：_______
echo - 决策因素：_______
echo.
echo ### 1.4 品牌调性
echo - [ ] 专业权威型
echo - [ ] 亲切温暖型
echo - [ ] 年轻活力型
echo - [ ] 高端精品型
echo - [ ] 其他：_________
echo.
echo ## 2. 输出变量
echo.
echo ```
echo $dao_tendency = "你的核心差异化定位"
echo $brand_tone = "品牌调性关键词"
echo $target_audience = "目标受众描述"
echo ```
echo.
echo ## 3. 哲学箴言（一句话概括）
echo.
echo 示例：
echo - "我们不只教知识，更培养思维方式"
echo - "小班制，让每个学员都被看见"
echo - "玄武区最懂XX的培训机构"
echo.
echo 你的箴言：_________________________________
) > anchor_analysis.md

echo [SUCCESS] 已生成锚定分析文档：anchor_analysis.md
echo [WARNING] 请填写该文档后再继续执行后续步骤
echo.
pause
goto menu

:step1
echo.
echo ============================================================================
echo 步骤1: 缘起盘点 - 分析市场矛盾与趋势
echo ============================================================================
echo.
echo 正在生成市场分析模板...

(
echo # 市场调研分析
echo.
echo ## 1. 对立面识别
echo.
echo ^| 对立维度 ^| A端 ^| B端 ^| 当前趋势 ^|
echo ^|---------^|-----^|-----^|---------^|
echo ^| 价格 ^| 高端定价 ^| 平价走量 ^| → _______ ^|
echo ^| 班型 ^| 大班教学 ^| 小班/一对一 ^| → _______ ^|
echo ^| 内容 ^| 应试导向 ^| 素质培养 ^| → _______ ^|
echo ^| 形式 ^| 线下授课 ^| 线上直播 ^| → _______ ^|
echo ^| 营销 ^| 硬广推销 ^| 内容种草 ^| → _______ ^|
echo.
echo ## 2. 趋势拐点
echo.
echo ### 2.1 消费者行为变化
echo - [ ] 对XX类型培训的需求上升/下降
echo - [ ] 决策周期变长/变短
echo - [ ] 更关注口碑/价格/效果
echo.
echo ### 2.2 竞品动态
echo - 主要竞品1：_______，他们的策略：_______
echo - 主要竞品2：_______，他们的弱点：_______
echo - 市场空白点：_______
echo.
echo ### 2.3 自然力量（外部因素）
echo - [ ] 政策变化
echo - [ ] 季节因素
echo - [ ] 社会热点
echo - [ ] 技术变革
echo.
echo ## 3. 输出变量
echo.
echo ```
echo $opposites = {价格对立, 班型对立, 内容对立, 形式对立}
echo $inflection = "当前市场正在发生的关键转变"
echo $natural_forces = [政策, 季节, 热点, 技术]
echo ```
) > market_analysis.md

echo [SUCCESS] 已生成市场分析模板：market_analysis.md
echo.
pause
goto menu

:step2
echo.
echo ============================================================================
echo 步骤2: 视角切换 - 多维度内容创作
echo ============================================================================
echo.
echo 正在生成内容创作指南...

if not exist "content_perspectives" mkdir "content_perspectives"

:: 视角A
(
echo # 视角A：理性逻辑（显性卖点）
echo.
echo ## push_perspective({"逻辑":0.6, "数学":0.4})
echo.
echo ### 内容方向
echo - 课程大纲详解
echo - 师资背景介绍
echo - 学员数据展示（升学率、提分幅度）
echo - 价格对比分析
echo - 教学成果量化
echo.
echo ### 文案风格
echo - 专业、理性、数据化
echo - 使用数字和对比
echo - 强调性价比
echo.
echo ### 示例标题
echo 1. "南京玄武区XX培训｜90%%学员提分20+的秘诀"
echo 2. "小班制教学 vs 大班课，为什么我们更贵但效果更好？"
echo 3. "师资背景公开｜我们的老师都有这些资质"
echo.
echo ### 封面设计
echo - 数据图表
echo - 对比表格
echo - 资质证书展示
) > content_perspectives\perspective_A_rational.md

:: 视角B
(
echo # 视角B：情感共鸣（隐性故事）
echo.
echo ## push_perspective({"诗意":0.6, "语言":0.4})
echo.
echo ### 内容方向
echo - 学员成长故事
echo - 家长真实反馈
echo - 学习蜕变记录
echo - 课堂温馨瞬间
echo - 老师的教学情怀
echo.
echo ### 文案风格
echo - 温暖、走心、有温度
echo - 讲故事，不讲道理
echo - 留白，让读者自己感受
echo.
echo ### 示例标题
echo 1. "从60分到90分，这个玄武区的男孩经历了什么"
echo 2. "妈妈的一条私信，让我决定做这个账号"
echo 3. "在这里，每个孩子都被看见"
echo.
echo ### 封面设计
echo - 真实场景照片
echo - 学员笑脸
echo - 温馨课堂氛围
) > content_perspectives\perspective_B_emotional.md

:: 视角C
(
echo # 视角C：柔弱（以柔克刚）
echo.
echo ## push_perspective({"诗意":0.5, "关系":0.5})
echo.
echo ### 内容方向
echo - 不强推，分享干货
echo - 解答常见问题
echo - 提供学习资料
echo - 建立信任关系
echo - 低压力互动
echo.
echo ### 文案风格
echo - 谦逊、真诚、不炫耀
echo - "不争"的姿态
echo - 让用户主动选择
echo.
echo ### 示例标题
echo 1. "关于XX培训的10个真相，我可能不会告诉你"
echo 2. "如果你正在纠结要不要报班，先看看这个"
echo 3. "我们不承诺提分，但我们承诺..."
echo.
echo ### 封面设计
echo - 简洁、素雅
echo - 避免过度营销感
echo - 给人安心感
) > content_perspectives\perspective_C_soft.md

:: 视角D
(
echo # 视角D：反者（趋势洞察）
echo.
echo ## push_perspective({"元认知":0.6, "时间":0.4})
echo.
echo ### 内容方向
echo - 行业趋势分析
echo - 学习方法论
echo - 教育观念转变
echo - 避坑指南
echo - 前瞻观点
echo.
echo ### 文案风格
echo - 深度、洞察、有观点
echo - 预测趋势
echo - 提供独特视角
echo.
echo ### 示例标题
echo 1. "2026年，培训行业正在发生的3个变化"
echo 2. "为什么越来越多的家长选择小班制？"
echo 3. "传统大班课的终结：个性化教育时代来了"
echo.
echo ### 封面设计
echo - 观点鲜明
echo - 数字列表
echo - 引发好奇
) > content_perspectives\perspective_D_insight.md

echo [SUCCESS] 已生成4个视角的内容创作指南
echo [INFO] 建议每个视角至少创作2-3篇笔记
echo.
pause
goto menu

:step3
echo.
echo ============================================================================
echo 步骤3: 多世界推演 - 对比不同策略路径
echo ============================================================================
echo.
echo 正在生成策略推演文档...

(
echo # 招生策略多世界推演
echo.
echo ## 世界W1：硬广投放（有为）
echo.
echo ### 策略
echo - 大量投放薯条广告
echo - 购买头部达人合作
echo - 强调促销和优惠
echo - 高频次发布硬广内容
echo.
echo ### 预期结果
echo - 短期曝光：⭐⭐⭐⭐⭐
echo - 线索获取：⭐⭐⭐⭐
echo - 转化成本：⭐⭐（较高）
echo - 品牌认知：⭐⭐⭐
echo - 长期口碑：⭐⭐
echo.
echo ### 风险
echo - 用户审美疲劳
echo - 竞品跟进价格
echo - 信任建立困难
echo - 一旦停止投放，流量归零
echo.
echo ---
echo.
echo ## 世界W2：内容种草（无为）
echo.
echo ### 策略
echo - 持续输出有价值内容
echo - 精准选择腰部达人
echo - 建立私域流量池
echo - 口碑自然传播
echo.
echo ### 预期结果
echo - 短期曝光：⭐⭐⭐
echo - 线索获取：⭐⭐⭐
echo - 转化成本：⭐⭐⭐⭐⭐（较低）
echo - 品牌认知：⭐⭐⭐⭐⭐
echo - 长期口碑：⭐⭐⭐⭐⭐
echo.
echo ### 风险
echo - 见效较慢
echo - 需要持续投入
echo - 内容质量要求高
echo.
echo ---
echo.
echo ## 决策矩阵
echo.
echo ^| 维度 ^| W1硬广 ^| W2种草 ^| 权重 ^|
echo ^|------^|--------^|--------^|------^|
echo ^| 与预算匹配度 ^| 6/10 ^| 8/10 ^| 20%% ^|
echo ^| 时间可行性 ^| 8/10 ^| 6/10 ^| 20%% ^|
echo ^| 长期价值 ^| 4/10 ^| 9/10 ^| 30%% ^|
echo ^| 执行难度 ^| 7/10 ^| 6/10 ^| 15%% ^|
echo ^| 风险可控性 ^| 5/10 ^| 7/10 ^| 15%% ^|
echo ^| **加权总分** ^| **5.9** ^| **7.45** ^| - ^|
echo.
echo ## 结论
echo.
echo **选择W2路径为主，W1路径为辅**
echo.
echo ```
echo $optimal_strategy = "70%%内容种草 + 30%%精准投放"
echo ```
) > strategy_simulation.md

echo [SUCCESS] 策略推演完成，结果已保存至：strategy_simulation.md
echo.
pause
goto menu

:step4
echo.
echo ============================================================================
echo 步骤4: 变量创造 - 设计行动方案
echo ============================================================================
echo.
echo 正在生成详细执行计划...

(
echo # 小红书招生执行计划
echo.
echo ## 时间线（14天）
echo.
echo ### Week 1: 准备期 + 内容启动
echo.
echo #### Day 1-2: 准备工作
echo - [ ] 完善小红书账号资料（头像、简介、背景图）
echo - [ ] 确定内容方向和视觉风格
echo - [ ] 拍摄/收集素材（课堂照片、学员案例、环境展示）
echo - [ ] 建立内容日历
echo.
echo #### Day 3-4: 内容创作
echo - [ ] 撰写4篇不同视角的笔记文案
echo - [ ] 制作封面图（建议尺寸3:4）
echo - [ ] 准备标题库（每个内容5个备选标题）
echo.
echo #### Day 5-7: 发布测试
echo - [ ] 每天发布1篇笔记
echo - [ ] 记录基础数据（浏览量、点赞、收藏、评论）
echo - [ ] 观察哪个视角表现更好
echo.
echo ### Week 2: 放大期 + 转化收割
echo.
echo #### Day 8-10: 达人合作
echo - [ ] 联系并确定2-3个合作达人
echo - [ ] 提供Brief和素材
echo - [ ] 跟进内容发布
echo.
echo #### Day 11-12: 投放优化
echo - [ ] 选择数据表现最好的2篇笔记
echo - [ ] 投放薯条（每篇500元）
echo - [ ] 监控数据并调整
echo.
echo #### Day 13-14: 私域转化
echo - [ ] 私信回复潜在客户
echo - [ ] 邀请试听/体验课
echo - [ ] 完成签约转化
echo.
echo ---
echo.
echo ## 达人合作清单
echo.
echo ### 筛选标准
echo - 粉丝数：1万-10万（性价比最高）
echo - 领域：教育/亲子/本地生活
echo - 地区：南京（优先玄武区周边）
echo - 互动率：^>5%%
echo - 内容风格：与品牌调性匹配
echo.
echo ### 合作方式
echo 1. **体验分享型**：达人带学员来体验，真实分享
echo 2. **干货推荐型**：达人以教育内容切入，自然推荐
echo 3. **探店型**：达人实地探访，展示环境
echo.
echo ### 合作预算分配
echo - 达人A（3万粉）：1,500元
echo - 达人B（2万粉）：1,000元
echo - 达人C（5千粉）：500元
echo - 预留机动：1,000元
echo.
echo ---
echo.
echo ## 内容发布计划
echo.
echo ^| 日期 ^| 视角 ^| 主题 ^| 发布时间 ^|
echo ^|------^|------^|------^|---------^|
echo ^| Day 3 ^| A-理性 ^| 课程介绍+数据展示 ^| 19:00 ^|
echo ^| Day 4 ^| B-情感 ^| 学员成长故事 ^| 12:00 ^|
echo ^| Day 5 ^| C-柔弱 ^| 学习干货分享 ^| 20:00 ^|
echo ^| Day 6 ^| D-洞察 ^| 行业趋势分析 ^| 18:00 ^|
echo ^| Day 7 ^| A-理性 ^| 师资介绍 ^| 19:00 ^|
echo ^| Day 8 ^| B-情感 ^| 家长反馈合集 ^| 12:00 ^|
echo ^| Day 9 ^| C-柔弱 ^| 常见问题解答 ^| 20:00 ^|
echo ^| ... ^| ... ^| ... ^| ... ^|
echo.
echo ---
echo.
echo ## 私域转化流程
echo.
echo ```
echo 用户看到笔记 → 评论/私信咨询 → 回复引流话术 → 添加微信 
echo → 发送试听邀请 → 预约体验课 → 课程咨询 → 签约报名
echo ```
echo.
echo ### 引流话术模板
echo **场景1：评论区咨询**
echo ^> "谢谢关注！具体课程安排和价格可以私信了解哦～"
echo.
echo **场景2：私信咨询**
echo ^> "你好！我是XX老师。我们目前在玄武区有XX课程，
echo ^> 小班制教学，主打XX特色。
echo ^> 方便的话可以加微信详细聊：XXXXX
echo ^> 这周有免费试听名额，要不要来体验一下？"
echo.
echo **场景3：加微信后**
echo ^> "欢迎！这是我们的课程介绍和活动详情。
echo ^> 你比较关注哪个方面？我可以针对性介绍。
echo ^> 另外这周六下午有个试听课，要不要过来感受一下？"
echo.
echo ---
echo.
echo ## 数据监控指标
echo.
echo ### 每日必看
echo - [ ] 笔记浏览量
echo - [ ] 互动率（点赞+收藏+评论/浏览量）
echo - [ ] 私信咨询数
echo - [ ] 微信添加数
echo.
echo ### 每周复盘
echo - [ ] 哪个视角内容表现最好？
echo - [ ] 哪个时间段发布效果最好？
echo - [ ] 转化漏斗各环节数据
echo - [ ] 预算消耗和线索成本
echo.
echo ### 关键指标目标
echo - 笔记平均浏览量：^>1000
echo - 互动率：^>5%%
echo - 私信咨询率：^>2%%
echo - 微信添加率：^>50%%
echo - 试听预约率：^>30%%
echo - 最终转化率：^>20%%
) > execution_plan.md

echo [SUCCESS] 执行计划已生成：execution_plan.md
echo.
pause
goto menu

:step5
echo.
echo ============================================================================
echo 步骤5: 元迭代 - 复盘与优化
echo ============================================================================
echo.
echo 正在生成复盘模板...

(
echo # 招生复盘模板
echo.
echo ## 执行摘要
echo.
echo - 执行周期：_______
echo - 总预算消耗：_______
echo - 获得线索数：_______
echo - 成功转化数：_______
echo - 单个线索成本：_______
echo - 单个成交成本：_______
echo.
echo ---
echo.
echo ## 内容表现复盘
echo.
echo ### 各视角表现对比
echo.
echo ^| 视角 ^| 笔记数 ^| 总浏览 ^| 平均互动率 ^| 引流效果 ^|
echo ^|------^|--------^|--------^|-----------^|---------^|
echo ^| A-理性 ^| ___ ^| ___ ^| ___%% ^| ___人 ^|
echo ^| B-情感 ^| ___ ^| ___ ^| ___%% ^| ___人 ^|
echo ^| C-柔弱 ^| ___ ^| ___ ^| ___%% ^| ___人 ^|
echo ^| D-洞察 ^| ___ ^| ___ ^| ___%% ^| ___人 ^|
echo.
echo ### 最佳表现笔记
echo 1. 标题：_______
echo    - 浏览量：_______
echo    - 互动率：_______
echo    - 引流数：_______
echo    - 成功因素：_______
echo.
echo 2. ...
echo.
echo ### 失败笔记分析
echo 1. 标题：_______
echo    - 问题：_______
echo    - 改进建议：_______
echo.
echo ---
echo.
echo ## 投放效果复盘
echo.
echo ### 薯条投放
echo - 投放笔记数：_______
echo - 总消耗：_______
echo - 获得曝光：_______
echo - CPM：_______
echo - 投入产出比：_______
echo.
echo ### 达人合作
echo ^| 达人 ^| 粉丝数 ^| 费用 ^| 笔记数据 ^| 引流效果 ^| ROI ^|
echo ^|------^|--------^|------^|---------^|---------^|-----^|
echo ^| 达人A ^| ___ ^| ___ ^| ___ ^| ___ ^| ___ ^|
echo ^| 达人B ^| ___ ^| ___ ^| ___ ^| ___ ^| ___ ^|
echo.
echo ---
echo.
echo ## 转化漏斗分析
echo.
echo ```
echo 笔记浏览 _____人
echo   ↓ 私信咨询 _____人 (转化率___%%)
echo   ↓ 加微信 _____人 (转化率___%%)
echo   ↓ 预约试听 _____人 (转化率___%%)
echo   ↓ 实际到课 _____人 (转化率___%%)
echo   ↓ 签约报名 _____人 (转化率___%%)
echo ```
echo.
echo ### 流失分析
echo - 哪个环节流失最严重？_______
echo - 原因：_______
echo - 改进措施：_______
echo.
echo ---
echo.
echo ## 经验沉淀
echo.
echo ### 成功模式（下次复用）
echo 1. _______
echo 2. _______
echo 3. _______
echo.
echo ### 失败教训（下次避免）
echo 1. _______
echo 2. _______
echo 3. _______
echo.
echo ### 方法论参数更新
echo ```
echo # 根据本次执行调整参数
echo $perspective_weights = {
echo   "A-理性": ___,  # 根据表现调整
echo   "B-情感": ___,
echo   "C-柔弱": ___,
echo   "D-洞察": ___
echo }
echo.
echo $best_posting_time = "___"  # 最佳发布时间
echo $optimal_budget_split = "___"  # 最佳预算分配
echo ```
echo.
echo ---
echo.
echo ## 下一步行动计划
echo.
echo 1. _______
echo 2. _______
echo 3. _______
) > review_template.md

echo [SUCCESS] 复盘模板已生成：review_template.md
echo.
pause
goto menu

:daily
echo.
echo 正在生成每日检查清单...

(
echo # 每日执行检查清单
echo.
echo ## 上午任务（10:00-12:00）
echo - [ ] 查看昨日笔记数据
echo - [ ] 回复所有评论和私信
echo - [ ] 准备今日发布内容（如需要）
echo - [ ] 查看竞品动态
echo.
echo ## 下午任务（14:00-17:00）
echo - [ ] 私域跟进（微信沟通潜在客户）
echo - [ ] 内容创作/素材收集
echo - [ ] 达人合作对接（如需要）
echo.
echo ## 晚上任务（19:00-21:00）
echo - [ ] 发布今日笔记（按计划时间）
echo - [ ] 监控发布数据
echo - [ ] 记录当日关键数据
echo.
echo ## 数据记录表
echo.
echo ^| 日期 ^| 笔记数 ^| 总浏览 ^| 新增粉丝 ^| 私信数 ^| 加微数 ^| 预约数 ^| 备注 ^|
echo ^|------^|--------^|--------^|---------^|--------^|--------^|--------^|------^|
echo ^| D1 ^| ^| ^| ^| ^| ^| ^| ^|
echo ^| D2 ^| ^| ^| ^| ^| ^| ^| ^|
echo ^| ... ^| ^| ^| ^| ^| ^| ^| ^|
) > daily_checklist.md

echo [SUCCESS] 每日检查清单已生成：daily_checklist.md
echo.
pause
goto menu

:crisis
echo.
echo 正在生成危机应对预案...

(
echo # 危机应对预案
echo.
echo ## 常见问题及回复
echo.
echo ### 负面评论处理
echo **情况1：质疑教学质量**
echo - 不删除、不硬刚
echo - 回复："感谢反馈，我们会持续改进。方便私信聊聊具体情况吗？"
echo - 私信了解详情，妥善处理
echo.
echo **情况2：价格质疑**
echo - 回复："确实比大班课贵一些，主要因为小班教学成本更高。如果预算有限，我们也有其他方案可以推荐～"
echo.
echo **情况3：恶意攻击**
echo - 保留证据
echo - 理性回复澄清事实
echo - 严重情况可举报处理
echo.
echo ---
echo.
echo ## 突发事件应对
echo.
echo ### 达人合作出问题
echo - 达人内容不符合预期
echo - 数据表现很差
echo - 应对：保留沟通记录，按合同执行，及时止损
echo.
echo ### 平台规则变化
echo - 笔记被限流
echo - 账号被警告
echo - 应对：暂停推广，自查内容，申诉恢复
echo.
echo ### 竞品恶意竞争
echo - 被恶意举报
echo - 负面内容攻击
echo - 应对：保留证据，平台申诉，法律途径（必要时）
) > crisis_response.md

echo [SUCCESS] 危机应对预案已生成：crisis_response.md
echo.
pause
goto menu

:all
echo.
echo ============================================================================
echo 正在生成全部文档...
echo ============================================================================
echo.
call :step0 >nul 2>&1
call :step1 >nul 2>&1
call :step2 >nul 2>&1
call :step3 >nul 2>&1
call :step4 >nul 2>&1
call :step5 >nul 2>&1
call :daily >nul 2>&1
call :crisis >nul 2>&1
echo.
echo ============================================================================
echo [SUCCESS] 所有文档已生成完毕！
echo ============================================================================
echo.
echo 生成的文件列表：
dir /b *.md 2>nul
echo.
pause
goto menu

:end
echo.
echo 退出脚本...
timeout /t 2 >nul
exit /b
