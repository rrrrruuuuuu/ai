"""
豆包视频生成器
通过Playwright自动化操作豆包网页版生成视频
"""

import asyncio
from playwright.async_api import async_playwright, Page, Browser, BrowserContext
from pathlib import Path
import time
import random
import json
import logging
import aiohttp
from typing import Optional, Dict

logger = logging.getLogger(__name__)


class DoubaoGenerator:
    """豆包视频生成自动化"""

    def __init__(
        self,
        cookies_path: str = "data/cookies/doubao_cookies.json",
        download_path: str = "downloads",
        headless: bool = False
    ):
        """
        初始化豆包生成器

        Args:
            cookies_path: cookies保存路径
            download_path: 视频下载路径
            headless: 是否无头模式运行
        """
        self.cookies_path = Path(cookies_path)
        self.download_path = Path(download_path)
        self.download_path.mkdir(parents=True, exist_ok=True)
        self.headless = headless

        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

        # 使用统计
        self.daily_usage = {"count": 0, "limit": 5}

        logger.info(f"初始化豆包生成器，无头模式: {headless}")

    async def init_browser(self):
        """初始化浏览器，模拟真实用户"""
        logger.info("启动浏览器...")

        self.playwright = await async_playwright().start()

        # 使用真实的浏览器指纹
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
            ]
        )

        # 创建context，模拟真实用户环境
        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
            locale='zh-CN',
            timezone_id='Asia/Shanghai',
        )

        # 注入反检测脚本
        await self.context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });

            window.chrome = {
                runtime: {}
            };

            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );
        """)

        # 加载cookies（如果存在）
        if self.cookies_path.exists():
            logger.info("加载已保存的cookies")
            cookies = json.loads(self.cookies_path.read_text())
            await self.context.add_cookies(cookies)

        self.page = await self.context.new_page()
        logger.info("浏览器初始化完成")

    async def human_like_delay(self, min_ms: int = 500, max_ms: int = 2000):
        """模拟人类操作延迟"""
        await asyncio.sleep(random.uniform(min_ms / 1000, max_ms / 1000))

    async def human_like_type(self, selector: str, text: str):
        """模拟人类打字"""
        element = await self.page.wait_for_selector(selector)
        await element.click()
        await self.human_like_delay(300, 800)

        for char in text:
            await element.type(char, delay=random.randint(50, 150))

    async def save_cookies(self):
        """保存cookies以便下次使用"""
        cookies = await self.context.cookies()
        self.cookies_path.parent.mkdir(parents=True, exist_ok=True)
        self.cookies_path.write_text(json.dumps(cookies, indent=2))
        logger.info("已保存登录状态到 " + str(self.cookies_path))

    async def login(self, phone_number: Optional[str] = None, wait_time: int = 120):
        """
        登录豆包或火山方舟

        Args:
            phone_number: 手机号（可选，如果提供则尝试手机号登录）
            wait_time: 等待登录完成的最大时间（秒）
        """
        logger.info("访问火山方舟...")
        await self.page.goto(
            'https://console.volcengine.com/ark/region:ark+cn-beijing/experience?name=%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90',
            wait_until='networkidle'
        )
        await self.human_like_delay(2000, 3000)

        # 检查是否已登录
        try:
            # 尝试查找已登录状态的元素
            await self.page.wait_for_selector('[class*="user"]', timeout=5000)
            logger.info("✅ 已经登录")
            await self.save_cookies()
            return True
        except:
            logger.info("需要登录...")

        # 等待用户手动登录
        if "login" in self.page.url:
            logger.warning(f"⚠️ 请在浏览器中完成登录（等待{wait_time}秒）...")
            try:
                await self.page.wait_for_url("**/ark/**", timeout=wait_time * 1000)
                logger.info("✅ 登录成功")
                await self.save_cookies()
                return True
            except:
                logger.error("❌ 登录超时")
                return False

        return True

    async def generate_video(self, image_path: str, prompt: str) -> Dict:
        """
        生成视频

        Args:
            image_path: 图片路径
            prompt: 视频提示词

        Returns:
            包含视频信息的字典
        """
        logger.info(f"开始生成视频")
        logger.info(f"  图片: {image_path}")
        logger.info(f"  提示词: {prompt}")

        try:
            # 确保在正确的页面
            if "ark" not in self.page.url:
                await self.page.goto(
                    'https://console.volcengine.com/ark/region:ark+cn-beijing/experience?name=%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90',
                    wait_until='networkidle'
                )
                await self.human_like_delay(2000, 3000)

            # 1. 选择图生视频模式
            logger.info("选择图生视频模式...")
            try:
                img2video_btn = await self.page.wait_for_selector(
                    'text="图生视频"', timeout=10000
                )
                await img2video_btn.click()
                await self.human_like_delay()
            except Exception as e:
                logger.warning(f"未找到图生视频选项: {e}，继续...")

            # 2. 上传图片
            logger.info("上传图片...")
            file_input = await self.page.wait_for_selector(
                'input[type="file"]', timeout=10000
            )
            await file_input.set_input_files(str(Path(image_path).absolute()))
            await self.human_like_delay(3000, 5000)

            # 3. 输入提示词
            logger.info("输入提示词...")
            prompt_selectors = [
                'textarea[placeholder*="提示词"]',
                'textarea[placeholder*="描述"]',
                'textarea[placeholder*="prompt"]',
                'textarea',
            ]

            prompt_input = None
            for selector in prompt_selectors:
                try:
                    prompt_input = await self.page.wait_for_selector(
                        selector, timeout=3000
                    )
                    break
                except:
                    continue

            if not prompt_input:
                raise Exception("未找到提示词输入框")

            await prompt_input.click()
            await self.human_like_delay()
            await prompt_input.fill('')  # 清空
            await prompt_input.fill(prompt)
            await self.human_like_delay(1000, 2000)

            # 4. 点击生成按钮
            logger.info("点击生成按钮...")
            generate_selectors = [
                'button:has-text("生成")',
                'button:has-text("开始生成")',
                'button:has-text("立即生成")',
            ]

            for selector in generate_selectors:
                try:
                    generate_btn = await self.page.wait_for_selector(
                        selector, timeout=3000
                    )
                    await generate_btn.click()
                    logger.info("已点击生成按钮")
                    break
                except:
                    continue

            await self.human_like_delay(2000, 3000)

            # 5. 等待生成完成（最多5分钟）
            logger.info("⏳ 等待视频生成中（最多5分钟）...")
            max_wait_time = 300  # 5分钟
            start_time = time.time()

            video_element = None
            last_log_time = start_time

            while time.time() - start_time < max_wait_time:
                elapsed = int(time.time() - start_time)

                # 每10秒打印一次进度
                if time.time() - last_log_time >= 10:
                    logger.info(f"  生成中... {elapsed}秒")
                    last_log_time = time.time()

                try:
                    # 查找视频元素
                    video_element = await self.page.wait_for_selector(
                        'video[src]', timeout=5000
                    )
                    if video_element:
                        logger.info("✅ 视频生成完成！")
                        break
                except:
                    # 检查是否有错误提示
                    try:
                        error = await self.page.query_selector('[class*="error"]')
                        if error:
                            error_text = await error.inner_text()
                            raise Exception(f"生成失败: {error_text}")
                    except:
                        pass

                    await asyncio.sleep(5)

            if not video_element:
                raise Exception("生成超时（5分钟）")

            # 6. 获取视频URL
            video_url = await video_element.get_attribute('src')
            logger.info(f"视频URL: {video_url}")

            # 7. 下载视频
            video_path = await self.download_video(video_url, image_path)

            # 8. 更新使用次数
            self.daily_usage['count'] += 1
            logger.info(
                f"使用次数: {self.daily_usage['count']}/{self.daily_usage['limit']}"
            )

            return {
                'video_url': video_url,
                'video_path': str(video_path),
                'prompt': prompt,
                'image_path': image_path,
                'platform': 'doubao_ark'
            }

        except Exception as e:
            logger.error(f"❌ 视频生成失败: {e}")
            raise

    async def download_video(self, video_url: str, original_image_path: str) -> Path:
        """下载生成的视频"""
        # 生成文件名
        timestamp = int(time.time())
        original_name = Path(original_image_path).stem
        video_filename = f"{original_name}_{timestamp}.mp4"
        video_path = self.download_path / video_filename

        logger.info(f"下载视频到: {video_path}")

        async with aiohttp.ClientSession() as session:
            async with session.get(video_url) as response:
                if response.status == 200:
                    video_path.write_bytes(await response.read())
                    logger.info("✅ 视频下载成功")
                    return video_path
                else:
                    raise Exception(f"下载失败: HTTP {response.status}")

    async def close(self):
        """关闭浏览器"""
        logger.info("关闭浏览器...")
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def __aenter__(self):
        """异步上下文管理器入口"""
        await self.init_browser()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """异步上下文管理器出口"""
        await self.close()
