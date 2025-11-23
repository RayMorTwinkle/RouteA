#!/usr/bin/env python3
"""
变异操作基类
"""

from abc import ABC, abstractmethod
from core.individual import Individual


class MutationOperator(ABC):
    """变异操作基类"""
    
    @abstractmethod
    def mutate(self, individual: Individual) -> None:
        """
        对个体进行变异操作
        
        Args:
            individual: 需要变异的个体
        """
        pass
    
    @classmethod
    def create(cls, method: str, **kwargs):
        """
        工厂方法，创建指定的变异算子
        
        Args:
            method: 变异方法名称
            **kwargs: 额外参数
            
        Returns:
            变异算子实例
        """
        from .swap_mutation import SwapMutation
        from .inversion_mutation import InversionMutation
        from .scramble_mutation import ScrambleMutation
        
        if method == "swap":
            return SwapMutation(**kwargs)
        elif method == "inversion":
            return InversionMutation(**kwargs)
        elif method == "scramble":
            return ScrambleMutation(**kwargs)
        else:
            raise ValueError(f"未知的变异方法: {method}")