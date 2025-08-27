#!/usr/bin/env python3
"""
模板创作工作流
帮助创作者高效地创作和管理对话模板
"""

import json
import hashlib
from pathlib import Path
from typing import Dict, List, Any

class TemplateCreator:
    def __init__(self):
        self.template_types = ["pivot", "daily", "conflict", "secret", "rumor"]
        self.valid_variables = [
            "speaker_name", "listener_name", "delta_secret", "place",
            "relation", "emotion", "time_of_day", "weather"
        ]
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
        """生成模板ID"""
        return hashlib.md5(content.encode()).hexdigest()[:8]
    
    def extract_variables(self, text: str) -> List[str]:
        """提取文本中的变量"""
        import re
        return re.findall(r'\{(\w+)\}', text)
    
    def create_template_interactive(self) -> Dict[str, Any]:
        """交互式创建模板"""
        print("\n=== 创建新的对话模板 ===\n")
        
        # 选择类型
        print("选择模板类型:")
        for i, t in enumerate(self.template_types):
            print(f"{i+1}. {t}")
        
        while True:
            try:
                choice = int(input("\n输入编号 (1-5): ")) - 1
                if 0 <= choice < len(self.template_types):
                    template_type = self.template_types[choice]
                    break
                else:
                    print("请输入1-5之间的数字")
            except ValueError:
                print("请输入有效数字")
        
        # 输入对话文本
        print(f"\n创建 {template_type} 类型的对话模板")
        print("可用变量:", ", ".join(self.valid_variables))
        print("示例: {speaker_name} 对 {listener_name} 说: '今天天气真不错'")
        
        while True:
            text = input("\n输入对话文本: ").strip()
            if text:
                # 检查变量
                variables = self.extract_variables(text)
                invalid_vars = [v for v in variables if v not in self.valid_variables]
                if invalid_vars:
                    print(f"❌ 包含无效变量: {', '.join(invalid_vars)}")
                    continue
                break
            else:
                print("❌ 对话文本不能为空")
        
        # 设置条件
        conditions = {}
        print("\n设置条件 (可选，按回车跳过)")
        
        for var in variables:
            if var in self.valid_values:
                print(f"\n{var} 的可选值:")
                values = self.valid_values[var]
                for i, v in enumerate(values):
                    print(f"{i+1}. {v}")
                
                selected = []
                while True:
                    try:
                        choice = input(f"选择 {var} 的值 (输入编号，多个用逗号分隔，回车跳过): ").strip()
                        if not choice:
                            break
                        
                        indices = [int(x.strip())-1 for x in choice.split(',')]
                        if all(0 <= i < len(values) for i in indices):
                            selected = [values[i] for i in indices]
                            break
                        else:
                            print("请输入有效编号")
                    except ValueError:
                        print("请输入数字")
                
                if selected:
                    conditions[var] = selected
        
        # 生成模板ID
        content = f"{template_type}:{text}"
        template_id = self.generate_template_id(content)
        
        template = {
            "template_id": template_id,
            "type": template_type,
            "text": text,
            "variables": variables,
            "conditions": conditions
        }
        
        print("\n=== 模板预览 ===")
        print(json.dumps(template, indent=2, ensure_ascii=False))
        
        # 保存模板
        save = input("\n保存模板? (y/n): ").lower().strip()
        if save == 'y':
            return template
        else:
            return None
    
    def batch_create_templates(self, num_templates: int = 10):
        """批量创建模板"""
        templates = []
        
        print(f"\n=== 批量创建 {num_templates} 个模板 ===")
        
        for i in range(num_templates):
            print(f"\n模板 {i+1}/{num_templates}")
            template = self.create_template_interactive()
            if template:
                templates.append(template)
                
                # 保存到文件
                filename = f"template_{template['template_id']}.json"
                filepath = Path("data/templates") / filename
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(template, f, indent=2, ensure_ascii=False)
                
                print(f"✅ 已保存到: {filename}")
            
            if i < num_templates - 1:
                cont = input("\n继续下一个? (y/n): ").lower().strip()
                if cont != 'y':
                    break
        
        return templates
    
    def create_from_prompt(self, prompt: str, template_type: str) -> Dict[str, Any]:
        """根据提示创建模板"""
        print(f"\n基于提示创建 {template_type} 模板: {prompt}")
        
        # 提取可能的变量
        variables = []
        for var in self.valid_variables:
            if var in prompt.lower():
                variables.append(var)
        
        # 生成对话文本
        print("\n根据提示创作对话文本:")
        print(f"类型: {template_type}")
        print(f"提示: {prompt}")
        print(f"建议包含的变量: {', '.join(variables) if variables else '无'}")
        
        text = input("\n输入对话文本: ").strip()
        if not text:
            return None
        
        # 自动提取变量
        extracted_vars = self.extract_variables(text)
        
        # 生成模板
        content = f"{template_type}:{text}"
        template_id = self.generate_template_id(content)
        
        template = {
            "template_id": template_id,
            "type": template_type,
            "text": text,
            "variables": extracted_vars,
            "conditions": {}
        }
        
        return template
    
    def show_statistics(self):
        """显示模板统计信息"""
        template_dir = Path("data/templates")
        if not template_dir.exists():
            print("❌ templates目录不存在")
            return
        
        template_files = list(template_dir.glob("template_*.json"))
        
        stats = {
            "total": len(template_files),
            "by_type": {t: 0 for t in self.template_types},
            "avg_variables": 0,
            "with_conditions": 0
        }
        
        total_vars = 0
        
        for filepath in template_files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    template = json.load(f)
                
                stats["by_type"][template["type"]] += 1
                total_vars += len(template["variables"])
                
                if template["conditions"]:
                    stats["with_conditions"] += 1
                    
            except Exception as e:
                print(f"❌ 读取 {filepath} 失败: {e}")
        
        if stats["total"] > 0:
            stats["avg_variables"] = total_vars / stats["total"]
        
        print("\n=== 模板统计 ===")
        print(f"总模板数: {stats['total']}")
        print(f"平均变量数: {stats['avg_variables']:.1f}")
        print(f"有条件的模板: {stats['with_conditions']} ({stats['with_conditions']/stats['total']*100:.1f}%)" if stats['total'] > 0 else "")
        print("\n按类型分布:")
        for t, count in stats["by_type"].items():
            print(f"  {t}: {count}")

def main():
    """主函数"""
    creator = TemplateCreator()
    
    while True:
        print("\n=== 对话模板创作工作流 ===")
        print("1. 创建单个模板")
        print("2. 批量创建模板")
        print("3. 查看统计信息")
        print("4. 退出")
        
        choice = input("\n选择操作 (1-4): ").strip()
        
        if choice == "1":
            template = creator.create_template_interactive()
            if template:
                filename = f"template_{template['template_id']}.json"
                filepath = Path("data/templates") / filename
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(template, f, indent=2, ensure_ascii=False)
                
                print(f"✅ 模板已保存到: {filename}")
        
        elif choice == "2":
            try:
                num = int(input("要创建的模板数量: "))
                templates = creator.batch_create_templates(num)
                print(f"\n✅ 成功创建 {len(templates)} 个模板")
            except ValueError:
                print("❌ 请输入有效数字")
        
        elif choice == "3":
            creator.show_statistics()
        
        elif choice == "4":
            print("再见！")
            break
        
        else:
            print("❌ 无效选择")

if __name__ == "__main__":
    main()