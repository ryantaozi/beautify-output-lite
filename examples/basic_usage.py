#!/usr/bin/env python3
"""
beautify-output-lite 基础使用示例
专为日常聊天回复优化
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from beautify_output_lite import (
    beautify_lite,
    create_feishu_card_lite,
    smart_beautify_lite,
    BeautifyConfig,
    BeautifyOutputLite
)


def example_daily_chat():
    """日常聊天示例"""
    print("=== 日常聊天美化示例 ===")
    
    text = """你好！今天想聊什么？
    
    我有几个建议：
    1. 股票分析
    2. 技术讨论  
    3. 日常聊天
    
    或者你可以直接告诉我你的需求。"""
    
    result = beautify_lite(text, theme="daily")
    print(result)


def example_tech_discussion():
    """技术讨论示例"""
    print("\n=== 技术讨论美化示例 ===")
    
    text = """Python代码优化建议：
    
    - 使用列表推导式替代循环
    - 避免不必要的全局变量
    - 使用适当的数据结构
    
    性能对比：
    | 方法 | 执行时间 | 内存使用 |
    |------|----------|----------|
    | 循环 | 1.2s | 50MB |
    | 列表推导 | 0.8s | 30MB |"""
    
    result = beautify_lite(text, theme="tech")
    print(result)


def example_finance_analysis():
    """金融分析示例"""
    print("\n=== 金融分析美化示例 ===")
    
    text = """今日股票分析：
    
    重点关注：
    - 茅台 (600519)：+3.2%
    - 宁德时代 (300750)：+1.8%
    - 招商银行 (600036)：-0.5%
    
    资金流向：
    | 板块 | 净流入(亿) | 涨跌幅 |
    |------|------------|--------|
    | 新能源 | 15.2 | +2.3% |
    | 白酒 | 8.7 | +1.5% |
    | 银行 | -3.2 | -0.8% |"""
    
    result = beautify_lite(text, theme="finance")
    print(result)


def example_feishu_card():
    """飞书卡片示例"""
    print("\n=== 飞书卡片生成示例 ===")
    
    text = """今日工作安排：
    
    上午：
    1. 晨会 (9:00-9:30)
    2. 代码审查 (10:00-11:30)
    3. 功能开发
    
    下午：
    1. 团队协作 (14:00-15:30)
    2. 测试部署 (16:00-17:00)
    3. 日报总结"""
    
    card = create_feishu_card_lite(text, "今日工作安排")
    
    # 打印卡片JSON（实际使用中发送到飞书）
    import json
    print(json.dumps(card, ensure_ascii=False, indent=2))


def example_smart_beautify():
    """智能美化示例"""
    print("\n=== 智能美化示例 ===")
    
    # 技术内容
    tech_text = "Python异步编程asyncio使用指南"
    tech_result = smart_beautify_lite(tech_text)
    print(f"技术内容: {tech_result[:100]}...")
    
    # 金融内容
    finance_text = "今日A股市场资金流向分析报告"
    finance_result = smart_beautify_lite(finance_text)
    print(f"金融内容: {finance_result[:100]}...")
    
    # 日常内容
    daily_text = "你好！今天有什么计划？"
    daily_result = smart_beautify_lite(daily_text)
    print(f"日常内容: {daily_result[:100]}...")


def example_custom_config():
    """自定义配置示例"""
    print("\n=== 自定义配置示例 ===")
    
    # 创建自定义配置
    config = BeautifyConfig(
        theme="daily",
        detail_level="minimal",  # 极简模式
        enable_emoji=True,
        enable_tables=False,     # 关闭表格美化
        platform="terminal"
    )
    
    # 创建美化器
    beautifier = BeautifyOutputLite(config)
    
    text = """简单回复测试：
    
    这是一个测试消息，用于演示极简模式。
    表格不会被美化，只进行基础格式化。"""
    
    result = beautifier.beautify_text(text)
    print(result)


def example_performance():
    """性能测试示例"""
    print("\n=== 性能测试示例 ===")
    
    import time
    
    text = "这是一个性能测试消息。" * 10
    
    # 测试10次取平均
    times = []
    for i in range(10):
        start = time.time()
        result = beautify_lite(text)
        end = time.time()
        times.append(end - start)
    
    avg_time = sum(times) / len(times) * 1000  # 转换为毫秒
    print(f"平均处理时间: {avg_time:.2f}ms")
    print(f"最短时间: {min(times)*1000:.2f}ms")
    print(f"最长时间: {max(times)*1000:.2f}ms")


def main():
    """运行所有示例"""
    print("beautify-output-lite 示例程序")
    print("=" * 50)
    
    example_daily_chat()
    example_tech_discussion()
    example_finance_analysis()
    example_feishu_card()
    example_smart_beautify()
    example_custom_config()
    example_performance()
    
    print("\n" + "=" * 50)
    print("所有示例运行完成！")


if __name__ == "__main__":
    main()