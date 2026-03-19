# beautify-output-lite

![Version](https://img.shields.io/badge/version-1.0.0--lite-green)
![Lines](https://img.shields.io/badge/lines-<500-blue)
![License](https://img.shields.io/badge/license-MIT-orange)

**极简AI输出美化工具**，专为日常聊天回复优化。500行以内，极速启动，内存占用低。

## ✨ 为什么需要轻量版？

完整版 `beautify-output` 功能强大但较重（2700+行），对于**日常聊天回复**场景来说过于复杂。轻量版专注于：

- ✅ **极简代码**：< 500行，易于维护
- ✅ **极速启动**：< 100ms 响应时间
- ✅ **日常优化**：专为聊天场景设计
- ✅ **低内存**：最小化资源占用

## 🚀 快速开始

### 安装
```bash
# 无需复杂依赖，纯Python标准库
cd skills/beautify-output-lite
# 直接使用，无需安装
```

### 基础使用
```python
from beautify_output_lite import beautify_lite

text = "你好！今天想聊什么？"
result = beautify_lite(text, theme="daily")
print(result)
```

### 飞书卡片
```python
from beautify_output_lite import create_feishu_card_lite

card = create_feishu_card_lite("今日工作安排", "任务提醒")
# 发送到飞书
```

## 🎨 核心功能

### 1. 智能主题检测
自动识别内容类型，应用对应主题：

| 主题 | 颜色 | Emoji | 适用场景 |
|------|------|-------|---------|
| **daily** | 紫色系 | 💬📝🗣️ | 日常聊天、对话 |
| **tech** | 蓝色系 | 💻🔧⚙️ | 技术讨论、编程 |
| **finance** | 金色系 | 💰📈💹 | 金融分析、投资 |

### 2. 极简表格美化
```python
text = """
| 项目 | 状态 | 进度 |
|------|------|------|
| 任务A | 进行中 | 75% |
| 任务B | 已完成 | 100% |
"""
result = beautify_lite(text)
```

### 3. 飞书卡片生成
生成交互式飞书卡片，支持：
- 主题颜色映射
- Markdown内容渲染
- 交互按钮（👍/👎 反馈）
- 宽屏模式

## 📊 性能对比

| 指标 | 完整版 | 轻量版 |
|------|--------|--------|
| 代码行数 | ~2700 | **< 500** |
| 启动时间 | 200-500ms | **< 100ms** |
| 内存占用 | 较高 | **极低** |
| 核心模块 | 9个 | **3个** |
| 依赖数量 | 多个 | **0（纯标准库）** |

## ⚙️ 配置

### 基础配置
```python
from beautify_output_lite import BeautifyConfig

config = BeautifyConfig(
    theme="daily",              # 主题
    detail_level="balanced",    # 详细程度
    enable_emoji=True,          # 启用emoji
    enable_tables=True,         # 启用表格美化
    platform="terminal"         # 平台
)
```

### YAML配置
```yaml
# config_lite.yaml
theme:
  default: "daily"
  auto_detect: true

output:
  detail_level: "balanced"
  enable_emoji: true

platform:
  default: "terminal"
  auto_detect: true
```

## 🎯 适用场景

### ✅ 推荐使用
- **日常聊天回复**（主要目标）
- **快速消息处理**
- **飞书群聊互动**
- **简单格式化需求**
- **终端命令行输出**

### ❌ 不推荐使用
- 复杂金融分析报告
- 专业文档生成
- 需要高级自定义功能
- 长期项目文档

## 🔄 与完整版的关系

轻量版不是完整版的替代品，而是**补充**：

- **轻量版**：日常使用，快速响应
- **完整版**：专业场景，功能全面
- **智能切换**：根据任务复杂度自动选择

## 📁 项目结构

```
beautify-output-lite/
├── SKILL.md                    # Skill描述
├── README.md                   # 此文件
├── beautify_output_lite.py     # 主模块（< 500行）
├── requirements_lite.txt       # 最少依赖
├── config_lite.yaml           # 极简配置
├── examples/                  # 使用示例
│   └── basic_usage.py         # 基础示例
└── tests/                     # 基础测试
```

## 📝 开发状态

- **版本**：v1.0.0-lite
- **状态**：开发完成 ✅
- **代码量**：< 500行
- **测试**：基础功能测试通过

## 🚀 快速体验

```bash
# 运行示例
cd skills/beautify-output-lite
python examples/basic_usage.py

# 直接测试
python -c "from beautify_output_lite import beautify_lite; print(beautify_lite('测试消息'))"
```

## 👥 贡献

欢迎提交Issue和Pull Request！由于是轻量版，建议：
1. 保持代码简洁（< 500行）
2. 优先考虑日常聊天场景
3. 避免复杂依赖

## 📄 许可证

MIT License

## 🙏 致谢

基于完整版 `beautify-output` 的核心思想，专注于日常聊天场景的极简实现。