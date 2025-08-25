// 基础类型定义
export interface NPCGene {
  id: string;
  clusterId: string;
  personality: PersonalityGene;
  background: BackgroundGene;
  motivation: MotivationGene;
  relationship: RelationshipGene;
  expression: ExpressionGene;
  communication: CommunicationGene;
  emotion: EmotionGene;
  narrativeRole: NarrativeRoleGene;
  storyArc: StoryArcGene;
  conflictStyle: ConflictStyleGene;
  createdAt: Date;
  updatedAt: Date;
}

export interface PersonalityGene {
  openness: number;
  conscientiousness: number;
  extraversion: number;
  agreeableness: number;
  neuroticism: number;
  riskTolerance: number;
  patience: number;
  curiosity: number;
  loyalty: number;
}

export interface BackgroundGene {
  origin: string;
  socialClass: number;
  education: number;
  occupation: string;
  lifeExperience: number;
  culturalBackground: string[];
  trauma: string[];
  achievements: string[];
  relationships: string[];
}

export interface MotivationGene {
  primaryDrive: string;
  secondaryDrive: string;
  fears: string[];
  desires: string[];
  values: string[];
  goals: string[];
  ambition: number;
  altruism: number;
  powerSeeking: number;
}

export interface RelationshipGene {
  trustLevel: number;
  empathy: number;
  socialSkills: number;
  conflictResolution: number;
  relationshipStyle: string;
  attachmentStyle: string;
  communicationPreference: string;
}

export interface ExpressionGene {
  creativity: number;
  expressiveness: number;
  humor: number;
  sarcasm: number;
  formality: number;
  vocabulary: number;
}

export interface CommunicationGene {
  verbosity: number;
  clarity: number;
  persuasiveness: number;
  listening: number;
  assertiveness: number;
}

export interface EmotionGene {
  emotionalRange: number;
  emotionalControl: number;
  empathy: number;
  optimism: number;
  anxiety: number;
}

export interface NarrativeRoleGene {
  role: string;
  importance: number;
  influence: number;
  agency: number;
}

export interface StoryArcGene {
  arcType: string;
  complexity: number;
  pacing: number;
  tension: number;
  resolution: number;
}

export interface ConflictStyleGene {
  approach: string;
  intensity: number;
  persistence: number;
  compromise: number;
}

// 系统接口
export interface GeneTemplate {
  id: string;
  name: string;
  description: string;
  gene: Partial<NPCGene>;
  clusterType: string;
  weight: number;
}

export interface GenePool {
  id: string;
  clusterId: string;
  genes: NPCGene[];
  templates: GeneTemplate[];
  generation: number;
}

export interface MutationConfig {
  pointMutationRate: number;
  structuralMutationRate: number;
  crossoverRate: number;
  selectionPressure: number;
}

export interface ExpressionResult {
  behavior: BehaviorProfile;
  dialogueStyle: DialogueStyle;
  emotionalResponse: EmotionalResponse;
  decisionMaking: DecisionMaking;
}

export interface BehaviorProfile {
  communicationStyle: string;
  socialInteraction: string;
  riskTaking: number;
  patience: number;
}

export interface DialogueStyle {
  formality: number;
  complexity: number;
  emotionality: number;
  vocabulary: number;
  humor: number;
}

export interface EmotionalResponse {
  primaryEmotion: string;
  intensity: number;
  expression: string;
  regulation: number;
}

export interface DecisionMaking {
  style: string;
  speed: number;
  riskTolerance: number;
  analytical: number;
}