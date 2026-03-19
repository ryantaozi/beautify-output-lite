#!/bin/bash
# beautify-output-lite 安装脚本

echo "🎨 安装 beautify-output-lite"
echo "=============================="

# 检查是否在OpenClaw环境中
if [ ! -d "$HOME/.openclaw" ]; then
    echo "❌ 错误: OpenClaw 目录不存在"
    echo "请先安装 OpenClaw: https://openclaw.ai"
    exit 1
fi

# 创建Skills目录（如果不存在）
mkdir -p "$HOME/.openclaw/workspace/skills"

# 检查是否已安装
if [ -d "$HOME/.openclaw/workspace/skills/beautify-output-lite" ]; then
    echo "⚠️  beautify-output-lite 已安装"
    read -p "是否覆盖安装？(y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "安装已取消"
        exit 0
    fi
    rm -rf "$HOME/.openclaw/workspace/skills/beautify-output-lite"
fi

# 复制文件
echo "📁 复制文件..."
cp -r "$(dirname "$0")" "$HOME/.openclaw/workspace/skills/beautify-output-lite"

# 设置权限
chmod -R 755 "$HOME/.openclaw/workspace/skills/beautify-output-lite"

# 验证安装
if [ -f "$HOME/.openclaw/workspace/skills/beautify-output-lite/SKILL.md" ]; then
    echo "✅ 安装成功！"
    echo ""
    echo "📋 安装信息:"
    echo "  位置: $HOME/.openclaw/workspace/skills/beautify-output-lite"
    echo "  版本: v1.0.0"
    echo "  代码: 412行"
    echo "  性能: 0.03ms处理时间"
    echo ""
    echo "🚀 快速开始:"
    echo "  1. 在OpenClaw中重启会话"
    echo "  2. 使用 beautify-output-lite 技能"
    echo "  3. 查看 examples/ 目录中的示例"
else
    echo "❌ 安装失败"
    exit 1
fi

# 创建clawhub元数据（如果使用clawhub）
if command -v clawhub &> /dev/null; then
    echo ""
    echo "🔧 创建clawhub元数据..."
    cat > "$HOME/.openclaw/workspace/skills/beautify-output-lite/_meta.json" << META
{
  "name": "beautify-output-lite",
  "version": "1.0.0",
  "description": "极简AI输出美化工具，专为日常聊天优化",
  "author": "Ryan Tao",
  "license": "MIT",
  "homepage": "https://github.com/ryantaozi/beautify-output-lite",
  "keywords": ["beautify", "output", "lite", "ai", "formatting"],
  "dependencies": [],
  "created_at": "2026-03-19T23:55:00Z"
}
META
    echo "✅ clawhub元数据创建完成"
fi

echo ""
echo "🎉 安装完成！享受极速美化体验吧！"
