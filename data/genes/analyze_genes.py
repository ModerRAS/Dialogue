#!/usr/bin/env python3
"""
基因分析脚本
用于分析生成的基因文件的质量和多样性
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Tuple
import struct

def analyze_gene_files():
    """分析所有基因文件"""
    script_dir = Path(__file__).parent
    gene_files = list(script_dir.glob('gene_*.bin'))
    
    if not gene_files:
        print("未找到基因文件")
        return
    
    print(f"分析 {len(gene_files)} 个基因文件...")
    
    # 初始化统计器
    stats = {
        'social_hierarchy': [0] * 5,
        'values': [0] * 4,
        'cultures': [0] * 4,
        'age_groups': [0] * 4,
        'speech_styles': [0] * 5,
        'total_secrets': 0,
        'avg_mood': 0,
        'personality_dims': {
            'openness': [],
            'conscientiousness': [],
            'extraversion': [],
            'agreeableness': [],
            'neuroticism': []
        }
    }
    
    total_mood = 0
    
    # 分析每个基因文件
    for gene_file in sorted(gene_files):
        with open(gene_file, 'rb') as f:
            gene_data = f.read()
        
        if len(gene_data) != 32:
            print(f"警告: {gene_file.name} 长度不正确")
            continue
        
        # H: 社会阶层
        hierarchy = gene_data[0]
        if hierarchy < 5:
            stats['social_hierarchy'][hierarchy] += 1
        
        # V: 价值观
        values = gene_data[1]
        if values < 4:
            stats['values'][values] += 1
        
        # C: 文化
        culture = gene_data[8]
        if culture < 4:
            stats['cultures'][culture] += 1
        
        # A: 年龄组
        age = gene_data[7]
        if age < 4:
            stats['age_groups'][age] += 1
        
        # T: 说话风格
        speech = gene_data[6]
        if speech < 5:
            stats['speech_styles'][speech] += 1
        
        # M: 情绪基线
        mood = gene_data[9]
        total_mood += mood
        
        # S: 秘密掩码
        secret_bytes = gene_data[4:6]
        secret_mask = struct.unpack('<H', secret_bytes)[0]
        stats['total_secrets'] += bin(secret_mask).count('1')
        
        # P: 大五人格
        personality_bytes = gene_data[2:4]
        personality = struct.unpack('<H', personality_bytes)[0]
        
        # 解析每个人格维度（每2位一个维度）
        for i, dim in enumerate(['openness', 'conscientiousness', 'extraversion', 'agreeableness', 'neuroticism']):
            value = (personality >> (i * 2)) & 0x3
            stats['personality_dims'][dim].append(value)
    
    # 计算百分比
    total_genes = len(gene_files)
    
    print("\n" + "="*50)
    print("基因多样性分析报告")
    print("="*50)
    
    print(f"\n📊 社会阶层分布:")
    hierarchy_names = ['贫民', '劳工', '中产', '上层', '贵族']
    for i, (count, name) in enumerate(zip(stats['social_hierarchy'], hierarchy_names)):
        percentage = (count / total_genes) * 100
        print(f"  {name}: {count:4d} ({percentage:5.1f}%)")
    
    print(f"\n🎯 价值观分布:")
    value_names = ['秩序', '自由', '利己', '混沌']
    for i, (count, name) in enumerate(zip(stats['values'], value_names)):
        percentage = (count / total_genes) * 100
        print(f"  {name}: {count:4d} ({percentage:5.1f}%)")
    
    print(f"\n🌍 文化背景分布:")
    culture_names = ['原住民', '移民', '都市', '游牧']
    for i, (count, name) in enumerate(zip(stats['cultures'], culture_names)):
        percentage = (count / total_genes) * 100
        print(f"  {name}: {count:4d} ({percentage:5.1f}%)")
    
    print(f"\n👥 年龄组分布:")
    age_names = ['少年', '青年', '中年', '老年']
    for i, (count, name) in enumerate(zip(stats['age_groups'], age_names)):
        percentage = (count / total_genes) * 100
        print(f"  {name}: {count:4d} ({percentage:5.1f}%)")
    
    print(f"\n💬 说话风格分布:")
    speech_names = ['诗意', '直白', '讽刺', '黑话', '官腔']
    for i, (count, name) in enumerate(zip(stats['speech_styles'], speech_names)):
        percentage = (count / total_genes) * 100
        print(f"  {name}: {count:4d} ({percentage:5.1f}%)")
    
    print(f"\n🎭 大五人格分析:")
    for dim, values in stats['personality_dims'].items():
        avg_value = sum(values) / len(values)
        std_value = (sum((x - avg_value) ** 2 for x in values) / len(values)) ** 0.5
        dim_names = {
            'openness': '开放性',
            'conscientiousness': '尽责性',
            'extraversion': '外向性',
            'agreeableness': '宜人性',
            'neuroticism': '神经质'
        }
        print(f"  {dim_names[dim]}: 平均={avg_value:.2f}, 标准差={std_value:.2f}")
    
    print(f"\n🔍 秘密统计:")
    avg_secrets = stats['total_secrets'] / total_genes
    print(f"  平均每个NPC的秘密数量: {avg_secrets:.2f}")
    
    print(f"\n😊 情绪基线:")
    avg_mood_value = total_mood / total_genes
    mood_mapped = avg_mood_value / 127.5 - 1.0
    print(f"  平均情绪值: {avg_mood_value:.1f} (映射到: {mood_mapped:+.2f})")
    
    print(f"\n📈 质量指标:")
    # 计算熵值（多样性指标）
    def calculate_entropy(distribution):
        entropy = 0
        for count in distribution:
            if count > 0:
                p = count / total_genes
                entropy -= p * (p and __import__('math').log2(p))
        return entropy
    
    hierarchy_entropy = calculate_entropy(stats['social_hierarchy'])
    values_entropy = calculate_entropy(stats['values'])
    culture_entropy = calculate_entropy(stats['cultures'])
    
    print(f"  社会阶层熵值: {hierarchy_entropy:.3f} (越高越多样)")
    print(f"  价值观熵值: {values_entropy:.3f}")
    print(f"  文化熵值: {culture_entropy:.3f}")
    
    print(f"\n✅ 基因质量评估:")
    # 金字塔结构检查
    pyramid_ratio = stats['social_hierarchy'][0] / total_genes
    if 0.35 <= pyramid_ratio <= 0.45:
        print("  ✓ 社会阶层金字塔结构合理")
    else:
        print(f"  ⚠ 社会阶层分布异常 (贫民比例: {pyramid_ratio:.1%})")
    
    # 年龄分布检查
    youth_ratio = stats['age_groups'][1] / total_genes
    if 0.40 <= youth_ratio <= 0.50:
        print("  ✓ 年龄分布符合现实")
    else:
        print(f"  ⚠ 年龄分布异常 (青年比例: {youth_ratio:.1%})")
    
    # 多样性检查
    if hierarchy_entropy > 1.5:
        print("  ✓ 社会阶层多样性良好")
    else:
        print("  ⚠ 社会阶层多样性不足")
    
    print(f"\n🎯 总结:")
    print(f"  总共分析了 {total_genes} 个基因文件")
    print(f"  每个文件32字节，共 {total_genes * 32} 字节数据")
    print(f"  基因生成质量: {'优秀' if all([hierarchy_entropy > 1.5, values_entropy > 1.5, culture_entropy > 1.5]) else '需要改进'}")

if __name__ == '__main__':
    analyze_gene_files()