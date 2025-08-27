#!/usr/bin/env python3
"""
拓扑生成器2运行脚本 - 支持分批生成后500个集群
"""

import sys
import json
from pathlib import Path
from topology_generator2 import TopologyGenerator2

def check_existing_clusters(output_dir: str):
    """检查已存在的集群文件"""
    output_path = Path(output_dir)
    if not output_path.exists():
        return 500  # 从500开始
    
    cluster_files = list(output_path.glob("cluster_*.json"))
    if not cluster_files:
        return 500  # 从500开始
    
    # 找到最大的集群ID
    max_id = 0
    for file in cluster_files:
        try:
            cluster_id = int(file.stem.split("_")[1])
            max_id = max(max_id, cluster_id)
        except (ValueError, IndexError):
            continue
    
    # 如果最大ID小于500，从500开始
    if max_id < 500:
        return 500
    
    return max_id + 1

def generate_next_batch():
    """生成下一批集群"""
    output_dir = "/root/WorkSpace/Sim/Dialogue/data/clusters"
    
    # 检查已生成的集群
    next_id = check_existing_clusters(output_dir)
    total_clusters = 1000
    
    if next_id >= total_clusters:
        print("所有1000个集群已经生成完成！")
        return
    
    print(f"从集群 {next_id} 开始生成")
    
    # 计算批次
    batch_size = 100
    start_batch = (next_id - 500) // batch_size
    total_batches = 5
    
    # 创建生成器
    generator = TopologyGenerator2(start_cluster=500, total_clusters=1000)
    
    # 生成当前批次
    current_batch = start_batch
    start_id = generator.start_cluster + current_batch * batch_size
    
    print(f"\n生成第 {current_batch + 1}/{total_batches} 批 (集群 {start_id}-{start_id + batch_size - 1})...")
    
    generated_files = generator.generate_batch(start_id, batch_size, output_dir)
    
    print(f"第 {current_batch + 1} 批完成！生成了 {len(generated_files)} 个文件")
    
    # 显示进度
    final_count = len(list(Path(output_dir).glob("cluster_*.json")))
    print(f"已生成文件总数: {final_count}/{total_clusters}")
    
    if final_count < total_clusters:
        print("继续运行脚本以生成下一批...")
    else:
        print("🎉 完成！已生成所有1000个集群的拓扑结构")

def generate_all_remaining():
    """一次性生成所有剩余的集群"""
    output_dir = "/root/WorkSpace/Sim/Dialogue/data/clusters"
    
    # 检查已生成的集群
    next_id = check_existing_clusters(output_dir)
    total_clusters = 1000
    
    if next_id >= total_clusters:
        print("所有1000个集群已经生成完成！")
        analyze_final_distribution(output_dir)
        return
    
    print(f"从集群 {next_id} 开始生成，共需生成 {total_clusters - next_id} 个集群")
    
    # 计算批次
    batch_size = 100
    start_batch = (next_id - 500) // batch_size
    total_batches = 5
    
    # 创建生成器
    generator = TopologyGenerator2(start_cluster=500, total_clusters=1000)
    
    # 生成所有剩余批次
    for current_batch in range(start_batch, total_batches):
        start_id = generator.start_cluster + current_batch * batch_size
        
        print(f"\n生成第 {current_batch + 1}/{total_batches} 批 (集群 {start_id}-{start_id + batch_size - 1})...")
        
        generated_files = generator.generate_batch(start_id, batch_size, output_dir)
        
        print(f"第 {current_batch + 1} 批完成！生成了 {len(generated_files)} 个文件")
        
        # 显示进度
        current_count = len(list(Path(output_dir).glob("cluster_*.json")))
        print(f"当前进度: {current_count}/{total_clusters} 个集群")
        
        if current_count >= total_clusters:
            break
    
    # 最终验证
    final_count = len(list(Path(output_dir).glob("cluster_*.json")))
    print(f"\n🎉 完成！已生成所有 {final_count} 个集群的拓扑结构")
    print(f"输出目录: {output_dir}")
    
    if final_count == total_clusters:
        print("✅ 所有1000个集群已成功生成！")
        analyze_final_distribution(output_dir)
    else:
        print(f"⚠️  警告：预期生成 {total_clusters} 个集群，实际生成 {final_count} 个")

def analyze_final_distribution(output_dir):
    """分析最终生成结果的地理分布"""
    from collections import Counter
    
    print("\n📊 最终地理分布分析:")
    
    # 分析前500个集群
    print("\n前500个集群分布:")
    regions_1 = Counter()
    for i in range(500):
        file_path = Path(output_dir) / f'cluster_{i}.json'
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                region = data['geography']['region']
                regions_1[region] += 1
    
    total_1 = sum(regions_1.values())
    print(f"总计: {total_1} 个集群")
    
    for region, count in sorted(regions_1.items()):
        percentage = (count / total_1) * 100
        print(f"  {region}: {count} ({percentage:.1f}%)")
    
    # 分析后500个集群
    print("\n后500个集群分布:")
    regions_2 = Counter()
    for i in range(500, 1000):
        file_path = Path(output_dir) / f'cluster_{i}.json'
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                region = data['geography']['region']
                regions_2[region] += 1
    
    total_2 = sum(regions_2.values())
    print(f"总计: {total_2} 个集群")
    
    for region, count in sorted(regions_2.items()):
        percentage = (count / total_2) * 100
        print(f"  {region}: {count} ({percentage:.1f}%)")
    
    # 预期分布对比（后500个）
    expected = {
        "forest_edge": 0.25,
        "mountain_mines": 0.20,
        "coastal_fishing": 0.20,
        "inland_farms": 0.20,
        "suburban_homes": 0.15
    }
    
    print("\n📈 后500个集群预期分布对比:")
    for region, exp_ratio in expected.items():
        actual_count = regions_2.get(region, 0)
        actual_ratio = actual_count / total_2 if total_2 > 0 else 0
        diff = actual_ratio - exp_ratio
        print(f"  {region}: 预期 {exp_ratio*100:.1f}%, 实际 {actual_ratio*100:.1f}% ({diff:+.1f}%)")

def show_cluster_sample(cluster_id: int = 500):
    """显示集群样本"""
    output_dir = "/root/WorkSpace/Sim/Dialogue/data/clusters"
    cluster_file = Path(output_dir) / f"cluster_{cluster_id}.json"
    
    if not cluster_file.exists():
        print(f"集群 {cluster_id} 不存在")
        return
    
    with open(cluster_file, 'r', encoding='utf-8') as f:
        cluster_data = json.load(f)
    
    print(f"集群 {cluster_id} 结构预览:")
    print(f"- NPC IDs: {cluster_data['npc_ids']}")
    print(f"- 主要区域: {cluster_data['geography']['region']}")
    print(f"- 环境因素: {cluster_data['geography']['environmental_factor']}")
    print(f"- 主要产业: {cluster_data['geography']['primary_industry']}")
    print(f"- 社区风格: {cluster_data['geography']['community_style']}")
    print(f"- 地理权重: {len(cluster_data['geography']['geographic_weights'])} 个区域")
    print(f"- 环境特征: {len(cluster_data['geography']['environmental_features'])} 个组件")
    print(f"- 信息扩散网络: {len(cluster_data['information_diffusion'])} 个组件")
    print(f"- 交通模式: {len(cluster_data['traffic_patterns'])} 种模式")
    print(f"- 内部秘密: {len(cluster_data['internal_secrets'])} 种类型")
    print(f"- 故事节拍: {len(cluster_data['story_beats'])} 个节拍")

def show_status():
    """显示生成状态"""
    output_dir = "/root/WorkSpace/Sim/Dialogue/data/clusters"
    cluster_files = list(Path(output_dir).glob("cluster_*.json"))
    
    if not cluster_files:
        print("尚未生成任何集群文件")
        return
    
    # 统计前500和后500
    first_500 = sum(1 for f in cluster_files if int(f.stem.split('_')[1]) < 500)
    last_500 = sum(1 for f in cluster_files if int(f.stem.split('_')[1]) >= 500)
    
    print(f"已生成集群总数: {len(cluster_files)}/1000")
    print(f"  前500个集群: {first_500}/500")
    print(f"  后500个集群: {last_500}/500")
    
    if first_500 < 500:
        print("⚠️  前500个集群尚未完全生成")
    elif last_500 < 500:
        print("⚠️  后500个集群尚未完全生成")
    else:
        print("✅ 所有集群已完全生成")

def main():
    """主函数"""
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "continue":
            generate_next_batch()
        elif command == "batch":
            generate_all_remaining()
        elif command == "sample":
            cluster_id = int(sys.argv[2]) if len(sys.argv) > 2 else 500
            show_cluster_sample(cluster_id)
        elif command == "status":
            show_status()
        else:
            print("未知命令")
    else:
        print("用法:")
        print("  python run_topology2.py continue   # 继续生成下一批")
        print("  python run_topology2.py batch      # 一次性生成所有剩余集群")
        print("  python run_topology2.py sample [id] # 显示集群样本")
        print("  python run_topology2.py status     # 显示生成状态")

if __name__ == "__main__":
    main()