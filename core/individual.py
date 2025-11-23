#!/usr/bin/env python3
"""
个体类定义模块
"""

from typing import List


class Individual:
    """个体类，表示一个TSP路径解"""
    
    def __init__(self, chromosome: List[int], fitness: float = None):
        self.chromosome = chromosome  # 染色体，表示城市访问顺序
        self.fitness = fitness  # 适应度值（路径总距离的倒数）
    
    def __repr__(self):
        return f"Individual(fitness={self.fitness:.2f}, path={self.chromosome})"