# 对话系统自动化生成工具

这是一个使用LLM接口自动生成NPC对话内容的工具，可以高效地创建大规模对话系统。

## 功能特点

- 🤖 使用LLM自动生成内容，避免手动编写的工作量和偷懒行为
- 🔒 安全的配置管理，敏感信息不会泄露到代码仓库
- 📊 内置质量检查机制，确保生成内容的质量
- 🚀 支持批量生成，可同时处理多个集群和NPC类型
- 🎯 专家级提示词模板，确保内容的专业性和一致性

## 系统架构

### 专家团队
- **叙事总监**：创建宏观节拍表（季度事件、年度灾难、经济周期）
- **文化包设计师**：设计集群文化包（价值观、信仰、习俗、禁忌）
- **模板撰写师**：编写NPC对话模板和互动脚本
- **质量保证专家**：检查生成内容的质量和一致性

### 工作流程
1. 加载集群和NPC类型数据
2. 使用专家提示词生成内容
3. 自动质量检查和验证
4. 生成详细的执行报告

## 快速开始

### 1. 系统要求

- Python 3.8+
- 已配置的Claude Code（会自动读取 ~/.claude/settings.json）

### 2. 安装依赖

```bash
pip install httpx
```

### 3. 运行生成器

#### 运行完整流水线
```bash
python scripts/dialogue_pipeline.py
```

#### 仅生成内容
```bash
python scripts/batch_generator.py
```

#### 质量检查
```bash
python scripts/quality_checker.py
```

### 4. 使用便捷脚本

```bash
# 使用便捷脚本
./scripts/run_generator.sh --mode full
```

## 输出结构

生成的内容会保存在 `generated_content/` 目录下：

```
generated_content/
├── batch_20240101_120000/
│   ├── narrative_cluster_001.json      # 集群叙事
│   ├── culture_cluster_001.json        # 文化包
│   ├── npc_templates.json             # NPC对话模板
│   ├── generation_summary.json        # 生成摘要
│   └── pipeline_report.json           # 完整流水线报告
└── batch_20240101_130000/
    └── ...
```

## 配置说明

### 集群数据 (data/clusters.json)
定义需要生成内容的集群信息，包括：
- 地理特征
- 文化背景
- 人口规模
- 主要产业
- 历史渊源
- 民族构成
- 自然环境

### NPC类型 (data/npc_types.json)
定义NPC的类型特征，包括：
- 性格特征
- 背景故事
- 常见场景
- 对话风格
- 文化背景
- 知识领域

### 专家模板 (data/expert_templates.json)
定义各个专家的提示词模板，确保生成内容的专业性。

## 安全注意事项

1. **API密钥安全**：
   - 自动读取Claude Code的配置文件 (~/.claude/settings.json)
   - 不会复制或存储任何敏感信息到项目中
   - 无需手动管理API密钥

2. **代理配置**：
   - 自动使用Claude Code的代理设置
   - 无需额外配置

3. **内容安全**：
   - 所有生成内容仅保存在本地
   - 不会自动上传到任何服务器

## 质量保证

系统包含多层质量检查：

1. **格式验证**：
   - JSON格式正确性
   - 必需字段完整性
   - 数据类型正确性

2. **内容验证**：
   - 内容长度和深度
   - 逻辑一致性
   - 文化准确性

3. **一致性检查**：
   - 跨文件一致性
   - 时间线一致性
   - 角色行为一致性

## 扩展开发

### 添加新的专家类型
1. 在 `data/expert_templates.json` 中添加新的专家定义
2. 在 `llm_generator.py` 中实现对应的生成方法
3. 在 `quality_checker.py` 中添加验证规则

### 自定义质量规则
修改 `quality_checker.py` 中的验证规则：
```python
rules = {
    "your_content_type": {
        "required_fields": ["field1", "field2"],
        "validation_rules": {
            "min_length": 100,
            "max_items": 10
        }
    }
}
```

## 常见问题

### Q: 如何处理API限流？
A: 脚本已内置错误处理和重试机制，遇到限流会自动等待后重试。

### Q: 生成的内容不符合预期怎么办？
A: 可以：
1. 调整 `data/expert_templates.json` 中的提示词
2. 修改输入数据中的参数
3. 使用质量报告中的建议优化

### Q: 如何批量生成大量内容？
A: 系统支持分批处理，可以：
1. 修改集群数据文件分批处理
2. 使用 `--clusters` 参数指定特定集群
3. 增加并发处理（需要API支持）

## 许可证

本项目仅用于学习和研究目的。