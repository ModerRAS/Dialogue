#!/usr/bin/env python3
"""
对话系统自动化生成脚本
使用LLM接口自动生成NPC对话内容
"""

import os
import sys
import json
import asyncio
import argparse
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path
from dataclasses import dataclass, asdict
import logging

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('llm_generator.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class LLMConfig:
    """LLM配置类"""
    api_key: str
    base_url: str
    model: str
    proxy: Optional[str] = None

@dataclass
class ExpertPrompt:
    """专家提示词模板"""
    name: str
    role: str
    expertise: List[str]
    template: str
    examples: List[str]

class LLMGenerator:
    """LLM内容生成器"""
    
    def __init__(self, config: LLMConfig):
        self.config = config
        self.session = None
        self.setup_client()
    
    def setup_client(self):
        """设置HTTP客户端"""
        import httpx
        
        # 设置环境变量中的代理
        if self.config.proxy:
            import os
            os.environ['HTTP_PROXY'] = self.config.proxy
            os.environ['HTTPS_PROXY'] = self.config.proxy
        
        self.session = httpx.Client(
            timeout=60.0,
            headers={
                "x-api-key": self.config.api_key,
                "anthropic-version": "2023-06-01"
            }
        )
    
    async def generate_content(self, prompt: str, max_tokens: int = 4000) -> str:
        """生成内容"""
        try:
            response = self.session.post(
                f"{self.config.base_url}/v1/messages",
                json={
                    "model": self.config.model,
                    "max_tokens": max_tokens,
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("content", [{}])[0].get("text", "")
            else:
                logger.error(f"API请求失败: {response.status_code} - {response.text}")
                return ""
                
        except Exception as e:
            logger.error(f"生成内容时出错: {e}")
            return ""

class DialogueSystemGenerator:
    """对话系统生成器"""
    
    def __init__(self, llm_config: LLMConfig):
        self.llm = LLMGenerator(llm_config)
        self.experts = self.load_expert_prompts()
        self.output_dir = Path("generated_content")
        self.output_dir.mkdir(exist_ok=True)
    
    def load_expert_prompts(self) -> Dict[str, ExpertPrompt]:
        """加载专家提示词模板"""
        experts = {
            "narrative_director": ExpertPrompt(
                name="叙事总监",
                role="负责创建宏观节拍表：季度事件、年度灾难、经济周期",
                expertise=["叙事设计", "世界观构建", "剧情规划"],
                template="""作为叙事总监，请为{cluster_id}集群创建一个季度的宏观节拍表。

集群信息：
- 地理特征：{geography}
- 文化背景：{culture}
- 人口规模：{population}
- 主要产业：{industries}

要求：
1. 包含3-5个重大事件
2. 事件之间要有逻辑联系
3. 体现集群特色
4. 为NPC互动创造机会

输出格式：
```json
{{
  "cluster_id": "{cluster_id}",
  "quarter_events": [
    {{
      "week": 1,
      "event_name": "事件名称",
      "description": "事件描述",
      "impact": "影响范围",
      "npc_participation": ["NPC类型1", "NPC类型2"]
    }}
  ]
}}
```""",
                examples=[]
            ),
            
            "culture_pack_designer": ExpertPrompt(
                name="文化包设计师",
                role="设计集群文化包：价值观、信仰、习俗、禁忌",
                expertise=["文化人类学", "社会学", "宗教研究"],
                template="""作为文化包设计师，请为{cluster_id}集群设计文化包。

集群背景：
- 地理位置：{location}
- 历史渊源：{history}
- 民族构成：{ethnic_groups}
- 自然环境：{environment}

请设计包含以下内容：
1. 核心价值观（3-5个）
2. 宗教信仰
3. 社会习俗
4. 饮食文化
5. 节庆活动
6. 社会禁忌

输出格式：
```json
{{
  "cluster_id": "{cluster_id}",
  "core_values": [],
  "religion": {},
  "customs": [],
  "cuisine": [],
  "festivals": [],
  "taboos": []
}}
```""",
                examples=[]
            ),
            
            "template_writer": ExpertPrompt(
                name="模板撰写师",
                role="编写NPC对话模板和互动脚本",
                expertise=["对话写作", "角色设计", "心理学"],
                template="""作为模板撰写师，请为{npc_type}类型的NPC创建对话模板。

NPC信息：
- 类型：{npc_type}
- 性格特征：{personality}
- 背景：{background}
- 常见场景：{scenarios}

请创建以下模板：
1. 问候语
2. 闲聊话题
3. 任务对话
4. 情感反应
5. 特殊互动

每个模板包含：
- 触发条件
- 对话内容
- 后续选项
- 分支逻辑

输出格式：
```json
{{
  "npc_type": "{npc_type}",
  "templates": {{
    "greeting": [],
    "chat": [],
    "quest": [],
    "emotion": [],
    "special": []
  }}
}}
```""",
                examples=[]
            )
        }
        
        return experts
    
    async def generate_cluster_narrative(self, cluster_info: Dict[str, Any]) -> Dict[str, Any]:
        """生成集群叙事内容"""
        expert = self.experts["narrative_director"]
        
        prompt = expert.template.format(
            cluster_id=cluster_info["id"],
            geography=cluster_info.get("geography", "未知"),
            culture=cluster_info.get("culture", "未知"),
            population=cluster_info.get("population", 1000),
            industries=", ".join(cluster_info.get("industries", ["未知"]))
        ) + "\n\n请直接输出JSON格式，不要包含任何其他文本、代码块标记或说明。"
        
        content = await self.llm.generate_content(prompt)
        
        # 尝试解析JSON
        try:
            # 如果内容被包裹在代码块中，提取JSON
            if "```json" in content:
                # 提取```json和```之间的内容
                start = content.find("```json") + 7
                end = content.find("```", start)
                json_str = content[start:end].strip()
                # 清理可能的转义字符
                json_str = json_str.replace('\n', '')
                return json.loads(json_str)
            elif content.strip().startswith("{") and content.strip().endswith("}"):
                # 直接是JSON格式
                return json.loads(content)
            else:
                # 尝试查找JSON对象
                start = content.find("{")
                end = content.rfind("}") + 1
                if start != -1 and end != 0:
                    json_str = content[start:end]
                    return json.loads(json_str)
                else:
                    raise ValueError("无法找到JSON内容")
        except Exception as e:
            # 如果JSON解析失败，保存原始内容
            return {
                "cluster_id": cluster_info["id"],
                "raw_content": content,
                "status": "parse_error",
                "error": str(e)
            }
    
    async def generate_culture_pack(self, cluster_info: Dict[str, Any]) -> Dict[str, Any]:
        """生成文化包"""
        expert = self.experts["culture_pack_designer"]
        
        prompt = expert.template.format(
            cluster_id=cluster_info["id"],
            location=cluster_info.get("location", "未知"),
            history=cluster_info.get("history", "未知"),
            ethnic_groups=", ".join(cluster_info.get("ethnic_groups", ["未知"])),
            environment=cluster_info.get("environment", "未知")
        ) + "\n\n请直接输出JSON格式，不要包含任何其他文本、代码块标记或说明。"
        
        content = await self.llm.generate_content(prompt)
        
        try:
            # 如果内容被包裹在代码块中，提取JSON
            if "```json" in content:
                # 提取```json和```之间的内容
                start = content.find("```json") + 7
                end = content.find("```", start)
                json_str = content[start:end].strip()
                return json.loads(json_str)
            elif content.strip().startswith("{") and content.strip().endswith("}"):
                # 直接是JSON格式
                return json.loads(content)
            else:
                # 尝试查找JSON对象
                start = content.find("{")
                end = content.rfind("}") + 1
                if start != -1 and end != 0:
                    json_str = content[start:end]
                    return json.loads(json_str)
                else:
                    raise ValueError("无法找到JSON内容")
        except Exception as e:
            return {
                "cluster_id": cluster_info["id"],
                "raw_content": content,
                "status": "parse_error",
                "error": str(e)
            }
    
    async def generate_npc_templates(self, npc_types: List[Dict[str, Any]]) -> Dict[str, Any]:
        """生成NPC模板"""
        expert = self.experts["template_writer"]
        results = {}
        
        for npc_type in npc_types:
            prompt = expert.template.format(
                npc_type=npc_type["type"],
                personality=", ".join(npc_type.get("personality", [])),
                background=npc_type.get("background", "未知"),
                scenarios=", ".join(npc_type.get("scenarios", []))
            ) + "\n\n请直接输出JSON格式，不要包含任何其他文本、代码块标记或说明。"
            
            content = await self.llm.generate_content(prompt)
            
            try:
                # 如果内容被包裹在代码块中，提取JSON
                if "```json" in content:
                    # 提取```json和```之间的内容
                    start = content.find("```json") + 7
                    end = content.find("```", start)
                    json_str = content[start:end].strip()
                    results[npc_type["type"]] = json.loads(json_str)
                elif content.strip().startswith("{") and content.strip().endswith("}"):
                    # 直接是JSON格式
                    results[npc_type["type"]] = json.loads(content)
                else:
                    # 尝试查找JSON对象
                    start = content.find("{")
                    end = content.rfind("}") + 1
                    if start != -1 and end != 0:
                        json_str = content[start:end]
                        results[npc_type["type"]] = json.loads(json_str)
                    else:
                        raise ValueError("无法找到JSON内容")
            except Exception as e:
                results[npc_type["type"]] = {
                    "raw_content": content,
                    "status": "parse_error",
                    "error": str(e)
                }
        
        return results
    
    async def batch_generate(self, clusters: List[Dict[str, Any]], npc_types: List[Dict[str, Any]]):
        """批量生成内容"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        batch_dir = self.output_dir / f"batch_{timestamp}"
        batch_dir.mkdir(exist_ok=True)
        
        logger.info(f"开始批量生成，输出目录：{batch_dir}")
        
        # 生成集群叙事
        narratives = {}
        for cluster in clusters:
            logger.info(f"生成集群 {cluster['id']} 的叙事内容")
            narrative = await self.generate_cluster_narrative(cluster)
            narratives[cluster["id"]] = narrative
        
        # 保存叙事内容
        with open(batch_dir / "narratives.json", "w", encoding="utf-8") as f:
            json.dump(narratives, f, ensure_ascii=False, indent=2)
        
        # 生成文化包
        culture_packs = {}
        for cluster in clusters:
            logger.info(f"生成集群 {cluster['id']} 的文化包")
            culture_pack = await self.generate_culture_pack(cluster)
            culture_packs[cluster["id"]] = culture_pack
        
        # 保存文化包
        with open(batch_dir / "culture_packs.json", "w", encoding="utf-8") as f:
            json.dump(culture_packs, f, ensure_ascii=False, indent=2)
        
        # 生成NPC模板
        logger.info("生成NPC模板")
        npc_templates = await self.generate_npc_templates(npc_types)
        
        # 保存NPC模板
        with open(batch_dir / "npc_templates.json", "w", encoding="utf-8") as f:
            json.dump(npc_templates, f, ensure_ascii=False, indent=2)
        
        # 生成生成报告
        report = {
            "timestamp": timestamp,
            "clusters_processed": len(clusters),
            "npc_types_processed": len(npc_types),
            "narratives_success": sum(1 for n in narratives.values() if n.get("status") != "parse_error"),
            "culture_packs_success": sum(1 for c in culture_packs.values() if c.get("status") != "parse_error"),
            "templates_success": sum(1 for t in npc_templates.values() if t.get("status") != "parse_error")
        }
        
        with open(batch_dir / "generation_report.json", "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        logger.info(f"批量生成完成！报告：{report}")
        return batch_dir

def load_config():
    """加载配置"""
    # 从Claude配置文件读取
    settings_path = Path.home() / ".claude" / "settings.json"
    
    if not settings_path.exists():
        raise ValueError(f"未找到Claude配置文件: {settings_path}")
    
    try:
        with open(settings_path, 'r', encoding='utf-8') as f:
            settings = json.load(f)
        
        # 从env部分获取配置
        env = settings.get("env", {})
        api_key = env.get("ANTHROPIC_API_KEY")
        base_url = env.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com")
        model = env.get("ANTHROPIC_MODEL", "claude-3-sonnet-20240229")
        proxy = env.get("HTTP_PROXY")
        
        if not api_key:
            raise ValueError("在settings.json中未找到ANTHROPIC_API_KEY")
        
        return LLMConfig(
            api_key=api_key,
            base_url=base_url,
            model=model,
            proxy=proxy
        )
        
    except Exception as e:
        raise ValueError(f"读取配置文件失败: {e}")

def load_sample_data():
    """加载示例数据"""
    # 这里可以加载实际的集群和NPC类型数据
    clusters = [
        {
            "id": "cluster_001",
            "geography": "山地森林",
            "culture": "狩猎采集文化",
            "population": 800,
            "industries": ["狩猎", "采集", "手工艺"],
            "location": "北部山区",
            "history": "古老的游猎部落",
            "ethnic_groups": ["山民"],
            "environment": "温带森林"
        }
    ]
    
    npc_types = [
        {
            "type": "猎人",
            "personality": ["勇敢", "耐心", "敏锐"],
            "background": "经验丰富的猎手",
            "scenarios": ["村庄入口", "森林", "酒馆"]
        }
    ]
    
    return clusters, npc_types

async def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="对话系统自动化生成器")
    parser.add_argument("--mode", choices=["batch", "single"], default="batch", help="运行模式")
    parser.add_argument("--cluster", type=str, help="单个集群ID（仅single模式）")
    parser.add_argument("--npc-type", type=str, help="NPC类型（仅single模式）")
    args = parser.parse_args()
    
    try:
        # 加载配置
        config = load_config()
        
        # 创建生成器
        generator = DialogueSystemGenerator(config)
        
        if args.mode == "batch":
            # 批量生成
            clusters, npc_types = load_sample_data()
            await generator.batch_generate(clusters, npc_types)
        else:
            # 单个生成
            # TODO: 实现单个生成逻辑
            logger.info("单个生成模式待实现")
            
    except Exception as e:
        logger.error(f"运行出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())