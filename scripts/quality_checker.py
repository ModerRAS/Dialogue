#!/usr/bin/env python3
"""
质量检查和验证模块
"""

import json
import re
import logging
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class QualityIssue:
    """质量问题"""
    severity: str  # "high", "medium", "low"
    type: str  # "format", "content", "logic", "culture"
    description: str
    location: str
    suggestion: str

@dataclass
class ValidationResult:
    """验证结果"""
    content_type: str
    content_id: str
    quality_score: float
    issues: List[QualityIssue]
    passed: bool
    recommendations: List[str]

class QualityChecker:
    """质量检查器"""
    
    def __init__(self):
        self.rules = self.load_validation_rules()
    
    def load_validation_rules(self) -> Dict[str, Any]:
        """加载验证规则"""
        return {
            "narrative": {
                "required_fields": ["cluster_id", "quarter_events"],
                "event_fields": ["week", "event_name", "description", "impact"],
                "week_range": (1, 13),
                "min_events": 3,
                "max_events": 5
            },
            "culture": {
                "required_fields": ["cluster_id"],
                "min_values": 3,
                "max_values": 5,
                "required_sections": ["core_values", "religion", "customs"]
            },
            "npc_template": {
                "required_fields": ["npc_type", "templates"],
                "required_templates": ["greeting", "chat", "quest", "emotion"],
                "min_dialogue_per_template": 1
            }
        }
    
    def validate_json_format(self, content: str, content_type: str) -> Tuple[bool, List[QualityIssue]]:
        """验证JSON格式"""
        issues = []
        
        try:
            data = json.loads(content)
            
            # 检查必需字段
            rules = self.rules.get(content_type, {})
            required_fields = rules.get("required_fields", [])
            
            for field in required_fields:
                if field not in data:
                    issues.append(QualityIssue(
                        severity="high",
                        type="format",
                        description=f"缺少必需字段: {field}",
                        location="root",
                        suggestion=f"添加 {field} 字段"
                    ))
            
            return len(issues) == 0, issues
            
        except json.JSONDecodeError as e:
            issues.append(QualityIssue(
                severity="high",
                type="format",
                description=f"JSON格式错误: {str(e)}",
                location="整体",
                suggestion="检查JSON语法，确保引号、括号匹配"
            ))
            return False, issues
    
    def validate_narrative_content(self, data: Dict[str, Any]) -> List[QualityIssue]:
        """验证叙事内容"""
        issues = []
        
        # 检查事件数量
        events = data.get("quarter_events", [])
        rules = self.rules["narrative"]
        
        if len(events) < rules["min_events"]:
            issues.append(QualityIssue(
                severity="medium",
                type="content",
                description=f"事件数量不足: {len(events)} < {rules['min_events']}",
                location="quarter_events",
                suggestion=f"添加至少 {rules['min_events']} 个事件"
            ))
        
        if len(events) > rules["max_events"]:
            issues.append(QualityIssue(
                severity="low",
                type="content",
                description=f"事件数量过多: {len(events)} > {rules['max_events']}",
                location="quarter_events",
                suggestion=f"减少事件数量到 {rules['max_events']} 个以内"
            ))
        
        # 检查每个事件
        for i, event in enumerate(events):
            # 检查必需字段
            for field in rules["event_fields"]:
                if field not in event:
                    issues.append(QualityIssue(
                        severity="high",
                        type="format",
                        description=f"事件 {i+1} 缺少字段: {field}",
                        location=f"quarter_events[{i}]",
                        suggestion=f"添加 {field} 字段"
                    ))
            
            # 检查周数范围
            week = event.get("week", 0)
            if not (rules["week_range"][0] <= week <= rules["week_range"][1]):
                issues.append(QualityIssue(
                    severity="medium",
                    type="logic",
                    description=f"事件 {i+1} 的周数超出范围: {week}",
                    location=f"quarter_events[{i}].week",
                    suggestion=f"将周数设置为 {rules['week_range'][0]}-{rules['week_range'][1]} 之间"
                ))
            
            # 检查描述长度
            description = event.get("description", "")
            if len(description) < 20:
                issues.append(QualityIssue(
                    severity="low",
                    type="content",
                    description=f"事件 {i+1} 的描述过于简短",
                    location=f"quarter_events[{i}].description",
                    suggestion="添加更详细的事件描述"
                ))
        
        return issues
    
    def validate_culture_content(self, data: Dict[str, Any]) -> List[QualityIssue]:
        """验证文化包内容"""
        issues = []
        rules = self.rules["culture"]
        
        # 检查必需部分
        for section in rules["required_sections"]:
            if section not in data:
                issues.append(QualityIssue(
                    severity="high",
                    type="format",
                    description=f"缺少必需部分: {section}",
                    location="root",
                    suggestion=f"添加 {section} 部分"
                ))
        
        # 检查核心价值观数量
        core_values = data.get("core_values", [])
        if len(core_values) < rules["min_values"]:
            issues.append(QualityIssue(
                severity="medium",
                type="content",
                description=f"核心价值观数量不足: {len(core_values)} < {rules['min_values']}",
                location="core_values",
                suggestion=f"添加至少 {rules['min_values']} 个核心价值观"
            ))
        
        if len(core_values) > rules["max_values"]:
            issues.append(QualityIssue(
                severity="low",
                type="content",
                description=f"核心价值观数量过多: {len(core_values)} > {rules['max_values']}",
                location="core_values",
                suggestion=f"减少核心价值观数量到 {rules['max_values']} 个以内"
            ))
        
        # 检查每个价值观的完整性
        for i, value in enumerate(core_values):
            if isinstance(value, dict):
                required_subfields = ["value", "description"]
                for field in required_subfields:
                    if field not in value:
                        issues.append(QualityIssue(
                            severity="medium",
                            type="format",
                            description=f"价值观 {i+1} 缺少字段: {field}",
                            location=f"core_values[{i}]",
                            suggestion=f"添加 {field} 字段"
                        ))
        
        return issues
    
    def validate_npc_template(self, data: Dict[str, Any]) -> List[QualityIssue]:
        """验证NPC模板"""
        issues = []
        rules = self.rules["npc_template"]
        
        # 检查模板部分
        templates = data.get("templates", {})
        for template_type in rules["required_templates"]:
            if template_type not in templates:
                issues.append(QualityIssue(
                    severity="high",
                    type="format",
                    description=f"缺少必需模板: {template_type}",
                    location="templates",
                    suggestion=f"添加 {template_type} 模板"
                ))
            
            # 检查模板内容
            elif template_type in templates:
                template_content = templates[template_type]
                if len(template_content) < rules["min_dialogue_per_template"]:
                    issues.append(QualityIssue(
                        severity="medium",
                        type="content",
                        description=f"{template_type} 模板内容不足",
                        location=f"templates.{template_type}",
                        suggestion=f"添加至少 {rules['min_dialogue_per_template']} 条对话"
                    ))
        
        return issues
    
    def check_content_consistency(self, content_collection: Dict[str, Any]) -> List[QualityIssue]:
        """检查内容一致性"""
        issues = []
        
        # 检查集群ID一致性
        cluster_ids = set()
        for content_type, items in content_collection.items():
            if isinstance(items, dict):
                for item_id, item in items.items():
                    if isinstance(item, dict) and "cluster_id" in item:
                        cluster_ids.add(item["cluster_id"])
        
        # 这里可以添加更多一致性检查逻辑
        
        return issues
    
    def calculate_quality_score(self, issues: List[QualityIssue]) -> float:
        """计算质量分数"""
        if not issues:
            return 10.0
        
        # 根据问题严重程度扣分
        deductions = {
            "high": 3.0,
            "medium": 1.5,
            "low": 0.5
        }
        
        total_deduction = sum(deductions[issue.severity] for issue in issues)
        score = max(0, 10 - total_deduction)
        
        return round(score, 1)
    
    def validate_content(self, content: str, content_type: str, content_id: str) -> ValidationResult:
        """验证内容"""
        all_issues = []
        
        # 1. 验证JSON格式
        format_valid, format_issues = self.validate_json_format(content, content_type)
        all_issues.extend(format_issues)
        
        if not format_valid:
            return ValidationResult(
                content_type=content_type,
                content_id=content_id,
                quality_score=0,
                issues=all_issues,
                passed=False,
                recommendations=["修复JSON格式错误"]
            )
        
        # 2. 解析内容并验证具体规则
        try:
            data = json.loads(content)
            
            if content_type == "narrative":
                content_issues = self.validate_narrative_content(data)
            elif content_type == "culture":
                content_issues = self.validate_culture_content(data)
            elif content_type == "npc_template":
                content_issues = self.validate_npc_template(data)
            else:
                content_issues = []
            
            all_issues.extend(content_issues)
            
        except Exception as e:
            all_issues.append(QualityIssue(
                severity="high",
                type="format",
                description=f"内容解析错误: {str(e)}",
                location="整体",
                suggestion="检查内容格式"
            ))
        
        # 计算质量分数
        quality_score = self.calculate_quality_score(all_issues)
        
        # 生成建议
        recommendations = []
        if quality_score < 7:
            recommendations.append("建议重新生成内容")
        
        for issue in all_issues:
            if issue.severity == "high":
                recommendations.append(f"必须修复: {issue.description}")
        
        return ValidationResult(
            content_type=content_type,
            content_id=content_id,
            quality_score=quality_score,
            issues=all_issues,
            passed=quality_score >= 7,
            recommendations=recommendations
        )

class QualityReportGenerator:
    """质量报告生成器"""
    
    def __init__(self):
        self.checker = QualityChecker()
    
    def generate_batch_report(self, batch_dir: Path) -> Dict[str, Any]:
        """生成批量质量报告"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "batch_directory": str(batch_dir),
            "summary": {
                "total_files": 0,
                "passed": 0,
                "failed": 0,
                "average_score": 0
            },
            "file_results": [],
            "common_issues": {},
            "recommendations": []
        }
        
        # 查找所有JSON文件
        json_files = list(batch_dir.glob("*.json"))
        report["summary"]["total_files"] = len(json_files)
        
        scores = []
        
        for json_file in json_files:
            # 确定内容类型
            content_type = self.determine_content_type(json_file.name)
            
            # 读取并验证内容
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                result = self.checker.validate_content(
                    content, 
                    content_type, 
                    json_file.stem
                )
                
                file_result = {
                    "filename": json_file.name,
                    "content_type": content_type,
                    "quality_score": result.quality_score,
                    "passed": result.passed,
                    "issues_count": len(result.issues)
                }
                
                report["file_results"].append(file_result)
                scores.append(result.quality_score)
                
                if result.passed:
                    report["summary"]["passed"] += 1
                else:
                    report["summary"]["failed"] += 1
                
                # 统计常见问题
                for issue in result.issues:
                    issue_key = f"{issue.type}:{issue.description}"
                    report["common_issues"][issue_key] = report["common_issues"].get(issue_key, 0) + 1
                
            except Exception as e:
                logger.error(f"验证文件 {json_file} 时出错: {e}")
        
        # 计算平均分
        if scores:
            report["summary"]["average_score"] = round(sum(scores) / len(scores), 2)
        
        # 生成总体建议
        report["recommendations"] = self.generate_overall_recommendations(report)
        
        return report
    
    def determine_content_type(self, filename: str) -> str:
        """根据文件名确定内容类型"""
        if "narrative" in filename:
            return "narrative"
        elif "culture" in filename:
            return "culture"
        elif "npc" in filename or "template" in filename:
            return "npc_template"
        else:
            return "unknown"
    
    def generate_overall_recommendations(self, report: Dict[str, Any]) -> List[str]:
        """生成总体建议"""
        recommendations = []
        
        # 基于平均分的建议
        avg_score = report["summary"]["average_score"]
        if avg_score < 5:
            recommendations.append("整体质量较低，建议检查生成参数并重新生成")
        elif avg_score < 7:
            recommendations.append("整体质量中等，建议优化提示词模板")
        else:
            recommendations.append("整体质量良好，可以微调细节")
        
        # 基于通过率的建议
        pass_rate = report["summary"]["passed"] / report["summary"]["total_files"]
        if pass_rate < 0.5:
            recommendations.append("通过率较低，建议检查API响应和解析逻辑")
        
        # 基于常见问题的建议
        top_issues = sorted(report["common_issues"].items(), key=lambda x: x[1], reverse=True)[:3]
        if top_issues:
            recommendations.append(f"最常见的问题: {top_issues[0][0]}")
        
        return recommendations

# 使用示例
if __name__ == "__main__":
    # 示例：验证单个内容
    checker = QualityChecker()
    
    sample_content = '''
    {
      "cluster_id": "test_cluster",
      "quarter_events": [
        {
          "week": 1,
          "event_name": "测试事件",
          "description": "这是一个测试事件描述",
          "impact": "测试影响"
        }
      ]
    }
    '''
    
    result = checker.validate_content(sample_content, "narrative", "test")
    print(f"质量分数: {result.quality_score}")
    print(f"通过: {result.passed}")
    print(f"问题数量: {len(result.issues)}")