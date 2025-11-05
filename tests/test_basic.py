"""
简单测试脚本
测试各个模块是否正常工作
"""

import asyncio
import sys
from pathlib import Path

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.analyzers import GeminiAnalyzer
from src.utils import setup_logging, print_banner
import logging


async def test_gemini_analyzer():
    """测试Gemini分析器"""
    print("\n=== 测试 Gemini 分析器 ===\n")

    # 需要先设置API key
    api_key = input("请输入你的Gemini API Key: ").strip()

    if not api_key:
        print("❌ 未提供API Key，跳过测试")
        return False

    try:
        analyzer = GeminiAnalyzer(api_key=api_key)
        print("✅ Gemini分析器初始化成功")

        # 测试简单的文本生成
        test_prompt = "请简单介绍一下你自己"
        response = analyzer.model.generate_content(test_prompt)
        print(f"✅ Gemini响应测试成功")
        print(f"   响应: {response.text[:100]}...")

        return True

    except Exception as e:
        print(f"❌ Gemini分析器测试失败: {e}")
        return False


async def test_image_analysis():
    """测试图像分析（需要提供测试图片）"""
    print("\n=== 测试图像分析 ===\n")

    image_path = input("请输入测试图片路径（回车跳过）: ").strip()

    if not image_path:
        print("⏭️  跳过图像分析测试")
        return True

    if not Path(image_path).exists():
        print(f"❌ 图片不存在: {image_path}")
        return False

    api_key = input("请输入你的Gemini API Key: ").strip()

    try:
        analyzer = GeminiAnalyzer(api_key=api_key)

        # 分析图片
        print("🔍 分析图片...")
        analysis = analyzer.analyze_pet_image(image_path)
        print(f"✅ 分析成功")
        print(f"   结果: {analysis[:200]}...\n")

        # 生成提示词
        print("✍️  生成提示词...")
        prompt = analyzer.generate_video_prompt(analysis)
        print(f"✅ 提示词生成成功")
        print(f"   提示词: {prompt}\n")

        return True

    except Exception as e:
        print(f"❌ 图像分析测试失败: {e}")
        return False


async def test_imports():
    """测试模块导入"""
    print("\n=== 测试模块导入 ===\n")

    try:
        from src.analyzers import GeminiAnalyzer
        print("✅ analyzers.GeminiAnalyzer")

        from src.generators import DoubaoGenerator
        print("✅ generators.DoubaoGenerator")

        from src.utils import (
            setup_logging,
            save_result,
            validate_image,
            print_banner
        )
        print("✅ utils.helpers")

        print("\n✅ 所有模块导入成功\n")
        return True

    except Exception as e:
        print(f"❌ 模块导入失败: {e}")
        return False


async def main():
    """主测试函数"""
    print_banner()
    print("🧪 开始测试...\n")

    # 设置日志
    setup_logging(level=logging.INFO)

    results = []

    # 测试1: 模块导入
    results.append(("模块导入", await test_imports()))

    # 测试2: Gemini分析器
    test_gemini = input("\n是否测试Gemini分析器？(需要API Key) [y/N]: ").strip().lower()
    if test_gemini == 'y':
        results.append(("Gemini分析器", await test_gemini_analyzer()))

    # 测试3: 图像分析
    test_image = input("\n是否测试图像分析？(需要API Key和测试图片) [y/N]: ").strip().lower()
    if test_image == 'y':
        results.append(("图像分析", await test_image_analysis()))

    # 汇总结果
    print("\n" + "="*60)
    print("测试结果汇总")
    print("="*60)

    for name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{name}: {status}")

    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
