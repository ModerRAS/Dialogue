#!/usr/bin/env python3
"""
对话模板生成系统
生成22000条多样化的对话模板
"""

import json
import hashlib
import random
from pathlib import Path
from typing import List, Dict, Any

class TemplateForge:
    def __init__(self):
        self.template_types = ["pivot", "daily", "conflict", "secret", "rumor"]
        self.variables = {
            "speaker_name": ["name"],
            "listener_name": ["name"],
            "delta_secret": ["blood_debt", "gambling_debt", "theft", "betrayal", "murder", "fraud", "escape", "revenge"],
            "place": ["riverside", "dock", "market", "tavern", "street", "home", "work", "forest"],
            "relation": ["stranger", "rival", "friend", "family", "lover", "authority", "merchant"],
            "emotion": ["anger", "fear", "joy", "sadness", "surprise", "disgust", "trust"],
            "time_of_day": ["dawn", "morning", "noon", "afternoon", "dusk", "evening", "night", "midnight"],
            "weather": ["sunny", "rainy", "cloudy", "stormy", "foggy", "windy", "snowy"]
        }
        
        # 模板文本模式
        self.template_patterns = {
            "pivot": [
                "{speaker_name} lowers voice: '{secret}... you didn't hear this from me, {listener_name}.'",
                "'{place} changes people,' {speaker_name} mutters, watching {listener_name}.",
                "{speaker_name} pauses dramatically: 'What if I told you about {secret}?'",
                "'Remember {place}?' {speaker_name} asks, eyes narrowing at {listener_name}.",
                "{speaker_name} gestures wildly: 'The {secret} connects everything!'"
            ],
            "daily": [
                "'Another {time_of_day} in {place},' {speaker_name} sighs to {listener_name}.",
                "{speaker_name} nods to {listener_name}: '{weather} weather today, huh?'",
                "'How are things at {place}?' {speaker_name} asks {listener_name}.",
                "{speaker_name} waves: 'Off to {place} again, {listener_name}?'",
                "'Seen any {relation} around?' {speaker_name} questions {listener_name}."
            ],
            "conflict": [
                "'You dare mention {secret}!' {speaker_name} shouts at {listener_name}.",
                "{speaker_name} grabs {listener_name}'s collar: 'Stay out of {place}!'",
                "'This is about {secret}, isn\'t it?' {speaker_name} accuses {listener_name}.",
                "{speaker_name} slams fist: '{place} is MY territory!'",
                "'You\'re just like every other {relation}!' {speaker_name} spits at {listener_name}."
            ],
            "secret": [
                "{speaker_name} whispers: 'I know about the {secret} at {place}.'",
                "'Promise not to tell?' {speaker_name} leans in to {listener_name}.",
                "{speaker_name} checks around: 'The {secret}... it\'s worse than they say.'",
                "'Between us,' {speaker_name} tells {listener_name}, '{secret} was my fault.'",
                "{speaker_name} shudders: 'I saw what happened at {place} that night.'"
            ],
            "rumor": [
                "'They say {secret} is spreading through {place},' {speaker_name} tells {listener_name}.",
                "'Heard a {relation} was asking about {secret},' {speaker_name} mentions.",
                "'Word is {weather} will reveal the {secret},' {speaker_name} speculates.",
                "'At {time_of_day}, they say the {secret} appears,' {speaker_name} shares.",
                "'Everyone\'s talking about {secret} in {place} lately.'"
            ]
        }
        
        # 条件映射
        self.condition_mapping = {
            "pivot": {
                "delta_secret": ["blood_debt", "gambling_debt", "betrayal", "murder"],
                "place": ["riverside", "dock", "market", "tavern"],
                "relation": ["stranger", "rival", "friend"],
                "time_of_day": ["dusk", "evening", "night", "midnight"]
            },
            "daily": {
                "place": ["market", "street", "home", "work"],
                "time_of_day": ["morning", "noon", "afternoon", "dusk"],
                "weather": ["sunny", "cloudy", "rainy"],
                "relation": ["friend", "family", "authority"]
            },
            "conflict": {
                "delta_secret": ["theft", "betrayal", "murder", "revenge"],
                "place": ["dock", "tavern", "street", "forest"],
                "relation": ["rival", "stranger", "authority"],
                "emotion": ["anger", "disgust", "fear"]
            },
            "secret": {
                "delta_secret": ["blood_debt", "fraud", "escape", "betrayal"],
                "place": ["home", "forest", "tavern", "riverside"],
                "relation": ["friend", "family", "lover"],
                "time_of_day": ["night", "midnight", "dawn"]
            },
            "rumor": {
                "delta_secret": ["murder", "fraud", "theft", "escape"],
                "place": ["market", "tavern", "street"],
                "relation": ["stranger", "merchant", "friend"],
                "weather": ["foggy", "stormy", "cloudy"]
            }
        }
    
    def generate_template_id(self, content: str) -> str:
        """生成模板ID"""
        return hashlib.md5(content.encode()).hexdigest()[:8]
    
    def extract_variables(self, text: str) -> List[str]:
        """提取文本中的变量"""
        import re
        return re.findall(r'\{(\w+)\}', text)
    
    def generate_conditions(self, template_type: str, variables: List[str]) -> Dict[str, List[str]]:
        """生成条件"""
        conditions = {}
        type_conditions = self.condition_mapping.get(template_type, {})
        
        for var in variables:
            if var in type_conditions:
                conditions[var] = random.sample(
                    type_conditions[var], 
                    min(3, len(type_conditions[var]))
                )
            elif var in self.variables:
                conditions[var] = random.sample(
                    self.variables[var], 
                    min(3, len(self.variables[var]))
                )
        
        return conditions
    
    def generate_template(self, template_type: str, index: int) -> Dict[str, Any]:
        """生成单个模板"""
        # 选择模式
        pattern = random.choice(self.template_patterns[template_type])
        
        # 替换变量为占位符
        text = pattern
        for var, values in self.variables.items():
            if f"{{{var}}}" in text:
                text = text.replace(f"{{{var}}}", f"{{{var}}}")
        
        # 提取变量
        variables = self.extract_variables(text)
        
        # 生成条件
        conditions = self.generate_conditions(template_type, variables)
        
        # 生成ID
        content = f"{template_type}:{index}:{text}"
        template_id = self.generate_template_id(content)
        
        return {
            "template_id": template_id,
            "type": template_type,
            "text": text,
            "variables": variables,
            "conditions": conditions
        }
    
    def generate_batch(self, batch_size: int, start_index: int = 0) -> List[Dict[str, Any]]:
        """生成一批模板"""
        templates = []
        
        # 确保每种类型都有足够的数量
        type_count = batch_size // len(self.template_types)
        
        for template_type in self.template_types:
            for i in range(type_count):
                template = self.generate_template(template_type, start_index + i)
                templates.append(template)
        
        # 填充剩余数量
        remaining = batch_size - len(templates)
        for i in range(remaining):
            template_type = random.choice(self.template_types)
            template = self.generate_template(template_type, start_index + type_count * len(self.template_types) + i)
            templates.append(template)
        
        return templates
    
    def save_templates(self, templates: List[Dict[str, Any]], output_dir: Path):
        """保存模板文件"""
        output_dir.mkdir(parents=True, exist_ok=True)
        
        for template in templates:
            filename = f"template_{template['template_id']}.json"
            filepath = output_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(template, f, indent=2, ensure_ascii=False)

def main():
    """主函数"""
    forge = TemplateForge()
    output_dir = Path("data/templates")
    
    total_templates = 22000
    batch_size = 500
    num_batches = total_templates // batch_size
    
    print(f"开始生成 {total_templates} 条对话模板...")
    
    for batch_idx in range(num_batches):
        start_idx = batch_idx * batch_size
        templates = forge.generate_batch(batch_size, start_idx)
        forge.save_templates(templates, output_dir)
        
        print(f"已生成批次 {batch_idx + 1}/{num_batches} ({len(templates)} 条模板)")
        
        # 每500条报告一次
        if (batch_idx + 1) % 10 == 0:
            print(f"=== 已完成 {((batch_idx + 1) * batch_size)} 条模板 ===")
    
    print(f"✅ 模板生成完成！共生成 {total_templates} 条模板")

if __name__ == "__main__":
    main()