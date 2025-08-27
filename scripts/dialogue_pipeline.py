#!/usr/bin/env python3
"""
完整的对话系统生成流水线
"""

import os
import sys
import asyncio
import argparse
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime

from batch_generator import BatchGenerator
from quality_checker import QualityReportGenerator
from llm_generator import load_config

class DialoguePipeline:
    """对话系统生成流水线"""
    
    def __init__(self, config_path: str = None):
        self.config = load_config()
        self.batch_gen = BatchGenerator(self.config)
        self.quality_reporter = QualityReportGenerator()
        self.results = {}
    
    async def run_full_pipeline(self, 
                              clusters_file: str = "data/clusters.json",
                              npc_types_file: str = "data/npc_types.json",
                              output_dir: str = None):
        """运行完整流水线"""
        print("🚀 开始对话系统生成流水线...")
        
        # 1. 设置输出目录
        if not output_dir:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_dir = Path("generated_content") / f"pipeline_{timestamp}"
        else:
            output_dir = Path(output_dir)
        
        output_dir.mkdir(parents=True, exist_ok=True)
        print(f"📁 输出目录: {output_dir}")
        
        # 2. 加载数据
        print("\n📖 加载数据...")
        clusters = self.batch_gen.load_cluster_data(clusters_file)
        npc_types = self.batch_gen.load_npc_types(npc_types_file)
        print(f"   - 加载了 {len(clusters)} 个集群")
        print(f"   - 加载了 {len(npc_types)} 种NPC类型")
        
        # 3. 生成内容
        print("\n✍️ 开始生成内容...")
        gen_start = datetime.now()
        
        content_dir = await self.batch_gen.generate_all_content(clusters, npc_types)
        
        gen_end = datetime.now()
        gen_duration = (gen_end - gen_start).total_seconds()
        print(f"⏱️ 内容生成耗时: {gen_duration:.2f} 秒")
        
        # 4. 质量检查
        print("\n🔍 开始质量检查...")
        qc_start = datetime.now()
        
        quality_report = self.quality_reporter.generate_batch_report(content_dir)
        
        qc_end = datetime.now()
        qc_duration = (qc_end - qc_start).total_seconds()
        print(f"⏱️ 质量检查耗时: {qc_duration:.2f} 秒")
        
        # 5. 生成报告
        print("\n📊 生成最终报告...")
        pipeline_report = {
            "pipeline_info": {
                "timestamp": datetime.now().isoformat(),
                "version": "1.0.0",
                "duration": {
                    "generation": gen_duration,
                    "quality_check": qc_duration,
                    "total": gen_duration + qc_duration
                }
            },
            "input_data": {
                "clusters_count": len(clusters),
                "npc_types_count": len(npc_types),
                "clusters_file": clusters_file,
                "npc_types_file": npc_types_file
            },
            "generation_results": {
                "content_directory": str(content_dir),
                "files_generated": len(list(content_dir.glob("*.json")))
            },
            "quality_report": quality_report
        }
        
        # 保存流水线报告
        report_file = output_dir / "pipeline_report.json"
        with open(report_file, "w", encoding="utf-8") as f:
            import json
            json.dump(pipeline_report, f, ensure_ascii=False, indent=2)
        
        # 6. 打印摘要
        self.print_summary(pipeline_report)
        
        # 7. 重新生成失败的内容（可选）
        if quality_report["summary"]["failed"] > 0:
            print(f"\n⚠️ 发现 {quality_report['summary']['failed']} 个文件未通过质量检查")
            retry = input("是否尝试重新生成失败的内容？(y/N): ")
            if retry.lower() == 'y':
                await self.retry_failed_content(pipeline_report, output_dir)
        
        print(f"\n✅ 流水线完成！报告已保存到: {report_file}")
        return pipeline_report
    
    async def retry_failed_content(self, report: Dict[str, Any], output_dir: Path):
        """重新生成失败的内容"""
        print("\n🔄 重新生成失败的内容...")
        
        # 这里可以实现重新生成逻辑
        # 需要解析质量报告，找出失败的原因，并调整参数重新生成
        
        print("🔧 重新生成功能开发中...")
    
    def print_summary(self, report: Dict[str, Any]):
        """打印执行摘要"""
        print("\n" + "="*60)
        print("📋 执行摘要")
        print("="*60)
        
        # 输入数据摘要
        input_data = report["input_data"]
        print(f"\n📥 输入数据:")
        print(f"   - 集群数量: {input_data['clusters_count']}")
        print(f"   - NPC类型数量: {input_data['npc_types_count']}")
        
        # 生成结果摘要
        gen_results = report["generation_results"]
        print(f"\n📤 生成结果:")
        print(f"   - 生成文件数: {gen_results['files_generated']}")
        print(f"   - 输出目录: {gen_results['content_directory']}")
        
        # 质量报告摘要
        quality_summary = report["quality_report"]["summary"]
        print(f"\n🎯 质量检查:")
        print(f"   - 平均分数: {quality_summary['average_score']}/10")
        print(f"   - 通过: {quality_summary['passed']}")
        print(f"   - 失败: {quality_summary['failed']}")
        print(f"   - 通过率: {quality_summary['passed']/quality_summary['total_files']*100:.1f}%")
        
        # 执行时间
        duration = report["pipeline_info"]["duration"]
        print(f"\n⏱️ 执行时间:")
        print(f"   - 内容生成: {duration['generation']:.2f} 秒")
        print(f"   - 质量检查: {duration['quality_check']:.2f} 秒")
        print(f"   - 总耗时: {duration['total']:.2f} 秒")
        
        # 建议
        recommendations = report["quality_report"]["recommendations"]
        if recommendations:
            print(f"\n💡 建议:")
            for rec in recommendations:
                print(f"   - {rec}")
        
        print("\n" + "="*60)

async def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="对话系统生成流水线")
    parser.add_argument("--clusters", type=str, default="data/clusters.json", help="集群数据文件")
    parser.add_argument("--npc-types", type=str, default="data/npc_types.json", help="NPC类型数据文件")
    parser.add_argument("--output", type=str, help="输出目录")
    parser.add_argument("--mode", choices=["full", "generate", "quality"], default="full", help="运行模式")
    
    args = parser.parse_args()
    
    # 创建流水线
    pipeline = DialoguePipeline()
    
    if args.mode == "full":
        # 运行完整流水线
        await pipeline.run_full_pipeline(
            clusters_file=args.clusters,
            npc_types_file=args.npc_types,
            output_dir=args.output
        )
    elif args.mode == "generate":
        # 仅生成内容
        batch_gen = BatchGenerator(pipeline.config)
        clusters = batch_gen.load_cluster_data(args.clusters)
        npc_types = batch_gen.load_npc_types(args.npc_types)
        await batch_gen.generate_all_content(clusters, npc_types)
    elif args.mode == "quality":
        # 仅质量检查
        if not args.output:
            print("错误：质量检查模式需要指定输出目录")
            sys.exit(1)
        
        quality_reporter = QualityReportGenerator()
        report = quality_reporter.generate_batch_report(Path(args.output))
        print(f"质量检查完成，平均分: {report['summary']['average_score']}")

if __name__ == "__main__":
    asyncio.run(main())