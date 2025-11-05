"""
快速示例
展示如何使用各个模块
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.analyzers import GeminiAnalyzer
from src.generators import DoubaoGenerator
from src.utils import setup_logging, print_banner
import logging


async def example_1_gemini_only():
    """示例1: 仅使用Gemini分析图片和生成提示词"""
    print("\n📝 示例1: 使用Gemini分析图片\n")

    # 初始化
    api_key = "your_gemini_api_key"  # 替换为你的API key
    analyzer = GeminiAnalyzer(api_key=api_key)

    # 分析图片
    image_path = "path/to/your/pet_image.jpg"  # 替换为你的图片路径
    result = analyzer.process_image(image_path, language="zh")

    print(f"图片: {result['image_path']}")
    print(f"分析: {result['analysis'][:100]}...")
    print(f"提示词: {result['prompt']}")


async def example_2_full_pipeline():
    """示例2: 完整流程（分析 + 生成视频）"""
    print("\n🎬 示例2: 完整视频生成流程\n")

    # 配置
    gemini_api_key = "your_gemini_api_key"
    image_path = "path/to/your/pet_image.jpg"

    # 1. 初始化Gemini分析器
    analyzer = GeminiAnalyzer(api_key=gemini_api_key)

    # 2. 分析图片并生成提示词
    print("🔍 分析图片...")
    analysis = analyzer.analyze_pet_image(image_path)
    prompt = analyzer.generate_video_prompt(analysis)
    print(f"✅ 提示词: {prompt}")

    # 3. 初始化豆包生成器
    generator = DoubaoGenerator(headless=False)

    try:
        # 4. 初始化浏览器
        await generator.init_browser()

        # 5. 登录
        print("🔐 登录豆包...")
        await generator.login()

        # 6. 生成视频
        print("🎬 生成视频...")
        result = await generator.generate_video(image_path, prompt)

        print(f"✅ 视频生成成功!")
        print(f"   路径: {result['video_path']}")

    finally:
        # 7. 关闭浏览器
        await generator.close()


async def example_3_batch_processing():
    """示例3: 批量处理多张图片"""
    print("\n📚 示例3: 批量处理\n")

    from main import PetVideoFactory

    # 创建工厂实例
    factory = PetVideoFactory(config_file="config.json")

    # 批量处理
    image_list = [
        "pet1.jpg",
        "pet2.jpg",
        "pet3.jpg"
    ]

    await factory.run(image_list)


async def example_4_custom_settings():
    """示例4: 自定义设置"""
    print("\n⚙️ 示例4: 自定义设置\n")

    # 自定义Gemini模型
    analyzer = GeminiAnalyzer(
        api_key="your_api_key",
        model_name="gemini-1.5-pro"  # 使用Pro版本（更强但额度少）
    )

    # 自定义豆包设置
    generator = DoubaoGenerator(
        headless=True,  # 无头模式，后台运行
        cookies_path="custom/path/cookies.json",
        download_path="custom/downloads"
    )

    # 生成英文提示词
    analysis = analyzer.analyze_pet_image("pet.jpg")
    english_prompt = analyzer.generate_video_prompt(analysis, language="en")
    print(f"English prompt: {english_prompt}")


if __name__ == "__main__":
    print_banner()

    print("萌宠视频生成工厂 - 使用示例")
    print("="*60)
    print("\n请选择要运行的示例:")
    print("1. Gemini图像分析示例")
    print("2. 完整视频生成流程")
    print("3. 批量处理示例")
    print("4. 自定义设置示例")
    print()

    choice = input("请输入选项 (1-4): ").strip()

    if choice == "1":
        asyncio.run(example_1_gemini_only())
    elif choice == "2":
        asyncio.run(example_2_full_pipeline())
    elif choice == "3":
        asyncio.run(example_3_batch_processing())
    elif choice == "4":
        asyncio.run(example_4_custom_settings())
    else:
        print("无效选项")
