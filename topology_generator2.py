#!/usr/bin/env python3
"""
拓扑生成器 - 生成后500个集群的拓扑结构（clusters 500-999）
包含新的地理区域、信息扩散权重和流量模式
"""

import json
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple, Any
import random

class TopologyGenerator2:
    def __init__(self, start_cluster: int = 500, total_clusters: int = 1000):
        self.start_cluster = start_cluster
        self.total_clusters = total_clusters
        self.npcs_per_cluster = 10
        
        # 新的地理区域类型 - 后500个集群专用
        self.geographic_regions = [
            "forest_edge",       # 森林边缘
            "mountain_mines",    # 山地矿区
            "coastal_fishing",   # 沿海渔村
            "inland_farms",      # 内陆农场
            "suburban_homes"     # 郊区住宅
        ]
        
        # 新地理区域的基础特征
        self.region_profiles = {
            "forest_edge": {
                "social_hierarchy": [1, 2],      # 中产阶级为主
                "values": [1, 4],               # 自然、和谐
                "personality_bias": [0.6, 0.5, 0.7, 0.8, 0.6],  # 大五人格偏向
                "traffic_multiplier": 0.7,
                "secret_density": 0.4,
                "environmental_factor": "wooded",
                "primary_industry": "forestry",
                "community_style": "close_knit"
            },
            "mountain_mines": {
                "social_hierarchy": [0, 1, 2],  # 工人到中层管理
                "values": [2, 5],               # 努力、坚韧
                "personality_bias": [0.4, 0.6, 0.8, 0.7, 0.5],
                "traffic_multiplier": 1.2,
                "secret_density": 0.7,
                "environmental_factor": "mountainous",
                "primary_industry": "mining",
                "community_style": "hardworking"
            },
            "coastal_fishing": {
                "social_hierarchy": [0, 1],     # 渔民和小商人
                "values": [1, 6],               # 自由、海洋
                "personality_bias": [0.5, 0.4, 0.6, 0.7, 0.8],
                "traffic_multiplier": 0.9,
                "secret_density": 0.5,
                "environmental_factor": "coastal",
                "primary_industry": "fishing",
                "community_style": "maritime"
            },
            "inland_farms": {
                "social_hierarchy": [0, 1, 2],  # 农民到地主
                "values": [4, 7],               # 传统、土地
                "personality_bias": [0.7, 0.6, 0.5, 0.6, 0.7],
                "traffic_multiplier": 0.6,
                "secret_density": 0.3,
                "environmental_factor": "agricultural",
                "primary_industry": "farming",
                "community_style": "traditional"
            },
            "suburban_homes": {
                "social_hierarchy": [2, 3],     # 中产到富裕
                "values": [0, 8],               # 秩序、家庭
                "personality_bias": [0.8, 0.7, 0.6, 0.5, 0.6],
                "traffic_multiplier": 1.1,
                "secret_density": 0.6,
                "environmental_factor": "residential",
                "primary_industry": "services",
                "community_style": "family_oriented"
            }
        }
        
        # 初始化地理分布
        self.cluster_regions = self._distribute_clusters_by_region()
        
    def _distribute_clusters_by_region(self) -> Dict[int, str]:
        """将后500个集群分配到新的地理区域"""
        distribution = {
            "forest_edge": 0.25,        # 25%
            "mountain_mines": 0.20,     # 20%
            "coastal_fishing": 0.20,    # 20%
            "inland_farms": 0.20,       # 20%
            "suburban_homes": 0.15      # 15%
        }
        
        cluster_regions = {}
        clusters_to_generate = self.total_clusters - self.start_cluster
        clusters_per_region = {
            region: int(count * clusters_to_generate)
            for region, count in distribution.items()
        }
        
        # 确保总数正确
        total_assigned = sum(clusters_per_region.values())
        remaining = clusters_to_generate - total_assigned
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
        
        for i in range(clusters_to_generate):
            cluster_id = self.start_cluster + i
            cluster_regions[cluster_id] = cluster_list[i]
            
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
            "population_density": random.uniform(0.2, 0.8),
            "economic_activity": random.uniform(0.3, 0.9),
            "social_cohesion": random.uniform(0.5, 0.9),
            "infrastructure_quality": random.uniform(0.3, 0.8),
            "environmental_conditions": random.uniform(0.4, 0.9),
            "natural_resources": random.uniform(0.2, 1.0),
            "terrain_difficulty": random.uniform(0.1, 0.7)
        }
        
        # 新增环境特定特征
        environmental_features = {
            "weather_patterns": self._generate_weather_patterns(region),
            "natural_hazards": self._generate_natural_hazards(region),
            "local_wildlife": self._generate_wildlife_factor(region),
            "seasonal_variations": self._generate_seasonal_patterns(region)
        }
        
        return {
            "region": region,
            "environmental_factor": profile["environmental_factor"],
            "primary_industry": profile["primary_industry"],
            "community_style": profile["community_style"],
            "geographic_weights": geographic_weights,
            "internal_features": internal_features,
            "environmental_features": environmental_features,
            "accessibility_score": random.uniform(0.4, 0.9)
        }
    
    def _calculate_region_compatibility(self, region1: str, region2: str) -> float:
        """计算两个新区域的兼容性"""
        compatibility_matrix = {
            ("forest_edge", "mountain_mines"): 0.7,
            ("forest_edge", "coastal_fishing"): 0.5,
            ("forest_edge", "inland_farms"): 0.8,
            ("forest_edge", "suburban_homes"): 0.6,
            ("mountain_mines", "coastal_fishing"): 0.3,
            ("mountain_mines", "inland_farms"): 0.6,
            ("mountain_mines", "suburban_homes"): 0.4,
            ("coastal_fishing", "inland_farms"): 0.7,
            ("coastal_fishing", "suburban_homes"): 0.8,
            ("inland_farms", "suburban_homes"): 0.9
        }
        
        key = (region1, region2)
        if key in compatibility_matrix:
            return compatibility_matrix[key]
        
        reverse_key = (region2, region1)
        if reverse_key in compatibility_matrix:
            return compatibility_matrix[reverse_key]
        
        return 0.5  # 默认兼容性
    
    def _generate_weather_patterns(self, region: str) -> Dict[str, float]:
        """生成天气模式"""
        weather_profiles = {
            "forest_edge": {"rainfall": 0.7, "temperature_variation": 0.6, "fog_frequency": 0.4},
            "mountain_mines": {"rainfall": 0.5, "temperature_variation": 0.9, "fog_frequency": 0.3},
            "coastal_fishing": {"rainfall": 0.6, "temperature_variation": 0.4, "fog_frequency": 0.7},
            "inland_farms": {"rainfall": 0.4, "temperature_variation": 0.7, "fog_frequency": 0.2},
            "suburban_homes": {"rainfall": 0.5, "temperature_variation": 0.5, "fog_frequency": 0.3}
        }
        
        base = weather_profiles[region]
        return {
            "rainfall_intensity": base["rainfall"] * random.uniform(0.8, 1.2),
            "temperature_stability": 1.0 - base["temperature_variation"] * random.uniform(0.8, 1.2),
            "storm_frequency": random.uniform(0.1, 0.4),
            "fog_density": base["fog_frequency"] * random.uniform(0.8, 1.2)
        }
    
    def _generate_natural_hazards(self, region: str) -> Dict[str, float]:
        """生成自然灾害风险"""
        hazard_profiles = {
            "forest_edge": {"wildfire": 0.6, "flooding": 0.4, "landslides": 0.3},
            "mountain_mines": {"wildfire": 0.3, "flooding": 0.2, "landslides": 0.8, "cave_ins": 0.7},
            "coastal_fishing": {"wildfire": 0.1, "flooding": 0.8, "landslides": 0.2, "storms": 0.9},
            "inland_farms": {"wildfire": 0.2, "flooding": 0.6, "landslides": 0.1, "drought": 0.7},
            "suburban_homes": {"wildfire": 0.2, "flooding": 0.3, "landslides": 0.1, "earthquakes": 0.4}
        }
        
        hazards = {}
        base = hazard_profiles[region]
        for hazard, base_prob in base.items():
            hazards[hazard] = min(base_prob * random.uniform(0.8, 1.2), 1.0)
        
        return hazards
    
    def _generate_wildlife_factor(self, region: str) -> Dict[str, float]:
        """生成野生动物因素"""
        wildlife_profiles = {
            "forest_edge": {"diversity": 0.9, "danger_level": 0.6, "resources": 0.8},
            "mountain_mines": {"diversity": 0.4, "danger_level": 0.7, "resources": 0.3},
            "coastal_fishing": {"diversity": 0.7, "danger_level": 0.4, "resources": 0.9},
            "inland_farms": {"diversity": 0.3, "danger_level": 0.2, "resources": 0.5},
            "suburban_homes": {"diversity": 0.2, "danger_level": 0.1, "resources": 0.1}
        }
        
        return wildlife_profiles[region]
    
    def _generate_seasonal_patterns(self, region: str) -> Dict[str, float]:
        """生成季节性变化模式"""
        seasonal_profiles = {
            "forest_edge": {"spring_activity": 0.9, "summer_activity": 0.7, "autumn_activity": 1.0, "winter_activity": 0.3},
            "mountain_mines": {"spring_activity": 0.6, "summer_activity": 0.9, "autumn_activity": 0.7, "winter_activity": 0.2},
            "coastal_fishing": {"spring_activity": 0.8, "summer_activity": 0.9, "autumn_activity": 0.8, "winter_activity": 0.6},
            "inland_farms": {"spring_activity": 1.0, "summer_activity": 0.8, "autumn_activity": 0.9, "winter_activity": 0.2},
            "suburban_homes": {"spring_activity": 0.7, "summer_activity": 0.9, "autumn_activity": 0.8, "winter_activity": 0.6}
        }
        
        return seasonal_profiles[region]
    
    def generate_information_diffusion(self, cluster_id: int) -> Dict[str, Any]:
        """生成信息扩散权重"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 邻里关系网络
        neighborhood_network = {
            "connection_strength": random.uniform(0.4, 0.9),
            "trust_level": random.uniform(0.5, 0.9),
            "communication_frequency": random.uniform(0.3, 1.0),
            "shared_interests": random.uniform(0.4, 0.8),
            "community_events": random.uniform(0.2, 0.7)
        }
        
        # 贸易路线网络
        trade_routes = {
            "commercial_activity": random.uniform(0.2, 0.9),
            "trade_volume": random.uniform(0.1, 0.8),
            "market_access": random.uniform(0.3, 0.8),
            "merchant_networks": random.uniform(0.2, 0.7),
            "resource_flow": random.uniform(0.3, 0.9)
        }
        
        # 秘密网络
        secret_networks = {
            "information_flow": random.uniform(0.1, 0.6),
            "gossip_channels": random.uniform(0.2, 0.8),
            "hidden_connections": random.uniform(0.1, 0.5),
            "information_reliability": random.uniform(0.4, 0.9),
            "local_traditions": random.uniform(0.5, 0.9)
        }
        
        # 环境信息网络
        environmental_network = {
            "weather_communication": random.uniform(0.4, 0.9),
            "wildlife_warnings": random.uniform(0.3, 0.7),
            "resource_information": random.uniform(0.2, 0.8),
            "seasonal_alerts": random.uniform(0.5, 0.9)
        }
        
        # 信息扩散速率
        diffusion_rates = {
            "news_spread": random.uniform(0.3, 0.8) * profile["traffic_multiplier"],
            "rumor_propagation": random.uniform(0.4, 0.7) * profile["secret_density"],
            "official_information": random.uniform(0.3, 0.8),
            "cultural_exchange": random.uniform(0.2, 0.7),
            "environmental_alerts": random.uniform(0.5, 0.9)
        }
        
        return {
            "neighborhood_network": neighborhood_network,
            "trade_routes": trade_routes,
            "secret_networks": secret_networks,
            "environmental_network": environmental_network,
            "diffusion_rates": diffusion_rates
        }
    
    def generate_traffic_patterns(self, cluster_id: int) -> Dict[str, Any]:
        """生成交通流量模式"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 日常通勤模式
        daily_commute = {
            "morning_peak": {
                "volume": random.uniform(0.5, 0.9) * profile["traffic_multiplier"],
                "duration_hours": random.uniform(1, 3),
                "main_destinations": random.sample(self.geographic_regions, 3)
            },
            "evening_peak": {
                "volume": random.uniform(0.6, 0.9) * profile["traffic_multiplier"],
                "duration_hours": random.uniform(1, 3),
                "main_destinations": random.sample(self.geographic_regions, 3)
            },
            "off_peak": {
                "volume": random.uniform(0.2, 0.4) * profile["traffic_multiplier"],
                "activity_level": random.uniform(0.3, 0.6)
            }
        }
        
        # 季节性活动模式
        seasonal_activities = {
            "spring_festival": {
                "duration_days": random.choice([3, 5, 7]),
                "peak_volume": random.uniform(1.5, 2.5) * profile["traffic_multiplier"],
                "activity_type": "planting" if region == "inland_farms" else "celebration",
                "participant_multiplier": random.uniform(1.2, 2.0)
            },
            "harvest_season": {
                "duration_days": random.choice([7, 14, 21]),
                "peak_volume": random.uniform(2.0, 3.0) * profile["traffic_multiplier"],
                "activity_type": "harvest",
                "trade_volume_multiplier": random.uniform(1.5, 2.5)
            },
            "winter_gathering": {
                "duration_days": random.choice([1, 3, 5]),
                "peak_volume": random.uniform(1.2, 2.0) * profile["traffic_multiplier"],
                "activity_type": "community",
                "social_intensity": random.uniform(0.7, 1.0)
            }
        }
        
        # 资源运输模式
        resource_transport = {
            "primary_resources": self._get_primary_resources(region),
            "transport_frequency": random.uniform(0.3, 0.9),
            "trade_routes_used": random.randint(2, 5),
            "seasonal_variations": random.uniform(0.4, 0.8),
            "economic_importance": random.uniform(0.5, 1.0)
        }
        
        return {
            "daily_commute": daily_commute,
            "seasonal_activities": seasonal_activities,
            "resource_transport": resource_transport
        }
    
    def _get_primary_resources(self, region: str) -> List[str]:
        """获取区域主要资源"""
        resource_map = {
            "forest_edge": ["timber", "herbs", "wild_game", "berries"],
            "mountain_mines": ["ore", "minerals", "stone", "gems"],
            "coastal_fishing": ["fish", "salt", "pearls", "seaweed"],
            "inland_farms": ["grain", "vegetables", "livestock", "dairy"],
            "suburban_homes": ["manufactured_goods", "services", "skilled_labor", "education"]
        }
        return resource_map[region]
    
    def generate_internal_secrets(self, cluster_id: int) -> Dict[str, Any]:
        """生成内部秘密结构"""
        region = self.cluster_regions[cluster_id]
        profile = self.region_profiles[region]
        
        # 区域特定的秘密类型
        regional_secret_types = {
            "forest_edge": [
                "hidden_grove", "ancient_tree_knowledge", "forest_guardian_identity",
                "herbal_secrets", "wildlife_communication", "woodland_paths"
            ],
            "mountain_mines": [
                "vein_locations", "mining_accident_coverup", "ore_quality_deception",
                "tunnel_maps", "miners_union_secrets", "mountain_passes"
            ],
            "coastal_fishing": [
                "secret_fishing_spots", "smuggling_routes", "storm_prediction_methods",
                "pearl_diving_techniques", "coastal_caves", "marine_knowledge"
            ],
            "inland_farms": [
                "crop_rotation_secrets", "water_rights_disputes", "harvest_techniques",
                "land_ownership_claims", "farming_equipment_innovation", "soil_secrets"
            ],
            "suburban_homes": [
                "property_line_disputes", "neighborhood_alliances", "home_business_secrets",
                "family_reputations", "community_scandals", "local_politics"
            ]
        }
        
        # 通用秘密类型
        common_secret_types = [
            "blood_debt", "financial_debt", "hidden_identity", 
            "criminal_record", "forbidden_knowledge", "political_stance",
            "religious_beliefs", "family_feud", "betrayal_history",
            "special_abilities", "hidden_wealth", "identity_disguise",
            "psychological_trauma", "addiction_tendencies", "forbidden_relationships"
        ]
        
        cluster_secrets = {}
        
        # 添加区域特定秘密
        for secret_type in regional_secret_types[region]:
            base_probability = 0.15 * profile["secret_density"]
            cluster_secrets[secret_type] = {
                "prevalence": min(base_probability * random.uniform(1.2, 2.0), 0.9),
                "severity": random.uniform(0.3, 1.0),
                "awareness_level": random.uniform(0.2, 0.8),
                "propagation_resistance": random.uniform(0.4, 0.9),
                "regional_significance": True
            }
        
        # 添加通用秘密
        for secret_type in common_secret_types:
            base_probability = 0.08 * profile["secret_density"]
            cluster_secrets[secret_type] = {
                "prevalence": min(base_probability, 0.7),
                "severity": random.uniform(0.2, 1.0),
                "awareness_level": random.uniform(0.1, 0.8),
                "propagation_resistance": random.uniform(0.3, 0.9),
                "regional_significance": False
            }
        
        return cluster_secrets
    
    def generate_story_beats(self, cluster_id: int) -> List[Dict[str, Any]]:
        """生成故事节拍"""
        region = self.cluster_regions[cluster_id]
        
        # 基于区域的故事主题
        story_themes = {
            "forest_edge": ["nature_balance", "ancient_knowledge", "community_protection"],
            "mountain_mines": ["resource_struggle", "labor_conditions", "industrial_progress"],
            "coastal_fishing": ["maritime_traditions", "weather_battles", "coastal_life"],
            "inland_farms": ["agricultural_cycles", "land_disputes", "rural_traditions"],
            "suburban_homes": ["community_development", "family_dynamics", "suburban_growth"]
        }
        
        themes = story_themes[region]
        story_beats = []
        
        # 生成主要故事节拍
        for i in range(random.randint(4, 8)):
            beat = {
                "theme": random.choice(themes),
                "intensity": random.uniform(0.4, 1.0),
                "duration": random.choice(["brief", "extended", "lingering", "seasonal"]),
                "participants_involved": random.randint(3, 10),
                "impact_scope": random.choice(["local", "regional", "cluster_wide", "environmental"]),
                "emotional_tone": random.choice(["hopeful", "tense", "mysterious", "dramatic", "nostalgic"]),
                "development_stage": random.choice(["emerging", "developing", "climax", "resolution"]),
                "environmental_connection": random.uniform(0.3, 0.9)
            }
            story_beats.append(beat)
        
        return story_beats
    
    def generate_cluster(self, cluster_id: int) -> Dict[str, Any]:
        """生成单个集群的完整拓扑结构"""
        # 计算NPC ID范围 (5000-9999 for clusters 500-999)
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
                "topology_version": "2.0",
                "total_npcs": len(npc_ids),
                "primary_region": geography["region"],
                "environmental_factor": geography["environmental_factor"],
                "primary_industry": geography["primary_industry"],
                "community_style": geography["community_style"]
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
    """主函数 - 生成后500个集群的拓扑结构"""
    print("开始生成后500个集群的拓扑结构 (clusters 500-999)...")
    
    generator = TopologyGenerator2(start_cluster=500, total_clusters=1000)
    
    # 创建输出目录
    output_dir = "/root/WorkSpace/Sim/Dialogue/data/clusters"
    
    # 分批生成，每批100个
    batch_size = 100
    total_batches = 5
    
    for batch in range(total_batches):
        start_id = generator.start_cluster + batch * batch_size
        print(f"\n生成第 {batch + 1}/{total_batches} 批 (集群 {start_id}-{start_id + batch_size - 1})...")
        
        generated_files = generator.generate_batch(start_id, batch_size, output_dir)
        
        print(f"第 {batch + 1} 批完成！生成了 {len(generated_files)} 个文件")
        
        # 每完成100个文件暂停一次
        if batch < total_batches - 1:
            print(f"第 {batch + 1} 批完成，暂停等待提交")
            print(f"已生成文件总数: {len(list(Path(output_dir).glob('cluster_*.json')))}")
            return  # 暂停并返回，等待用户重新运行
    
    print(f"\n🎉 完成！已生成后500个集群的拓扑结构")
    print(f"输出目录: {output_dir}")
    
    # 验证生成的文件
    final_count = len(list(Path(output_dir).glob("cluster_*.json")))
    print(f"最终文件数量: {final_count}")

if __name__ == "__main__":
    main()