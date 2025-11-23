"""
数据准备模块
包含数据创建和距离矩阵计算功能
"""

from .data_creator import create_random_cities, load_cities_from_file
from .distance_matrix import DistanceMatrix

__all__ = ['create_random_cities', 'load_cities_from_file', 'DistanceMatrix']