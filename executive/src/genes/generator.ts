import { NPCGene, PersonalityGene, BackgroundGene, MotivationGene, RelationshipGene, ExpressionGene, CommunicationGene, EmotionGene, NarrativeRoleGene, StoryArcGene, ConflictStyleGene } from '../types/genes';

export class GeneGenerator {
  private mutationConfig = {
    pointMutationRate: 0.1,
    structuralMutationRate: 0.05,
    crossoverRate: 0.7,
    selectionPressure: 0.8
  };

  // 生成基础人格基因
  generatePersonalityGene(): PersonalityGene {
    return {
      openness: Math.random(),
      conscientiousness: Math.random(),
      extraversion: Math.random(),
      agreeableness: Math.random(),
      neuroticism: Math.random(),
      riskTolerance: Math.random(),
      patience: Math.random(),
      curiosity: Math.random(),
      loyalty: Math.random()
    };
  }

  // 生成背景基因
  generateBackgroundGene(clusterType: string): BackgroundGene {
    const origins = ['城市', '乡村', '山区', '沿海', '沙漠', '森林', '雪原', '草原'];
    const occupations = ['农民', '商人', '工匠', '学者', '士兵', '医生', '艺术家', '官员'];
    const cultures = ['东方文化', '西方文化', '北方文化', '南方文化', '游牧文化', '农耕文化'];
    
    return {
      origin: origins[Math.floor(Math.random() * origins.length)],
      socialClass: Math.random(),
      education: Math.random(),
      occupation: occupations[Math.floor(Math.random() * occupations.length)],
      lifeExperience: Math.random(),
      culturalBackground: [cultures[Math.floor(Math.random() * cultures.length)]],
      trauma: [],
      achievements: [],
      relationships: []
    };
  }

  // 生成动机基因
  generateMotivationGene(): MotivationGene {
    const drives = ['生存', '权力', '知识', '爱情', '财富', '名誉', '自由', '安全'];
    const fears = ['死亡', '失败', '孤独', '贫穷', '疾病', '背叛', '失去', '未知'];
    const desires = ['成功', '爱情', '财富', '权力', '知识', '自由', '安全', '认可'];
    const values = ['忠诚', '勇气', '智慧', '仁慈', '正义', '自由', '平等', '责任'];
    const goals = ['成为领导者', '获得财富', '寻找真爱', '探索世界', '学习知识', '保护家人', '追求艺术', '建立事业'];
    
    return {
      primaryDrive: drives[Math.floor(Math.random() * drives.length)],
      secondaryDrive: drives[Math.floor(Math.random() * drives.length)],
      fears: [fears[Math.floor(Math.random() * fears.length)]],
      desires: [desires[Math.floor(Math.random() * desires.length)]],
      values: [values[Math.floor(Math.random() * values.length)]],
      goals: [goals[Math.floor(Math.random() * goals.length)]],
      ambition: Math.random(),
      altruism: Math.random(),
      powerSeeking: Math.random()
    };
  }

  // 生成关系基因
  generateRelationshipGene(): RelationshipGene {
    const relationshipStyles = ['合作型', '竞争型', '独立型', '依赖型'];
    const attachmentStyles = ['安全型', '焦虑型', '回避型', '混乱型'];
    const communicationPreferences = ['直接型', '间接型', '情感型', '逻辑型'];
    
    return {
      trustLevel: Math.random(),
      empathy: Math.random(),
      socialSkills: Math.random(),
      conflictResolution: Math.random(),
      relationshipStyle: relationshipStyles[Math.floor(Math.random() * relationshipStyles.length)],
      attachmentStyle: attachmentStyles[Math.floor(Math.random() * attachmentStyles.length)],
      communicationPreference: communicationPreferences[Math.floor(Math.random() * communicationPreferences.length)]
    };
  }

  // 生成表达基因
  generateExpressionGene(): ExpressionGene {
    return {
      creativity: Math.random(),
      expressiveness: Math.random(),
      humor: Math.random(),
      sarcasm: Math.random(),
      formality: Math.random(),
      vocabulary: Math.random()
    };
  }

  // 生成沟通基因
  generateCommunicationGene(): CommunicationGene {
    return {
      verbosity: Math.random(),
      clarity: Math.random(),
      persuasiveness: Math.random(),
      listening: Math.random(),
      assertiveness: Math.random()
    };
  }

  // 生成情感基因
  generateEmotionGene(): EmotionGene {
    return {
      emotionalRange: Math.random(),
      emotionalControl: Math.random(),
      empathy: Math.random(),
      optimism: Math.random(),
      anxiety: Math.random()
    };
  }

  // 生成叙事角色基因
  generateNarrativeRoleGene(): NarrativeRoleGene {
    const roles = ['主角', '配角', '反派', '导师', '伙伴', '敌人', '中立者', '观察者'];
    
    return {
      role: roles[Math.floor(Math.random() * roles.length)],
      importance: Math.random(),
      influence: Math.random(),
      agency: Math.random()
    };
  }

  // 生成故事弧基因
  generateStoryArcGene(): StoryArcGene {
    const arcTypes = ['成长型', '衰落型', '循环型', '救赎型', '复仇型', '探索型', '爱情型', '权力型'];
    
    return {
      arcType: arcTypes[Math.floor(Math.random() * arcTypes.length)],
      complexity: Math.random(),
      pacing: Math.random(),
      tension: Math.random(),
      resolution: Math.random()
    };
  }

  // 生成冲突风格基因
  generateConflictStyleGene(): ConflictStyleGene {
    const approaches = ['对抗型', '回避型', '妥协型', '合作型', '适应型'];
    
    return {
      approach: approaches[Math.floor(Math.random() * approaches.length)],
      intensity: Math.random(),
      persistence: Math.random(),
      compromise: Math.random()
    };
  }

  // 生成完整NPC基因
  generateNPCGene(clusterId: string, clusterType: string): NPCGene {
    const id = `npc_${clusterId}_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
    const now = new Date();
    
    return {
      id,
      clusterId,
      personality: this.generatePersonalityGene(),
      background: this.generateBackgroundGene(clusterType),
      motivation: this.generateMotivationGene(),
      relationship: this.generateRelationshipGene(),
      expression: this.generateExpressionGene(),
      communication: this.generateCommunicationGene(),
      emotion: this.generateEmotionGene(),
      narrativeRole: this.generateNarrativeRoleGene(),
      storyArc: this.generateStoryArcGene(),
      conflictStyle: this.generateConflictStyleGene(),
      createdAt: now,
      updatedAt: now
    };
  }

  // 点变异
  pointMutation(value: number): number {
    if (Math.random() < this.mutationConfig.pointMutationRate) {
      const mutation = (Math.random() - 0.5) * 0.2;
      return Math.max(0, Math.min(1, value + mutation));
    }
    return value;
  }

  // 基因交叉
  crossover(parent1: NPCGene, parent2: NPCGene): NPCGene {
    const child: NPCGene = {
      id: `npc_cross_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`,
      clusterId: parent1.clusterId,
      personality: this.crossoverObject(parent1.personality, parent2.personality) as PersonalityGene,
      background: this.crossoverObject(parent1.background, parent2.background) as BackgroundGene,
      motivation: this.crossoverObject(parent1.motivation, parent2.motivation) as MotivationGene,
      relationship: this.crossoverObject(parent1.relationship, parent2.relationship) as RelationshipGene,
      expression: this.crossoverObject(parent1.expression, parent2.expression) as ExpressionGene,
      communication: this.crossoverObject(parent1.communication, parent2.communication) as CommunicationGene,
      emotion: this.crossoverObject(parent1.emotion, parent2.emotion) as EmotionGene,
      narrativeRole: this.crossoverObject(parent1.narrativeRole, parent2.narrativeRole) as NarrativeRoleGene,
      storyArc: this.crossoverObject(parent1.storyArc, parent2.storyArc) as StoryArcGene,
      conflictStyle: this.crossoverObject(parent1.conflictStyle, parent2.conflictStyle) as ConflictStyleGene,
      createdAt: new Date(),
      updatedAt: new Date()
    };
    
    return child;
  }

  // 对象交叉
  private crossoverObject(obj1: any, obj2: any): any {
    const result: any = {};
    for (const key in obj1) {
      if (typeof obj1[key] === 'number') {
        result[key] = Math.random() < 0.5 ? obj1[key] : obj2[key];
      } else if (Array.isArray(obj1[key])) {
        result[key] = Math.random() < 0.5 ? obj1[key] : obj2[key];
      } else {
        result[key] = Math.random() < 0.5 ? obj1[key] : obj2[key];
      }
    }
    return result;
  }

  // 基因变异
  mutateGene(gene: NPCGene): NPCGene {
    const mutated = { ...gene };
    
    // 变异数值型基因
    this.mutateNumericGene(mutated.personality);
    this.mutateNumericGene(mutated.expression);
    this.mutateNumericGene(mutated.communication);
    this.mutateNumericGene(mutated.emotion);
    this.mutateNumericGene(mutated.narrativeRole);
    this.mutateNumericGene(mutated.storyArc);
    this.mutateNumericGene(mutated.conflictStyle);
    
    // 变异背景基因
    if (Math.random() < this.mutationConfig.structuralMutationRate) {
      this.mutateBackgroundGene(mutated.background);
    }
    
    // 变异动机基因
    if (Math.random() < this.mutationConfig.structuralMutationRate) {
      this.mutateMotivationGene(mutated.motivation);
    }
    
    mutated.updatedAt = new Date();
    return mutated;
  }

  // 变异数值型基因
  private mutateNumericGene(gene: any): void {
    for (const key in gene) {
      if (typeof gene[key] === 'number') {
        gene[key] = this.pointMutation(gene[key]);
      }
    }
  }

  // 变异背景基因
  private mutateBackgroundGene(gene: BackgroundGene): void {
    const mutations = [
      () => { gene.socialClass = this.pointMutation(gene.socialClass); },
      () => { gene.education = this.pointMutation(gene.education); },
      () => { gene.lifeExperience = this.pointMutation(gene.lifeExperience); },
      () => { 
        const newTrauma = ['战争创伤', '失去亲人', '背叛', '失败', '疾病'][Math.floor(Math.random() * 5)];
        if (!gene.trauma.includes(newTrauma)) {
          gene.trauma.push(newTrauma);
        }
      }
    ];
    
    const mutation = mutations[Math.floor(Math.random() * mutations.length)];
    mutation();
  }

  // 变异动机基因
  private mutateMotivationGene(gene: MotivationGene): void {
    const mutations = [
      () => { gene.ambition = this.pointMutation(gene.ambition); },
      () => { gene.altruism = this.pointMutation(gene.altruism); },
      () => { gene.powerSeeking = this.pointMutation(gene.powerSeeking); },
      () => {
        const newGoal = ['新目标A', '新目标B', '新目标C', '新目标D'][Math.floor(Math.random() * 4)];
        if (!gene.goals.includes(newGoal)) {
          gene.goals.push(newGoal);
        }
      }
    ];
    
    const mutation = mutations[Math.floor(Math.random() * mutations.length)];
    mutation();
  }
}