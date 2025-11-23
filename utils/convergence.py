#!/usr/bin/env python3
"""
收敛曲线记录模块
"""

from typing import List


class ConvergenceTracker:
    """收敛曲线跟踪器"""
    
    def __init__(self):
        self.best_fitness_history = []
        self.average_fitness_history = []
        self.worst_fitness_history = []
    
    def record(self, population_fitness: List[float] or float) -> None:
        """
        记录当前代的适应度信息
        
        Args:
            population_fitness: 种群适应度列表或最优适应度值
        """
        if isinstance(population_fitness, (int, float)):
            # 如果传入的是单个值，假设是最优适应度
            best_fitness = population_fitness
            average_fitness = population_fitness
            worst_fitness = population_fitness
        else:
            # 如果传入的是适应度列表
            if not population_fitness:
                return
            
            best_fitness = max(population_fitness)
            average_fitness = sum(population_fitness) / len(population_fitness)
            worst_fitness = min(population_fitness)
        
        self.best_fitness_history.append(best_fitness)
        self.average_fitness_history.append(average_fitness)
        self.worst_fitness_history.append(worst_fitness)
    
    def get_curve(self) -> List[float]:
        """
        获取收敛曲线（最优适应度历史）
        
        Returns:
            最优适应度历史列表
        """
        return self.best_fitness_history
    
    def get_best_fitness(self) -> float:
        """
        获取历史最优适应度
        
        Returns:
            历史最优适应度值
        """
        if not self.best_fitness_history:
            return 0.0
        return max(self.best_fitness_history)
    
    def get_convergence_info(self) -> dict:
        """
        获取收敛信息
        
        Returns:
            包含收敛信息的字典
        """
        if not self.best_fitness_history:
            return {}
        
        return {
            'best_fitness': max(self.best_fitness_history),
            'average_fitness': sum(self.average_fitness_history) / len(self.average_fitness_history),
            'worst_fitness': min(self.worst_fitness_history),
            'generations': len(self.best_fitness_history),
            'convergence_generation': self._find_convergence_generation()
        }
    
    def _find_convergence_generation(self) -> int:
        """
        找到收敛的代数
        
        Returns:
            收敛代数
        """
        if len(self.best_fitness_history) < 2:
            return 0
        
        # 寻找适应度不再显著改善的代数
        threshold = 1e-6
        for i in range(len(self.best_fitness_history) - 1, 0, -1):
            improvement = self.best_fitness_history[i] - self.best_fitness_history[i-1]
            if improvement > threshold:
                return i
        
        return 0
    
    def reset(self) -> None:
        """重置记录器"""
        self.best_fitness_history.clear()
        self.average_fitness_history.clear()
        self.worst_fitness_history.clear()