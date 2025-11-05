"""主程序 - 萌宠视频生成工厂"""

import asyncio
from pathlib import Path
import time
import sys
import os

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent))

from src.analyzers import GeminiAnalyzer
from src.generators import DoubaoGenerator
from src.utils import (
    setup_logging,
    save_result,
    load_config,
    validate_image,
    format_time,
    print_banner
)
import logging

logger = logging.getLogger(__name__)


class PetVideoFactory:
    """萌宠视频生成工厂"""

    def __init__(self, config_file: str = "config.json"):
        """
        初始化工厂

        Args:
            config_file: 配置文件路径
        """
        # 加载配置
        try:
            self.config = load_config(config_file)
        except FileNotFoundError:
            logger.warning("配置文件不存在，使用环境变量...")
            self.config = self._load_from_env()

        # 初始化组件
        self.analyzer = GeminiAnalyzer(
            api_key=self.config['gemini']['api_key'],
            model_name=self.config['gemini']['model']
        )

        self.generator = DoubaoGenerator(
            cookies_path=self.config['doubao']['cookies_path'],
            download_path=self.config['doubao']['download_path'],
            headless=self.config['doubao']['headless']
        )

        self.prompt_language = self.config['video']['prompt_language']

    def _load_from_env(self):
        """从环境变量加载配置"""
        from dotenv import load_dotenv
        load_dotenv()

        return {
            'gemini': {
                'api_key': os.getenv('GEMINI_API_KEY', ''),
                'model': os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')
            },
            'doubao': {
                'headless': os.getenv('DOUBAO_HEADLESS', 'false').lower() == 'true',
                'cookies_path': os.getenv('DOUBAO_COOKIES_PATH', 'data/cookies/doubao_cookies.json'),
                'download_path': os.getenv('DOWNLOAD_PATH', 'downloads')
            },
            'video': {
                'prompt_language': os.getenv('PROMPT_LANGUAGE', 'zh'),
                'resolution': os.getenv('VIDEO_RESOLUTION', '1080p'),
                'duration': int(os.getenv('VIDEO_DURATION', '5'))
            },
            'limits': {
                'daily_limit': int(os.getenv('DAILY_LIMIT', '5'))
            },
            'paths': {
                'log_dir': os.getenv('LOG_PATH', 'logs'),
                'data_dir': os.getenv('DATA_PATH', 'data'),
                'download_dir': os.getenv('DOWNLOAD_PATH', 'downloads')
            }
        }

    async def process_single_image(self, image_path: str) -> dict:
        """
        处理单张图片

        Args:
            image_path: 图片路径

        Returns:
            处理结果
        """
        logger.info(f"\n{'='*70}")
        logger.info(f"🖼️  处理图片: {image_path}")
        logger.info(f"{'='*70}")

        start_time = time.time()

        try:
            # 1. 验证图片
            if not validate_image(image_path):
                raise ValueError("图片文件无效")

            # 2. 分析图片
            logger.info("\n🔍 Step 1/3: 使用Gemini分析图片...")
            analysis = self.analyzer.analyze_pet_image(image_path)
            logger.info(f"✅ 分析完成")
            logger.info(f"   {analysis[:100]}...")

            # 3. 生成提示词
            logger.info("\n✍️  Step 2/3: 生成视频提示词...")
            prompt = self.analyzer.generate_video_prompt(
                analysis, language=self.prompt_language
            )
            logger.info(f"✅ 提示词: {prompt}")

            # 4. 生成视频
            logger.info("\n🎬 Step 3/3: 在豆包上生成视频...")
            video_result = await self.generator.generate_video(image_path, prompt)

            # 计算耗时
            elapsed_time = time.time() - start_time

            result = {
                'image_path': image_path,
                'analysis': analysis,
                'prompt': prompt,
                'video_url': video_result['video_url'],
                'video_path': video_result['video_path'],
                'platform': video_result['platform'],
                'elapsed_time': elapsed_time,
                'timestamp': time.time()
            }

            logger.info(f"\n{'='*70}")
            logger.info("✅ 处理完成！")
            logger.info(f"   视频路径: {video_result['video_path']}")
            logger.info(f"   耗时: {format_time(elapsed_time)}")
            logger.info(f"   使用次数: {self.generator.daily_usage['count']}/{self.generator.daily_usage['limit']}")
            logger.info(f"{'='*70}\n")

            # 保存结果
            save_result(result, "data/results.json")

            return result

        except Exception as e:
            logger.error(f"❌ 处理失败: {e}")
            raise

    async def process_batch(self, image_paths: list) -> list:
        """
        批量处理图片

        Args:
            image_paths: 图片路径列表

        Returns:
            结果列表
        """
        logger.info(f"\n📊 批量处理模式: 共 {len(image_paths)} 张图片")

        results = []

        for i, image_path in enumerate(image_paths, 1):
            logger.info(f"\n{'='*70}")
            logger.info(f"进度: {i}/{len(image_paths)}")
            logger.info(f"{'='*70}")

            # 检查今日额度
            if self.generator.daily_usage['count'] >= self.generator.daily_usage['limit']:
                logger.warning("⚠️ 今日免费额度已用完")
                break

            try:
                result = await self.process_single_image(image_path)
                results.append(result)

                # 随机延迟，模拟真实用户行为
                if i < len(image_paths):
                    import random
                    delay = random.randint(30, 60)
                    logger.info(f"😴 休息 {delay} 秒后处理下一张...")
                    await asyncio.sleep(delay)

            except Exception as e:
                logger.error(f"❌ 处理失败: {e}")
                results.append({
                    'image_path': image_path,
                    'error': str(e)
                })
                continue

        return results

    async def run(self, image_paths: list):
        """
        运行工厂

        Args:
            image_paths: 图片路径列表
        """
        print_banner()

        # 初始化浏览器
        await self.generator.init_browser()

        # 登录
        logger.info("🔐 开始登录...")
        login_success = await self.generator.login()

        if not login_success:
            logger.error("登录失败，退出程序")
            await self.generator.close()
            return

        try:
            if len(image_paths) == 1:
                # 单张处理
                await self.process_single_image(image_paths[0])
            else:
                # 批量处理
                await self.process_batch(image_paths)

        finally:
            # 关闭浏览器
            await self.generator.close()


async def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='萌宠视频生成工厂')
    parser.add_argument('images', nargs='+', help='图片路径')
    parser.add_argument('--config', default='config.json', help='配置文件路径')
    parser.add_argument('--log-level', default='INFO', help='日志级别')

    args = parser.parse_args()

    # 设置日志
    log_file = setup_logging(level=getattr(logging, args.log_level))
    logger.info(f"日志文件: {log_file}")

    # 创建工厂
    factory = PetVideoFactory(config_file=args.config)

    # 运行
    await factory.run(args.images)


if __name__ == "__main__":
    asyncio.run(main())
