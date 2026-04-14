#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多模型协作聚合 - 可视化卡片生成器
将多个 LLM 的输出转换为 Feishu 交互卡片 JSON
"""

import json
import argparse
import re
from pathlib import Path
from typing import List, Dict, Any

# 角色 emoji 映射
ROLE_EMOJI = {
    "系统规划者": "🔧",
    "领域专家": "🎓",
    "批判评估者": "⚠️",
    "创意拓展者": "💡",
    "B2B SaaS 产品策略师": "🏢",
    "副业风控专家": "🛡️",
    "增长黑客": "🚀",
}


def truncate_text(text: str, max_chars: int = 15) -> str:
    """截断文本，超出部分显示 ..."""
    if not text:
        return "-"
    text = text.strip().replace("\n", " ")
    if len(text) <= max_chars:
        return text
    return text[:max_chars - 1] + "…"


def extract_key_sections(content: str) -> Dict[str, str]:
    """从模型输出中提取关键部分用于对比表格"""
    result = {
        "核心方向": "-",
        "启动方式": "-",
        "3个月里程碑": "-",
        "最大风险": "-",
    }
    
    # 核心方向 / 推荐方向
    m = re.search(r'(?:核心方向|推荐方向|具体方向|产品定位)[:：]\s*(.+?)(?:\n|$)', content)
    if m:
        result["核心方向"] = m.group(1).strip()
    
    # 启动方式
    m = re.search(r'(?:启动方式|核心策略|产品形态)[:：]\s*(.+?)(?:\n|$)', content)
    if m:
        result["启动方式"] = m.group(1).strip()
    
    # 3个月里程碑 / 执行计划
    m = re.search(r'(?:3个月里程碑|前3个月执行计划|3个月具体里程碑)[:：]?\s*(.+?)(?:\n|$)', content)
    if m:
        result["3个月里程碑"] = m.group(1).strip()
    
    # 最大风险
    m = re.search(r'(?:最大风险|最大陷阱|潜在风险|风险提示)[:：]\s*(.+?)(?:\n|$)', content)
    if m:
        result["最大风险"] = m.group(1).strip()
    
    return result


def build_consensus_content(consensus_points: List[str]) -> str:
    """构建共识点 Markdown 文本"""
    lines = []
    for point in consensus_points:
        lines.append(f"• {point}")
    return "\n".join(lines) if lines else "• 暂无高置信度共识"


def build_divergence_content(divergences: List[Dict[str, Any]]) -> str:
    """构建分歧点 Markdown 文本"""
    lines = []
    for idx, div in enumerate(divergences, 1):
        lines.append(f"**{idx}. {div['dimension']}**")
        for agent in div.get("agents", []):
            emoji = ROLE_EMOJI.get(agent["role"], "🤖")
            lines.append(f"- {emoji} {agent['role']}：{agent['stance']}")
        lines.append("")
    return "\n".join(lines) if lines else "• 暂无显著分歧"


def build_comparison_table_cells(participants: List[Dict], responses: List[Dict], dimensions: List[str]) -> List[List[Dict]]:
    """构建 Feishu 表格的 cells 数据"""
    # Header row
    header = [{"tag": "text", "text": "维度"}]
    for p in participants:
        emoji = ROLE_EMOJI.get(p["role"], "🤖")
        header.append({"tag": "text", "text": f"{emoji} {truncate_text(p['role'], 8)}"})
    
    cells = [header]
    
    # Data rows
    for dim in dimensions:
        row = [{"tag": "text", "text": dim}]
        for resp in responses:
            sections = resp.get("extracted_sections", {})
            val = sections.get(dim, "-")
            row.append({"tag": "text", "text": truncate_text(val, 15)})
        cells.append(row)
    
    return cells


def generate_card(
    round_num: int,
    question_summary: str,
    participants: List[Dict[str, Any]],
    responses: List[Dict[str, Any]],
    consensus_points: List[str],
    divergences: List[Dict[str, Any]],
    dimensions: List[str] = None,
) -> Dict[str, Any]:
    """生成完整的 Feishu 卡片 JSON"""
    
    if dimensions is None:
        dimensions = ["核心方向", "启动方式", "3个月里程碑", "最大风险"]
    
    # 提取每个响应的关键部分
    for resp in responses:
        resp["extracted_sections"] = extract_key_sections(resp.get("content", ""))
    
    consensus_content = build_consensus_content(consensus_points)
    divergence_content = build_divergence_content(divergences)
    table_cells = build_comparison_table_cells(participants, responses, dimensions)
    
    card = {
        "config": {"wide_screen_mode": True},
        "elements": [
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": f"**🧠 多模型协作 - 第{round_num}轮聚合结果**\n\n<font color='grey'>{len(participants)}位专家已给出初稿，以下是共识与分歧分析</font>"
                }
            },
            {"tag": "hr"},
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": f"**✅ 共识点（{len(consensus_points)}/{len(participants)} 一致认同）**"
                }
            },
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": consensus_content
                }
            },
            {"tag": "hr"},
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
                    "content": divergence_content
                }
            },
            {"tag": "hr"},
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": "**📊 专家对比矩阵**"
                }
            },
            {
                "tag": "table",
                "cells": table_cells,
                "header_style": {
                    "text_align": "center",
                    "bold": True,
                    "background_style": "grey",
                    "text_size": "normal"
                },
                "row_style": {
                    "text_align": "left",
                    "text_size": "normal"
                }
            },
            {"tag": "hr"},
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
                        "text": {"tag": "plain_text", "content": "🎯 更聚焦某个方向"},
                        "type": "primary",
                        "value": {"action": "feedback_focus"}
                    },
                    {
                        "tag": "button",
                        "text": {"tag": "plain_text", "content": "⚠️ 增加风险分析"},
                        "type": "default",
                        "value": {"action": "feedback_risk"}
                    },
                    {
                        "tag": "button",
                        "text": {"tag": "plain_text", "content": "💰 补充预算约束"},
                        "type": "default",
                        "value": {"action": "feedback_budget"}
                    },
                    {
                        "tag": "button",
                        "text": {"tag": "plain_text", "content": "🚀 直接生成总方案"},
                        "type": "primary",
                        "value": {"action": "proceed_final"}
                    }
                ],
                "layout": "bisected"
            }
        ]
    }
    
    return card


def main():
    parser = argparse.ArgumentParser(description="生成多模型协作聚合的 Feishu 卡片")
    parser.add_argument("--input", "-i", required=True, help="输入 JSON 文件路径")
    parser.add_argument("--output", "-o", required=True, help="输出卡片 JSON 文件路径")
    args = parser.parse_args()
    
    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    card = generate_card(
        round_num=data.get("round", 1),
        question_summary=data.get("question_summary", ""),
        participants=data.get("participants", []),
        responses=data.get("responses", []),
        consensus_points=data.get("consensus_points", []),
        divergences=data.get("divergences", []),
        dimensions=data.get("dimensions", None),
    )
    
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(card, f, ensure_ascii=False, indent=2)
    
    try:
        print(f"卡片已生成: {output_path}")
    except UnicodeEncodeError:
        print(f"Card generated: {output_path}")


if __name__ == "__main__":
    main()
