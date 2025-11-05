"""
Gemini图像分析器
使用Google Gemini API分析宠物图片并生成视频提示词
"""

import google.generativeai as genai
from PIL import Image
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class GeminiAnalyzer:
    """使用Gemini分析图片和生成提示词"""

    def __init__(self, api_key: str, model_name: str = "gemini-1.5-flash"):
        """
        初始化Gemini分析器

        Args:
            api_key: Google Gemini API密钥
            model_name: 模型名称，默认使用gemini-1.5-flash（速度快、免费额度高）
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)
        logger.info(f"初始化Gemini分析器，模型: {model_name}")

    def analyze_pet_image(self, image_path: str) -> str:
        """
        分析宠物图片

        Args:
            image_path: 图片路径

        Returns:
            图片分析结果（中文描述）
        """
        logger.info(f"开始分析图片: {image_path}")

        try:
            img = Image.open(image_path)

            prompt = """
            请详细分析这张宠物图片，包括以下方面：
            1. 宠物类型和品种（如果能识别）
            2. 外观特征：毛色、体型、五官、表情
            3. 当前姿态和动作状态
            4. 所在场景和环境
            5. 情绪状态（开心、困倦、好奇、警惕等）
            6. 画面光线和氛围

            请用简洁的中文描述，重点突出视觉特征。
            """

            response = self.model.generate_content([prompt, img])
            analysis = response.text.strip()

            logger.info(f"图片分析完成，长度: {len(analysis)}字")
            logger.debug(f"分析结果: {analysis[:100]}...")

            return analysis

        except Exception as e:
            logger.error(f"图片分析失败: {e}")
            raise

    def generate_video_prompt(self, analysis: str, language: str = "zh") -> str:
        """
        基于图片分析生成视频提示词

        Args:
            analysis: 图片分析结果
            language: 提示词语言，'zh'为中文，'en'为英文

        Returns:
            适合图生视频的提示词
        """
        logger.info(f"开始生成视频提示词，语言: {language}")

        if language == "zh":
            system_prompt = """
            你是一个专业的AI视频提示词生成专家。基于给定的图片分析，生成一个适合AI图生视频的中文提示词。

            要求：
            1. 使用简洁的中文
            2. 描述一个简短自然的动作或行为（3-5秒）
            3. 突出萌宠的可爱特点
            4. 动作要微妙自然，不要过度夸张（如：轻轻摇尾巴、打哈欠、眨眼睛）
            5. 包含场景氛围描述
            6. 控制在1-2句话，20-40字

            好的示例：
            - "橘猫慵懒地伸懒腰，打了个小哈欠，温馨居家场景"
            - "金毛轻轻摇着尾巴，好奇地看向镜头，阳光洒在身上"
            - "小猫眨着大眼睛，缓缓伸出小爪子，柔和的室内光线"

            避免：
            - 过度复杂的动作（如：跳跃、奔跑、翻滚）
            - 场景大幅变化
            - 过长的描述

            请直接输出提示词，不要额外解释。
            """
        else:  # en
            system_prompt = """
            You are a professional AI video prompt generator. Based on the given image analysis, generate an English prompt suitable for AI image-to-video generation.

            Requirements:
            1. Use concise English
            2. Describe a brief natural action or behavior (3-5 seconds)
            3. Highlight the cute features of the pet
            4. Keep the motion subtle and natural (e.g., gentle tail wag, yawn, blink)
            5. Include scene atmosphere description
            6. Keep it to 1-2 sentences, 15-30 words
            7. Include terms like: smooth motion, natural movement, soft lighting, high quality

            Good examples:
            - "A fluffy orange cat slowly stretching and yawning on a cozy couch, warm indoor lighting, smooth natural motion"
            - "Golden retriever gently wagging its tail, looking curiously at camera, sunlight streaming through, heartwarming"
            - "Small kitten blinking big eyes, slowly extending tiny paw, soft indoor lighting, cute and adorable"

            Output only the prompt, no extra explanation.
            """

        try:
            user_prompt = f"基于以下图片分析，生成视频提示词：\n\n{analysis}"

            response = self.model.generate_content([system_prompt, user_prompt])
            prompt = response.text.strip().strip('"').strip("'")

            logger.info(f"视频提示词生成完成: {prompt}")

            return prompt

        except Exception as e:
            logger.error(f"提示词生成失败: {e}")
            raise

    def process_image(self, image_path: str, language: str = "zh") -> dict:
        """
        完整处理流程：分析图片 + 生成提示词

        Args:
            image_path: 图片路径
            language: 提示词语言

        Returns:
            包含分析结果和提示词的字典
        """
        analysis = self.analyze_pet_image(image_path)
        prompt = self.generate_video_prompt(analysis, language)

        return {
            "image_path": image_path,
            "analysis": analysis,
            "prompt": prompt,
            "language": language
        }
