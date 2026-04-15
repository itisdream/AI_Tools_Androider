#!/usr/bin/env python3
"""
Android AI Tools - AI 驱动的 Android 开发工具集

基于 LangChain 和 LangGraph 构建，为 Android 开发者提供：
- 代码生成与分析
- 构建与调试辅助
- 测试用例生成
- 文档与资源管理
- Python 辅助工具

使用方式:
    python main.py              # 交互式模式
    python main.py list         # 列出所有 Agent
    python main.py check        # 检查环境配置
    python main.py query -a code -q "生成一个登录页面"
"""

from cli import main

if __name__ == "__main__":
    main()
