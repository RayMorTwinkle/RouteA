#!/usr/bin/env python3
"""
精英保留机制
"""

from typing import List
from ga_tsp import Individual


def elite_preservation(parent_population: List[Individual], 
                     offspring_population: List[Individual], 
                     elite_size: int) -> List[Individual]:
    """
    精英保留策略：确保最优个体不会丢失
    
    Args:
        parent_population: 父代种群
        offspring_population: 子代种群
        elite_size: 精英保留数量
        
    Returns:
        新一代种群
    """
    if elite_size == 0:
        return offspring_population
    
    # 从父代中选择精英个体（适应度最高的）
    sorted_parents = sorted(parent_population, key=lambda ind: ind.fitness, reverse=True)
    elites = sorted_parents[:elite_size]
    
    # 从子代中选择优秀个体（适应度最高的）
    sorted_offspring = sorted(offspring_population, key=lambda ind: ind.fitness, reverse=True)
    
    # 合并父代精英和子代优秀个体
    combined_population = elites + sorted_offspring
    
    # 按适应度排序并选择前population_size个
    combined_population = sorted(combined_population, key=lambda ind: ind.fitness, reverse=True)
    new_population = combined_population[:len(parent_population)]
    
    # 确保精英个体确实被保留
    best_parent_fitness = max(ind.fitness for ind in parent_population)
    best_new_fitness = max(ind.fitness for ind in new_population)
    
    # 如果最优个体丢失了，强制保留它
    if best_new_fitness < best_parent_fitness:
        # 找到父代最优个体
        best_parent = max(parent_population, key=lambda ind: ind.fitness)
        # 替换新种群中最差的个体
        worst_index = min(range(len(new_population)), key=lambda i: new_population[i].fitness)
        new_population[worst_index] = best_parent
    
    return new_population


def adaptive_elite_preservation(parent_population: List[Individual], 
                              offspring_population: List[Individual], 
                              elite_size: int,
                              generation: int,
                              max_generations: int) -> List[Individual]:
    """
    自适应精英保留策略：根据进化代数调整精英保留数量
    
    Args:
        parent_population: 父代种群
        offspring_population: 子代种群
        elite_size: 基础精英保留数量
        generation: 当前代数
        max_generations: 最大代数
        
    Returns:
        新一代种群
    """
    # 随着进化进行，逐渐减少精英保留数量
    progress = generation / max_generations
    adaptive_elite_size = max(1, int(elite_size * (1 - progress * 0.5)))
    
    return elite_preservation(parent_population, offspring_population, adaptive_elite_size)