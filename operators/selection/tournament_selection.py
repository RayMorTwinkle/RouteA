#!/usr/bin/env python3
"""
锦标赛选择算子
"""

import numpy as np
from typing import List
from ga_tsp import Individual
from .base_selection import SelectionOperator


class TournamentSelection(SelectionOperator):
    """锦标赛选择"""
    
    def __init__(self, tournament_size: int = 3):
        self.tournament_size = tournament_size
    
    def select(self, population: List[Individual], num_selected: int) -> List[Individual]:
        """
        使用锦标赛选择方法选择个体
        
        Args:
            population: 种群列表
            num_selected: 需要选择的个体数量
            
        Returns:
            被选择的个体列表
        """
        if not population:
            return []
        
        selected = []
        
        for _ in range(num_selected):
            # 随机选择 tournament_size 个个体进行锦标赛
            tournament_indices = np.random.choice(
                len(population), 
                size=min(self.tournament_size, len(population)), 
                replace=False
            )
            
            # 选择适应度最高的个体
            best_individual = None
            best_fitness = -float('inf')
            
            for idx in tournament_indices:
                individual = population[idx]
                if individual.fitness > best_fitness:
                    best_fitness = individual.fitness
                    best_individual = individual
            
            if best_individual is not None:
                selected.append(best_individual)
        
        return selected