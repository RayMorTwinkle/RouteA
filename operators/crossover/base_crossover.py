#!/usr/bin/env python3
"""
交叉操作基类
"""

from abc import ABC, abstractmethod
from core.individual import Individual


class CrossoverOperator(ABC):
    """交叉操作基类"""
    
    @abstractmethod
    def crossover(self, parent1: Individual, parent2: Individual) -> tuple:
        """
        对两个父代个体进行交叉操作
        
        Args:
            parent1: 第一个父代个体
            parent2: 第二个父代个体
            
        Returns:
            两个子代个体 (child1, child2)
        """
        pass
    
    @classmethod
    def create(cls, method: str, **kwargs):
        """
        工厂方法，创建指定的交叉算子
        
        Args:
            method: 交叉方法名称
            **kwargs: 额外参数
            
        Returns:
            交叉算子实例
        """
        from .order_crossover import OrderCrossover
        
        if method == "order":
            return OrderCrossover(**kwargs)
        else:
            raise ValueError(f"未知的交叉方法: {method}")