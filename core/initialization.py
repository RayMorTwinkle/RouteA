#!/usr/bin/env python3
"""
种群初始化模块
"""

import numpy as np
from typing import List

from .individual import Individual


def create_individual(num_cities: int) -> Individual:
    """
    创建一个个体（随机路径）
    
    Args:
        num_cities: 城市数量
        
    Returns:
        个体对象
    """
    chromosome = list(range(num_cities))
    np.random.shuffle(chromosome)
    return Individual(chromosome)


def initialize_population(num_cities: int, population_size: int) -> List[Individual]:
    """
    初始化种群
    
    Args:
        num_cities: 城市数量
        population_size: 种群大小
        
    Returns:
        种群列表
    """
    population = []
    
    for _ in range(population_size):
        individual = create_individual(num_cities)
        population.append(individual)
    
    return population


def create_greedy_individual(cities: List[tuple]) -> Individual:
    """
    使用贪心算法创建一个较优的初始个体
    
    Args:
        cities: 城市坐标列表
        
    Returns:
        个体对象
    """
    num_cities = len(cities)
    
    if num_cities == 0:
        return Individual([])
    
    # 从随机城市开始
    start_city = np.random.randint(0, num_cities)
    path = [start_city]
    unvisited = set(range(num_cities))
    unvisited.remove(start_city)
    
    current_city = start_city
    
    while unvisited:
        # 找到距离当前城市最近的未访问城市
        nearest_city = None
        min_distance = float('inf')
        
        for city in unvisited:
            distance = _calculate_distance(cities[current_city], cities[city])
            if distance < min_distance:
                min_distance = distance
                nearest_city = city
        
        if nearest_city is not None:
            path.append(nearest_city)
            unvisited.remove(nearest_city)
            current_city = nearest_city
    
    return Individual(path)


def _calculate_distance(city1: tuple, city2: tuple) -> float:
    """计算两个城市之间的欧几里得距离"""
    x1, y1 = city1
    x2, y2 = city2
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)