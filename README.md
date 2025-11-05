# 🐱 萌宠视频生成工厂 Pet Video Factory 🐶

一个自动化的AI萌宠视频生成工具，通过输入宠物图片，自动分析、生成提示词，并生成高质量的萌宠视频。

## ✨ 特性

- 🤖 **AI图像分析**: 使用Google Gemini自动分析宠物图片
- ✍️ **智能提示词生成**: 自动生成适合视频生成的提示词
- 🎬 **自动化视频生成**: 模拟人类操作豆包网页版，使用免费额度生成视频
- 💰 **完全免费**: 利用Gemini和豆包的免费额度，零成本生成
- 🔄 **批量处理**: 支持批量处理多张图片
- 📊 **结果记录**: 自动保存处理结果和生成的视频

## 🎯 工作流程

```
输入图片
   ↓
Gemini分析图片（免费）
   ↓
Gemini生成提示词（免费）
   ↓
豆包自动化生成视频（免费额度）
   ↓
输出高质量视频
```

## 📋 前置要求

- Python 3.8+
- Google Gemini API Key（免费）
- 豆包账号（免费注册）
- Chrome/Chromium浏览器

## 🚀 快速开始

### 1. 克隆或进入项目目录

```bash
cd /home/zr/all_sdk/p2p_sdk/ai
```

### 2. 运行安装脚本

```bash
./setup.sh
```

或手动安装：

```bash
# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 安装Playwright浏览器
python -m playwright install chromium
```

### 3. 配置API密钥

编辑 `config.json`（推荐）或 `.env` 文件：

```json
{
  "gemini": {
    "api_key": "你的Gemini_API_Key",
    "model": "gemini-1.5-flash"
  },
  ...
}
```

或在 `.env` 中：

```bash
GEMINI_API_KEY=你的Gemini_API_Key
```

#### 如何获取Gemini API Key？

1. 访问 [Google AI Studio](https://aistudio.google.com/app/apikey)
2. 登录Google账号
3. 点击 "Get API Key" 创建密钥
4. 复制密钥到配置文件

### 4. 运行程序

#### 单张图片：

```bash
python main.py path/to/your/pet_image.jpg
```

或使用快捷脚本：

```bash
./run.sh path/to/your/pet_image.jpg
```

#### 批量处理：

```bash
python main.py image1.jpg image2.jpg image3.jpg
```

### 5. 首次运行 - 登录豆包

程序会自动打开浏览器，首次运行需要手动登录：

1. 浏览器会打开豆包火山方舟页面
2. 使用手机号或其他方式登录
3. 登录成功后，cookies会自动保存
4. 以后运行无需再次登录

## 📁 项目结构

```
ai/
├── src/
│   ├── analyzers/           # 图像分析模块
│   │   └── gemini_analyzer.py
│   ├── generators/          # 视频生成模块
│   │   └── doubao_generator.py
│   └── utils/               # 工具函数
│       └── helpers.py
├── data/
│   ├── cookies/             # cookies存储
│   └── results.json         # 结果记录
├── downloads/               # 生成的视频
├── logs/                    # 日志文件
├── tests/                   # 测试文件
├── main.py                  # 主程序
├── config.json.example      # 配置文件模板
├── .env.example             # 环境变量模板
├── requirements.txt         # Python依赖
├── setup.sh                 # 安装脚本
├── run.sh                   # 运行脚本
└── README.md                # 本文件
```

## ⚙️ 配置说明

### config.json 配置项

```json
{
  "gemini": {
    "api_key": "你的API密钥",
    "model": "gemini-1.5-flash"  // 使用Flash版本，速度快、免费额度高
  },
  "doubao": {
    "headless": false,  // 是否无头模式（false可看到浏览器操作）
    "cookies_path": "data/cookies/doubao_cookies.json",
    "download_path": "downloads"
  },
  "video": {
    "prompt_language": "zh",  // 提示词语言：zh=中文, en=英文
    "resolution": "1080p",
    "duration": 5
  },
  "limits": {
    "daily_limit": 5  // 每日免费额度
  }
}
```

## 💡 使用技巧

### 1. 提高成功率

- 使用清晰、光线充足的宠物图片
- 图片中宠物占比较大效果更好
- 避免过于复杂的背景

### 2. 批量处理建议

```bash
# 一次处理3-5张图片
python main.py pet1.jpg pet2.jpg pet3.jpg

# 程序会在每张图片之间自动延迟30-60秒
```

### 3. 自定义提示词语言

```python
# 在config.json中修改
"video": {
  "prompt_language": "en"  // 使用英文提示词
}
```

### 4. 查看详细日志

```bash
python main.py --log-level DEBUG your_image.jpg
```

## 📊 成本分析

| 服务 | 免费额度 | 使用情况 |
|------|---------|---------|
| Gemini 1.5 Flash | 1500次/天 | 每张图片2次（分析+提示词） |
| 豆包火山方舟 | 5次/天 | 每张图片1次 |
| **总计** | **每天最多5条视频** | **完全免费** |

## 🔧 故障排除

### 问题1: 找不到Playwright

```bash
# 重新安装Playwright
pip install playwright
python -m playwright install chromium
```

### 问题2: Gemini API错误

- 检查API Key是否正确
- 确认API Key有效期
- 检查网络连接（可能需要代理）

### 问题3: 豆包登录失败

- 确保使用的是火山方舟入口
- 手动登录后cookies会自动保存
- 删除旧cookies重新登录: `rm data/cookies/doubao_cookies.json`

### 问题4: 视频生成超时

- 检查网络连接
- 增加timeout时间（在代码中修改）
- 豆包服务繁忙时可能需要等待

### 问题5: 找不到页面元素

豆包页面可能更新，导致选择器失效：

1. 打开非无头模式查看页面: `"headless": false`
2. 检查 `doubao_generator.py` 中的选择器
3. 根据实际页面结构更新选择器

## 🎨 高级用法

### 自定义分析提示词

编辑 `src/analyzers/gemini_analyzer.py`:

```python
prompt = """
你的自定义分析提示词...
"""
```

### 修改视频生成等待时间

编辑 `src/generators/doubao_generator.py`:

```python
max_wait_time = 300  # 修改为你想要的秒数
```

### 添加多账号轮换

可以扩展 `DoubaoGenerator` 类，实现多账号cookies轮换。

## 📝 示例

### 示例1: 单张图片处理

```bash
$ python main.py cute_cat.jpg

╔══════════════════════════════════════════════════════════╗
║          🐱 萌宠视频生成工厂 Pet Video Factory 🐶         ║
╚══════════════════════════════════════════════════════════╝

🖼️  处理图片: cute_cat.jpg
🔍 Step 1/3: 使用Gemini分析图片...
✅ 分析完成
✍️  Step 2/3: 生成视频提示词...
✅ 提示词: 橘猫慵懒地伸懒腰，打了个小哈欠，温馨居家场景
🎬 Step 3/3: 在豆包上生成视频...
⏳ 等待视频生成中...
✅ 视频生成完成！
   视频路径: downloads/cute_cat_1234567890.mp4
   耗时: 2.5分钟
```

### 示例2: 批量处理

```bash
$ python main.py pets/*.jpg

📊 批量处理模式: 共 3 张图片
进度: 1/3
...
进度: 2/3
...
进度: 3/3
...
✅ 全部完成！
```

## 🤝 贡献

欢迎提交Issue和Pull Request！

## ⚠️ 注意事项

1. **合规使用**: 仅使用自己的免费额度，不要滥用
2. **频率控制**: 程序已内置延迟，避免被识别为机器人
3. **账号安全**: 建议使用小号测试
4. **仅供学习**: 本项目仅供学习研究，请勿用于商业用途

## 📄 许可证

MIT License

## 🔗 相关链接

- [Google Gemini API](https://ai.google.dev/)
- [豆包官网](https://www.doubao.com/)
- [火山方舟](https://console.volcengine.com/ark/)
- [Playwright文档](https://playwright.dev/python/)

## 💬 反馈

如有问题或建议，请提交Issue或联系作者。

---

**Happy Coding! 🎉**
