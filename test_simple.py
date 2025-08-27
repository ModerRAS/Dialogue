#!/usr/bin/env python3
"""
简化的测试脚本
"""

import asyncio
import json
from pathlib import Path
from scripts.llm_generator import load_config, DialogueSystemGenerator

async def test_single_generation():
    """测试单个内容生成"""
    print("开始测试...")
    
    # 加载配置
    config = load_config()
    print(f"配置加载成功: {config.model}")
    
    # 创建生成器
    generator = DialogueSystemGenerator(config)
    
    # 测试数据
    test_cluster = {
        "id": "cluster_mountain_01",
        "geography": "高山峡谷",
        "culture": "山地游牧文化",
        "population": 1200,
        "industries": ["畜牧", "采矿", "毛织品"],
        "season": "春季"
    }
    
    # 生成叙事内容
    print("\n生成叙事内容...")
    narrative = await generator.generate_cluster_narrative(test_cluster)
    
    # 保存结果
    output_dir = Path("test_output")
    output_dir.mkdir(exist_ok=True)
    
    with open(output_dir / "test_narrative.json", "w", encoding="utf-8") as f:
        json.dump(narrative, f, ensure_ascii=False, indent=2)
    
    print(f"生成完成！结果保存在: {output_dir / 'test_narrative.json'}")
    print(f"内容预览: {str(narrative)[:200]}...")

if __name__ == "__main__":
    asyncio.run(test_single_generation())