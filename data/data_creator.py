#!/usr/bin/env python3
"""
数据创建模块 - 生成随机城市坐标或从文件加载数据
"""

import numpy as np
from typing import List, Tuple


def create_random_cities(num_cities: int, seed: int = None) -> List[Tuple[float, float]]:
    """
    创建指定数量的随机城市坐标
    
    Args:
        num_cities: 城市数量
        seed: 随机种子
        
    Returns:
        城市坐标列表，每个城市为(x, y)元组
    """
    if seed is not None:
        np.random.seed(seed)
    
    # 在100x100的网格中随机生成城市坐标
    cities = [(np.random.uniform(0, 100), np.random.uniform(0, 100)) 
              for _ in range(num_cities)]
    
    return cities


def load_cities_from_file(file_path: str) -> List[Tuple[float, float]]:
    """
    从文件加载城市坐标数据
    
    Args:
        file_path: 数据文件路径
        
    Returns:
        城市坐标列表
    """
    cities = []
    try:
        with open(file_path, 'r') as f:
            for line in f:
                if line.strip() and not line.startswith('#'):
                    parts = line.strip().split()
                    if len(parts) >= 2:
                        x, y = float(parts[0]), float(parts[1])
                        cities.append((x, y))
    except FileNotFoundError:
        print(f"文件 {file_path} 不存在，使用默认随机数据")
        cities = create_random_cities(20)
    
    return cities


def create_tsp_lib_instance(instance_name: str) -> List[Tuple[float, float]]:
    """
    创建TSP标准测试实例
    
    Args:
        instance_name: 测试实例名称
        
    Returns:
        城市坐标列表
    """
    # 这里可以添加标准TSP测试实例的坐标数据
    # 例如：eil51, berlin52, st70等
    
    # 暂时返回随机数据
    return create_random_cities(20)