#!/usr/bin/env python3
"""
遗传算法解决TSP问题的核心类
"""

import numpy as np
from typing import List, Tuple

from core.individual import Individual
from core.initialization import initialize_population
from core.fitness import calculate_fitness
from core.distance import calculate_total_distance
from operators.selection.base_selection import SelectionOperator
from operators.crossover.base_crossover import CrossoverOperator
from operators.mutation.base_mutation import MutationOperator
from utils.elite_preservation import elite_preservation
from utils.convergence import ConvergenceTracker


class GATSP:
    """遗传算法TSP求解器"""
    
    def __init__(self, parameters):
        self.params = parameters
        self.convergence_tracker = ConvergenceTracker()
        
        # 初始化遗传算子
        self.selection_operator = SelectionOperator.create(self.params.selection_method)
        self.crossover_operator = CrossoverOperator.create(self.params.crossover_method)
        self.mutation_operator = MutationOperator.create(self.params.mutation_method)
    
    def run(self, cities: List[Tuple[float, float]]) -> Tuple[Individual, List[float]]:
        """运行遗传算法"""
        
        # 初始化种群
        population = initialize_population(
            len(cities), 
            self.params.population_size
        )
        
        # 计算初始适应度
        population = calculate_fitness(population, cities)
        
        # 记录初始收敛情况
        best_fitness = max(ind.fitness for ind in population)
        self.convergence_tracker.record(best_fitness)
        
        print("开始进化过程...")
        
        for generation in range(self.params.max_generations):
            # 选择
            selected_population = self.selection_operator.select(population, self.params.population_size)
            
            # 交叉
            offspring = []
            for i in range(0, len(selected_population), 2):
                if i + 1 < len(selected_population):
                    parent1 = selected_population[i]
                    parent2 = selected_population[i + 1]
                    
                    if np.random.random() < self.params.crossover_rate:
                        child1, child2 = self.crossover_operator.crossover(parent1, parent2)
                        offspring.extend([child1, child2])
                    else:
                        offspring.extend([parent1, parent2])
            
            # 变异
            for individual in offspring:
                if np.random.random() < self.params.mutation_rate:
                    self.mutation_operator.mutate(individual)
            
            # 计算子代适应度
            offspring = calculate_fitness(offspring, cities)
            
            # 精英保留
            population = elite_preservation(population, offspring, self.params.elite_size)
            
            # 记录收敛情况
            best_fitness = max(ind.fitness for ind in population)
            self.convergence_tracker.record(best_fitness)
            
            # 打印进度
            if generation % 50 == 0:
                best_distance = 1.0 / best_fitness
                print(f"第 {generation} 代, 最优路径长度: {best_distance:.2f}")
        
        # 返回最优个体和收敛曲线
        best_individual = max(population, key=lambda ind: ind.fitness)
        return best_individual, self.convergence_tracker.get_curve()