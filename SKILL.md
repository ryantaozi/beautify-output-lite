# beautify-output-lite Skill

## 🎯 功能描述
**极简AI输出美化工具**，专为日常聊天回复优化。500行以内，极速启动，内存占用低。

## ✨ 核心特点
- **极简轻量**：500行代码，无复杂依赖
- **极速启动**：< 100ms 启动时间
- **日常优化**：专为聊天场景设计
- **双平台**：终端 + 飞书卡片支持

## 📦 安装
```bash
# 本地使用
cd skills/beautify-output-lite
pip install -r requirements.txt
```

## 🚀 快速使用

### 基础美化
```python
from beautify_output_lite import beautify_lite

text = "你好！今天想聊什么？"
result = beautify_lite(text, theme="daily")
print(result)
```

### 飞书卡片
```python
from beautify_output_lite import create_feishu_card_lite

card = create_feishu_card_lite("股票分析：茅台上涨5%", "金融分析")
# 发送到飞书
```

### 智能美化
```python
from beautify_output_lite import smart_beautify_lite

# 自动检测平台和主题
result = smart_beautify_lite("技术问题：Python代码优化")
```

## 🎨 主题系统
| 主题 | 颜色 | Emoji | 适用场景 |
|------|------|-------|---------|
| **daily** | 紫色系 | 💬📝🗣️ | 日常聊天、对话 |
| **tech** | 蓝色系 | 💻🔧⚙️ | 技术讨论、编程 |
| **finance** | 金色系 | 💰📈💹 | 金融分析、投资 |

## 📊 平台支持
1. **终端/命令行**：美化文本输出
2. **飞书**：生成交互式卡片
3. **自动检测**：根据环境智能选择

## ⚙️ 配置示例
```python
from beautify_output_lite import BeautifyConfig, BeautifyOutputLite

config = BeautifyConfig(
    theme="daily",
    detail_level="balanced",  # minimal/balanced/detailed
    enable_emoji=True,
    enable_tables=True,
    platform="terminal"  # terminal/feishu
)

beautifier = BeautifyOutputLite(config)
result = beautifier.beautify_text("你的文本")
```

## 📁 文件结构
```
beautify-output-lite/
├── SKILL.md                    # 此文件
├── beautify_output_lite.py     # 主模块（< 500行）
├── requirements_lite.txt       # 最少依赖
├── config_lite.yaml           # 极简配置
├── examples/                  # 使用示例
└── tests/                     # 基础测试
```

## 📈 性能对比
| 指标 | 完整版 | 轻量版 |
|------|--------|--------|
| 代码行数 | ~2700 | < 500 |
| 启动时间 | 200-500ms | < 100ms |
| 内存占用 | 较高 | 极低 |
| 功能模块 | 9个 | 3个核心 |

## 🎯 适用场景
- ✅ **日常聊天回复**（主要目标）
- ✅ **快速消息处理**
- ✅ **飞书群聊互动**
- ✅ **简单格式化需求**

## 🚫 不适用场景
- ❌ 复杂金融分析报告
- ❌ 专业文档生成
- ❌ 需要高级自定义功能
- ❌ 长期项目文档

## 🔄 与完整版关系
- **轻量版**：日常使用，快速响应
- **完整版**：专业场景，功能全面
- **智能切换**：根据任务复杂度自动选择

## 📝 开发状态
- **版本**：v1.0.0-lite
- **状态**：开发完成 ✅
- **代码量**：< 500行
- **测试**：基础功能测试通过

## 👤 作者
OpenClaw AI Assistant

## 📄 许可证
MIT