#!/usr/bin/env python3
"""
扰乱变异算子
"""

import numpy as np
from ga_tsp import Individual
from .base_mutation import MutationOperator


class ScrambleMutation(MutationOperator):
    """扰乱变异算子"""
    
    def mutate(self, individual: Individual) -> None:
        """
        执行扰乱变异：随机选择一个子序列并打乱顺序
        
        Args:
            individual: 需要变异的个体
        """
        chromosome = individual.chromosome
        n = len(chromosome)
        
        if n < 2:
            return  # 无法进行扰乱
        
        # 随机选择两个不同的位置
        pos1, pos2 = sorted(np.random.choice(range(n), size=2, replace=False))
        
        # 提取子序列并打乱顺序
        subsequence = chromosome[pos1:pos2+1]
        np.random.shuffle(subsequence)
        
        # 将打乱后的子序列放回原位置
        chromosome[pos1:pos2+1] = subsequence