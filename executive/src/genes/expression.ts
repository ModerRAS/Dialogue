import { NPCGene, GeneTemplate, GenePool, ExpressionResult, BehaviorProfile, DialogueStyle, EmotionalResponse, DecisionMaking } from '../types/genes';

export class GeneExpression {
  // 基因表达到行为
  expressBehavior(gene: NPCGene): BehaviorProfile {
    const personality = gene.personality;
    const communication = gene.communication;
    const emotion = gene.emotion;
    
    return {
      communicationStyle: this.determineCommunicationStyle(personality, communication),
      socialInteraction: this.determineSocialInteraction(personality, emotion),
      riskTaking: this.calculateRiskTaking(personality),
      patience: this.calculatePatience(personality)
    };
  }

  // 基因表达到对话风格
  expressDialogueStyle(gene: NPCGene): DialogueStyle {
    const expression = gene.expression;
    const communication = gene.communication;
    const personality = gene.personality;
    
    return {
      formality: this.calculateFormality(expression, personality),
      complexity: this.calculateComplexity(gene.background, expression),
      emotionality: this.calculateEmotionality(emotion, personality),
      vocabulary: expression.vocabulary,
      humor: expression.humor
    };
  }

  // 基因表达到情感反应
  expressEmotionalResponse(gene: NPCGene, stimulus: string): EmotionalResponse {
    const emotion = gene.emotion;
    const personality = gene.personality;
    
    const primaryEmotion = this.determinePrimaryEmotion(emotion, personality, stimulus);
    const intensity = this.calculateEmotionalIntensity(emotion, primaryEmotion);
    
    return {
      primaryEmotion,
      intensity,
      expression: this.determineEmotionalExpression(emotion, personality),
      regulation: emotion.emotionalControl
    };
  }

  // 基因表达到决策风格
  expressDecisionMaking(gene: NPCGene): DecisionMaking {
    const personality = gene.personality;
    const motivation = gene.motivation;
    const conflict = gene.conflictStyle;
    
    return {
      style: this.determineDecisionStyle(personality, conflict),
      speed: this.calculateDecisionSpeed(personality, motivation),
      riskTolerance: personality.riskTolerance,
      analytical: personality.conscientiousness
    };
  }

  // 综合基因表达
  expressGene(gene: NPCGene, stimulus?: string): ExpressionResult {
    return {
      behavior: this.expressBehavior(gene),
      dialogueStyle: this.expressDialogueStyle(gene),
      emotionalResponse: stimulus ? this.expressEmotionalResponse(gene, stimulus) : this.getDefaultEmotionalResponse(gene),
      decisionMaking: this.expressDecisionMaking(gene)
    };
  }

  // 确定沟通风格
  private determineCommunicationStyle(personality: any, communication: any): string {
    const extraversion = personality.extraversion;
    const assertiveness = communication.assertiveness;
    const clarity = communication.clarity;
    
    if (extraversion > 0.7 && assertiveness > 0.7) {
      return '直接强势型';
    } else if (extraversion > 0.7 && assertiveness < 0.3) {
      return '热情友好型';
    } else if (extraversion < 0.3 && assertiveness > 0.7) {
      return '冷静权威型';
    } else if (extraversion < 0.3 && assertiveness < 0.3) {
      return '内向谨慎型';
    } else if (clarity > 0.8) {
      return '清晰逻辑型';
    } else {
      return '平衡型';
    }
  }

  // 确定社交互动方式
  private determineSocialInteraction(personality: any, emotion: any): string {
    const extraversion = personality.extraversion;
    const agreeableness = personality.agreeableness;
    const empathy = emotion.empathy;
    
    if (extraversion > 0.8 && agreeableness > 0.8) {
      return '主动社交型';
    } else if (extraversion > 0.8 && agreeableness < 0.3) {
      return '竞争型';
    } else if (extraversion < 0.3 && agreeableness > 0.8) {
      return '支持型';
    } else if (extraversion < 0.3 && agreeableness < 0.3) {
      return '独立型';
    } else if (empathy > 0.8) {
      return '共情型';
    } else {
      return '适应型';
    }
  }

  // 计算风险承受度
  private calculateRiskTaking(personality: any): number {
    return (personality.openness * 0.4 + personality.extraversion * 0.3 + personality.riskTolerance * 0.3);
  }

  // 计算耐心程度
  private calculatePatience(personality: any): number {
    return (personality.conscientiousness * 0.5 + personality.agreeableness * 0.3 + personality.patience * 0.2);
  }

  // 计算正式程度
  private calculateFormality(expression: any, personality: any): number {
    return (expression.formality * 0.6 + personality.conscientiousness * 0.3 + (1 - personality.extraversion) * 0.1);
  }

  // 计算复杂度
  private calculateComplexity(background: any, expression: any): number {
    return (background.education * 0.4 + expression.creativity * 0.3 + expression.vocabulary * 0.3);
  }

  // 计算情感程度
  private calculateEmotionality(emotion: any, personality: any): number {
    return (emotion.emotionalRange * 0.5 + personality.neuroticism * 0.3 + emotion.empathy * 0.2);
  }

  // 确定主要情感
  private determinePrimaryEmotion(emotion: any, personality: any, stimulus: string): string {
    const emotions = ['快乐', '悲伤', '愤怒', '恐惧', '惊讶', '厌恶'];
    
    // 基于人格特质倾向
    if (personality.extraversion > 0.7) {
      return '快乐';
    } else if (personality.neuroticism > 0.7) {
      return '恐惧';
    } else if (personality.agreeableness < 0.3) {
      return '愤怒';
    }
    
    // 基于情感基因
    if (emotion.emotionalRange > 0.8) {
      return emotions[Math.floor(Math.random() * emotions.length)];
    }
    
    return '平静';
  }

  // 计算情感强度
  private calculateEmotionalIntensity(emotion: any, primaryEmotion: string): number {
    const baseIntensity = emotion.emotionalRange * 0.7;
    const regulation = emotion.emotionalControl * 0.3;
    
    return Math.min(1, Math.max(0, baseIntensity - regulation));
  }

  // 确定情感表达方式
  private determineEmotionalExpression(emotion: any, personality: any): string {
    const expressiveness = emotion.emotionalRange;
    const control = emotion.emotionalControl;
    const extraversion = personality.extraversion;
    
    if (expressiveness > 0.8 && control < 0.3) {
      return '外显型';
    } else if (expressiveness > 0.8 && control > 0.7) {
      return '内敛型';
    } else if (extraversion > 0.7) {
      return '社交型';
    } else {
      return '理性型';
    }
  }

  // 确定决策风格
  private determineDecisionStyle(personality: any, conflict: any): string {
    const conscientiousness = personality.conscientiousness;
    const openness = personality.openness;
    const approach = conflict.approach;
    
    if (conscientiousness > 0.8) {
      return '分析型';
    } else if (openness > 0.8) {
      return '创新型';
    } else if (approach === '合作型') {
      return '协商型';
    } else if (approach === '对抗型') {
      return '决断型';
    } else {
      return '实用型';
    }
  }

  // 计算决策速度
  private calculateDecisionSpeed(personality: any, motivation: any): number {
    const conscientiousness = personality.conscientiousness;
    const ambition = motivation.ambition;
    
    return (ambition * 0.6 + (1 - conscientiousness) * 0.4);
  }

  // 获取默认情感反应
  private getDefaultEmotionalResponse(gene: NPCGene): EmotionalResponse {
    return {
      primaryEmotion: '平静',
      intensity: 0.3,
      expression: this.determineEmotionalExpression(gene.emotion, gene.personality),
      regulation: gene.emotion.emotionalControl
    };
  }

  // 基因适配度评估
  assessFitness(gene: NPCGene, environment: string): number {
    const behavior = this.expressBehavior(gene);
    const dialogue = this.expressDialogueStyle(gene);
    const emotion = this.expressEmotionalResponse(gene, 'neutral');
    
    // 环境适配度评分
    let fitness = 0;
    
    // 基础适配度
    fitness += gene.personality.openness * 0.2;
    fitness += gene.communication.clarity * 0.2;
    fitness += gene.emotion.emotionalControl * 0.2;
    fitness += gene.motivation.ambition * 0.2;
    fitness += gene.expression.creativity * 0.2;
    
    return Math.min(1, fitness);
  }

  // 基因相似度计算
  calculateSimilarity(gene1: NPCGene, gene2: NPCGene): number {
    let similarity = 0;
    let factors = 0;
    
    // 计算各维度的相似度
    const dimensions = ['personality', 'expression', 'communication', 'emotion'];
    
    for (const dim of dimensions) {
      const g1 = gene1[dim as keyof NPCGene] as any;
      const g2 = gene2[dim as keyof NPCGene] as any;
      
      for (const key in g1) {
        if (typeof g1[key] === 'number' && typeof g2[key] === 'number') {
          similarity += 1 - Math.abs(g1[key] - g2[key]);
          factors++;
        }
      }
    }
    
    return factors > 0 ? similarity / factors : 0;
  }
}