# 🚀 快速入门指南

## 第一次使用？跟着这个指南，5分钟开始生成视频！

### 步骤1: 安装依赖 (2分钟)

```bash
cd /home/zr/all_sdk/p2p_sdk/ai
./setup.sh
```

这个脚本会自动：
- ✅ 创建Python虚拟环境
- ✅ 安装所有依赖
- ✅ 安装Playwright浏览器
- ✅ 创建配置文件模板

### 步骤2: 获取Gemini API Key (1分钟)

1. 访问 https://aistudio.google.com/app/apikey
2. 登录Google账号
3. 点击 "Get API Key" → "Create API key"
4. 复制生成的API Key

### 步骤3: 配置 (1分钟)

打开 `config.json` 文件（如果不存在，复制 `config.json.example`）：

```bash
cp config.json.example config.json
nano config.json  # 或使用你喜欢的编辑器
```

只需修改一行：

```json
{
  "gemini": {
    "api_key": "粘贴你的API_Key在这里",  // ← 改这里！
    "model": "gemini-1.5-flash"
  },
  ...
}
```

保存并退出。

### 步骤4: 准备一张宠物图片 (0分钟)

找一张你喜欢的宠物图片，比如：
- `my_cute_cat.jpg`
- `lovely_dog.png`

### 步骤5: 运行！(1分钟)

```bash
# 激活虚拟环境（如果还没激活）
source venv/bin/activate

# 运行
python main.py my_cute_cat.jpg
```

### 步骤6: 首次登录豆包

程序会自动打开浏览器：

1. **等待页面加载** - 会自动打开火山方舟页面
2. **登录** - 使用手机号或其他方式登录
3. **等待** - 登录成功后，程序会自动继续
4. **坐和放宽** - 剩下的全自动！

### 预期输出

```
╔══════════════════════════════════════════════════════════╗
║          🐱 萌宠视频生成工厂 Pet Video Factory 🐶         ║
╚══════════════════════════════════════════════════════════╝

🖼️  处理图片: my_cute_cat.jpg
====================================================================

🔍 Step 1/3: 使用Gemini分析图片...
✅ 分析完成
   这是一只可爱的橘色短毛猫，正慵懒地趴在沙发上...

✍️  Step 2/3: 生成视频提示词...
✅ 提示词: 橘猫慵懒地伸懒腰，打了个小哈欠，温馨居家场景

🎬 Step 3/3: 在豆包上生成视频...
🌐 访问火山方舟...
🔐 开始登录...
📤 上传图片...
✍️ 输入提示词...
🚀 开始生成...
⏳ 等待视频生成中（最多5分钟）...
  生成中... 10秒
  生成中... 20秒
  ...
✅ 视频生成完成！
⬇️ 下载视频到: downloads/my_cute_cat_1730880000.mp4
✅ 视频下载成功

====================================================================
✅ 处理完成！
   视频路径: downloads/my_cute_cat_1730880000.mp4
   耗时: 2.3分钟
   使用次数: 1/5
====================================================================
```

### 🎉 完成！

你的第一个萌宠视频已生成！

视频保存在 `downloads/` 目录中。

---

## 常见问题

### Q1: 提示"未找到配置文件"？

**A:** 运行以下命令创建配置文件：

```bash
cp config.json.example config.json
```

然后编辑 `config.json` 填入API Key。

### Q2: Gemini API报错？

**A:** 检查：
- API Key是否正确复制（没有多余空格）
- 是否需要科学上网（Gemini在某些地区需要）
- API Key是否有效（刚创建的有时需要等几分钟）

### Q3: 浏览器没有打开？

**A:** 检查Playwright是否安装：

```bash
python -m playwright install chromium
```

### Q4: 豆包页面打不开？

**A:**
- 检查网络连接
- 尝试手动访问 https://console.volcengine.com/ark/
- 可能需要科学上网

### Q5: 每天只能生成5个视频吗？

**A:** 是的，这是豆包火山方舟的免费额度。如果需要更多：
- 等第二天（额度重置）
- 使用多个账号（不推荐滥用）
- 考虑付费API（3.67元/条）

---

## 下一步

### 批量处理

一次处理多张图片：

```bash
python main.py pet1.jpg pet2.jpg pet3.jpg pet4.jpg pet5.jpg
```

程序会自动：
- 依次处理每张图片
- 在每张图片之间延迟30-60秒
- 到达每日限额时自动停止

### 自定义提示词语言

修改 `config.json`:

```json
"video": {
  "prompt_language": "en"  // 改为英文提示词
}
```

### 后台运行（无头模式）

适合批量处理：

```json
"doubao": {
  "headless": true  // 不显示浏览器窗口
}
```

### 查看所有结果

所有生成结果保存在 `data/results.json`:

```bash
cat data/results.json | python -m json.tool
```

---

## 需要帮助？

查看完整文档：[README.md](README.md)

或运行测试脚本：

```bash
python tests/test_basic.py
```

---

**祝你使用愉快！🎉**
