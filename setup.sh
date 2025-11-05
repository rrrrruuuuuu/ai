#!/bin/bash

# 快速开始脚本 - 萌宠视频生成工厂

echo "🐱 萌宠视频生成工厂 - 快速开始 🐶"
echo "=================================="

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 python3"
    exit 1
fi

echo "✓ Python 已安装"

# 创建虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔌 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📥 安装依赖..."
pip install -r requirements.txt

# 安装 Playwright 浏览器
echo "🌐 安装 Playwright 浏览器..."
python -m playwright install chromium

# 创建配置文件
if [ ! -f "config.json" ]; then
    echo "⚙️  创建配置文件..."
    cp config.json.example config.json
    echo "⚠️  请编辑 config.json 填入你的 Gemini API Key"
fi

if [ ! -f ".env" ]; then
    echo "⚙️  创建环境变量文件..."
    cp .env.example .env
    echo "⚠️  请编辑 .env 填入你的 Gemini API Key"
fi

echo ""
echo "✅ 安装完成！"
echo ""
echo "下一步："
echo "1. 编辑 config.json 或 .env，填入你的 Gemini API Key"
echo "2. 运行: python main.py path/to/your/pet_image.jpg"
echo ""
