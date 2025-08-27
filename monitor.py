#!/usr/bin/env python3
"""
监控生成进度
"""

import os
import json
import time
from pathlib import Path

def monitor_progress():
    """监控生成进度"""
    output_dir = Path("generated_content")
    
    if not output_dir.exists():
        print("还没有生成内容")
        return
    
    # 找到最新的生成目录
    batch_dirs = [d for d in output_dir.iterdir() if d.is_dir() and d.name.startswith("batch_")]
    if not batch_dirs:
        print("没有找到批量生成目录")
        return
    
    latest_dir = max(batch_dirs, key=lambda x: x.stat().st_mtime)
    print(f"监控目录: {latest_dir}")
    
    # 监控文件变化
    last_count = 0
    while True:
        files = list(latest_dir.glob("*.json"))
        current_count = len(files)
        
        if current_count != last_count:
            print(f"\n文件数量: {current_count}")
            for file in sorted(files):
                print(f"  - {file.name}")
            
            # 检查最新的文件
            if files:
                latest_file = max(files, key=lambda x: x.stat().st_mtime)
                try:
                    with open(latest_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    if isinstance(data, dict) and "quarter_events" in data:
                        events = len(data["quarter_events"])
                        print(f"  最新叙事事件数: {events}")
                    elif isinstance(data, dict) and "core_values" in data:
                        values = len(data["core_values"])
                        print(f"  最新文化价值观数: {values}")
                except:
                    pass
            
            last_count = current_count
        
        time.sleep(2)

if __name__ == "__main__":
    monitor_progress()