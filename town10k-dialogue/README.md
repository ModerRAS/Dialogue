# Town10K Dialogue Project - MCP适配版

## 项目概述
为1000个集群、10,000个NPC的对话系统生成完整的内容资产，遵循MCP调度器的7天开发周期。

## 目录结构（符合MCP要求）
```
town10k-dialogue/
├── data/                    # 所有最终资产
│   ├── genes/              # 32字节基因文件 (*.bin)
│   │   ├── schema.json     # 基因架构定义
│   │   ├── mutation_rules.json # 变异规则
│   │   ├── gene_00000.bin  # NPC基因文件
│   │   └── manifest.json   # 基因清单
│   ├── clusters/           # 集群描述文件
│   │   ├── cluster_0000.json
│   │   └── manifest.json
│   ├── templates/          # 对话模板
│   │   ├── template_*.json
│   │   └── manifest.json
│   ├── culture/            # 文化包
│   │   ├── culture_*.json
│   │   └── manifest.json
│   ├── arcs/               # 宏故事弧
│   │   ├── macro_arc_*.json
│   │   └── manifest.json
│   └── qa/                 # 质量保证
│       ├── sensitive.json
│       ├── continuity.json
│       └── diff_report.json
├── scripts/                # 调度器脚本
│   ├── day1_executor.py    # Day 1执行器
│   ├── gene_architect.py   # 基因架构师
│   ├── gene_populator.py   # 基因填充器
│   └── cluster_story.py   # 集群故事生成器
├── docs/                   # 文档（不入仓）
└── .gitignore             # Git忽略规则
```

## 数据结构定义

### 1. Gene（32字节，小端序）
```
字节 0   : H  社会阶层 (0-4)
字节 1   : V  价值观 (0-3)
字节 2-3 : P  大五人格 (16位)
字节 4-5 : S  秘密掩码 (16位)
字节 6   : T  说话风格 (0-4)
字节 7   : A  年龄 (0-3)
字节 8   : C  文化 (0-3)
字节 9   : M  情绪基线 (0-255)
字节10-31: X  突变保留区
```

### 2. Cluster文件格式
```json
{
  "cluster_id": 0,
  "npc_ids": [0,1,2,3,4,5,6,7,8,9],
  "geography": "riverside_market",
  "internal_secrets": ["smuggling_route"],
  "story_beats": [
    {"day":0,"event":"flood_rumor","scope":"cluster"},
    {"day":30,"event":"black_market_raid","scope":"macro"},
    {"day":90,"event":"wedding","scope":"cluster"}
  ]
}
```

## 7天开发计划

### Day 0 - 准备
- [x] 初始化Git仓库
- [x] 创建目录结构
- [x] 设置.gitignore

### Day 1 - 基因系统
- [ ] GeneArchitect节点：生成schema和mutation_rules
- [ ] GenePopulator节点：生成10,000个基因文件
- [ ] 创建标签 v0.1-schema

### Day 2 - 集群系统
- [ ] 100个ClusterStory节点并行：生成cluster_*.json
- [ ] 每完成1个文件自动提交
- [ ] 验证所有集群文件

### Day 3 - 模板系统
- [ ] 10个TemplateForge节点并行
- [ ] 每节点生成2,200条模板
- [ ] 支持变量替换和条件约束

### Day 4 - 文化包
- [ ] 4个CulturePack节点并行
- [ ] 生成口音、俚语、文化规则
- [ ] 集群到文化的映射

### Day 5 - 故事弧
- [ ] MacroArcWriter节点
- [ ] 生成4个季度故事弧
- [ ] 定义事件传播机制

### Day 6 - 质量保证
- [ ] QASensitive：敏感性内容扫描
- [ ] QAContinuity：连续性检查
- [ ] DiffTester：50万对NPC差异测试

### Day 7 - 发布
- [ ] ManifestBuilder：生成最终清单
- [ ] 创建标签 v1.0-complete
- [ ] 推送远端仓库

## Git工作流
- 每5分钟或完成单个文件自动提交
- 每日00:00 UTC创建新分支dayX
- 提交格式：`<module>:<description> <hash>`

## 运行方式

### Day 1执行
```bash
python3 scripts/day1_executor.py
```

### 单个节点执行（Day 2）
```bash
# 节点000（集群0-9）
python3 scripts/cluster_story.py --node-id 000

# 节点001（集群10-19）
python3 scripts/cluster_story.py --node-id 001
```

## 当前状态
- [x] 项目结构重构完成
- [x] Day 0基础设置完成
- [ ] Day 1基因系统（开发中）
- [ ] Day 2-7任务（待开发）

## 注意事项
1. 所有数据文件必须使用定义的格式
2. 禁止向data/目录外写入文件
3. 每5分钟自动提交或完成文件后立即提交
4. 二进制文件不入Git仓库，但清单文件会记录SHA256