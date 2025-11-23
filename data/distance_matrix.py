#!/usr/bin/env python3
"""
距离矩阵计算模块
计算城市之间的距离矩阵
"""

import numpy as np
from typing import List, Tuple


class DistanceMatrix:
    """距离矩阵类"""
    
    def __init__(self, cities: List[Tuple[float, float]]):
        """
        初始化距离矩阵
        
        Args:
            cities: 城市坐标列表
        """
        self.cities = cities
        self.num_cities = len(cities)
        self.matrix = self._calculate_distance_matrix()
    
    def _calculate_distance_matrix(self) -> np.ndarray:
        """计算距离矩阵"""
        matrix = np.zeros((self.num_cities, self.num_cities))
        
        for i in range(self.num_cities):
            for j in range(i + 1, self.num_cities):
                distance = self._euclidean_distance(self.cities[i], self.cities[j])
                matrix[i][j] = distance
                matrix[j][i] = distance
        
        return matrix
    
    def _euclidean_distance(self, city1: Tuple[float, float], city2: Tuple[float, float]) -> float:
        """计算两个城市之间的欧几里得距离"""
        x1, y1 = city1
        x2, y2 = city2
        return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    def get_distance(self, city1_idx: int, city2_idx: int) -> float:
        """获取两个城市之间的距离"""
        return self.matrix[city1_idx][city2_idx]
    
    def get_total_distance(self, path: List[int]) -> float:
        """计算路径总距离"""
        total_distance = 0.0
        
        for i in range(len(path)):
            current_city = path[i]
            next_city = path[(i + 1) % len(path)]  # 循环回到起点
            total_distance += self.get_distance(current_city, next_city)
        
        return total_distance
    
    def __repr__(self):
        return f"DistanceMatrix({self.num_cities} cities)"