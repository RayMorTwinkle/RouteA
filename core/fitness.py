#!/usr/bin/env python3
"""
适应度计算模块
"""

from typing import List
from .individual import Individual
from .distance import calculate_total_distance


def calculate_individual_fitness(individual: Individual, cities: List[tuple]) -> Individual:
    """
    计算单个个体的适应度
    
    Args:
        individual: 个体对象
        cities: 城市坐标列表
        
    Returns:
        更新适应度后的个体
    """
    total_distance = calculate_total_distance(individual.chromosome, cities)
    
    # 适应度是路径总距离的倒数（距离越小，适应度越大）
    # 为了避免除零错误，加上一个很小的值
    individual.fitness = 1.0 / (total_distance + 1e-10)
    
    return individual


def calculate_fitness(population: List[Individual], cities: List[tuple]) -> List[Individual]:
    """
    计算整个种群的适应度
    
    Args:
        population: 种群列表
        cities: 城市坐标列表
        
    Returns:
        更新适应度后的种群
    """
    for individual in population:
        calculate_individual_fitness(individual, cities)
    
    return population


def normalize_fitness(population: List[Individual], method: str = "linear") -> List[Individual]:
    """
    对适应度进行归一化处理
    
    Args:
        population: 种群列表
        method: 归一化方法（linear, exponential）
        
    Returns:
        归一化后的种群
    """
    if not population:
        return population
    
    fitness_values = [ind.fitness for ind in population]
    
    if method == "linear":
        # 线性缩放
        min_fitness = min(fitness_values)
        max_fitness = max(fitness_values)
        
        if max_fitness == min_fitness:
            # 所有个体适应度相同
            for ind in population:
                ind.fitness = 1.0
        else:
            for ind in population:
                ind.fitness = (ind.fitness - min_fitness) / (max_fitness - min_fitness)
    
    elif method == "exponential":
        # 指数缩放
        for ind in population:
            ind.fitness = ind.fitness ** 2
    
    return population