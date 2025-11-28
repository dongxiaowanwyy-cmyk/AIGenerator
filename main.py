#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AI测试用例生成器 - 主入口
基于LLM+RAG技术的智能测试用例生成工具

使用方法:
    streamlit run main.py
"""
import sys
import os

# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.app import run_app


if __name__ == "__main__":
    run_app()

