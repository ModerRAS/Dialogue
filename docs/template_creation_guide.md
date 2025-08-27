# 对话模板人工创作指南

## 核心原则
对话模板必须由人工创作，确保自然、真实、符合人物性格。

## 模板结构

### 基本格式
```json
{
  "template_id": "8字符hash",
  "type": "pivot|daily|conflict|secret|rumor",
  "text": "包含占位符的对话文本",
  "variables": ["变量名列表"],
  "conditions": {
    "基因字段": ["允许的值"]
  }
}
```

### 变量占位符格式
- `{speaker_name}` - 说话者名字
- `{listener_name}` - 听者名字
- `{delta_secret}` - 秘密类型
- `{place}` - 地点
- `{relation}` - 关系
- `{emotion}` - 情绪
- `{time_of_day}` - 时间
- `{weather}` - 天气

## 创作要点

### 1. 真实性
- 避免生硬的表达
- 加入口语化特征
- 考虑人物背景（阶层、文化、年龄）
- 使用符合身份的词汇

### 2. 多样性
- 同一意思多种表达方式
- 不同性格不同说话风格
- 考虑情绪状态的影响
- 适应不同社交场合

### 3. 条件匹配
- 明确哪些基因特征适合此模板
- 考虑社会阶层、价值观、文化背景
- 匹配说话风格（诗意、直白、讽刺等）

## 创作流程

### 步骤1：确定类型和场景
- 选择模板类型（pivot/daily/conflict/secret/rumor）
- 设定具体场景和情境
- 确定参与人物关系

### 步骤2：撰写对话
- 写出自然流畅的对话
- 标记可替换的变量
- 确保语法正确

### 步骤3：设置条件
- 分析适合的人物特征
- 设置基因条件限制
- 确保逻辑一致性

### 步骤4：测试优化
- 用不同变量值测试
- 检查是否自然流畅
- 优化表达方式

## 示例模板

### Pivot模板（关键转折）
```json
{
  "template_id": "a1b2c3d4",
  "type": "pivot",
  "text": "{speaker_name} 压低声音：'关于 {delta_secret} 的事... 我觉得 {listener_name} 该知道真相。'",
  "variables": ["speaker_name", "delta_secret", "listener_name"],
  "conditions": {
    "delta_secret": ["blood_debt", "betrayal", "murder"],
    "relation": ["friend", "family", "lover"],
    "T": [1, 2]  // 直白或讽刺风格
  }
}
```

### Daily模板（日常对话）
```json
{
  "template_id": "e5f6g7h8",
  "type": "daily", 
  "text": "{speaker_name} 朝 {listener_name} 点点头：'又是 {weather} 的 {time_of_day}，去 {place} 吗？'",
  "variables": ["speaker_name", "listener_name", "weather", "time_of_day", "place"],
  "conditions": {
    "place": ["market", "work", "street"],
    "H": [0, 1, 2],  // 贫民、劳工、中产
    "T": [1]  // 直白风格
  }
}
```

### Conflict模板（冲突对话）
```json
{
  "template_id": "i9j0k1l2",
  "type": "conflict",
  "text": "{speaker_name} 一拳砸在桌上：'{place} 不是你该来的地方！{relation} 都不会这么做！'",
  "variables": ["speaker_name", "place", "relation"],
  "conditions": {
    "emotion": ["anger", "disgust"],
    "V": [0, 3],  // 秩序或混沌价值观
    "T": [1, 2]  // 直白或讽刺
  }
}
```

## 质量检查清单

- [ ] 对话听起来像真人会说的话
- [ ] 变量替换后仍然自然
- [ ] 条件设置合理
- [ ] 符合人物身份特征
- [ ] 语法正确，标点规范
- [ ] 避免敏感和冒犯性内容
- [ ] 有足够的变化和多样性

## 创作建议

1. **观察生活**：从真实对话中获取灵感
2. **角色代入**：想象自己是那个NPC
3. **情境模拟**：设定具体场景再创作
4. **反复修改**：好的模板都是改出来的
5. **团队协作**：多人创作可增加多样性

## 工具支持

使用 `template_validator.py` 检查模板格式和条件一致性。