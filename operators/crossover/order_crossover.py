#!/usr/bin/env python3
"""
顺序交叉算子 (Order Crossover - OX)
"""

import numpy as np
from ga_tsp import Individual
from .base_crossover import CrossoverOperator


class OrderCrossover(CrossoverOperator):
    """顺序交叉算子"""
    
    def crossover(self, parent1: Individual, parent2: Individual) -> tuple:
        """
        执行顺序交叉操作
        
        Args:
            parent1: 第一个父代个体
            parent2: 第二个父代个体
            
        Returns:
            两个子代个体 (child1, child2)
        """
        chromosome1 = parent1.chromosome.copy()
        chromosome2 = parent2.chromosome.copy()
        
        n = len(chromosome1)
        
        # 随机选择两个交叉点
        crossover_points = sorted(np.random.choice(range(1, n), size=2, replace=False))
        start, end = crossover_points
        
        # 创建子代染色体
        child1_chromosome = self._ox_crossover(chromosome1, chromosome2, start, end)
        child2_chromosome = self._ox_crossover(chromosome2, chromosome1, start, end)
        
        # 创建子代个体
        child1 = Individual(child1_chromosome)
        child2 = Individual(child2_chromosome)
        
        return child1, child2
    
    def _ox_crossover(self, parent1: list, parent2: list, start: int, end: int) -> list:
        """
        执行单个顺序交叉操作
        
        Args:
            parent1: 第一个父代染色体
            parent2: 第二个父代染色体
            start: 交叉起始点
            end: 交叉结束点
            
        Returns:
            子代染色体
        """
        n = len(parent1)
        child = [None] * n
        
        # 复制父代1的交叉段到子代
        child[start:end] = parent1[start:end]
        
        # 从父代2中按顺序填充剩余位置
        current_pos = end % n
        parent2_pos = end % n
        
        while None in child:
            # 如果当前位置为空，且父代2的当前基因不在子代中
            if child[current_pos] is None:
                gene = parent2[parent2_pos]
                
                # 如果基因不在子代中，则填充
                if gene not in child:
                    child[current_pos] = gene
                    current_pos = (current_pos + 1) % n
                else:
                    parent2_pos = (parent2_pos + 1) % n
            else:
                current_pos = (current_pos + 1) % n
        
        return child