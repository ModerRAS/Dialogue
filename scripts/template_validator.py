#!/usr/bin/env python3
"""
模板验证工具
用于检查人工创作的模板格式和条件一致性
"""

import json
import hashlib
from pathlib import Path
from typing import Dict, List, Any

class TemplateValidator:
    def __init__(self):
        self.valid_types = ["pivot", "daily", "conflict", "secret", "rumor"]
        self.valid_variables = [
            "speaker_name", "listener_name", "delta_secret", "place",
            "relation", "emotion", "time_of_day", "weather"
        ]
        self.gene_fields = {
            "H": list(range(6)),  # 0-5
            "V": list(range(4)),  # 0-3
            "T": list(range(5)),  # 0-4
            "A": list(range(4)),  # 0-3
            "C": list(range(4)),  # 0-4
        }
        self.valid_values = {
            "delta_secret": ["blood_debt", "gambling_debt", "theft", "betrayal", 
                            "murder", "fraud", "escape", "revenge"],
            "place": ["riverside", "dock", "market", "tavern", "street", 
                     "home", "work", "forest", "mountain", "coast"],
            "relation": ["stranger", "rival", "friend", "family", "lover", 
                        "authority", "merchant", "neighbor"],
            "emotion": ["anger", "fear", "joy", "sadness", "surprise", 
                       "disgust", "trust", "anticipation"],
            "time_of_day": ["dawn", "morning", "noon", "afternoon", 
                           "dusk", "evening", "night", "midnight"],
            "weather": ["sunny", "rainy", "cloudy", "stormy", "foggy", 
                       "windy", "snowy", "overcast"]
        }
    
    def generate_template_id(self, content: str) -> str:
        """生成正确的模板ID"""
        return hashlib.md5(content.encode()).hexdigest()[:8]
    
    def extract_variables(self, text: str) -> List[str]:
        """提取文本中的变量"""
        import re
        return re.findall(r'\{(\w+)\}', text)
    
    def validate_template(self, template: Dict[str, Any], filepath: str = "") -> Dict[str, Any]:
        """验证单个模板"""
        errors = []
        warnings = []
        
        # 检查必需字段
        required_fields = ["template_id", "type", "text", "variables", "conditions"]
        for field in required_fields:
            if field not in template:
                errors.append(f"缺少必需字段: {field}")
        
        if errors:
            return {"valid": False, "errors": errors, "warnings": warnings}
        
        # 验证template_id
        content = f"{template['type']}:{template['text']}"
        expected_id = self.generate_template_id(content)
        if template["template_id"] != expected_id:
            warnings.append(f"template_id不正确，应为: {expected_id}")
        
        # 验证type
        if template["type"] not in self.valid_types:
            errors.append(f"无效的type: {template['type']}")
        
        # 验证text
        if not isinstance(template["text"], str) or len(template["text"].strip()) == 0:
            errors.append("text不能为空")
        
        # 验证variables
        if not isinstance(template["variables"], list):
            errors.append("variables必须是数组")
        else:
            extracted_vars = self.extract_variables(template["text"])
            if set(template["variables"]) != set(extracted_vars):
                errors.append(f"variables列表与text中的变量不匹配。text中: {extracted_vars}, variables: {template['variables']}")
            
            for var in template["variables"]:
                if var not in self.valid_variables:
                    errors.append(f"无效的变量: {var}")
        
        # 验证conditions
        if not isinstance(template["conditions"], dict):
            errors.append("conditions必须是对象")
        else:
            for key, values in template["conditions"].items():
                # 检查基因字段
                if key in self.gene_fields:
                    if not isinstance(values, list):
                        errors.append(f"{key}的值必须是数组")
                    else:
                        for v in values:
                            if v not in self.gene_fields[key]:
                                errors.append(f"{key}的值{v}无效，允许范围: {self.gene_fields[key]}")
                
                # 检查其他字段
                elif key in self.valid_values:
                    if not isinstance(values, list):
                        errors.append(f"{key}的值必须是数组")
                    else:
                        for v in values:
                            if v not in self.valid_values[key]:
                                errors.append(f"{key}的值{v}无效，允许值: {self.valid_values[key]}")
                
                # 未知的condition key
                else:
                    warnings.append(f"未知的condition key: {key}")
        
        # 检查条件是否与变量匹配
        for var in template["variables"]:
            if var.replace("delta_", "") not in template["conditions"] and var not in template["conditions"]:
                warnings.append(f"变量{var}在conditions中没有对应限制")
        
        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings,
            "filepath": filepath
        }
    
    def validate_directory(self, template_dir: Path) -> Dict[str, Any]:
        """验证目录下所有模板"""
        results = {
            "total": 0,
            "valid": 0,
            "invalid": 0,
            "errors": [],
            "warnings": [],
            "details": []
        }
        
        template_files = list(template_dir.glob("template_*.json"))
        
        for filepath in template_files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    template = json.load(f)
                
                result = self.validate_template(template, str(filepath))
                results["details"].append(result)
                results["total"] += 1
                
                if result["valid"]:
                    results["valid"] += 1
                else:
                    results["invalid"] += 1
                    results["errors"].extend([f"{filepath}: {e}" for e in result["errors"]])
                
                results["warnings"].extend([f"{filepath}: {w}" for w in result["warnings"]])
                
            except Exception as e:
                results["errors"].append(f"{filepath}: 读取失败 - {str(e)}")
                results["invalid"] += 1
                results["total"] += 1
        
        return results
    
    def create_sample_template(self, template_type: str) -> Dict[str, Any]:
        """创建示例模板"""
        samples = {
            "pivot": {
                "text": "{speaker_name} 压低声音：'关于 {delta_secret} 的事... {listener_name}，我觉得你该知道。'",
                "conditions": {
                    "delta_secret": ["blood_debt", "betrayal"],
                    "relation": ["friend", "family"]
                }
            },
            "daily": {
                "text": "'今天 {weather} 啊，' {speaker_name} 对 {listener_name} 说，'又要去 {place} 了。'",
                "conditions": {
                    "place": ["market", "work"],
                    "weather": ["sunny", "rainy"],
                    "relation": ["friend", "neighbor"]
                }
            },
            "conflict": {
                "text": "{speaker_name} 怒视着 {listener_name}：'{place} 不是你该来的地方！'",
                "conditions": {
                    "place": ["tavern", "forest"],
                    "relation": ["rival", "stranger"],
                    "emotion": ["anger"]
                }
            },
            "secret": {
                "text": "{speaker_name} 环顾四周后轻声说：'我见过那个 {delta_secret}... 在 {place}。'",
                "conditions": {
                    "delta_secret": ["murder", "theft"],
                    "place": ["forest", "riverside"],
                    "relation": ["friend", "lover"]
                }
            },
            "rumor": {
                "text": "'听说了吗？' {speaker_name} 悄悄告诉 {listener_name}，'有人看到 {place} 出现了 {delta_secret} 的迹象。'",
                "conditions": {
                    "place": ["market", "tavern"],
                    "delta_secret": ["ghost", "treasure"],
                    "relation": ["friend", "stranger"]
                }
            }
        }
        
        if template_type not in samples:
            return None
        
        sample = samples[template_type]
        variables = self.extract_variables(sample["text"])
        content = f"{template_type}:{sample['text']}"
        template_id = self.generate_template_id(content)
        
        return {
            "template_id": template_id,
            "type": template_type,
            "text": sample["text"],
            "variables": variables,
            "conditions": sample["conditions"]
        }

def main():
    """主函数"""
    validator = TemplateValidator()
    template_dir = Path("data/templates")
    
    if not template_dir.exists():
        print("❌ templates目录不存在")
        return
    
    print("🔍 验证模板文件...")
    results = validator.validate_directory(template_dir)
    
    print(f"\n📊 验证结果:")
    print(f"   总计: {results['total']}")
    print(f"   有效: {results['valid']}")
    print(f"   无效: {results['invalid']}")
    
    if results["errors"]:
        print(f"\n❌ 错误 ({len(results['errors'])} 个):")
        for error in results["errors"][:10]:  # 只显示前10个
            print(f"   - {error}")
        if len(results["errors"]) > 10:
            print(f"   ... 还有 {len(results['errors']) - 10} 个错误")
    
    if results["warnings"]:
        print(f"\n⚠️  警告 ({len(results['warnings'])} 个):")
        for warning in results["warnings"][:10]:  # 只显示前10个
            print(f"   - {warning}")
        if len(results["warnings"]) > 10:
            print(f"   ... 还有 {len(results['warnings']) - 10} 个警告")
    
    if results["invalid"] == 0:
        print("\n✅ 所有模板格式正确！")

if __name__ == "__main__":
    main()