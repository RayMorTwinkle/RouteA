#!/usr/bin/env python3
"""
排序选择算子
"""

import numpy as np
from typing import List
from ga_tsp import Individual
from .base_selection import SelectionOperator


class RankSelection(SelectionOperator):
    """排序选择"""
    
    def __init__(self, selection_pressure: float = 1.5):
        self.selection_pressure = selection_pressure
    
    def select(self, population: List[Individual], num_selected: int) -> List[Individual]:
        """
        使用排序选择方法选择个体
        
        Args:
            population: 种群列表
            num_selected: 需要选择的个体数量
            
        Returns:
            被选择的个体列表
        """
        if not population:
            return []
        
        # 按适应度排序
        sorted_population = sorted(population, key=lambda ind: ind.fitness)
        
        # 计算每个排名的选择概率
        n = len(sorted_population)
        probabilities = self._calculate_rank_probabilities(n)
        
        # 轮盘赌选择
        selected = []
        for _ in range(num_selected):
            r = np.random.random()
            cumulative_prob = 0.0
            
            for i, prob in enumerate(probabilities):
                cumulative_prob += prob
                if r <= cumulative_prob:
                    selected.append(sorted_population[i])
                    break
        
        return selected
    
    def _calculate_rank_probabilities(self, n: int) -> List[float]:
        """
        计算每个排名的选择概率
        
        Args:
            n: 种群大小
            
        Returns:
            每个排名的概率列表
        """
        probabilities = []
        
        for rank in range(1, n + 1):
            # 排名越靠前（适应度越高），概率越大
            prob = (2 - self.selection_pressure) / n + \
                   (2 * rank * (self.selection_pressure - 1)) / (n * (n - 1))
            probabilities.append(prob)
        
        # 归一化概率
        total_prob = sum(probabilities)
        if total_prob > 0:
            probabilities = [p / total_prob for p in probabilities]
        
        return probabilities