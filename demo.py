#!/usr/bin/env python3
"""
演示脚本 - 展示对话系统生成功能
使用模拟数据展示系统流程
"""

import json
import time
from datetime import datetime
from pathlib import Path

def create_demo_narrative():
    """创建演示叙事内容"""
    return {
        "cluster_id": "cluster_mountain_01",
        "season": "春季",
        "quarter_events": [
            {
                "week": 1,
                "event_name": "春季迁徙",
                "description": "山民们赶着牲畜从冬季营地转移到春季牧场",
                "impact": "整个集群的活动范围改变",
                "npc_participation": ["牧民", "猎人", "村长"],
                "player_actions": ["帮助迁徙", "护卫队伍", "寻找走失的牲畜"]
            },
            {
                "week": 3,
                "event_name": "山神祭祀",
                "description": "祭祀山神，保佑春季平安",
                "impact": "提升集群凝聚力",
                "npc_participation": ["巫师", "村长", "所有村民"],
                "player_actions": ["参加祭祀", "准备祭品", "学习祭祀仪式"]
            },
            {
                "week": 6,
                "event_name": "幼崽诞生季",
                "description": "春季出生的牲畜幼崽需要特别照顾",
                "impact": "增加劳动力需求",
                "npc_participation": ["牧民", "医生", "孩子"],
                "player_actions": ["照顾幼崽", "治疗病弱幼崽", "建造畜栏"]
            },
            {
                "week": 9,
                "event_name": "春季贸易",
                "description": "与低地商人进行春季贸易",
                "impact": "获得稀缺物资",
                "npc_participation": ["商人", "村长", "手工艺人"],
                "player_actions": ["交易物品", "护卫商队", "获取情报"]
            }
        ]
    }

def create_demo_culture():
    """创建演示文化包"""
    return {
        "cluster_id": "cluster_mountain_01",
        "core_values": [
            {
                "value": "团结互助",
                "description": "山民们必须团结一致才能在严酷环境中生存",
                "manifestation": "共同劳动、分享食物、集体决策"
            },
            {
                "value": "敬畏自然",
                "description": "对自然力量保持敬畏之心",
                "manifestation": "祭祀仪式、可持续狩猎、保护环境"
            },
            {
                "value": "传统传承",
                "description": "重视祖先智慧和传统技艺",
                "manifestation": "口述历史、师徒制、节日庆典"
            },
            {
                "value": "勇敢坚韧",
                "description": "面对困难时保持勇气和坚韧",
                "manifestation": "狩猎挑战、天气考验、防御野兽"
            }
        ],
        "religion": {
            "name": "山神信仰",
            "beliefs": ["山是活的生命体", "祖先灵魂居住在山中", "万物有灵"],
            "practices": ["祭祀仪式", "萨满舞蹈", "占卜预言"],
            "deities": ["山神爷爷", "风婆婆", "雨神姐姐"]
        },
        "social_structure": {
            "hierarchy": "村长-长老-普通村民",
            "family_unit": "扩展家庭",
            "governance": "长老议事会"
        },
        "symbols": [
            {
                "symbol": "雪山鹰",
                "meaning": "自由与力量",
                "usage": "部落图腾、战旗、首饰"
            },
            {
                "symbol": "牦牛",
                "meaning": "财富与生存",
                "usage": "祭祀、货币、食物来源"
            }
        ]
    }

def create_demo_npc_templates():
    """创建演示NPC模板"""
    return {
        "村长": {
            "npc_type": "村长",
            "personality_traits": ["威严", "睿智", "公正"],
            "dialogue_style": "正式而亲切",
            "templates": {
                "greeting": [
                    {
                        "trigger": "初次见面",
                        "text": "欢迎你，外乡人。我是这个村庄的村长。",
                        "responses": ["问候村长", "询问村庄情况", "请求帮助"],
                        "cultural_note": "村长会使用传统问候语，体现对客人的尊重"
                    },
                    {
                        "trigger": "再次见面",
                        "text": "啊，是你回来了。村里最近有些变化，你想听听吗？",
                        "responses": ["询问变化", "分享见闻", "接受任务"],
                        "cultural_note": "显示村长记得玩家，体现山民的重情重义"
                    }
                ],
                "chat": [
                    {
                        "topic": "村庄历史",
                        "opening": "我们的村庄已经在这座山上存在了十几代...",
                        "branches": [
                            {
                                "player_response": "为什么要选择在这里建村？",
                                "npc_reply": "因为这里有神山庇护，而且视野开阔，可以提前发现危险。",
                                "mood_change": "满意"
                            },
                            {
                                "player_response": "村里有多少人？",
                                "npc_reply": "加上附近的几个牧场，大约有一千二百人。",
                                "mood_change": "平静"
                            }
                        ]
                    }
                ],
                "quest": [
                    {
                        "quest_type": "救援任务",
                        "offer": "有猎人没有按时回来，我担心他在山里出了事。",
                        "acceptance": "谢谢你愿意帮忙。带上这个信号弹，遇到危险就放。",
                        "rejection": "我理解，山路确实危险。我会派人继续寻找。",
                        "progress_updates": ["找到了猎人的足迹", "听到野兽吼叫", "发现受伤的猎人"],
                        "completion": "你救回了我们的猎人！这是全村的心意。"
                    }
                ]
            }
        }
    }

def run_demo():
    """运行演示"""
    print("🎭 对话系统生成演示")
    print("=" * 50)
    
    # 创建输出目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path("demo_output") / f"demo_{timestamp}"
    output_dir.mkdir(parents=True)
    
    print(f"📁 演示输出目录: {output_dir}")
    
    # 生成内容
    print("\n📝 生成集群叙事内容...")
    narrative = create_demo_narrative()
    with open(output_dir / "narrative_demo.json", "w", encoding="utf-8") as f:
        json.dump(narrative, f, ensure_ascii=False, indent=2)
    print("✅ 叙事内容已生成")
    
    print("\n🏛️ 生成文化包...")
    culture = create_demo_culture()
    with open(output_dir / "culture_demo.json", "w", encoding="utf-8") as f:
        json.dump(culture, f, ensure_ascii=False, indent=2)
    print("✅ 文化包已生成")
    
    print("\n💬 生成NPC对话模板...")
    npc_templates = create_demo_npc_templates()
    with open(output_dir / "npc_templates_demo.json", "w", encoding="utf-8") as f:
        json.dump(npc_templates, f, ensure_ascii=False, indent=2)
    print("✅ NPC模板已生成")
    
    # 生成报告
    report = {
        "demo_info": {
            "timestamp": timestamp,
            "version": "演示版本 1.0",
            "note": "这是使用模拟数据的演示，展示系统功能"
        },
        "generated_content": {
            "narrative_events": len(narrative["quarter_events"]),
            "culture_values": len(culture["core_values"]),
            "npc_types": len(npc_templates)
        },
        "features": [
            "✨ 自动生成集群叙事时间线",
            "🎭 创建完整的文化体系",
            "💬 生成多样化的NPC对话",
            "🔍 内置质量检查机制",
            "📊 详细的生成报告"
        ]
    }
    
    with open(output_dir / "demo_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    
    print("\n📊 生成演示报告...")
    
    # 展示内容预览
    print("\n📋 内容预览:")
    print(f"\n🎬 叙事事件 ({len(narrative['quarter_events'])}个):")
    for event in narrative["quarter_events"][:2]:
        print(f"   - 第{event['week']}周: {event['event_name']}")
    
    print(f"\n🏛️ 核心价值观 ({len(culture['core_values'])}个):")
    for value in culture["core_values"][:2]:
        print(f"   - {value['value']}: {value['description'][:30]}...")
    
    print(f"\n💬 NPC模板 ({len(npc_templates)}种):")
    for npc_type_name, npc_data in npc_templates.items():
        templates = npc_data["templates"]
        print(f"   - {npc_type_name}: {len(templates)}类对话模板")
    
    print("\n🎉 演示完成！")
    print(f"📂 所有文件保存在: {output_dir}")
    print("\n💡 实际使用时，系统会：")
    print("   1. 通过LLM API自动生成内容")
    print("   2. 进行质量检查和验证")
    print("   3. 支持批量处理多个集群")
    print("   4. 生成详细的质量报告")

if __name__ == "__main__":
    run_demo()