#!/usr/bin/env python3
"""
遗传算法解决旅行商问题(TSP)的主程序入口
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ga_tsp import GATSP
from data.data_creator import create_random_cities
from parameters.ga_parameters import GAParameters
from visualization.plot_results import plot_results


def main():
    """主函数"""
    print("=== 遗传算法解决TSP问题 ===")
    
    # 参数设置
    params = GAParameters(
        population_size=100,
        max_generations=300,
        crossover_rate=0.8,
        mutation_rate=0.2,
        elite_size=5
    )
    
    # 创建测试数据
    num_cities = 20
    cities = create_random_cities(num_cities, seed=42)
    print(f"创建了 {num_cities} 个随机城市")
    
    # 初始化遗传算法
    ga = GATSP(params)
    
    # 运行遗传算法
    print("开始运行遗传算法...")
    best_individual, convergence_curve = ga.run(cities)
    
    # 输出结果
    print(f"\n最优路径长度: {best_individual.fitness}")
    print(f"最优路径: {best_individual.chromosome}")
    
    # 可视化结果
    plot_results(cities, best_individual.chromosome, convergence_curve)
    
    # 保存结果图
    from visualization.plot_results import save_plot
    save_plot("tsp_result.png", cities, best_individual.chromosome, convergence_curve)
    print("结果图已保存为 'tsp_result.png'")
    
    print("\n程序执行完成!")


if __name__ == "__main__":
    main()