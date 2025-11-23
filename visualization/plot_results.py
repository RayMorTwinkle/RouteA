#!/usr/bin/env python3
"""
结果可视化模块
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple


def plot_results(cities: List[Tuple[float, float]], 
                best_path: List[int], 
                convergence_curve: List[float]) -> None:
    """
    绘制完整的结果图
    
    Args:
        cities: 城市坐标列表
        best_path: 最优路径
        convergence_curve: 收敛曲线
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # 绘制TSP路径图
    plot_tsp_solution(ax1, cities, best_path)
    
    # 绘制收敛曲线
    plot_convergence(ax2, convergence_curve)
    
    plt.tight_layout()
    plt.show()


def plot_tsp_solution(ax: plt.Axes, 
                     cities: List[Tuple[float, float]], 
                     path: List[int]) -> None:
    """
    绘制TSP路径图
    
    Args:
        ax: matplotlib坐标轴对象
        cities: 城市坐标列表
        path: 路径顺序
    """
    if not cities or not path:
        return
    
    # 提取城市坐标
    x_coords = [city[0] for city in cities]
    y_coords = [city[1] for city in cities]
    
    # 绘制城市点
    ax.scatter(x_coords, y_coords, c='red', s=50, zorder=5)
    
    # 绘制城市标签
    for i, (x, y) in enumerate(cities):
        ax.annotate(str(i), (x, y), xytext=(5, 5), textcoords='offset points')
    
    # 绘制路径
    path_x = [cities[i][0] for i in path]
    path_y = [cities[i][1] for i in path]
    
    # 闭合路径（回到起点）
    path_x.append(path_x[0])
    path_y.append(path_y[0])
    
    ax.plot(path_x, path_y, 'b-', alpha=0.7, linewidth=1)
    ax.plot(path_x, path_y, 'bo', alpha=0.5, markersize=4)
    
    # 计算总距离
    total_distance = _calculate_total_distance(cities, path)
    
    ax.set_title(f'TSP最优路径 (总距离: {total_distance:.2f})')
    ax.set_xlabel('X坐标')
    ax.set_ylabel('Y坐标')
    ax.grid(True, alpha=0.3)


def plot_convergence(ax: plt.Axes, convergence_curve: List[float]) -> None:
    """
    绘制收敛曲线
    
    Args:
        ax: matplotlib坐标轴对象
        convergence_curve: 收敛曲线数据
    """
    if not convergence_curve:
        return
    
    # 转换为路径长度（适应度的倒数）
    path_lengths = [1.0 / fitness if fitness > 0 else float('inf') 
                    for fitness in convergence_curve]
    
    generations = range(len(convergence_curve))
    
    ax.plot(generations, path_lengths, 'g-', linewidth=2)
    ax.set_title('收敛曲线')
    ax.set_xlabel('代数')
    ax.set_ylabel('最优路径长度')
    ax.grid(True, alpha=0.3)
    
    # 标记最优解
    min_length = min(path_lengths)
    min_gen = path_lengths.index(min_length)
    ax.plot(min_gen, min_length, 'ro', markersize=8)
    ax.annotate(f'最优: {min_length:.2f}', 
                (min_gen, min_length), 
                xytext=(10, 10), 
                textcoords='offset points',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))


def plot_comparison(ax: plt.Axes, 
                   algorithms_data: List[Tuple[str, List[float]]], 
                   title: str = "算法比较") -> None:
    """
    绘制多个算法的比较图
    
    Args:
        ax: matplotlib坐标轴对象
        algorithms_data: 算法数据列表，每个元素为(算法名称, 收敛曲线)
        title: 图表标题
    """
    colors = ['blue', 'red', 'green', 'orange', 'purple']
    
    for i, (algo_name, curve) in enumerate(algorithms_data):
        if not curve:
            continue
        
        path_lengths = [1.0 / fitness if fitness > 0 else float('inf') 
                       for fitness in curve]
        generations = range(len(curve))
        
        color = colors[i % len(colors)]
        ax.plot(generations, path_lengths, color=color, label=algo_name, linewidth=2)
    
    ax.set_title(title)
    ax.set_xlabel('代数')
    ax.set_ylabel('最优路径长度')
    ax.legend()
    ax.grid(True, alpha=0.3)


def _calculate_total_distance(cities: List[Tuple[float, float]], 
                            path: List[int]) -> float:
    """计算路径总距离"""
    if len(path) <= 1:
        return 0.0
    
    total_distance = 0.0
    
    for i in range(len(path) - 1):
        city1 = cities[path[i]]
        city2 = cities[path[i + 1]]
        distance = np.sqrt((city2[0] - city1[0])**2 + (city2[1] - city1[1])**2)
        total_distance += distance
    
    # 加上回到起点的距离
    first_city = cities[path[0]]
    last_city = cities[path[-1]]
    return_distance = np.sqrt((last_city[0] - first_city[0])**2 + 
                             (last_city[1] - first_city[1])**2)
    
    return total_distance + return_distance


def save_plot(filename: str, cities: List[Tuple[float, float]], 
             best_path: List[int], convergence_curve: List[float]) -> None:
    """
    保存结果图到文件
    
    Args:
        filename: 文件名
        cities: 城市坐标列表
        best_path: 最优路径
        convergence_curve: 收敛曲线
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    plot_tsp_solution(ax1, cities, best_path)
    plot_convergence(ax2, convergence_curve)
    
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()