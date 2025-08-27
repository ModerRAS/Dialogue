#!/usr/bin/env python3
"""
文化包生成系统
为4个文化群体创建独特的语言特征
"""

import json
import random
from pathlib import Path
from typing import Dict, List, Any

class CulturePackGenerator:
    def __init__(self):
        self.cultures = [
            {
                "id": 1,
                "name": "Riverside Dwellers",
                "description": "河流居住者，以渔业和贸易为生",
                "clusters": list(range(0, 250)),  # cluster_0 到 cluster_249
                "accent": {
                    "suffix": ["-lah", "-mah", "-wor"],
                    "prefix": ["Aiyah-", "Wah-"],
                    "swear": ["curse the tide", "drown me", "river's wrath"],
                    "greeting": ["River's blessing", "Fair tides", "Flow well"]
                },
                "lexicon": {
                    "money": ["shells", "pearls", "river-gold"],
                    "police": ["tide-watchers", "river-guards", "flow-keepers"],
                    "food": ["river-catch", "tide-fruit", "flow-bread"],
                    "home": ["river-hut", "tide-house", "flow-shelter"],
                    "friend": ["flow-mate", "tide-brother", "river-sister"],
                    "enemy": ["rock-dweller", "dam-builder", "polluter"]
                }
            },
            {
                "id": 2,
                "name": "Mountain Folk",
                "description": "山地居民，坚韧朴实",
                "clusters": list(range(250, 500)),  # cluster_250 到 cluster_499
                "accent": {
                    "suffix": ["-eh", "-aye", "-by"],
                    "prefix": ["Well-", "Aye-"],
                    "swear": ["stone's curse", "mountain's bite", "rock fall"],
                    "greeting": ["Stone solid", "Peak's peace", "Stand firm"]
                },
                "lexicon": {
                    "money": ["stone-coins", "iron-shards", "mountain-gold"],
                    "police": ["rock-guard", "peak-watchers", "stone-keepers"],
                    "food": ["mountain-stew", "hard-bread", "stone-root"],
                    "home": ["stone-house", "rock-shelter", "cave-dwelling"],
                    "friend": ["rock-brother", "stone-sister", "peak-mate"],
                    "enemy": ["valley-dweller", "soft-earth", "wind-rider"]
                }
            },
            {
                "id": 3,
                "name": "Forest People",
                "description": "森林居民，与自然和谐共处",
                "clusters": list(range(500, 750)),  # cluster_500 到 cluster_749
                "accent": {
                    "suffix": ["-nya", "-san", "-len"],
                    "prefix": ["Ah-", "Oh-"],
                    "swear": ["forest's anger", "thorn's curse", "root rot"],
                    "greeting": ["Green grow", "Leaf peace", "Root strong"]
                },
                "lexicon": {
                    "money": ["leaf-coins", "seed-pearls", "forest-gold"],
                    "police": ["leaf-guard", "tree-watchers", "forest-keepers"],
                    "food": ["forest-bounty", "green-gather", "root-harvest"],
                    "home": ["tree-house", "leaf-shelter", "grove-dwelling"],
                    "friend": ["leaf-brother", "root-sister", "branch-mate"],
                    "enemy": ["axe-wielder", "tree-cutter", "burner"]
                }
            },
            {
                "id": 4,
                "name": "Coastal Traders",
                "description": "沿海商人，见多识广",
                "clusters": list(range(750, 1000)),  # cluster_750 到 cluster_999
                "accent": {
                    "suffix": ["-yo", "-san", "-chan"],
                    "prefix": ["Oy-", "Hey-"],
                    "swear": ["tide's curse", "storm's wrath", "siren's call"],
                    "greeting": ["Fair winds", "Good harbor", "Smooth sailing"]
                },
                "lexicon": {
                    "money": ["gold", "silver", "trade-coins"],
                    "police": ["harbor-guard", "tide-watch", "customs"],
                    "food": ["sea-food", "trade-spice", "port-eats"],
                    "home": ["harbor-house", "trade-post", "port-inn"],
                    "friend": ["shipmate", "trade-brother", "port-friend"],
                    "enemy": ["pirate", "smuggler", "cheat"]
                }
            }
        ]
    
    def generate_slang_variations(self, base_culture: Dict) -> Dict[str, List[str]]:
        """生成俚语变化"""
        slang = {
            "greetings": [],
            "farewells": [],
            "agreements": [],
            "disagreements": [],
            "emotions": []
        }
        
        # 根据文化特征生成俚语
        if base_culture["id"] == 1:  # Riverside
            slang.update({
                "greetings": [
                    "Flow been good to ya?",
                    "Tide bring you luck?",
                    "Came up with the current?"
                ],
                "farewells": [
                    "May the tide favor you",
                    "Go with the flow",
                    "Till next tide"
                ]
            })
        elif base_culture["id"] == 2:  # Mountain
            slang.update({
                "greetings": [
                    "Rock steady today?",
                    "Peak treating you well?",
                    "Stand firm, friend"
                ],
                "farewells": [
                    "Keep your feet on stone",
                    "May your path be solid",
                    "Till the stone calls"
                ]
            })
        elif base_culture["id"] == 3:  # Forest
            slang.update({
                "greetings": [
                    "Green be with you",
                    "Roots run deep today?",
                    "Leaves rustling kindly?"
                ],
                "farewells": [
                    "May the forest watch over you",
                    "Walk with the trees",
                    "Till the seeds sprout again"
                ]
            })
        elif base_culture["id"] == 4:  # Coastal
            slang.update({
                "greetings": [
                    "Winds favor your journey?",
                    "Harbor treating you well?",
                    "Sails full today?"
                ],
                "farewells": [
                    "Fair winds and following seas",
                    "May your anchor hold",
                    "Till we meet in port"
                ]
            })
        
        return slang
    
    def generate_proverbs(self, culture: Dict) -> List[str]:
        """生成谚语"""
        proverbs = []
        
        if culture["id"] == 1:  # Riverside
            proverbs.extend([
                "The tide washes away all footprints, but not all memories",
                "A still river runs deep, but a raging one drowns",
                "Follow the current, but know where you're going"
            ])
        elif culture["id"] == 2:  # Mountain
            proverbs.extend([
                "The stone that resists the wind longest becomes the sharpest",
                "Even the highest peak was once a stone",
                "A solid foundation withstands any storm"
            ])
        elif culture["id"] == 3:  # Forest
            proverbs.extend([
                "The strongest tree bends in the wind",
                "Every seed carries the forest within it",
                "The deepest roots are often hidden"
            ])
        elif culture["id"] == 4:  # Coastal
            proverbs.extend([
                "A smooth sea never made a skilled sailor",
                "The best harbor is often the hardest to find",
                "Don't judge a ship by its harbor"
            ])
        
        return proverbs
    
    def generate_culture_pack(self, culture: Dict) -> Dict[str, Any]:
        """生成完整的文化包"""
        # 生成俚语
        slang = self.generate_slang_variations(culture)
        
        # 生成谚语
        proverbs = self.generate_proverbs(culture)
        
        # 生成语法规则
        grammar_rules = {
            "word_order": "SVO",  # 主谓宾
            "question_form": f"Add {culture['accent']['prefix'][0]} to beginning",
            "negation": f"Add 'not' before verb, end with {culture['accent']['suffix'][0]}",
            "possession": f"Use '{culture['accent']['suffix'][0]} after noun'"
        }
        
        # 生成社交习惯
        social_customs = {
            "greeting_protocol": [
                f"Begin with '{culture['accent']['greeting'][0]}'",
                "Inquire about well-being",
                "Comment on relevant environment (river/weather/etc)"
            ],
            "farewell_protocol": [
                "Express well wishes",
                f"Use appropriate farewell from slang list",
                "Mention next meeting"
            ],
            "taboos": [
                "Never insult the core element (river/mountain/forest/sea)",
                "Avoid mentioning rival culture's superiority",
                "Respect elders' speech patterns"
            ]
        }
        
        culture_pack = {
            "pack_id": culture["id"],
            "name": culture["name"],
            "description": culture["description"],
            "clusters": culture["clusters"],
            "accent": culture["accent"],
            "lexicon": culture["lexicon"],
            "slang": slang,
            "proverbs": proverbs,
            "grammar_rules": grammar_rules,
            "social_customs": social_customs,
            "influence_radius": {
                "primary": culture["clusters"],
                "secondary": [],  # 相邻集群
                "tertiary": []     # 影响更远的集群
            }
        }
        
        # 计算影响力
        culture_pack["influence_radius"]["secondary"] = [
            c - 1 if c > 0 else c + 1 
            for c in culture["clusters"]
        ]
        
        return culture_pack
    
    def generate_all_packs(self) -> List[Dict[str, Any]]:
        """生成所有文化包"""
        packs = []
        
        for culture in self.cultures:
            print(f"生成文化包 {culture['id']}: {culture['name']}")
            pack = self.generate_culture_pack(culture)
            packs.append(pack)
        
        return packs
    
    def save_packs(self, packs: List[Dict[str, Any]], output_dir: Path):
        """保存文化包"""
        output_dir.mkdir(parents=True, exist_ok=True)
        
        for pack in packs:
            filename = f"culture_{pack['pack_id']}.json"
            filepath = output_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(pack, f, indent=2, ensure_ascii=False)
            
            print(f"✅ 保存: {filename}")

def main():
    """主函数"""
    generator = CulturePackGenerator()
    output_dir = Path("data/culture")
    
    print("🎭 生成文化包...")
    packs = generator.generate_all_packs()
    
    print(f"\n💾 保存 {len(packs)} 个文化包...")
    generator.save_packs(packs, output_dir)
    
    print("\n📊 文化包分布:")
    for pack in packs:
        print(f"   文化 {pack['pack_id']}: {pack['name']} ({len(pack['clusters'])} 个集群)")
    
    print("\n✅ 文化包生成完成！")

if __name__ == "__main__":
    main()