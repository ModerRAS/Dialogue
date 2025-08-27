#!/usr/bin/env python3
"""
Town10K Dialogue System Demo
演示系统功能
"""

import json
import struct
import random
from pathlib import Path
from typing import Dict, Any, List

class DialogueSystem:
    def __init__(self):
        self.data_dir = Path("data")
        self.genes_dir = self.data_dir / "genes"
        self.clusters_dir = self.data_dir / "clusters"
        self.templates_dir = self.data_dir / "templates"
        self.culture_dir = self.data_dir / "culture"
        
    def load_gene(self, npc_id: int) -> bytes:
        """加载NPC基因数据"""
        gene_file = self.genes_dir / f"gene_{npc_id:05d}.bin"
        with open(gene_file, "rb") as f:
            return f.read()
    
    def parse_gene(self, gene_data: bytes) -> Dict[str, Any]:
        """解析基因数据"""
        return {
            "npc_id": struct.unpack("<H", gene_data[0:2])[0],
            "cluster_id": struct.unpack("<H", gene_data[2:4])[0],
            "traits": gene_data[4:8].hex(),
            "relationships": gene_data[8:16].hex(),
            "story_weights": gene_data[16:32].hex()
        }
    
    def load_cluster(self, cluster_id: int) -> Dict[str, Any]:
        """加载集群数据"""
        # 将集群ID映射到0-999范围
        normalized_id = cluster_id % 1000
        cluster_file = self.clusters_dir / f"cluster_{normalized_id:04d}.json"
        with open(cluster_file, "r") as f:
            return json.load(f)
    
    def load_culture(self, culture_id: int) -> Dict[str, Any]:
        """加载文化包"""
        culture_file = self.culture_dir / f"culture_{culture_id}.json"
        with open(culture_file, "r") as f:
            return json.load(f)
    
    def get_npc_culture(self, cluster_id: int) -> int:
        """根据集群ID获取文化包ID"""
        # 将集群ID映射到0-999范围
        normalized_id = cluster_id % 1000
        if 250 <= normalized_id < 500:
            return 1
        elif 500 <= normalized_id < 750:
            return 2
        elif 750 <= normalized_id < 1000:
            return 3
        else:
            return 4
    
    def load_random_templates(self, count: int = 5) -> List[Dict[str, Any]]:
        """加载随机模板"""
        template_files = list(self.templates_dir.glob("template_*.json"))
        selected = random.sample(template_files, min(count, len(template_files)))
        
        templates = []
        for file in selected:
            with open(file, "r") as f:
                templates.append(json.load(f))
        return templates
    
    def apply_culture_to_text(self, text: str, culture: Dict[str, Any]) -> str:
        """应用文化特征到文本"""
        # 应用口音后缀
        if "{speaker_name}" in text:
            text = text.replace("{speaker_name}", f"Speaker{culture['accent']['suffix']}")
        
        # 应用词汇替换
        for word, replacement in culture["accent"]["word_replacements"].items():
            text = text.replace(f" {word} ", f" {replacement} ")
        
        return text
    
    def generate_dialogue_example(self, npc_id: int) -> Dict[str, Any]:
        """生成对话示例"""
        # 加载NPC基因
        gene_data = self.load_gene(npc_id)
        gene_info = self.parse_gene(gene_data)
        
        # 加载集群
        cluster = self.load_cluster(gene_info["cluster_id"])
        
        # 加载文化
        culture_id = self.get_npc_culture(gene_info["cluster_id"])
        culture = self.load_culture(culture_id)
        
        # 加载随机模板
        templates = self.load_random_templates(3)
        
        # 应用文化特征
        examples = []
        for template in templates:
            processed_text = self.apply_culture_to_text(template["text"], culture)
            examples.append({
                "template_id": template["template_id"],
                "type": template["type"],
                "original_text": template["text"],
                "processed_text": processed_text,
                "conditions": template.get("conditions", {})
            })
        
        return {
            "npc_id": npc_id,
            "cluster_id": gene_info["cluster_id"],
            "culture": culture["culture_name"],
            "geography": cluster["geography"],
            "dialogue_examples": examples,
            "culture_features": {
                "greetings": culture["greetings"][:2],
                "farewells": culture["farewells"][:2],
                "common_phrases": culture["common_phrases"],
                "proverbs": culture["proverbs"][:1]
            }
        }

def main():
    """主函数"""
    print("🎭 Town10K Dialogue System Demo")
    print("=" * 50)
    
    system = DialogueSystem()
    
    # 生成几个NPC的对话示例
    demo_npcs = [0, 100, 500, 750, 999]
    
    for npc_id in demo_npcs:
        print(f"\n👤 NPC {npc_id:05d}")
        print("-" * 30)
        
        example = system.generate_dialogue_example(npc_id)
        
        print(f"集群: {example['cluster_id']:04d}")
        print(f"文化: {example['culture']}")
        print(f"地理: {example['geography']}")
        
        print("\n📝 文化特征:")
        print(f"  问候语: {example['culture_features']['greetings']}")
        print(f"  告别语: {example['culture_features']['farewells']}")
        print(f"  常用短语: {example['culture_features']['common_phrases']}")
        print(f"  谚语: {example['culture_features']['proverbs']}")
        
        print("\n💬 对话示例:")
        for i, dialogue in enumerate(example['dialogue_examples'], 1):
            print(f"  {i}. [{dialogue['type']}] {dialogue['processed_text']}")
            if dialogue['conditions']:
                print(f"     条件: {dialogue['conditions']}")
    
    # 显示系统统计
    print("\n📊 系统统计")
    print("-" * 30)
    
    gene_count = len(list(system.genes_dir.glob("gene_*.bin")))
    cluster_count = len(list(system.clusters_dir.glob("cluster_*.json")))
    template_count = len(list(system.templates_dir.glob("template_*.json")))
    culture_count = len(list(system.culture_dir.glob("culture_*.json")))
    
    print(f"NPC基因: {gene_count:,} 个")
    print(f"集群: {cluster_count:,} 个")
    print(f"对话模板: {template_count:,} 个")
    print(f"文化包: {culture_count} 个")
    
    print("\n✨ 演示完成！")

if __name__ == "__main__":
    main()