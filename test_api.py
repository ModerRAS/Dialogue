#!/usr/bin/env python3
"""
API连接测试
"""

import json
from scripts.llm_generator import load_config, LLMGenerator

def test_api_connection():
    """测试API连接"""
    print("测试API连接...")
    
    # 加载配置
    config = load_config()
    print(f"API Key: {config.api_key[:20]}...")
    print(f"Base URL: {config.base_url}")
    print(f"Model: {config.model}")
    
    # 创建生成器
    llm = LLMGenerator(config)
    
    # 简单测试
    test_prompt = "请生成一个简单的JSON: {\"test\": \"hello world\"}"
    
    print("\n发送测试请求...")
    try:
        # 使用同步方式测试
        import asyncio
        content = asyncio.run(llm.generate_content(test_prompt, max_tokens=100))
        print(f"响应内容: {content}")
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    test_api_connection()