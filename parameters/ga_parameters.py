#!/usr/bin/env python3
"""
遗传算法参数设置类
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class GAParameters:
    """遗传算法参数配置"""
    
    # 基本参数
    population_size: int = 100          # 种群大小
    max_generations: int = 500          # 最大迭代次数
    crossover_rate: float = 0.8         # 交叉概率
    mutation_rate: float = 0.2          # 变异概率
    elite_size: int = 10                # 精英保留数量
    
    # 遗传算子选择
    selection_method: str = "tournament"  # 选择方法: roulette, tournament, rank
    crossover_method: str = "order"       # 交叉方法: order
    mutation_method: str = "swap"         # 变异方法: swap, inversion, scramble
    
    # 锦标赛选择参数
    tournament_size: int = 3            # 锦标赛大小
    
    # 轮盘赌选择参数
    scaling_factor: float = 1.5         # 适应度缩放因子
    
    # 排序选择参数
    selection_pressure: float = 1.5     # 选择压力
    
    def validate(self):
        """验证参数有效性"""
        assert self.population_size > 0, "种群大小必须大于0"
        assert self.max_generations > 0, "最大迭代次数必须大于0"
        assert 0 <= self.crossover_rate <= 1, "交叉概率必须在0-1之间"
        assert 0 <= self.mutation_rate <= 1, "变异概率必须在0-1之间"
        assert self.elite_size < self.population_size, "精英保留数量必须小于种群大小"
        
        assert self.selection_method in ["roulette", "tournament", "rank"], \
            "选择方法必须是roulette、tournament或rank"
        assert self.crossover_method in ["order"], \
            "交叉方法必须是order"
        assert self.mutation_method in ["swap", "inversion", "scramble"], \
            "变异方法必须是swap、inversion或scramble"
        
        if self.selection_method == "tournament":
            assert self.tournament_size > 0, "锦标赛大小必须大于0"
            assert self.tournament_size <= self.population_size, "锦标赛大小不能超过种群大小"
    
    def __post_init__(self):
        """初始化后验证参数"""
        self.validate()
    
    def __str__(self):
        """字符串表示"""
        return f"""遗传算法参数:
  种群大小: {self.population_size}
  最大迭代次数: {self.max_generations}
  交叉概率: {self.crossover_rate}
  变异概率: {self.mutation_rate}
  精英保留数量: {self.elite_size}
  选择方法: {self.selection_method}
  交叉方法: {self.crossover_method}
  变异方法: {self.mutation_method}"""