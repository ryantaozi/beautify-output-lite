#!/usr/bin/env python3
"""
beautify-output-lite - 极简AI输出美化工具
专为日常聊天回复优化，500行以内，极速启动
"""

import re
import json
from typing import Dict, List, Optional, Tuple, Union
from dataclasses import dataclass
from enum import Enum


class Theme(Enum):
    """极简主题系统"""
    DAILY = "daily"      # 日常聊天（紫色系）
    TECH = "tech"        # 技术讨论（蓝色系）
    FINANCE = "finance"  # 金融相关（金色系）
    DEFAULT = "daily"


class Platform(Enum):
    """支持的平台"""
    TERMINAL = "terminal"   # 终端/命令行
    FEISHU = "feishu"       # 飞书
    DEFAULT = "terminal"


@dataclass
class BeautifyConfig:
    """极简配置"""
    theme: Theme = Theme.DEFAULT
    detail_level: str = "balanced"  # minimal/balanced/detailed
    enable_emoji: bool = True
    enable_tables: bool = True
    enable_lists: bool = True
    platform: Platform = Platform.DEFAULT


class BeautifyOutputLite:
    """极简美化引擎"""
    
    # 主题颜色映射
    THEME_COLORS = {
        Theme.DAILY: {
            "primary": "#8E44AD",  # 紫色
            "secondary": "#9B59B6",
            "accent": "#AF7AC5",
            "emoji": "💬📝🗣️"
        },
        Theme.TECH: {
            "primary": "#3498DB",  # 蓝色
            "secondary": "#5DADE2",
            "accent": "#85C1E9",
            "emoji": "💻🔧⚙️"
        },
        Theme.FINANCE: {
            "primary": "#F39C12",  # 金色
            "secondary": "#F7DC6F",
            "accent": "#F8C471",
            "emoji": "💰📈💹"
        }
    }
    
    # 内容类型关键词
    CONTENT_KEYWORDS = {
        Theme.TECH: [
            "python", "代码", "编程", "技术", "系统", "服务器", "部署",
            "docker", "git", "api", "数据库", "bug", "修复", "测试"
        ],
        Theme.FINANCE: [
            "股票", "期货", "投资", "资金", "价格", "涨跌", "分析",
            "策略", "交易", "盈利", "亏损", "行情", "市场", "经济"
        ],
        Theme.DAILY: [
            "你好", "谢谢", "帮忙", "问题", "建议", "聊天", "日常",
            "生活", "工作", "任务", "提醒", "计划", "安排"
        ]
    }
    
    def __init__(self, config: Optional[BeautifyConfig] = None):
        self.config = config or BeautifyConfig()
        self._detect_platform()
    
    def _detect_platform(self) -> None:
        """极简平台检测"""
        # 这里可以扩展更多平台检测逻辑
        # 目前简单返回配置的平台
        pass
    
    def detect_theme(self, text: str) -> Theme:
        """极简主题检测"""
        text_lower = text.lower()
        
        # 统计关键词出现次数
        theme_scores = {theme: 0 for theme in Theme}
        
        for theme, keywords in self.CONTENT_KEYWORDS.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    theme_scores[theme] += 1
        
        # 找到最高分的主题
        max_score = 0
        detected_theme = Theme.DEFAULT
        
        for theme, score in theme_scores.items():
            if score > max_score:
                max_score = score
                detected_theme = theme
        
        return detected_theme
    
    def beautify_text(self, text: str, theme: Optional[Theme] = None) -> str:
        """美化文本（核心功能）"""
        if not text.strip():
            return text
        
        # 确定主题
        final_theme = theme or self.detect_theme(text)
        colors = self.THEME_COLORS[final_theme]
        
        # 应用美化
        result_parts = []
        
        # 1. 添加主题emoji前缀
        if self.config.enable_emoji:
            emoji = colors["emoji"].split()[0]  # 取第一个emoji
            result_parts.append(f"{emoji} ")
        
        # 2. 处理段落
        paragraphs = text.split('\n\n')
        for para in paragraphs:
            if para.strip():
                beautified_para = self._beautify_paragraph(para, final_theme)
                result_parts.append(beautified_para)
        
        # 3. 处理列表和表格
        full_text = '\n\n'.join(result_parts)
        full_text = self._beautify_lists(full_text)
        full_text = self._beautify_tables(full_text)
        
        return full_text
    
    def _beautify_paragraph(self, paragraph: str, theme: Theme) -> str:
        """美化单个段落"""
        # 简单美化：首行缩进、添加适当间距
        lines = paragraph.split('\n')
        beautified_lines = []
        
        for i, line in enumerate(lines):
            if line.strip():
                # 根据详细程度调整
                if self.config.detail_level == "minimal" and i > 2:
                    break
                
                # 添加适当的缩进和格式
                if line.strip().startswith(('#', '-', '*', '>', '```')):
                    beautified_lines.append(line)
                else:
                    # 普通文本行
                    beautified_lines.append(line)
        
        return '\n'.join(beautified_lines)
    
    def _beautify_lists(self, text: str) -> str:
        """美化列表（极简版）"""
        if not self.config.enable_lists:
            return text
        
        lines = text.split('\n')
        result_lines = []
        
        for line in lines:
            stripped = line.strip()
            
            # 无序列表美化
            if stripped.startswith('- '):
                if self.config.platform == Platform.TERMINAL:
                    result_lines.append(f"• {stripped[2:]}")
                else:
                    result_lines.append(line)
            # 有序列表美化
            elif re.match(r'^\d+\.\s+', stripped):
                if self.config.platform == Platform.TERMINAL:
                    result_lines.append(line)
                else:
                    result_lines.append(line)
            else:
                result_lines.append(line)
        
        return '\n'.join(result_lines)
    
    def _beautify_tables(self, text: str) -> str:
        """美化表格（极简版）"""
        if not self.config.enable_tables:
            return text
        
        # 简单表格检测（包含 | 的行）
        lines = text.split('\n')
        table_lines = []
        in_table = False
        result_lines = []
        
        for line in lines:
            if '|' in line and any(cell.strip() for cell in line.split('|')[1:-1]):
                table_lines.append(line)
                in_table = True
            else:
                if in_table and table_lines:
                    # 处理收集到的表格行
                    beautified_table = self._format_simple_table(table_lines)
                    result_lines.append(beautified_table)
                    table_lines = []
                    in_table = False
                result_lines.append(line)
        
        # 处理最后可能存在的表格
        if in_table and table_lines:
            beautified_table = self._format_simple_table(table_lines)
            result_lines.append(beautified_table)
        
        return '\n'.join(result_lines)
    
    def _format_simple_table(self, table_lines: List[str]) -> str:
        """格式化简单表格"""
        if len(table_lines) < 2:
            return '\n'.join(table_lines)
        
        # 解析表格
        rows = []
        for line in table_lines:
            cells = [cell.strip() for cell in line.split('|') if cell.strip() != '']
            if cells:
                rows.append(cells)
        
        if len(rows) < 2:
            return '\n'.join(table_lines)
        
        # 计算列宽
        col_widths = [0] * len(rows[0])
        for row in rows:
            for i, cell in enumerate(row):
                if i < len(col_widths):
                    col_widths[i] = max(col_widths[i], len(cell))
        
        # 生成美化后的表格
        result = []
        
        # 表头分隔线
        if '---' in table_lines[1] or '===' in table_lines[1]:
            header_row = rows[0]
            separator = rows[1]
            data_rows = rows[2:]
            
            # 格式化表头
            header_formatted = '| ' + ' | '.join(
                cell.ljust(col_widths[i]) for i, cell in enumerate(header_row)
            ) + ' |'
            result.append(header_formatted)
            
            # 分隔线
            separator_line = '|' + '|'.join(
                '-' * (col_widths[i] + 2) for i in range(len(col_widths))
            ) + '|'
            result.append(separator_line)
            
            # 数据行
            for row in data_rows:
                row_formatted = '| ' + ' | '.join(
                    cell.ljust(col_widths[i]) for i, cell in enumerate(row)
                ) + ' |'
                result.append(row_formatted)
        else:
            # 没有明确表头的简单表格
            for row in rows:
                row_formatted = '| ' + ' | '.join(
                    cell.ljust(col_widths[i]) for i, cell in enumerate(row)
                ) + ' |'
                result.append(row_formatted)
        
        return '\n'.join(result)
    
    def create_feishu_card_lite(self, text: str, title: str = "") -> Dict:
        """创建极简飞书卡片"""
        theme = self.detect_theme(text)
        colors = self.THEME_COLORS[theme]
        
        # 基础卡片结构
        card = {
            "config": {
                "wide_screen_mode": True
            },
            "header": {
                "title": {
                    "tag": "plain_text",
                    "content": title or "AI助手回复"
                },
                "template": colors["primary"]
            },
            "elements": []
        }
        
        # 添加内容
        content_text = self.beautify_text(text, theme)
        
        # 简单分割内容，避免过长
        paragraphs = content_text.split('\n\n')
        for para in paragraphs[:5]:  # 限制最多5个段落
            if para.strip():
                card["elements"].append({
                    "tag": "markdown",
                    "content": para
                })
        
        # 添加简单的交互按钮
        card["elements"].append({
            "tag": "action",
            "actions": [
                {
                    "tag": "button",
                    "text": {
                        "tag": "plain_text",
                        "content": "👍 有用"
                    },
                    "type": "primary",
                    "value": {"action": "feedback_positive"}
                },
                {
                    "tag": "button",
                    "text": {
                        "tag": "plain_text",
                        "content": "👎 改进"
                    },
                    "type": "default",
                    "value": {"action": "feedback_negative"}
                }
            ]
        })
        
        return card
    
    def smart_beautify(self, text: str, **kwargs) -> Union[str, Dict]:
        """智能美化接口"""
        # 更新配置
        if kwargs:
            for key, value in kwargs.items():
                if hasattr(self.config, key):
                    setattr(self.config, key, value)
        
        # 根据平台选择输出格式
        if self.config.platform == Platform.FEISHU:
            return self.create_feishu_card_lite(text)
        else:
            return self.beautify_text(text)


# 便捷函数
def beautify_lite(text: str, theme: Optional[str] = None, platform: str = "terminal") -> str:
    """便捷美化函数"""
    config = BeautifyConfig()
    
    if theme:
        try:
            config.theme = Theme(theme)
        except ValueError:
            config.theme = Theme.DEFAULT
    
    if platform:
        try:
            config.platform = Platform(platform)
        except ValueError:
            config.platform = Platform.DEFAULT
    
    beautifier = BeautifyOutputLite(config)
    return beautifier.beautify_text(text)


def create_feishu_card_lite(text: str, title: str = "") -> Dict:
    """便捷飞书卡片生成"""
    beautifier = BeautifyOutputLite(BeautifyConfig(platform=Platform.FEISHU))
    return beautifier.create_feishu_card_lite(text, title)


def smart_beautify_lite(text: str, **kwargs) -> Union[str, Dict]:
    """便捷智能美化"""
    beautifier = BeautifyOutputLite()
    return beautifier.smart_beautify(text, **kwargs)


if __name__ == "__main__":
    # 简单测试
    test_text = """你好！今天想聊什么？
    
    我有几个建议：
    1. 股票分析
    2. 技术讨论
    3. 日常聊天
    
    表格示例：
    | 项目 | 状态 | 进度 |
    |------|------|------|
    | 任务A | 进行中 | 75% |
    | 任务B | 已完成 | 100% |
    """
    
    print("=== 终端美化测试 ===")
    result = beautify_lite(test_text, theme="daily")
    print(result)
    
    print("\n=== 飞书卡片测试 ===")
    card = create_feishu_card_lite(test_text, "测试卡片")
    print(json.dumps(card, ensure_ascii=False, indent=2))