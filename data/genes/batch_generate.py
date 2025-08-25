#!/usr/bin/env python3
"""
批量NPC基因生成脚本
用于生成剩余9000个基因文件（gene_1000.bin到gene_9999.bin）
"""

import os
import sys
from pathlib import Path

# 添加当前目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from gene_generator import GeneGenerator

def generate_remaining_genes():
    """生成剩余的9000个基因文件"""
    script_dir = Path(__file__).parent
    schema_path = script_dir / 'schema.json'
    mutation_rules_path = script_dir / 'mutation_rules.json'
    
    # 检查是否已有基因文件
    existing_files = list(script_dir.glob('gene_*.bin'))
    if existing_files:
        print(f"发现已有 {len(existing_files)} 个基因文件")
        # 找到最大的ID
        max_id = max(int(f.stem.split('_')[1]) for f in existing_files)
        start_id = max_id + 1
        print(f"将从 gene_{start_id}.bin 开始生成")
    else:
        start_id = 0
    
    total_needed = 10000 - start_id
    if total_needed <= 0:
        print("所有10000个基因文件已生成完成！")
        return
    
    print(f"需要生成 {total_needed} 个基因文件")
    
    # 创建基因生成器
    generator = GeneGenerator(str(schema_path), str(mutation_rules_path))
    
    # 分批生成，每批1000个
    batch_size = 1000
    remaining = total_needed
    
    while remaining > 0:
        current_batch = min(batch_size, remaining)
        end_id = start_id + current_batch - 1
        
        print(f"\n生成第 {start_id}-{end_id} 个基因文件...")
        
        # 生成当前批次
        output_files = generator.generate_batch(start_id, current_batch, str(script_dir))
        
        print(f"完成！已生成 {len(output_files)} 个文件")
        
        # 更新计数器
        start_id += current_batch
        remaining -= current_batch
        
        # 检查是否需要暂停
        if remaining > 0:
            print("等待调度器提交...")
            input("按Enter键继续生成下一批...")
    
    print(f"\n🎉 完成！已生成所有10000个NPC基因文件")
    
    # 验证最终结果
    final_count = len(list(script_dir.glob('gene_*.bin')))
    print(f"最终文件数量: {final_count}")

if __name__ == '__main__':
    generate_remaining_genes()