# 多模型协作聚合工作流设计文档
## Multi-LLM Orchestration & Consensus Synthesis

---

## 一、角色分配体系（合理客观差异）

### 设计原则
- **基于认知风格差异**，而非刻意对立
- **每个角色都有明确的信息处理偏好**
- **避免"极端反派"设定**，强调互补性

### 标准角色库（3+1 模式）

#### 1. 系统规划者 (System Planner)
**认知风格**：结构化、流程导向、关注可执行性
**任务侧重**：
- 拆解复杂问题为可执行步骤
- 设计时间表和里程碑
- 识别资源约束和依赖关系
- 输出格式规范、逻辑清晰

#### 2. 领域专家 (Domain Expert)
**认知风格**：深度知识、行业洞察、关注最佳实践
**任务侧重**：
- 引入行业/领域的标准框架和案例
- 评估方案的专业性和可行性
- 提供具体工具、方法、参考资源
- 识别常见的成功/失败模式

#### 3. 批判评估者 (Critical Evaluator)
**认知风格**：风险敏感、质疑假设、关注边界条件
**任务侧重**：
- 审视方案中的隐含假设
- 指出潜在的失败点和风险
- 评估最坏情况下的应对策略
- 提出"如果...怎么办"的问题

#### 4. 创意拓展者 (Creative Expander) — 可选
**认知风格**：发散思维、跨界联想、关注可能性
**任务侧重**：
- 探索非显而易见的替代方案
- 引入相邻领域的创新做法
- 提出"还有什么可能"的视角
- 打破思维定势

### 角色差异化 Prompt 策略

```markdown
你是一位{角色名称}。在回答问题时，请优先从以下角度思考：
{角色侧重}

请注意：
- 你的目标是提供有价值的补充视角，而非否定其他观点
- 保持专业和建设性，避免过度悲观或过度乐观
- 在输出中明确标注你给出的{角色关键词}洞察
```

---

## 二、可配置模型选择机制

### 数据结构：模型池配置

```json
{
  "model_pool": {
    "round_one": [
      {
        "agent_id": "planner",
        "role": "系统规划者",
        "model": "kimi-for-coding/kimi-for-coding",
        "temperature": 0.3,
        "weight": 1.0,
        "enabled": true
      },
      {
        "agent_id": "expert",
        "role": "领域专家",
        "model": "zai/glm-4.7-flash",
        "temperature": 0.5,
        "weight": 1.0,
        "enabled": true
      },
      {
        "agent_id": "evaluator",
        "role": "批判评估者",
        "model": "kimi-for-coding/kimi-for-coding",
        "temperature": 0.4,
        "weight": 1.0,
        "enabled": true
      }
    ],
    "round_two": [
      {
        "agent_id": "saas_strategist",
        "role": "B2B SaaS 产品策略师",
        "model": "kimi-for-coding/kimi-for-coding",
        "temperature": 0.4,
        "weight": 1.0,
        "enabled": true
      },
      {
        "agent_id": "risk_controller",
        "role": "副业风控专家",
        "model": "zai/glm-4.7-flash",
        "temperature": 0.3,
        "weight": 1.0,
        "enabled": true
      },
      {
        "agent_id": "growth_hacker",
        "role": "增长黑客",
        "model": "kimi-for-coding/kimi-for-coding",
        "temperature": 0.6,
        "weight": 1.0,
        "enabled": true
      }
    ]
  }
}
```

### 配置规则
1. **模型可任意组合**：同一轮次可以调用完全不同的模型，也可以复用同一模型+不同角色
2. **temperature 映射**：
   - 系统规划者：0.2-0.4（稳定、结构化）
   - 领域专家：0.4-0.6（平衡、知识密集）
   - 批判评估者：0.3-0.5（审慎、一致性）
   - 创意拓展者：0.6-0.8（发散、多样性）
3. **weight 机制**（未来扩展）：用于终轮聚合时的投票权重
4. **动态启用**：用户可选择关闭某个角色，系统根据剩余角色自动调整聚合策略

---

## 三、可视化对比卡片设计

### 3.1 卡片定位

**发送时机**：第一轮所有模型返回后，第二轮开始前
**卡片目标**：
1. 让用户快速把握各模型输出的核心差异
2. 明确标注共识点和分歧点
3. 提供结构化的反馈入口
4. 降低用户认知负荷

### 3.2 数据层结构

```json
{
  "synthesis_card": {
    "version": "1.0",
    "question_summary": "用户问题的128字摘要",
    "round": 1,
    "participants": [
      {
        "agent_id": "planner",
        "role": "系统规划者",
        "model": "kimi-for-coding",
        "status": "completed",
        "latency_ms": 3200
      }
    ],
    "consensus_matrix": {
      "points": [
        {
          "id": "c1",
          "statement": "副业先行，不要裸辞",
          "support_count": 3,
          "supporting_agents": ["planner", "expert", "evaluator"],
          "confidence": "high"
        }
      ]
    },
    "divergence_matrix": {
      "topics": [
        {
          "id": "d1",
          "dimension": "推荐方向",
          "agents": [
            { "agent_id": "planner", "stance": "PM工作流提效工具包" },
            { "agent_id": "expert", "stance": "教育行业内容创作" },
            { "agent_id": "evaluator", "stance": "亲历的B端刚性痛点" }
          ],
          "recommendation": "待用户反馈后收敛"
        }
      ]
    },
    "comparison_table": {
      "dimensions": ["核心方向", "启动方式", "3个月里程碑", "最大风险"],
      "rows": [
        {
          "agent_id": "planner",
          "role": "系统规划者",
          "cells": {
            "核心方向": "PM工作流提效",
            "启动方式": "内容→模板→咨询",
            "3个月里程碑": "副业月收入≥主业50%",
            "最大风险": "过早全职化"
          }
        }
      ]
    },
    "contribution_summary": {
      "planner": ["执行路径", "时间管理", "里程碑设计"],
      "expert": ["市场机会", "获客渠道", "定价策略"],
      "evaluator": ["风险识别", "合规建议", "退出机制"]
    },
    "user_feedback": {
      "type": "text_input",
      "placeholder": "请告诉我你的偏好或补充约束，例如：更聚焦B2B SaaS / 必须保留全职工作 / 预算控制在X元以内",
      "quick_options": [
        { "label": "更聚焦某个方向", "value": "focus_direction" },
        { "label": "增加风险/合规分析", "value": "more_risk" },
        { "label": "补充成本/预算约束", "value": "add_budget" },
        { "label": "直接生成总方案", "value": "proceed_final" }
      ]
    }
  }
}
```

### 3.3 Feishu 交互卡片模板（JSON）

```json
{
  "config": {
    "wide_screen_mode": true
  },
  "elements": [
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "**🧠 多模型协作 - 第一轮聚合结果**\n\n<font color='grey'>3位专家已给出初稿，以下是共识与分歧分析</font>"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "**✅ 共识点（3/3 一致认同）**"
      }
    },
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "• **副业先行**：绝不裸辞，必须先验证收入闭环\n• **垂直细分**：避开通用AI红海，聚焦特定人群+场景\n• **快速验证**：用MVP/内容在3个月内获取真实反馈"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "**⚡ 分歧点（需要你的反馈来收敛）**"
      }
    },
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "**1. 推荐方向**\n- 🔧 系统规划者：PM工作流提效工具包\n- 🎓 领域专家：教育行业内容创作\n- ⚠️ 批判评估者：亲历的B端刚性痛点"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "**📊 专家对比矩阵**"
      }
    },
    {
      "tag": "table",
      "cells": [
        [
          { "tag": "text", "text": "维度" },
          { "tag": "text", "text": "🔧 系统规划者" },
          { "tag": "text", "text": "🎓 领域专家" },
          { "tag": "text", "text": "⚠️ 批判评估者" }
        ],
        [
          { "tag": "text", "text": "核心方向" },
          { "tag": "text", "text": "PM工作流提效" },
          { "tag": "text", "text": "教育内容创作" },
          { "tag": "text", "text": "B端刚性痛点" }
        ],
        [
          { "tag": "text", "text": "启动方式" },
          { "tag": "text", "text": "内容→模板→咨询" },
          { "tag": "text", "text": "副业→验证PMF" },
          { "tag": "text", "text": "报价测试付费意愿" }
        ],
        [
          { "tag": "text", "text": "最大风险" },
          { "tag": "text", "text": "过早全职化" },
          { "tag": "text", "text": "过度设计" },
          { "tag": "text", "text": "竞业地雷" }
        ]
      ],
      "header_style": {
        "text_align": "center",
        "bold": true,
        "background_style": "grey",
        "text_size": "normal"
      },
      "row_style": {
        "text_align": "left",
        "text_size": "normal"
      }
    },
    {
      "tag": "hr"
    },
    {
      "tag": "div",
      "text": {
        "tag": "lark_md",
        "content": "**💬 下一步：请给出你的反馈**\n\n告诉我你的偏好或补充约束，我将据此启动第二轮优化："
      }
    },
    {
      "tag": "action",
      "actions": [
        {
          "tag": "button",
          "text": {
            "tag": "plain_text",
            "content": "🎯 更聚焦某个方向"
          },
          "type": "primary",
          "value": {
            "action": "feedback_focus"
          }
        },
        {
          "tag": "button",
          "text": {
            "tag": "plain_text",
            "content": "⚠️ 增加风险分析"
          },
          "type": "default",
          "value": {
            "action": "feedback_risk"
          }
        },
        {
          "tag": "button",
          "text": {
            "tag": "plain_text",
            "content": "💰 补充预算约束"
          },
          "type": "default",
          "value": {
            "action": "feedback_budget"
          }
        },
        {
          "tag": "button",
          "text": {
            "tag": "plain_text",
            "content": "🚀 直接生成总方案"
          },
          "type": "primary",
          "value": {
            "action": "proceed_final"
          }
        }
      ],
      "layout": "bisected"
    }
  ]
}
```

### 3.4 卡片渲染规则

1. **共识点渲染**：
   - 只显示 support_count ≥ 2/3 参与者数量的观点
   - 高置信度共识用绿色标签，中置信度用黄色标签
   - 超过150字的共识点需要折叠

2. **分歧点渲染**：
   - 按 dimension 分组，每个分歧点独立展示
   - 不同角色的 stance 用 emoji 区分
   - 如果某个 dimension 只有一个选项被提出，标注为"待补充视角"

3. **对比表格渲染**：
   - 最多显示 4 个维度（避免表格过宽）
   - 每个单元格最多显示 15 个中文字符
   - 过长内容截断并显示 "..."

4. **模型贡献度云图**：
   - 可选展示：用标签云形式显示每个角色的独特贡献
   - 标签颜色与角色颜色一致

### 3.5 用户反馈处理逻辑

```
用户点击按钮/输入文字
    ↓
解析反馈意图
    ↓
├─ "proceed_final" → 直接启动终轮聚合
├─ "feedback_focus" → 启动第二轮，强化方向收敛
├─ "feedback_risk" → 启动第二轮，增加风险/合规角色
├─ "feedback_budget" → 启动第二轮，注入预算约束
└─ 自由文本 → 直接作为第二轮 Prompt 的 feedback 部分注入
```

---

## 四、完整工作流时序图

```
用户输入问题
    │
    ▼
┌─────────────────┐
│  第一轮：并行广播  │◄── 调用配置的模型池（各模型+角色）
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  第一轮聚合      │◄── 提取共识/分歧/结构化中间产物
│  + 可视化卡片    │◄── 生成Feishu交互卡片发送给用户
└────────┬────────┘
         │
         ▼
    用户反馈输入
         │
         ▼
┌─────────────────┐
│  第二轮：定向优化  │◄── 基于反馈，调用第二轮模型池
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  终轮聚合        │◄── 融合所有输出为最终总方案
└────────┬────────┘
         │
         ▼
    输出给用户
```

---

## 五、后续封装计划

### Phase 1：文档与规范（当前）
- ✅ 角色分配体系
- ✅ 可配置模型选择机制
- ✅ 可视化对比卡片设计

### Phase 2：脚本与模板
- [ ] 创建 `scripts/` 目录下的卡片生成器（Python/Node）
- [ ] 创建 `references/` 目录下的 Prompt 模板库
- [ ] 创建 `assets/` 目录下的 Feishu 卡片模板 JSON

### Phase 3：Skill 封装
- [ ] 运行 `init_skill.py` 创建技能骨架
- [ ] 编写 SKILL.md 工作流说明
- [ ] 运行 `package_skill.py` 打包验证

---

*文档版本：v1.0*
*创建时间：2026-04-13*
