import { NPCGene, GenePool, MutationConfig } from '../types/genes';
import { GeneGenerator } from './generator';
import { GeneExpression } from './expression';

export class GenePoolManager {
  private pools: Map<string, GenePool> = new Map();
  private generator: GeneGenerator;
  private expression: GeneExpression;
  private mutationConfig: MutationConfig;

  constructor(mutationConfig?: Partial<MutationConfig>) {
    this.generator = new GeneGenerator();
    this.expression = new GeneExpression();
    this.mutationConfig = {
      pointMutationRate: 0.1,
      structuralMutationRate: 0.05,
      crossoverRate: 0.7,
      selectionPressure: 0.8,
      ...mutationConfig
    };
  }

  // 创建基因池
  createPool(clusterId: string, clusterType: string, initialSize: number = 100): GenePool {
    const pool: GenePool = {
      id: `pool_${clusterId}_${Date.now()}`,
      clusterId,
      genes: [],
      templates: [],
      generation: 0
    };

    // 生成初始基因
    for (let i = 0; i < initialSize; i++) {
      const gene = this.generator.generateNPCGene(clusterId, clusterType);
      pool.genes.push(gene);
    }

    this.pools.set(clusterId, pool);
    return pool;
  }

  // 获取基因池
  getPool(clusterId: string): GenePool | undefined {
    return this.pools.get(clusterId);
  }

  // 获取所有基因池
  getAllPools(): GenePool[] {
    return Array.from(this.pools.values());
  }

  // 向池中添加基因
  addGene(clusterId: string, gene: NPCGene): void {
    const pool = this.pools.get(clusterId);
    if (pool) {
      pool.genes.push(gene);
    }
  }

  // 从池中移除基因
  removeGene(clusterId: string, geneId: string): boolean {
    const pool = this.pools.get(clusterId);
    if (pool) {
      const index = pool.genes.findIndex(g => g.id === geneId);
      if (index !== -1) {
        pool.genes.splice(index, 1);
        return true;
      }
    }
    return false;
  }

  // 选择基因（基于适应度）
  selectGenes(clusterId: string, count: number, environment: string = 'default'): NPCGene[] {
    const pool = this.pools.get(clusterId);
    if (!pool || pool.genes.length === 0) return [];

    // 计算每个基因的适应度
    const genesWithFitness = pool.genes.map(gene => ({
      gene,
      fitness: this.expression.assessFitness(gene, environment)
    }));

    // 根据适应度排序
    genesWithFitness.sort((a, b) => b.fitness - a.fitness);

    // 选择前N个基因
    return genesWithFitness.slice(0, count).map(item => item.gene);
  }

  // 锦标赛选择
  tournamentSelection(clusterId: string, count: number, tournamentSize: number = 3): NPCGene[] {
    const pool = this.pools.get(clusterId);
    if (!pool || pool.genes.length === 0) return [];

    const selected: NPCGene[] = [];

    for (let i = 0; i < count; i++) {
      // 随机选择tournamentSize个基因
      const tournament = [];
      const poolGenes = [...pool.genes];
      
      for (let j = 0; j < tournamentSize && poolGenes.length > 0; j++) {
        const index = Math.floor(Math.random() * poolGenes.length);
        tournament.push(poolGenes[index]);
        poolGenes.splice(index, 1);
      }

      // 选择适应度最高的
      if (tournament.length > 0) {
        const best = tournament.reduce((prev, current) => 
          this.expression.assessFitness(current, 'default') > this.expression.assessFitness(prev, 'default') ? current : prev
        );
        selected.push(best);
      }
    }

    return selected;
  }

  // 轮盘赌选择
  rouletteWheelSelection(clusterId: string, count: number): NPCGene[] {
    const pool = this.pools.get(clusterId);
    if (!pool || pool.genes.length === 0) return [];

    // 计算适应度总和
    const totalFitness = pool.genes.reduce((sum, gene) => 
      sum + this.expression.assessFitness(gene, 'default'), 0);

    if (totalFitness === 0) return [];

    const selected: NPCGene[] = [];

    for (let i = 0; i < count; i++) {
      const random = Math.random() * totalFitness;
      let currentSum = 0;

      for (const gene of pool.genes) {
        currentSum += this.expression.assessFitness(gene, 'default');
        if (currentSum >= random) {
          selected.push(gene);
          break;
        }
      }
    }

    return selected;
  }

  // 基因池进化
  evolvePool(clusterId: string, environment: string = 'default'): boolean {
    const pool = this.pools.get(clusterId);
    if (!pool || pool.genes.length < 2) return false;

    // 选择父母
    const parents = this.selectGenes(clusterId, Math.floor(pool.genes.length * 0.5), environment);
    
    if (parents.length < 2) return false;

    const newGeneration: NPCGene[] = [];

    // 保留最优基因（精英保留）
    const eliteCount = Math.floor(pool.genes.length * 0.1);
    const elite = this.selectGenes(clusterId, eliteCount, environment);
    newGeneration.push(...elite);

    // 生成新一代
    while (newGeneration.length < pool.genes.length) {
      // 选择父母
      const parent1 = parents[Math.floor(Math.random() * parents.length)];
      const parent2 = parents[Math.floor(Math.random() * parents.length)];

      let child: NPCGene;

      // 交叉或复制
      if (Math.random() < this.mutationConfig.crossoverRate) {
        child = this.generator.crossover(parent1, parent2);
      } else {
        child = Math.random() < 0.5 ? { ...parent1 } : { ...parent2 };
        child.id = `npc_${clusterId}_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
        child.createdAt = new Date();
        child.updatedAt = new Date();
      }

      // 变异
      if (Math.random() < this.mutationConfig.pointMutationRate) {
        child = this.generator.mutateGene(child);
      }

      newGeneration.push(child);
    }

    // 更新基因池
    pool.genes = newGeneration;
    pool.generation++;
    pool.updatedAt = new Date();

    return true;
  }

  // 基因池统计
  getPoolStats(clusterId: string): {
    size: number;
    generation: number;
    averageFitness: number;
    bestFitness: number;
    diversity: number;
  } | null {
    const pool = this.pools.get(clusterId);
    if (!pool) return null;

    const fitnesses = pool.genes.map(gene => this.expression.assessFitness(gene, 'default'));
    const averageFitness = fitnesses.reduce((sum, f) => sum + f, 0) / fitnesses.length;
    const bestFitness = Math.max(...fitnesses);

    // 计算基因多样性
    let totalSimilarity = 0;
    let comparisons = 0;

    for (let i = 0; i < pool.genes.length; i++) {
      for (let j = i + 1; j < pool.genes.length; j++) {
        totalSimilarity += this.expression.calculateSimilarity(pool.genes[i], pool.genes[j]);
        comparisons++;
      }
    }

    const diversity = comparisons > 0 ? 1 - (totalSimilarity / comparisons) : 0;

    return {
      size: pool.genes.length,
      generation: pool.generation,
      averageFitness,
      bestFitness,
      diversity
    };
  }

  // 基因池优化
  optimizePool(clusterId: string, targetSize: number, environment: string = 'default'): void {
    const pool = this.pools.get(clusterId);
    if (!pool) return;

    // 如果池太小，添加新基因
    if (pool.genes.length < targetSize) {
      const needed = targetSize - pool.genes.length;
      for (let i = 0; i < needed; i++) {
        const bestGenes = this.selectGenes(clusterId, 2, environment);
        if (bestGenes.length >= 2) {
          const child = this.generator.crossover(bestGenes[0], bestGenes[1]);
          pool.genes.push(child);
        } else {
          const newGene = this.generator.generateNPCGene(clusterId, 'default');
          pool.genes.push(newGene);
        }
      }
    }

    // 如果池太大，移除最差的基因
    if (pool.genes.length > targetSize) {
      const fitnesses = pool.genes.map(gene => ({
        gene,
        fitness: this.expression.assessFitness(gene, environment)
      }));

      fitnesses.sort((a, b) => a.fitness - b.fitness);
      const toRemove = fitnesses.slice(0, pool.genes.length - targetSize);
      
      toRemove.forEach(item => {
        const index = pool.genes.findIndex(g => g.id === item.gene.id);
        if (index !== -1) {
          pool.genes.splice(index, 1);
        }
      });
    }
  }

  // 基因池迁移
  migrateGenes(fromClusterId: string, toClusterId: string, count: number = 5): boolean {
    const fromPool = this.pools.get(fromClusterId);
    const toPool = this.pools.get(toClusterId);

    if (!fromPool || !toPool) return false;

    // 选择要迁移的基因
    const migrants = this.selectGenes(fromClusterId, count, 'default');
    
    // 添加到目标池
    migrants.forEach(gene => {
      const migrant = { ...gene };
      migrant.clusterId = toClusterId;
      migrant.id = `npc_${toClusterId}_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
      migrant.createdAt = new Date();
      migrant.updatedAt = new Date();
      toPool.genes.push(migrant);
    });

    return true;
  }

  // 清理基因池
  cleanupPool(clusterId: string, fitnessThreshold: number = 0.1): void {
    const pool = this.pools.get(clusterId);
    if (!pool) return;

    // 移除低适应度基因
    pool.genes = pool.genes.filter(gene => 
      this.expression.assessFitness(gene, 'default') >= fitnessThreshold
    );
  }

  // 批量进化所有池
  evolveAllPools(environment: string = 'default'): void {
    for (const [clusterId, pool] of this.pools) {
      if (pool.genes.length >= 2) {
        this.evolvePool(clusterId, environment);
      }
    }
  }

  // 获取全局统计
  getGlobalStats(): {
    totalPools: number;
    totalGenes: number;
    averageGeneration: number;
    averageFitness: number;
    bestPool: string;
    worstPool: string;
  } {
    const pools = Array.from(this.pools.values());
    
    if (pools.length === 0) {
      return {
        totalPools: 0,
        totalGenes: 0,
        averageGeneration: 0,
        averageFitness: 0,
        bestPool: '',
        worstPool: ''
      };
    }

    const totalGenes = pools.reduce((sum, pool) => sum + pool.genes.length, 0);
    const averageGeneration = pools.reduce((sum, pool) => sum + pool.generation, 0) / pools.length;

    let totalFitness = 0;
    let totalFitnessCount = 0;
    let bestFitness = -1;
    let worstFitness = 1;
    let bestPoolId = '';
    let worstPoolId = '';

    for (const pool of pools) {
      const stats = this.getPoolStats(pool.clusterId);
      if (stats) {
        totalFitness += stats.averageFitness * stats.size;
        totalFitnessCount += stats.size;

        if (stats.bestFitness > bestFitness) {
          bestFitness = stats.bestFitness;
          bestPoolId = pool.clusterId;
        }

        if (stats.bestFitness < worstFitness) {
          worstFitness = stats.bestFitness;
          worstPoolId = pool.clusterId;
        }
      }
    }

    const averageFitness = totalFitnessCount > 0 ? totalFitness / totalFitnessCount : 0;

    return {
      totalPools: pools.length,
      totalGenes,
      averageGeneration,
      averageFitness,
      bestPool: bestPoolId,
      worstPool: worstPoolId
    };
  }
}