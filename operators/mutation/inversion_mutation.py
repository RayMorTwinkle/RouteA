#!/usr/bin/env python3
"""
倒置变异算子
"""

import numpy as np
from ga_tsp import Individual
from .base_mutation import MutationOperator


class InversionMutation(MutationOperator):
    """倒置变异算子"""
    
    def mutate(self, individual: Individual) -> None:
        """
        执行倒置变异：随机选择一个子序列并倒置
        
        Args:
            individual: 需要变异的个体
        """
        chromosome = individual.chromosome
        n = len(chromosome)
        
        if n < 2:
            return  # 无法进行倒置
        
        # 随机选择两个不同的位置
        pos1, pos2 = sorted(np.random.choice(range(n), size=2, replace=False))
        
        # 倒置子序列
        chromosome[pos1:pos2+1] = chromosome[pos1:pos2+1][::-1]