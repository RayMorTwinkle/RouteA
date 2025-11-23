#!/usr/bin/env python3
"""
轮盘赌选择算子
"""

import numpy as np
from typing import List
from ga_tsp import Individual
from .base_selection import SelectionOperator


class RouletteSelection(SelectionOperator):
    """轮盘赌选择"""
    
    def __init__(self, scaling_factor: float = 1.5):
        self.scaling_factor = scaling_factor
    
    def select(self, population: List[Individual], num_selected: int) -> List[Individual]:
        """
        使用轮盘赌选择方法选择个体
        
        Args:
            population: 种群列表
            num_selected: 需要选择的个体数量
            
        Returns:
            被选择的个体列表
        """
        if not population:
            return []
        
        # 计算适应度总和
        fitness_values = [ind.fitness for ind in population]
        
        # 适应度缩放（避免过早收敛）
        scaled_fitness = self._scale_fitness(fitness_values)
        
        # 计算选择概率
        total_fitness = sum(scaled_fitness)
        if total_fitness == 0:
            # 如果所有适应度都为0，则均匀选择
            probabilities = [1.0 / len(population)] * len(population)
        else:
            probabilities = [f / total_fitness for f in scaled_fitness]
        
        # 轮盘赌选择
        selected = []
        for _ in range(num_selected):
            # 生成随机数并选择个体
            r = np.random.random()
            cumulative_prob = 0.0
            
            for i, prob in enumerate(probabilities):
                cumulative_prob += prob
                if r <= cumulative_prob:
                    selected.append(population[i])
                    break
        
        return selected
    
    def _scale_fitness(self, fitness_values: List[float]) -> List[float]:
        """
        对适应度进行缩放
        
        Args:
            fitness_values: 适应度值列表
            
        Returns:
            缩放后的适应度值列表
        """
        if not fitness_values:
            return []
        
        min_fitness = min(fitness_values)
        max_fitness = max(fitness_values)
        
        if max_fitness == min_fitness:
            # 所有适应度相同
            return [1.0] * len(fitness_values)
        
        # 线性缩放
        scaled = []
        for f in fitness_values:
            scaled_fitness = f - min_fitness + (max_fitness - min_fitness) * (self.scaling_factor - 1)
            scaled.append(max(scaled_fitness, 0))  # 确保非负
        
        return scaled