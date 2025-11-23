#!/usr/bin/env python3
"""
距离计算模块
"""

import numpy as np
from typing import List, Tuple


def calculate_distance(city1: Tuple[float, float], city2: Tuple[float, float]) -> float:
    """
    计算两个城市之间的欧几里得距离
    
    Args:
        city1: 第一个城市的坐标 (x, y)
        city2: 第二个城市的坐标 (x, y)
        
    Returns:
        两个城市之间的距离
    """
    x1, y1 = city1
    x2, y2 = city2
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)


def calculate_path_distance(path: List[int], cities: List[Tuple[float, float]]) -> float:
    """
    计算路径中相邻城市之间的距离
    
    Args:
        path: 城市访问顺序列表
        cities: 城市坐标列表
        
    Returns:
        路径总距离
    """
    if len(path) <= 1:
        return 0.0
    
    total_distance = 0.0
    
    for i in range(len(path) - 1):
        city1_idx = path[i]
        city2_idx = path[i + 1]
        distance = calculate_distance(cities[city1_idx], cities[city2_idx])
        total_distance += distance
    
    return total_distance


def calculate_total_distance(path: List[int], cities: List[Tuple[float, float]]) -> float:
    """
    计算完整TSP路径的总距离（包括回到起点）
    
    Args:
        path: 城市访问顺序列表
        cities: 城市坐标列表
        
    Returns:
        完整路径总距离
    """
    if len(path) <= 1:
        return 0.0
    
    total_distance = calculate_path_distance(path, cities)
    
    # 加上从最后一个城市回到第一个城市的距离
    last_city_idx = path[-1]
    first_city_idx = path[0]
    return_distance = calculate_distance(cities[last_city_idx], cities[first_city_idx])
    
    total_distance += return_distance
    
    return total_distance


def calculate_distance_matrix(cities: List[Tuple[float, float]]) -> np.ndarray:
    """
    计算城市之间的距离矩阵
    
    Args:
        cities: 城市坐标列表
        
    Returns:
        距离矩阵 (n x n)
    """
    num_cities = len(cities)
    distance_matrix = np.zeros((num_cities, num_cities))
    
    for i in range(num_cities):
        for j in range(i + 1, num_cities):
            distance = calculate_distance(cities[i], cities[j])
            distance_matrix[i][j] = distance
            distance_matrix[j][i] = distance
    
    return distance_matrix