# 遗传算法解决旅行商问题 (TSP)

本项目使用遗传算法解决经典的旅行商问题(TSP)，提供了完整的模块化实现。

## 项目结构

```
GA_TSP_Project/
├── main.py                       # 主程序入口
├── ga_tsp.py                     # 算法核心类
├── data/                         # 数据准备模块
│   ├── __init__.py
│   ├── data_creator.py           # 数据创建主函数
│   └── distance_matrix.py        # 距离矩阵计算
├── parameters/                   # 参数设置模块
│   ├── __init__.py
│   └── ga_parameters.py          # 遗传算法参数设置
├── core/                         # 核心算法模块
│   ├── __init__.py
│   ├── initialization.py         # 种群初始化
│   ├── fitness.py                # 适应度计算
│   └── distance.py               # 路径距离计算
├── operators/                    # 遗传算子模块
│   ├── __init__.py
│   ├── selection/                # 选择操作
│   │   ├── __init__.py
│   │   ├── base_selection.py
│   │   ├── roulette_selection.py
│   │   ├── tournament_selection.py
│   │   └── rank_selection.py
│   ├── crossover/                # 交叉操作
│   │   ├── __init__.py
│   │   ├── base_crossover.py
│   │   └── order_crossover.py
│   └── mutation/                 # 变异操作
│       ├── __init__.py
│       ├── base_mutation.py
│       ├── swap_mutation.py
│       ├── inversion_mutation.py
│       └── scramble_mutation.py
├── utils/                        # 工具函数
│   ├── __init__.py
│   ├── elite_preservation.py     # 精英保留机制
│   └── convergence.py            # 收敛曲线记录
└── visualization/                # 结果可视化
    ├── __init__.py
    └── plot_results.py           # 可视化函数
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本使用

```bash
python main.py
```

### 自定义参数

```python
from ga_tsp import GATSP
from parameters.ga_parameters import GAParameters
from data.data_creator import create_random_cities

# 设置参数
params = GAParameters(
    population_size=200,
    max_generations=1000,
    crossover_rate=0.9,
    mutation_rate=0.1,
    elite_size=10,
    selection_method="tournament",
    crossover_method="order",
    mutation_method="swap"
)

# 创建测试数据
cities = create_random_cities(30, seed=42)

# 运行遗传算法
ga = GATSP(params)
best_individual, convergence_curve = ga.run(cities)

print(f"最优路径长度: {1.0 / best_individual.fitness:.2f}")
print(f"最优路径: {best_individual.chromosome}")
```

## 遗传算子说明

### 选择操作
- **轮盘赌选择 (Roulette Selection)**: 根据适应度比例选择个体
- **锦标赛选择 (Tournament Selection)**: 随机选择多个个体，选择最优的
- **排序选择 (Rank Selection)**: 根据个体排名进行选择

### 交叉操作
- **顺序交叉 (Order Crossover - OX)**: 保持城市访问顺序的交叉方法

### 变异操作
- **交换变异 (Swap Mutation)**: 随机交换两个城市的位置
- **倒置变异 (Inversion Mutation)**: 随机倒置一段路径
- **扰乱变异 (Scramble Mutation)**: 随机打乱一段路径的顺序

## 参数调优建议

1. **种群大小**: 通常设置为50-200，问题规模越大，种群大小应越大
2. **交叉概率**: 0.7-0.9，保证种群多样性
3. **变异概率**: 0.01-0.2，避免过早收敛
4. **精英保留**: 保留5-10%的最优个体

## 示例输出

```
=== 遗传算法解决TSP问题 ===
创建了 20 个随机城市
开始运行遗传算法...
开始进化过程...
第 0 代, 最优路径长度: 856.32
第 50 代, 最优路径长度: 542.18
第 100 代, 最优路径长度: 432.65
...

最优路径长度: 398.47
最优路径: [3, 15, 7, 12, 1, 18, 9, 14, 5, 11, 17, 8, 13, 6, 19, 2, 10, 16, 4, 0]

程序执行完成!
```

## 可视化结果

项目包含完整的可视化功能，可以显示：
- TSP最优路径图
- 收敛曲线图
- 算法比较图

## 扩展功能

1. **自适应参数**: 可以根据进化过程动态调整参数
2. **多种停止条件**: 最大代数、收敛阈值、时间限制等
3. **并行计算**: 支持多进程加速计算
4. **标准测试实例**: 支持TSPLIB标准测试数据

## 许可证

MIT License