#!/bin/bash

# 运行脚本 - 萌宠视频生成工厂

# 激活虚拟环境
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# 运行主程序
python main.py "$@"
