#!/usr/bin/env python3
"""
真实API测试脚本
"""

import json
import asyncio
from scripts.llm_generator import load_config, DialogueSystemGenerator

async def test_real_generation():
    """测试真实的LLM生成"""
    print("🤖 测试真实LLM生成...")
    
    # 加载配置
    config = load_config()
    print(f"模型: {config.model}")
    
    # 创建生成器
    generator = DialogueSystemGenerator(config)
    
    # 简单的测试集群
    test_cluster = {
        "id": "cluster_test_01",
        "geography": "山地",
        "culture": "游牧文化",
        "population": 500,
        "industries": ["畜牧"],
        "season": "春季"
    }
    
    print("\n📝 生成叙事内容...")
    try:
        # 生成叙事
        narrative = await generator.generate_cluster_narrative(test_cluster)
        
        print("\n📊 生成结果:")
        print(json.dumps(narrative, ensure_ascii=False, indent=2))
        
        # 保存结果
        with open("real_test_output.json", "w", encoding="utf-8") as f:
            json.dump(narrative, f, ensure_ascii=False, indent=2)
            
        print("\n✅ 生成成功！")
        
    except Exception as e:
        print(f"\n❌ 生成失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_real_generation())