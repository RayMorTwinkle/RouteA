#!/usr/bin/env python3
"""
交换变异算子
"""

import numpy as np
from ga_tsp import Individual
from .base_mutation import MutationOperator


class SwapMutation(MutationOperator):
    """交换变异算子"""
    
    def mutate(self, individual: Individual) -> None:
        """
        执行交换变异：随机交换两个城市的位置
        
        Args:
            individual: 需要变异的个体
        """
        chromosome = individual.chromosome
        n = len(chromosome)
        
        if n < 2:
            return  # 无法进行交换
        
        # 随机选择两个不同的位置
        pos1, pos2 = np.random.choice(range(n), size=2, replace=False)
        
        # 交换两个位置的城市
        chromosome[pos1], chromosome[pos2] = chromosome[pos2], chromosome[pos1]