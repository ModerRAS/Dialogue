#!/usr/bin/env python3
"""
NPC基因生成器
基于schema.json和mutation_rules.json生成10000个NPC基因文件
确保基因多样性：社会阶层金字塔分布、价值观文化偏重、人格正态分布等
"""

import json
import random
import numpy as np
import os
from pathlib import Path
from typing import Dict, List, Tuple
import struct

class GeneGenerator:
    def __init__(self, schema_path: str, mutation_rules_path: str):
        """初始化基因生成器"""
        with open(schema_path, 'r', encoding='utf-8') as f:
            self.schema = json.load(f)
        
        with open(mutation_rules_path, 'r', encoding='utf-8') as f:
            self.mutation_rules = json.load(f)
        
        # 设置随机种子确保可重现性
        random.seed(42)
        np.random.seed(42)
        
        # 社会阶层金字塔分布权重
        self.hierarchy_weights = [0.40, 0.35, 0.20, 0.04, 0.01]  # 贫民到贵族的金字塔
        
        # 年龄组现实分布
        self.age_weights = [0.18, 0.45, 0.28, 0.09]  # 少年、青年、中年、老年
        
        # 文化背景分布
        self.culture_weights = [0.25, 0.30, 0.35, 0.10]  # 原住民、移民、都市、游牧
        
        # 大五人格的正态分布参数 (均值, 标准差)
        self.personality_params = {
            'openness': (1.5, 0.8),      # 开放性
            'conscientiousness': (1.8, 0.7),  # 尽责性
            'extraversion': (1.5, 0.9),   # 外向性
            'agreeableness': (1.6, 0.8),  # 宜人性
            'neuroticism': (1.4, 0.9)     # 神经质
        }
        
        # 说话风格分布
        self.speech_weights = [0.15, 0.40, 0.20, 0.15, 0.10]  # 诗意、直白、讽刺、黑话、官腔
        
        # 文化-价值观偏重矩阵
        self.culture_value_biases = {
            0: [0.45, 0.15, 0.20, 0.20],  # 原住民：偏重秩序
            1: [0.20, 0.40, 0.25, 0.15],  # 移民：偏重自由
            2: [0.25, 0.30, 0.30, 0.15],  # 都市：平衡偏利己
            3: [0.15, 0.25, 0.20, 0.40]   # 游牧：偏重混沌
        }
        
        # 社会阶层-秘密概率映射
        self.hierarchy_secret_probs = {
            0: 0.15,  # 贫民：秘密较少
            1: 0.25,  # 劳工：中等秘密
            2: 0.35,  # 中产：较多秘密
            3: 0.50,  # 上层：很多秘密
            4: 0.70   # 贵族：最多秘密
        }
        
        # 秘密类型生成概率
        self.secret_generation_probs = {
            0: 0.20,  # 血债
            1: 0.35,  # 欠债
            2: 0.15,  # 身世之谜
            3: 0.25,  # 犯罪记录
            4: 0.08,  # 禁忌知识
            5: 0.18,  # 政治立场
            6: 0.12,  # 宗教信仰
            7: 0.22,  # 家族恩怨
            8: 0.16,  # 背叛历史
            9: 0.06,  # 特殊能力
            10: 0.30, # 财富隐藏
            11: 0.10, # 身份伪装
            12: 0.28, # 心理创伤
            13: 0.18, # 成瘾倾向
            14: 0.12, # 禁忌关系
            15: 0.04  # 命运诅咒
        }
    
    def generate_social_hierarchy(self) -> int:
        """生成社会阶层（金字塔分布）"""
        return np.random.choice(5, p=self.hierarchy_weights)
    
    def generate_values(self, culture: int) -> int:
        """根据文化背景生成价值观"""
        biases = self.culture_value_biases[culture]
        return np.random.choice(4, p=biases)
    
    def generate_big_five_personality(self) -> int:
        """生成大五人格（正态分布，16位编码）"""
        personality_bits = 0
        
        # 为每个人格维度生成2位值
        for i, (trait, (mean, std)) in enumerate(self.personality_params.items()):
            # 生成正态分布值，截断到0-3范围
            value = np.random.normal(mean, std)
            value = max(0, min(3, int(round(value))))
            
            # 将2位值放入正确的位置
            personality_bits |= (value << (i * 2))
        
        return personality_bits
    
    def generate_secrets(self, hierarchy: int) -> int:
        """根据社会阶层生成秘密掩码"""
        secret_mask = 0
        base_prob = self.hierarchy_secret_probs[hierarchy]
        
        for bit, prob in self.secret_generation_probs.items():
            # 根据社会阶层调整秘密生成概率
            adjusted_prob = prob * base_prob
            if random.random() < adjusted_prob:
                secret_mask |= (1 << bit)
        
        return secret_mask
    
    def generate_speech_style(self) -> int:
        """生成说话风格"""
        return np.random.choice(5, p=self.speech_weights)
    
    def generate_age_group(self) -> int:
        """生成年龄组别（现实分布）"""
        return np.random.choice(4, p=self.age_weights)
    
    def generate_culture(self) -> int:
        """生成文化背景"""
        return np.random.choice(4, p=self.culture_weights)
    
    def generate_mood_baseline(self) -> int:
        """生成情绪基线（正态分布，映射到0-255）"""
        # 生成正态分布的情绪值，均值略偏向积极
        mood = np.random.normal(140, 40)  # 均值140，标准差40
        return max(0, min(255, int(round(mood))))
    
    def generate_mutation_reserve(self) -> bytes:
        """生成突变保留区（随机字节）"""
        return bytes([random.randint(0, 255) for _ in range(22)])
    
    def generate_single_gene(self, npc_id: int) -> bytes:
        """生成单个NPC的32字节基因"""
        # 生成各个基因组件
        hierarchy = self.generate_social_hierarchy()
        culture = self.generate_culture()
        values = self.generate_values(culture)
        personality = self.generate_big_five_personality()
        secrets = self.generate_secrets(hierarchy)
        speech_style = self.generate_speech_style()
        age_group = self.generate_age_group()
        mood_baseline = self.generate_mood_baseline()
        mutation_reserve = self.generate_mutation_reserve()
        
        # 构建32字节基因
        gene = bytearray(32)
        
        # H: 社会阶层 (字节0)
        gene[0] = hierarchy
        
        # V: 价值观 (字节1)
        gene[1] = values
        
        # P: 大五人格 (字节2-3, 小端序)
        gene[2:4] = struct.pack('<H', personality)
        
        # S: 秘密掩码 (字节4-5, 小端序)
        gene[4:6] = struct.pack('<H', secrets)
        
        # T: 说话风格 (字节6)
        gene[6] = speech_style
        
        # A: 年龄组别 (字节7)
        gene[7] = age_group
        
        # C: 文化背景 (字节8)
        gene[8] = culture
        
        # M: 情绪基线 (字节9)
        gene[9] = mood_baseline
        
        # X: 突变保留区 (字节10-31)
        gene[10:32] = mutation_reserve
        
        return bytes(gene)
    
    def save_gene(self, gene: bytes, output_path: str):
        """保存基因到二进制文件"""
        with open(output_path, 'wb') as f:
            f.write(gene)
    
    def generate_batch(self, start_id: int, count: int, output_dir: str) -> List[str]:
        """批量生成基因文件"""
        output_paths = []
        
        for i in range(count):
            npc_id = start_id + i
            gene = self.generate_single_gene(npc_id)
            output_path = os.path.join(output_dir, f'gene_{npc_id}.bin')
            self.save_gene(gene, output_path)
            output_paths.append(output_path)
            
            if (i + 1) % 100 == 0:
                print(f'已生成 {i + 1}/{count} 个基因文件')
        
        return output_paths
    
    def validate_diversity(self, sample_size: int = 1000) -> Dict:
        """验证基因多样性"""
        sample_genes = [self.generate_single_gene(i) for i in range(sample_size)]
        
        # 统计各维度分布
        hierarchy_dist = [0] * 5
        value_dist = [0] * 4
        culture_dist = [0] * 4
        age_dist = [0] * 4
        
        for gene in sample_genes:
            hierarchy_dist[gene[0]] += 1
            value_dist[gene[1]] += 1
            culture_dist[gene[8]] += 1
            age_dist[gene[7]] += 1
        
        # 转换为百分比
        total = len(sample_genes)
        diversity_stats = {
            'social_hierarchy': [h/total for h in hierarchy_dist],
            'values': [v/total for v in value_dist],
            'culture': [c/total for c in culture_dist],
            'age_groups': [a/total for a in age_dist]
        }
        
        return diversity_stats

def main():
    """主函数"""
    # 设置路径
    script_dir = Path(__file__).parent
    schema_path = script_dir / 'schema.json'
    mutation_rules_path = script_dir / 'mutation_rules.json'
    output_dir = script_dir
    
    # 检查文件存在性
    if not schema_path.exists():
        print(f"错误: 找不到schema文件 {schema_path}")
        return
    
    if not mutation_rules_path.exists():
        print(f"错误: 找不到mutation rules文件 {mutation_rules_path}")
        return
    
    # 创建基因生成器
    generator = GeneGenerator(str(schema_path), str(mutation_rules_path))
    
    # 验证多样性
    print("验证基因多样性...")
    diversity = generator.validate_diversity()
    print("多样性统计:")
    for dimension, distribution in diversity.items():
        print(f"  {dimension}: {[f'{x:.1%}' for x in distribution]}")
    
    # 生成第一批1000个基因文件
    print("\n生成前1000个NPC基因文件...")
    output_files = generator.generate_batch(0, 1000, str(output_dir))
    
    print(f"\n完成！已生成 {len(output_files)} 个基因文件")
    print("等待调度器提交...")

if __name__ == '__main__':
    main()