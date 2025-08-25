#!/usr/bin/env python3
"""
拓扑生成器 - 生成500个集群的拓扑结构
包含地理权重矩阵、信息扩散权重和流量模式
"""

import json
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple, Any
import random

class TopologyGenerator:
    def __init__(self, total_clusters: int = 500):
        self.total_clusters = total_clusters
        self.npcs_per_cluster = 10
        self.geographic_regions = [
            "riverside_market",  # 河流市场区域
            "dock_area",        # 码头区
            "upper_district",   # 上城区
            "slums",            # 贫民窟
            "commercial_district" # 商业区
        ]
        
        # 地理区域的基础特征
        self.region_profiles = {
            "riverside_market": {
                "social_hierarchy": [1, 2, 3],  # 中产到上层
                "values": [0, 1],               # 秩序、自由
                "personality_bias": [0.6, 0.7, 0.8, 0.5, 0.4],  # 大五人格偏向
                "traffic_multiplier": 1.5,
                "secret_density": 0.3
            },
            "dock_area": {
                "social_hierarchy": [0, 1, 2],  # 劳工到中产
                "values": [1, 2],               # 自由、利己
                "personality_bias": [0.4, 0.5, 0.7, 0.4, 0.6],
                "traffic_multiplier": 1.8,
                "secret_density": 0.6
            },
            "upper_district": {
                "social_hierarchy": [3, 4],     # 上层到贵族
                "values": [0, 3],               # 秩序、混沌
                "personality_bias": [0.7, 0.8, 0.6, 0.6, 0.3],
                "traffic_multiplier": 0.8,
                "secret_density": 0.8
            },
            "slums": {
                "social_hierarchy": [0],        # 贫民
                "values": [2, 3],               # 利己、混沌
                "personality_bias": [0.3, 0.3, 0.6, 0.3, 0.8],
                "traffic_multiplier": 1.2,
                "secret_density": 0.9
            },
            "commercial_district": {
                "social_hierarchy": [1, 2, 3],  # 中产到上层
                "values": [0, 1, 2],            # 秩序、自由、利己
                "personality_bias": [0.5, 0.6, 0.8, 0.5, 0.5],
                "traffic_multiplier": 2.0,
                "secret_density": 0.4
            }
        }
        
        # 初始化地理分布
        self.cluster_regions = self._distribute_clusters_by_region()
        
    def _distribute_clusters_by_region(self) -> Dict[int, str]:
        """将集群分配到不同地理区域"""
        distribution = {
            "riverside_market": 0.25,  # 25%
            "dock_area": 0.20,         # 20%
            "upper_district": 0.15,    # 15%
            "slums": 0.25,             # 25%
            "commercial_district": 0.15 # 15%
        }
        
        cluster_regions = {}
        clusters_per_region = {
            region: int(count * self.total_clusters)
            for region, count in distribution.items()
        }
        
        # 确保总数正确
        total_assigned = sum(clusters_per_region.values())
        remaining = self.total_clusters - total_assigned
        if remaining > 0:
            # 按比例分配剩余的集群
            for region in sorted(distribution.keys(), key=lambda x: distribution[x], reverse=True):
                if remaining <= 0:
                    break
                clusters_per_region[region] += 1
                remaining -= 1
        
        # 随机分配集群到区域
        cluster_list = []
        for region, count in clusters_per_region.items():
            cluster_list.extend([region] * count)
        
        random.shuffle(cluster_list)
        
        for i in range(self.total_clusters):
            cluster_regions[i] = cluster_list[i]
            
        return cluster_regions
    
    def generate_geographic_weights(self, cluster_id: int) -> Dict[str, Any]:
        """生成地理权重矩阵"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 计算与其他区域的地理邻近权重
        geographic_weights = {}
        for other_region in self.geographic_regions:
            if other_region == region:
                geographic_weights[other_region] = 1.0
            else:
                # 基于区域兼容性计算权重
                compatibility = self._calculate_region_compatibility(region, other_region)
                distance_factor = random.uniform(0.1, 0.8)
                geographic_weights[other_region] = compatibility * distance_factor
        
        # 内部地理特征
        internal_features = {
            "population_density": random.uniform(0.3, 1.0),
            "economic_activity": random.uniform(0.2, 1.0),
            "social_cohesion": random.uniform(0.4, 0.9),
            "infrastructure_quality": random.uniform(0.2, 1.0),
            "environmental_conditions": random.uniform(0.3, 0.8)
        }
        
        return {
            "region": region,
            "geographic_weights": geographic_weights,
            "internal_features": internal_features,
            "accessibility_score": random.uniform(0.5, 1.0)
        }
    
    def _calculate_region_compatibility(self, region1: str, region2: str) -> float:
        """计算两个区域的兼容性"""
        compatibility_matrix = {
            ("riverside_market", "dock_area"): 0.8,
            ("riverside_market", "upper_district"): 0.6,
            ("riverside_market", "slums"): 0.4,
            ("riverside_market", "commercial_district"): 0.9,
            ("dock_area", "upper_district"): 0.3,
            ("dock_area", "slums"): 0.7,
            ("dock_area", "commercial_district"): 0.8,
            ("upper_district", "slums"): 0.2,
            ("upper_district", "commercial_district"): 0.7,
            ("slums", "commercial_district"): 0.5
        }
        
        key = (region1, region2)
        if key in compatibility_matrix:
            return compatibility_matrix[key]
        
        reverse_key = (region2, region1)
        if reverse_key in compatibility_matrix:
            return compatibility_matrix[reverse_key]
        
        return 0.5  # 默认兼容性
    
    def generate_information_diffusion(self, cluster_id: int) -> Dict[str, Any]:
        """生成信息扩散权重"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 邻里关系网络
        neighborhood_network = {
            "connection_strength": random.uniform(0.3, 0.9),
            "trust_level": random.uniform(0.4, 0.8),
            "communication_frequency": random.uniform(0.2, 1.0),
            "shared_interests": random.uniform(0.3, 0.7)
        }
        
        # 贸易路线网络
        trade_routes = {
            "commercial_activity": random.uniform(0.2, 1.0),
            "trade_volume": random.uniform(0.1, 1.0),
            "market_access": random.uniform(0.3, 0.9),
            "merchant_networks": random.uniform(0.2, 0.8)
        }
        
        # 秘密网络
        secret_networks = {
            "information_flow": random.uniform(0.1, 0.7),
            "gossip_channels": random.uniform(0.2, 0.9),
            "hidden_connections": random.uniform(0.1, 0.6),
            "information_reliability": random.uniform(0.3, 0.8)
        }
        
        # 信息扩散速率
        diffusion_rates = {
            "news_spread": random.uniform(0.3, 0.9) * profile["traffic_multiplier"],
            "rumor_propagation": random.uniform(0.4, 0.8) * profile["secret_density"],
            "official_information": random.uniform(0.2, 0.7),
            "cultural_exchange": random.uniform(0.1, 0.6)
        }
        
        return {
            "neighborhood_network": neighborhood_network,
            "trade_routes": trade_routes,
            "secret_networks": secret_networks,
            "diffusion_rates": diffusion_rates
        }
    
    def generate_traffic_patterns(self, cluster_id: int) -> Dict[str, Any]:
        """生成交通流量模式"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 日常通勤模式
        daily_commute = {
            "morning_peak": {
                "volume": random.uniform(0.6, 1.0) * profile["traffic_multiplier"],
                "duration_hours": random.uniform(2, 4),
                "main_destinations": random.sample(self.geographic_regions, 3)
            },
            "evening_peak": {
                "volume": random.uniform(0.7, 1.0) * profile["traffic_multiplier"],
                "duration_hours": random.uniform(2, 4),
                "main_destinations": random.sample(self.geographic_regions, 3)
            },
            "off_peak": {
                "volume": random.uniform(0.2, 0.5) * profile["traffic_multiplier"],
                "activity_level": random.uniform(0.3, 0.7)
            }
        }
        
        # 集市日模式
        market_day = {
            "frequency_weekly": random.choice([1, 2, 3]),
            "peak_volume": random.uniform(1.5, 2.5) * profile["traffic_multiplier"],
            "duration_hours": random.uniform(6, 12),
            "visitor_origin_distribution": self._generate_visitor_distribution(region),
            "economic_activity_multiplier": random.uniform(1.5, 3.0)
        }
        
        # 节日模式
        festival = {
            "frequency_yearly": random.choice([4, 6, 8, 12]),
            "peak_volume": random.uniform(2.0, 4.0) * profile["traffic_multiplier"],
            "duration_days": random.choice([1, 2, 3, 7]),
            "celebration_type": random.choice(["religious", "cultural", "harvest", "commercial"]),
            "social_gathering_intensity": random.uniform(0.7, 1.0)
        }
        
        return {
            "daily_commute": daily_commute,
            "market_day": market_day,
            "festival": festival
        }
    
    def _generate_visitor_distribution(self, home_region: str) -> Dict[str, float]:
        """生成游客来源分布"""
        base_distribution = {
            "riverside_market": 0.3,
            "dock_area": 0.2,
            "upper_district": 0.15,
            "slums": 0.15,
            "commercial_district": 0.2
        }
        
        # 根据目标区域调整分布
        if home_region == "upper_district":
            base_distribution["upper_district"] *= 1.5
        elif home_region == "slums":
            base_distribution["slums"] *= 0.7
        
        # 归一化
        total = sum(base_distribution.values())
        return {region: value/total for region, value in base_distribution.items()}
    
    def generate_internal_secrets(self, cluster_id: int) -> Dict[str, Any]:
        """生成内部秘密结构"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 基于区域的秘密类型分布
        secret_types = [
            "blood_debt", "financial_debt", "hidden_identity", 
            "criminal_record", "forbidden_knowledge", "political_stance",
            "religious_beliefs", "family_feud", "betrayal_history",
            "special_abilities", "hidden_wealth", "identity_disguise",
            "psychological_trauma", "addiction_tendencies", "forbidden_relationships"
        ]
        
        cluster_secrets = {}
        for secret_type in secret_types:
            # 基于区域特征调整秘密生成概率
            base_probability = 0.1 * profile["secret_density"]
            if secret_type in ["financial_debt", "criminal_record"]:
                if region in ["slums", "dock_area"]:
                    base_probability *= 1.5
            elif secret_type in ["political_stance", "family_feud"]:
                if region in ["upper_district", "commercial_district"]:
                    base_probability *= 1.3
            
            cluster_secrets[secret_type] = {
                "prevalence": min(base_probability, 0.9),
                "severity": random.uniform(0.2, 1.0),
                "awareness_level": random.uniform(0.1, 0.8),
                "propagation_resistance": random.uniform(0.3, 0.9)
            }
        
        return cluster_secrets
    
    def generate_story_beats(self, cluster_id: int) -> List[Dict[str, Any]]:
        """生成故事节拍"""
        region = self.cluster_regions[cluster_id]
        
        # 基于区域的故事主题
        story_themes = {
            "riverside_market": ["commerce", "social_gathering", "news_spread"],
            "dock_area": ["labor", "smuggling", "immigrant_stories"],
            "upper_district": ["politics", "intrigue", "legacy"],
            "slums": ["survival", "community", "resistance"],
            "commercial_district": ["ambition", "competition", "innovation"]
        }
        
        themes = story_themes[region]
        story_beats = []
        
        # 生成主要故事节拍
        for i in range(random.randint(3, 7)):
            beat = {
                "theme": random.choice(themes),
                "intensity": random.uniform(0.3, 1.0),
                "duration": random.choice(["brief", "extended", "lingering"]),
                "participants_involved": random.randint(2, 8),
                "impact_scope": random.choice(["local", "regional", "cluster_wide"]),
                "emotional_tone": random.choice(["hopeful", "tense", "mysterious", "dramatic"]),
                "development_stage": random.choice(["emerging", "developing", "climax", "resolution"])
            }
            story_beats.append(beat)
        
        return story_beats
    
    def generate_cluster(self, cluster_id: int) -> Dict[str, Any]:
        """生成单个集群的完整拓扑结构"""
        # 计算NPC ID范围
        start_npc_id = cluster_id * self.npcs_per_cluster
        end_npc_id = start_npc_id + self.npcs_per_cluster - 1
        npc_ids = list(range(start_npc_id, end_npc_id + 1))
        
        # 生成各个组件
        geography = self.generate_geographic_weights(cluster_id)
        information_diffusion = self.generate_information_diffusion(cluster_id)
        traffic_patterns = self.generate_traffic_patterns(cluster_id)
        internal_secrets = self.generate_internal_secrets(cluster_id)
        story_beats = self.generate_story_beats(cluster_id)
        
        cluster_data = {
            "cluster_id": cluster_id,
            "npc_ids": npc_ids,
            "geography": geography,
            "information_diffusion": information_diffusion,
            "traffic_patterns": traffic_patterns,
            "internal_secrets": internal_secrets,
            "story_beats": story_beats,
            "metadata": {
                "generation_timestamp": "2025-08-25",
                "topology_version": "1.0",
                "total_npcs": len(npc_ids),
                "primary_region": geography["region"]
            }
        }
        
        return cluster_data
    
    def generate_batch(self, start_id: int, count: int, output_dir: str) -> List[str]:
        """批量生成集群文件"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        generated_files = []
        
        for i in range(count):
            cluster_id = start_id + i
            if cluster_id >= self.total_clusters:
                break
            
            cluster_data = self.generate_cluster(cluster_id)
            filename = f"cluster_{cluster_id}.json"
            filepath = output_path / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(cluster_data, f, indent=2, ensure_ascii=False)
            
            generated_files.append(str(filepath))
            
            if (i + 1) % 10 == 0:
                print(f"已生成 {i + 1}/{count} 个集群文件")
        
        return generated_files

def main():
    """主函数 - 生成前500个集群的拓扑结构"""
    print("开始生成500个集群的拓扑结构...")
    
    generator = TopologyGenerator(total_clusters=500)
    
    # 创建输出目录
    output_dir = "/root/WorkSpace/Sim/Dialogue/data/clusters"
    
    # 分批生成，每批100个
    batch_size = 100
    total_batches = 5
    
    for batch in range(total_batches):
        start_id = batch * batch_size
        print(f"\n生成第 {batch + 1}/{total_batches} 批 (集群 {start_id}-{start_id + batch_size - 1})...")
        
        generated_files = generator.generate_batch(start_id, batch_size, output_dir)
        
        print(f"第 {batch + 1} 批完成！生成了 {len(generated_files)} 个文件")
        
        # 每完成100个文件暂停一次
        if batch < total_batches - 1:
            print(f"第 {batch + 1} 批完成，暂停等待提交")
            print(f"已生成文件总数: {len(list(Path(output_dir).glob('cluster_*.json')))}")
            return  # 暂停并返回，等待用户重新运行
    
    print(f"\n🎉 完成！已生成所有500个集群的拓扑结构")
    print(f"输出目录: {output_dir}")
    
    # 验证生成的文件
    final_count = len(list(Path(output_dir).glob("cluster_*.json")))
    print(f"最终文件数量: {final_count}")

if __name__ == "__main__":
    main()