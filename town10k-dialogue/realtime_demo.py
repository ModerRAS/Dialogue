#!/usr/bin/env python3
"""
实时对话生成演示
展示NPC之间的动态对话交互
"""

import json
import struct
import random
from pathlib import Path
from typing import Dict, Any, List
from demo import DialogueSystem

class RealTimeDialogue(DialogueSystem):
    def __init__(self):
        super().__init__()
        self.npc_states = {}  # NPC状态缓存
        
    def get_npc_state(self, npc_id: int) -> Dict[str, Any]:
        """获取NPC状态"""
        if npc_id not in self.npc_states:
            gene_data = self.load_gene(npc_id)
            gene_info = self.parse_gene(gene_data)
            
            cluster = self.load_cluster(gene_info["cluster_id"])
            culture_id = self.get_npc_culture(gene_info["cluster_id"])
            culture = self.load_culture(culture_id)
            
            self.npc_states[npc_id] = {
                "id": npc_id,
                "name": f"NPC_{npc_id:05d}",
                "cluster_id": gene_info["cluster_id"],
                "culture": culture,
                "geography": cluster["geography"],
                "current_emotion": random.choice(["happy", "sad", "angry", "fearful", "surprised", "neutral"]),
                "current_location": random.choice(["market", "tavern", "street", "riverside", "dock"]),
                "secrets": random.choice(["blood_debt", "forbidden_love", "gambling_debt", "stolen_goods", "none"]),
                "relationship_with_others": {}
            }
        
        return self.npc_states[npc_id]
    
    def find_matching_template(self, speaker_state: Dict[str, Any], 
                            listener_state: Dict[str, Any], 
                            dialogue_type: str = None) -> Dict[str, Any]:
        """查找匹配的对话模板"""
        # 获取所有模板
        template_files = list(self.templates_dir.glob("template_*.json"))
        
        # 筛选匹配的模板
        matching_templates = []
        
        for file in random.sample(template_files, min(100, len(template_files))):
            with open(file, "r") as f:
                template = json.load(f)
            
            # 如果指定了对话类型，只匹配该类型
            if dialogue_type and template["type"] != dialogue_type:
                continue
            
            # 检查条件
            conditions = template.get("conditions", {})
            match = True
            
            for condition_key, allowed_values in conditions.items():
                if condition_key == "emotion":
                    if speaker_state["current_emotion"] not in allowed_values:
                        match = False
                        break
                elif condition_key == "place":
                    if speaker_state["current_location"] not in allowed_values:
                        match = False
                        break
                elif condition_key == "relation":
                    # 简化的关系检查
                    if not any(rel in allowed_values for rel in ["friend", "stranger", "rival"]):
                        match = False
                        break
                elif condition_key == "delta_secret":
                    if speaker_state["secrets"] not in allowed_values:
                        match = False
                        break
            
            if match:
                matching_templates.append(template)
        
        return random.choice(matching_templates) if matching_templates else None
    
    def generate_dialogue_line(self, speaker_id: int, listener_id: int, 
                             dialogue_type: str = None) -> str:
        """生成一行对话"""
        speaker_state = self.get_npc_state(speaker_id)
        listener_state = self.get_npc_state(listener_id)
        
        # 查找匹配模板
        template = self.find_matching_template(speaker_state, listener_state, dialogue_type)
        
        if not template:
            return f"{speaker_state['name']} (no suitable template found)"
        
        # 处理模板文本
        text = template["text"]
        
        # 应用文化特征
        culture = speaker_state["culture"]
        text = self.apply_culture_to_text(text, culture)
        
        # 替换变量
        text = text.replace("{speaker_name}", speaker_state["name"])
        text = text.replace("{listener_name}", listener_state["name"])
        text = text.replace("{emotion}", speaker_state["current_emotion"])
        text = text.replace("{place}", speaker_state["current_location"])
        text = text.replace("{time}", random.choice(["morning", "afternoon", "evening", "night"]))
        text = text.replace("{delta_secret}", speaker_state["secrets"])
        
        return text
    
    def simulate_conversation(self, npc_ids: List[int], turns: int = 6):
        """模拟对话"""
        print(f"\n🎬 对话场景: {', '.join([f'NPC_{id:05d}' for id in npc_ids])}")
        print("=" * 60)
        
        # 初始化关系
        for i, npc_id in enumerate(npc_ids):
            state = self.get_npc_state(npc_id)
            for other_id in npc_ids:
                if other_id != npc_id:
                    state["relationship_with_others"][other_id] = random.choice(["friend", "stranger", "rival"])
        
        # 生成对话
        for turn in range(turns):
            speaker_id = npc_ids[turn % len(npc_ids)]
            listener_id = npc_ids[(turn + 1) % len(npc_ids)]
            
            # 根据上下文选择对话类型
            if turn == 0:
                dialogue_type = "greeting"
            elif turn == turns - 1:
                dialogue_type = "farewell"
            else:
                dialogue_type = None
            
            line = self.generate_dialogue_line(speaker_id, listener_id, dialogue_type)
            print(f"{turn + 1}. {line}")
            
            # 随机更新情绪
            if random.random() < 0.3:
                speaker_state = self.get_npc_state(speaker_id)
                speaker_state["current_emotion"] = random.choice(["happy", "sad", "angry", "fearful", "surprised"])

def main():
    """主函数"""
    print("🎭 Town10K 实时对话生成演示")
    print("=" * 60)
    
    system = RealTimeDialogue()
    
    # 场景1: 同一文化背景的对话
    print("\n📍 场景1: 南部文化区 (集群 250-499)")
    system.simulate_conversation([300, 301, 302], turns=6)
    
    # 场景2: 不同文化背景的对话
    print("\n📍 场景2: 跨文化交流")
    system.simulate_conversation([100, 600, 900], turns=8)
    
    # 场景3: 特定地点的对话
    print("\n📍 场景3: 酒馆闲聊")
    # 强制设置地点为酒馆
    for npc_id in [450, 451, 452]:
        state = system.get_npc_state(npc_id)
        state["current_location"] = "tavern"
    
    system.simulate_conversation([450, 451, 452], turns=6)
    
    # 场景4: 紧急情况
    print("\n📍 场景4: 紧急事件")
    # 设置紧急情绪
    for npc_id in [750, 751]:
        state = system.get_npc_state(npc_id)
        state["current_emotion"] = "fearful"
        state["secrets"] = "blood_debt"
    
    system.simulate_conversation([750, 751], turns=4)
    
    print("\n✨ 演示完成！")

if __name__ == "__main__":
    main()