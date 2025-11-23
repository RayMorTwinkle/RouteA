#!/usr/bin/env python3
"""
选择操作基类
"""

from abc import ABC, abstractmethod
from typing import List
from core.individual import Individual


class SelectionOperator(ABC):
    """选择操作基类"""
    
    @abstractmethod
    def select(self, population: List[Individual], num_selected: int) -> List[Individual]:
        """
        从种群中选择个体
        
        Args:
            population: 种群列表
            num_selected: 需要选择的个体数量
            
        Returns:
            被选择的个体列表
        """
        pass
    
    @classmethod
    def create(cls, method: str, **kwargs):
        """
        工厂方法，创建指定的选择算子
        
        Args:
            method: 选择方法名称
            **kwargs: 额外参数
            
        Returns:
            选择算子实例
        """
        from .roulette_selection import RouletteSelection
        from .tournament_selection import TournamentSelection
        from .rank_selection import RankSelection
        
        if method == "roulette":
            return RouletteSelection(**kwargs)
        elif method == "tournament":
            return TournamentSelection(**kwargs)
        elif method == "rank":
            return RankSelection(**kwargs)
        else:
            raise ValueError(f"未知的选择方法: {method}")