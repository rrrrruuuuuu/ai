"""
工具函数
"""

import logging
from pathlib import Path
from datetime import datetime
import json
from typing import Dict, List


def setup_logging(log_dir: str = "logs", level=logging.INFO):
    """
    设置日志

    Args:
        log_dir: 日志目录
        level: 日志级别
    """
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)

    # 生成日志文件名
    log_file = log_path / f"pet_video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

    # 配置日志格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 文件处理器
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setFormatter(formatter)

    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # 配置根日志记录器
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

    return log_file


def save_result(result: Dict, output_file: str = "results.json"):
    """
    保存结果到JSON文件

    Args:
        result: 结果字典
        output_file: 输出文件路径
    """
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # 如果文件已存在，追加到数组中
    if output_path.exists():
        try:
            data = json.loads(output_path.read_text())
            if not isinstance(data, list):
                data = [data]
        except:
            data = []
    else:
        data = []

    data.append(result)

    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2))


def load_config(config_file: str = "config.json") -> Dict:
    """
    加载配置文件

    Args:
        config_file: 配置文件路径

    Returns:
        配置字典
    """
    config_path = Path(config_file)

    if not config_path.exists():
        raise FileNotFoundError(f"配置文件不存在: {config_file}")

    return json.loads(config_path.read_text())


def validate_image(image_path: str) -> bool:
    """
    验证图片文件是否有效

    Args:
        image_path: 图片路径

    Returns:
        是否有效
    """
    from PIL import Image

    try:
        img = Image.open(image_path)
        img.verify()
        return True
    except Exception as e:
        logging.error(f"图片验证失败 {image_path}: {e}")
        return False


def format_time(seconds: float) -> str:
    """
    格式化时间

    Args:
        seconds: 秒数

    Returns:
        格式化的时间字符串
    """
    if seconds < 60:
        return f"{seconds:.1f}秒"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}分钟"
    else:
        hours = seconds / 3600
        return f"{hours:.1f}小时"


def print_banner():
    """打印项目横幅"""
    banner = """
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║          🐱 萌宠视频生成工厂 Pet Video Factory 🐶         ║
║                                                          ║
║     输入图片 → AI分析 → 生成提示词 → 自动生成视频         ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
    """
    print(banner)
