#!/usr/bin/env python3
"""
批量生成配置和管理脚本
"""

import json
import asyncio
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime

from llm_generator import DialogueSystemGenerator, LLMConfig

class BatchGenerator:
    """批量生成管理器"""
    
    def __init__(self, config: LLMConfig):
        self.config = config
        self.generator = DialogueSystemGenerator(config)
        self.batch_log = []
    
    def load_cluster_data(self, file_path: str = "data/clusters.json") -> List[Dict[str, Any]]:
        """加载集群数据"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 如果是包含clusters键的对象，提取clusters数组
                if isinstance(data, dict) and "clusters" in data:
                    return data["clusters"]
                return data
        except FileNotFoundError:
            print(f"未找到集群数据文件: {file_path}")
            return self.generate_sample_clusters()
    
    def load_npc_types(self, file_path: str = "data/npc_types.json") -> List[Dict[str, Any]]:
        """加载NPC类型数据"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 如果是包含npc_types键的对象，提取npc_types数组
                if isinstance(data, dict) and "npc_types" in data:
                    return data["npc_types"]
                return data
        except FileNotFoundError:
            print(f"未找到NPC类型数据文件: {file_path}")
            return self.generate_sample_npc_types()
    
    def generate_sample_clusters(self) -> List[Dict[str, Any]]:
        """生成示例集群数据"""
        return [
            {
                "id": "cluster_mountain_01",
                "geography": "高山峡谷",
                "culture": "山地游牧文化",
                "population": 1200,
                "industries": ["畜牧", "采矿", "毛织品"],
                "location": "东部山脉",
                "history": "古老的游牧民族",
                "ethnic_groups": ["山民"],
                "environment": "高山草甸",
                "development_stage": "封建社会早期",
                "season": "春季"
            },
            {
                "id": "cluster_forest_01",
                "geography": "温带森林",
                "culture": "狩猎采集文化",
                "population": 800,
                "industries": ["狩猎", "采集", "草药"],
                "location": "中央森林",
                "history": "原始部落社会",
                "ethnic_groups": ["森林民"],
                "environment": "茂密森林",
                "development_stage": "部落社会",
                "season": "夏季"
            },
            {
                "id": "cluster_coastal_01",
                "geography": "海岸平原",
                "culture": "海洋贸易文化",
                "population": 3000,
                "industries": ["渔业", "贸易", "造船"],
                "location": "南海沿岸",
                "history": "商业港口城市",
                "ethnic_groups": ["商人", "渔民"],
                "environment": "亚热带海岸",
                "development_stage": "商业社会",
                "season": "秋季"
            },
            {
                "id": "cluster_desert_01",
                "geography": "沙漠绿洲",
                "culture": "绿洲农业文化",
                "population": 1500,
                "industries": ["农业", "香料贸易", "手工艺"],
                "location": "西部沙漠",
                "history": "古老的绿洲文明",
                "ethnic_groups": ["沙漠民"],
                "environment": "沙漠绿洲",
                "development_stage": "城邦文明",
                "season": "冬季"
            }
        ]
    
    def generate_sample_npc_types(self) -> List[Dict[str, Any]]:
        """生成示例NPC类型数据"""
        return [
            {
                "type": "村长",
                "personality": ["威严", "睿智", "公正"],
                "background": "村庄的领导者，经验丰富",
                "scenarios": ["村庄中心", "集会", "处理纠纷"],
                "dialogue_style": "正式而亲切",
                "culture": "传统权威",
                "knowledge_domains": ["管理", "传统", "历史"],
                "emotional_range": ["严肃", "关切", "满意"],
                "social_tendencies": ["领导", "调解", "教导"]
            },
            {
                "type": "商人",
                "personality": ["精明", "健谈", "贪婪"],
                "background": "四处奔波的贸易者",
                "scenarios": ["市场", "酒馆", "商队"],
                "dialogue_style": "热情而讨价还价",
                "culture": "商业文化",
                "knowledge_domains": ["商品", "价格", "路线"],
                "emotional_range": ["兴奋", "失望", "狡猾"],
                "social_tendencies": ["交易", "谈判", "社交"]
            },
            {
                "type": "猎人",
                "personality": ["沉默", "敏锐", "勇敢"],
                "background": "森林中的猎手",
                "scenarios": ["森林边缘", "村庄入口", "酒馆"],
                "dialogue_style": "简洁直接",
                "culture": "自然崇拜",
                "knowledge_domains": ["狩猎", "追踪", "动植物"],
                "emotional_range": ["警惕", "满足", "愤怒"],
                "social_tendencies": ["独处", "观察", "保护"]
            },
            {
                "type": "巫师",
                "personality": ["神秘", "博学", "古怪"],
                "background": "掌握古老知识的智者",
                "scenarios": ["塔楼", "图书馆", "神秘地点"],
                "dialogue_style": "充满隐喻",
                "culture": "神秘学传统",
                "knowledge_domains": ["魔法", "历史", "预言"],
                "emotional_range": ["沉思", "激动", "忧虑"],
                "social_tendencies": ["教导", "预言", "隐居"]
            },
            {
                "type": "农民",
                "personality": ["朴实", "勤劳", "保守"],
                "background": "土地的耕种者",
                "scenarios": ["农田", "村庄", "市场"],
                "dialogue_style": "简单直白",
                "culture": "农耕文化",
                "knowledge_domains": ["农业", "天气", "作物"],
                "emotional_range": ["满足", "担忧", "希望"],
                "social_tendencies": ["合作", "传统", "家庭"]
            }
        ]
    
    async def generate_all_content(self, clusters: List[Dict[str, Any]], npc_types: List[Dict[str, Any]]):
        """生成所有内容"""
        print(f"开始批量生成 {len(clusters)} 个集群和 {len(npc_types)} 种NPC类型的内容...")
        
        # 创建输出目录
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = Path("generated_content") / f"batch_{timestamp}"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. 生成所有集群的叙事内容
        print("\n=== 生成集群叙事内容 ===")
        narratives = {}
        for cluster in clusters:
            print(f"正在生成集群 {cluster['id']} 的叙事内容...")
            narrative = await self.generator.generate_cluster_narrative(cluster)
            narratives[cluster['id']] = narrative
            
            # 保存单个集群叙事
            with open(output_dir / f"narrative_{cluster['id']}.json", "w", encoding="utf-8") as f:
                json.dump(narrative, f, ensure_ascii=False, indent=2)
        
        # 2. 生成所有集群的文化包
        print("\n=== 生成集群文化包 ===")
        culture_packs = {}
        for cluster in clusters:
            print(f"正在生成集群 {cluster['id']} 的文化包...")
            culture_pack = await self.generator.generate_culture_pack(cluster)
            culture_packs[cluster['id']] = culture_pack
            
            # 保存单个集群文化包
            with open(output_dir / f"culture_{cluster['id']}.json", "w", encoding="utf-8") as f:
                json.dump(culture_pack, f, ensure_ascii=False, indent=2)
        
        # 3. 生成所有NPC类型的对话模板
        print("\n=== 生成NPC对话模板 ===")
        npc_templates = await self.generator.generate_npc_templates(npc_types)
        
        # 保存NPC模板
        with open(output_dir / "npc_templates.json", "w", encoding="utf-8") as f:
            json.dump(npc_templates, f, ensure_ascii=False, indent=2)
        
        # 4. 生成汇总报告
        report = {
            "timestamp": timestamp,
            "generation_summary": {
                "clusters_processed": len(clusters),
                "npc_types_processed": len(npc_types),
                "narratives_generated": len(narratives),
                "culture_packs_generated": len(culture_packs),
                "npc_template_sets_generated": len(npc_templates)
            },
            "quality_metrics": {
                "narratives_success": sum(1 for n in narratives.values() if n.get("status") != "parse_error"),
                "culture_packs_success": sum(1 for c in culture_packs.values() if c.get("status") != "parse_error"),
                "templates_success": sum(1 for t in npc_templates.values() if t.get("status") != "parse_error")
            },
            "content_index": {
                "clusters": list(clusters.keys()) if isinstance(clusters, dict) else [c["id"] for c in clusters],
                "npc_types": list(npc_templates.keys())
            }
        }
        
        with open(output_dir / "generation_summary.json", "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"\n批量生成完成！")
        print(f"输出目录: {output_dir}")
        print(f"生成报告: {report['generation_summary']}")
        
        return output_dir
    
    async def generate_partial_content(self, cluster_ids: List[str] = None, npc_types: List[str] = None):
        """生成部分内容"""
        clusters = self.load_cluster_data()
        npc_types_data = self.load_npc_types()
        
        # 过滤需要生成的内容
        if cluster_ids:
            clusters = [c for c in clusters if c["id"] in cluster_ids]
        
        if npc_types:
            npc_types_data = [n for n in npc_types_data if n["type"] in npc_types]
        
        return await self.generate_all_content(clusters, npc_types_data)

async def main():
    """主函数"""
    import os
    from llm_generator import load_config
    
    # 加载配置
    config = load_config()
    
    # 创建批量生成器
    batch_gen = BatchGenerator(config)
    
    # 加载数据
    clusters = batch_gen.load_cluster_data()
    npc_types = batch_gen.load_npc_types()
    
    # 执行批量生成
    output_dir = await batch_gen.generate_all_content(clusters, npc_types)
    
    print(f"\n生成的内容保存在: {output_dir}")

if __name__ == "__main__":
    asyncio.run(main())