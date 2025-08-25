import { NPCGene, GeneTemplate, GenePool } from '../types/genes';
import { GeneGenerator } from './generator';
import { GeneExpression } from './expression';

export class GeneTemplateLibrary {
  private templates: Map<string, GeneTemplate> = new Map();
  private generator: GeneGenerator;
  private expression: GeneExpression;

  constructor() {
    this.generator = new GeneGenerator();
    this.expression = new GeneExpression();
    this.initializePredefinedTemplates();
  }

  // 初始化预定义模板
  private initializePredefinedTemplates(): void {
    // 领导者模板
    this.addTemplate({
      id: 'leader_template',
      name: '领导者',
      description: '具有领导力和决策能力的NPC',
      gene: {
        personality: {
          openness: 0.7,
          conscientiousness: 0.8,
          extraversion: 0.9,
          agreeableness: 0.6,
          neuroticism: 0.3,
          riskTolerance: 0.8,
          patience: 0.6,
          curiosity: 0.7,
          loyalty: 0.8
        },
        motivation: {
          primaryDrive: '权力',
          secondaryDrive: '名誉',
          ambition: 0.9,
          altruism: 0.4,
          powerSeeking: 0.9
        },
        narrativeRole: {
          role: '主角',
          importance: 0.9,
          influence: 0.9,
          agency: 0.9
        }
      },
      clusterType: '政治',
      weight: 1.0
    });

    // 学者模板
    this.addTemplate({
      id: 'scholar_template',
      name: '学者',
      description: '追求知识和智慧的NPC',
      gene: {
        personality: {
          openness: 0.9,
          conscientiousness: 0.8,
          extraversion: 0.3,
          agreeableness: 0.7,
          neuroticism: 0.4,
          riskTolerance: 0.4,
          patience: 0.9,
          curiosity: 0.9,
          loyalty: 0.7
        },
        motivation: {
          primaryDrive: '知识',
          secondaryDrive: '真理',
          ambition: 0.7,
          altruism: 0.6,
          powerSeeking: 0.2
        },
        narrativeRole: {
          role: '导师',
          importance: 0.7,
          influence: 0.8,
          agency: 0.6
        }
      },
      clusterType: '学术',
      weight: 1.0
    });

    // 商人模板
    this.addTemplate({
      id: 'merchant_template',
      name: '商人',
      description: '追求财富和商业成功的NPC',
      gene: {
        personality: {
          openness: 0.6,
          conscientiousness: 0.7,
          extraversion: 0.8,
          agreeableness: 0.5,
          neuroticism: 0.4,
          riskTolerance: 0.7,
          patience: 0.6,
          curiosity: 0.6,
          loyalty: 0.5
        },
        motivation: {
          primaryDrive: '财富',
          secondaryDrive: '成功',
          ambition: 0.8,
          altruism: 0.3,
          powerSeeking: 0.6
        },
        narrativeRole: {
          role: '配角',
          importance: 0.6,
          influence: 0.7,
          agency: 0.8
        }
      },
      clusterType: '商业',
      weight: 1.0
    });

    // 战士模板
    this.addTemplate({
      id: 'warrior_template',
      name: '战士',
      description: '勇敢善战的NPC',
      gene: {
        personality: {
          openness: 0.4,
          conscientiousness: 0.8,
          extraversion: 0.7,
          agreeableness: 0.4,
          neuroticism: 0.3,
          riskTolerance: 0.9,
          patience: 0.5,
          curiosity: 0.4,
          loyalty: 0.9
        },
        motivation: {
          primaryDrive: '荣誉',
          secondaryDrive: '保护',
          ambition: 0.6,
          altruism: 0.7,
          powerSeeking: 0.4
        },
        narrativeRole: {
          role: '伙伴',
          importance: 0.7,
          influence: 0.6,
          agency: 0.8
        }
      },
      clusterType: '军事',
      weight: 1.0
    });

    // 艺术家模板
    this.addTemplate({
      id: 'artist_template',
      name: '艺术家',
      description: '追求艺术和美的NPC',
      gene: {
        personality: {
          openness: 0.9,
          conscientiousness: 0.5,
          extraversion: 0.6,
          agreeableness: 0.7,
          neuroticism: 0.6,
          riskTolerance: 0.7,
          patience: 0.4,
          curiosity: 0.9,
          loyalty: 0.6
        },
        motivation: {
          primaryDrive: '创造',
          secondaryDrive: '美',
          ambition: 0.7,
          altruism: 0.5,
          powerSeeking: 0.2
        },
        narrativeRole: {
          role: '配角',
          importance: 0.6,
          influence: 0.5,
          agency: 0.7
        }
      },
      clusterType: '艺术',
      weight: 1.0
    });

    // 普通人模板
    this.addTemplate({
      id: 'commoner_template',
      name: '普通人',
      description: '平凡的日常NPC',
      gene: {
        personality: {
          openness: 0.5,
          conscientiousness: 0.6,
          extraversion: 0.5,
          agreeableness: 0.6,
          neuroticism: 0.5,
          riskTolerance: 0.4,
          patience: 0.6,
          curiosity: 0.5,
          loyalty: 0.6
        },
        motivation: {
          primaryDrive: '生存',
          secondaryDrive: '安全',
          ambition: 0.4,
          altruism: 0.5,
          powerSeeking: 0.2
        },
        narrativeRole: {
          role: '中立者',
          importance: 0.3,
          influence: 0.3,
          agency: 0.4
        }
      },
      clusterType: '平民',
      weight: 1.0
    });

    // 反派模板
    this.addTemplate({
      id: 'villain_template',
      name: '反派',
      description: '具有邪恶倾向的NPC',
      gene: {
        personality: {
          openness: 0.6,
          conscientiousness: 0.3,
          extraversion: 0.7,
          agreeableness: 0.2,
          neuroticism: 0.8,
          riskTolerance: 0.8,
          patience: 0.3,
          curiosity: 0.6,
          loyalty: 0.2
        },
        motivation: {
          primaryDrive: '权力',
          secondaryDrive: '复仇',
          ambition: 0.9,
          altruism: 0.1,
          powerSeeking: 0.9
        },
        narrativeRole: {
          role: '反派',
          importance: 0.9,
          influence: 0.8,
          agency: 0.9
        }
      },
      clusterType: '黑暗',
      weight: 0.5
    });
  }

  // 添加模板
  addTemplate(template: GeneTemplate): void {
    this.templates.set(template.id, template);
  }

  // 获取模板
  getTemplate(id: string): GeneTemplate | undefined {
    return this.templates.get(id);
  }

  // 获取所有模板
  getAllTemplates(): GeneTemplate[] {
    return Array.from(this.templates.values());
  }

  // 根据簇类型获取模板
  getTemplatesByClusterType(clusterType: string): GeneTemplate[] {
    return Array.from(this.templates.values()).filter(
      template => template.clusterType === clusterType
    );
  }

  // 生成基于模板的NPC基因
  generateFromTemplate(templateId: string, clusterId: string): NPCGene | null {
    const template = this.getTemplate(templateId);
    if (!template) return null;

    // 基于模板生成基因
    const baseGene = this.generator.generateNPCGene(clusterId, template.clusterType);
    
    // 应用模板基因特征
    if (template.gene.personality) {
      Object.assign(baseGene.personality, template.gene.personality);
    }
    if (template.gene.motivation) {
      Object.assign(baseGene.motivation, template.gene.motivation);
    }
    if (template.gene.narrativeRole) {
      Object.assign(baseGene.narrativeRole, template.gene.narrativeRole);
    }

    return baseGene;
  }

  // 根据簇类型智能选择模板
  selectTemplateForCluster(clusterType: string): GeneTemplate {
    const clusterTemplates = this.getTemplatesByClusterType(clusterType);
    
    if (clusterTemplates.length > 0) {
      // 根据权重随机选择
      const totalWeight = clusterTemplates.reduce((sum, t) => sum + t.weight, 0);
      let random = Math.random() * totalWeight;
      
      for (const template of clusterTemplates) {
        random -= template.weight;
        if (random <= 0) {
          return template;
        }
      }
    }
    
    // 如果没有找到特定类型的模板，使用普通人模板
    return this.getTemplate('commoner_template')!;
  }

  // 创建模板变体
  createTemplateVariant(templateId: string, variationRate: number = 0.2): GeneTemplate | null {
    const original = this.getTemplate(templateId);
    if (!original) return null;

    const variant: GeneTemplate = {
      ...original,
      id: `${templateId}_variant_${Date.now()}`,
      name: `${original.name} (变体)`,
      description: `${original.description}的变体版本`,
      gene: { ...original.gene }
    };

    // 对基因进行变异
    if (variant.gene.personality) {
      this.mutatePersonality(variant.gene.personality, variationRate);
    }
    if (variant.gene.motivation) {
      this.mutateMotivation(variant.gene.motivation, variationRate);
    }
    if (variant.gene.narrativeRole) {
      this.mutateNarrativeRole(variant.gene.narrativeRole, variationRate);
    }

    return variant;
  }

  // 变异人格基因
  private mutatePersonality(personality: any, rate: number): void {
    for (const key in personality) {
      if (typeof personality[key] === 'number') {
        if (Math.random() < rate) {
          personality[key] = Math.max(0, Math.min(1, personality[key] + (Math.random() - 0.5) * 0.4));
        }
      }
    }
  }

  // 变异动机基因
  private mutateMotivation(motivation: any, rate: number): void {
    for (const key in motivation) {
      if (typeof motivation[key] === 'number') {
        if (Math.random() < rate) {
          motivation[key] = Math.max(0, Math.min(1, motivation[key] + (Math.random() - 0.5) * 0.4));
        }
      }
    }
  }

  // 变异叙事角色基因
  private mutateNarrativeRole(role: any, rate: number): void {
    for (const key in role) {
      if (typeof role[key] === 'number') {
        if (Math.random() < rate) {
          role[key] = Math.max(0, Math.min(1, role[key] + (Math.random() - 0.5) * 0.4));
        }
      }
    }
  }

  // 评估模板质量
  assessTemplateQuality(template: GeneTemplate): number {
    let quality = 0;
    let factors = 0;

    // 评估基因完整性
    if (template.gene.personality) {
      const personality = template.gene.personality;
      const personalityScore = Object.values(personality).reduce((sum: number, val: any) => sum + val, 0) / Object.keys(personality).length;
      quality += personalityScore * 0.3;
      factors += 0.3;
    }

    if (template.gene.motivation) {
      const motivation = template.gene.motivation;
      const motivationScore = Object.values(motivation).reduce((sum: number, val: any) => sum + val, 0) / Object.keys(motivation).length;
      quality += motivationScore * 0.3;
      factors += 0.3;
    }

    if (template.gene.narrativeRole) {
      const role = template.gene.narrativeRole;
      const roleScore = Object.values(role).reduce((sum: number, val: any) => sum + val, 0) / Object.keys(role).length;
      quality += roleScore * 0.2;
      factors += 0.2;
    }

    // 评估描述质量
    if (template.description && template.description.length > 10) {
      quality += 0.2;
      factors += 0.2;
    }

    return factors > 0 ? quality / factors : 0;
  }

  // 获取最佳模板
  getBestTemplates(count: number = 5): GeneTemplate[] {
    const templates = this.getAllTemplates();
    return templates
      .sort((a, b) => this.assessTemplateQuality(b) - this.assessTemplateQuality(a))
      .slice(0, count);
  }

  // 清理低质量模板
  cleanupLowQualityTemplates(threshold: number = 0.3): void {
    for (const [id, template] of this.templates) {
      if (this.assessTemplateQuality(template) < threshold) {
        this.templates.delete(id);
      }
    }
  }
}