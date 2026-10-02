<div align="center">

> [English](./README_en.md) | **简体中文**

<img src="assets/logo.svg" alt="RouteA" width="128">

# RouteA · 遗传算法求解旅行商问题

**把「走遍所有城市再回到起点，怎样最短」交给进化——模块化的遗传算法 TSP 求解器**

纯 Python + NumPy，一套可插拔的选择 / 交叉 / 变异算子，一条收敛曲线看它如何逼近最优路线。

![Language](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Deps](https://img.shields.io/badge/deps-NumPy%20%2B%20Matplotlib-013243?logo=numpy&logoColor=white)
![Algorithm](https://img.shields.io/badge/algorithm-genetic%20algorithm-6366F1)
![Operators](https://img.shields.io/badge/operators-3%20selection%20%C2%B7%201%20crossover%20%C2%B7%203%20mutation-8B5CF6)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

## 它解决什么问题

旅行商问题（TSP）是经典的 NP 难题：给定 N 个城市和两两距离，求访问每座城市恰好一次并回到起点的最短回路。城市数一多，穷举就不可行——而**遗传算法**用「种群 + 选择 + 交叉 + 变异 + 精英保留」的进化框架，能在可接受的时间内给出接近最优的路线。

RouteA 把这套进化框架**拆成干净可插拔的模块**：每个遗传算子都是独立类、通过工厂方法按名字创建，核心类 `GATSP` 只负责编排一代代的进化流程。你想换一种选择策略、加一种变异方式，都不必改动算法主干。

> 这是一个**教学与实验导向**的实现：结构清晰、算子齐全、可视化开箱即用，适合作为学习遗传算法 / 求解 TSP 的起点，而不是追求极致性能的生产求解器。

---

## ✨ 功能

- 🧬 **完整进化流程**：种群初始化 → 适应度评估 → 选择 → 交叉 → 变异 → 精英保留，逐代迭代直至收敛
- 🎯 **三种选择算子**：轮盘赌（`roulette`，带适应度缩放）、锦标赛（`tournament`）、排序（`rank`，带选择压力）
- ✂️ **顺序交叉（OX）**：`order` 算子在对两个父代做两点交叉时保证子代仍是合法排列、不出现重复城市
- 🔀 **三种变异算子**：交换（`swap`）、倒置（`inversion`）、扰乱（`scramble`）
- 🛡️ **精英保留**：每代强制保留父代最优个体，避免最优解在进化中丢失
- 📉 **收敛跟踪**：`ConvergenceTracker` 记录每代最优适应度，可给出收敛代数与最优值
- 📊 **开箱可视化**：最优路径图 + 收敛曲线，支持单张出图与 300 DPI 落盘
- 🧩 **工厂式算子装配**：把算子名（如 `"tournament"`）传给 `GAParameters` 即可切换，无需改代码

---

## 🚀 快速开始

### 方式一：面向 AI Agent（一键安装，推荐）

把下面这段提示词直接发给你的本地 AI Agent（Claude Code / Codex / OpenCode …），它会自动完成安装与验证：

````markdown
请帮我安装并运行 RouteA（GitHub: https://github.com/RayMorTwinkle/RouteA）。
背景：RouteA 是一个纯 Python 的遗传算法 TSP 求解器，要求 Python 3.8+。

步骤：
1. 克隆：git clone https://github.com/RayMorTwinkle/RouteA.git && cd RouteA
2. （可选）建虚拟环境：python3 -m venv .venv && source .venv/bin/activate
3. 安装依赖：pip install -r requirements.txt
4. 运行示例：python main.py
5. 确认当前目录下生成了 tsp_result.png（最优路径图 + 收敛曲线），并向用户简述 GA 的进化流程与可调参数。
````

### 方式二：面向人类用户

```bash
git clone https://github.com/RayMorTwinkle/RouteA.git
cd RouteA
python3 -m venv .venv && source .venv/bin/activate   # 可选
pip install -r requirements.txt
python main.py
```

> **环境要求**：Python 3.8+。仅依赖 `numpy>=1.21.0` 与 `matplotlib>=3.5.0`。
> 运行后会在当前目录生成 `tsp_result.png`（左：最优路径；右：收敛曲线），
> 同时弹出交互窗口（无显示环境时仅落盘）。

---

## 🖥️ 使用

### 命令行运行示例

```bash
python main.py
```

`main.py` 用固定配置做了一次端到端演示：**20 个随机城市（`seed=42`）、种群 100、迭代 300 代、
交叉概率 0.8、变异概率 0.2、精英保留 5**。

### 作为库调用

```python
from ga_tsp import GATSP
from parameters.ga_parameters import GAParameters
from data.data_creator import create_random_cities

# 1) 配置遗传算法参数
params = GAParameters(
    population_size=200,       # 种群大小
    max_generations=1000,      # 最大迭代代数
    crossover_rate=0.9,        # 交叉概率
    mutation_rate=0.1,         # 变异概率
    elite_size=10,             # 精英保留数量
    selection_method="tournament",   # roulette / tournament / rank
    crossover_method="order",        # 目前仅 order
    mutation_method="swap",          # swap / inversion / scramble
)

# 2) 准备城市坐标（在 100×100 网格内随机生成）
cities = create_random_cities(30, seed=42)

# 3) 运行，拿回最优个体与收敛曲线
ga = GATSP(params)
best_individual, convergence_curve = ga.run(cities)

print(f"最优路径长度: {1.0 / best_individual.fitness:.2f}")  # 适应度是距离的倒数
print(f"最优路径: {best_individual.chromosome}")             # 城市访问顺序
```

### 可调参数（`GAParameters`）

| 参数 | 默认值 | 说明 |
|---|---|---|
| `population_size` | `100` | 种群大小 |
| `max_generations` | `500` | 最大迭代代数 |
| `crossover_rate` | `0.8` | 交叉概率（0–1） |
| `mutation_rate` | `0.2` | 变异概率（0–1，逐个体触发） |
| `elite_size` | `10` | 每代保留的精英数量 |
| `selection_method` | `"tournament"` | `roulette` / `tournament` / `rank` |
| `crossover_method` | `"order"` | `order` |
| `mutation_method` | `"swap"` | `swap` / `inversion` / `scramble` |
| `tournament_size` | `3` | 锦标赛选择的参赛规模 |
| `scaling_factor` | `1.5` | 轮盘赌的适应度缩放因子 |
| `selection_pressure` | `1.5` | 排序选择的选择压力 |

> 参数在构造时会自动通过 `GAParameters.validate()` 校验（在 `dataclass` 的 `__post_init__` 中触发），
> 非法取值会立即抛出 `AssertionError`。

### 加载自定义城市数据

```python
from data.data_creator import load_cities_from_file

# 纯文本，每行 "x y"，以 # 开头的行会被忽略
cities = load_cities_from_file("my_cities.txt")
```

---

## 🏗️ 架构

### 系统总览

`main.py` 是唯一入口；`GATSP` 是编排中枢，向下调用 `core`（个体 / 初始化 / 适应度 / 距离）、
`operators`（选择 / 交叉 / 变异，经工厂装配）、`utils`（精英保留 / 收敛跟踪），最后交给 `visualization` 出图。

```mermaid
flowchart TB
  subgraph ENTRY["入口"]
    MAIN["main.py<br/>端到端演示"]
  end

  subgraph CONFIG["配置与数据"]
    PARAMS["parameters/ga_parameters.py<br/>GAParameters（含 validate）"]
    DATA["data/data_creator.py<br/>create_random_cities / load_cities_from_file"]
    DM["data/distance_matrix.py<br/>DistanceMatrix"]
  end

  subgraph ENGINE["算法中枢"]
    GA["ga_tsp.py · GATSP<br/>run(cities)"]
  end

  subgraph CORE["core/ 核心"]
    IND["individual.py · Individual"]
    INIT["initialization.py<br/>initialize_population"]
    FIT["fitness.py<br/>calculate_fitness"]
    DIST["distance.py<br/>calculate_total_distance"]
  end

  subgraph OPS["operators/ 遗传算子（工厂装配）"]
    SEL["selection/<br/>roulette · tournament · rank"]
    CRO["crossover/<br/>OrderCrossover (OX)"]
    MUT["mutation/<br/>swap · inversion · scramble"]
  end

  subgraph UTILS["utils/ 工具"]
    ELITE["elite_preservation.py"]
    CONV["convergence.py · ConvergenceTracker"]
  end

  subgraph VIZ["visualization/"]
    PLOT["plot_results.py<br/>plot_results / save_plot"]
  end

  MAIN --> PARAMS
  MAIN --> DATA
  MAIN --> GA
  MAIN --> PLOT
  GA --> INIT
  GA --> FIT
  GA --> SEL
  GA --> CRO
  GA --> MUT
  GA --> ELITE
  GA --> CONV
  INIT --> IND
  FIT --> IND
  FIT --> DIST
  DATA --> DM
```

### 一代的进化流水线

每一代都是同一条流水线：选择 → 交叉 → 变异 → 评估 → 精英保留 → 记录。全部由 `GATSP.run()` 驱动。

```mermaid
flowchart LR
  A["父代种群<br/>population"] --> B["selection_operator.select()<br/>选出 population_size 个"]
  B --> C{"按 crossover_rate<br/>成对交叉?"}
  C -->|命中| D["crossover_operator.crossover()<br/>两子代"]
  C -->|未命中| E["原样保留父代"]
  D --> F["逐个体：<br/>np.random.random() &lt; mutation_rate"]
  E --> F
  F --> G["mutation_operator.mutate()"]
  G --> H["calculate_fitness(offspring, cities)"]
  H --> I["elite_preservation(parent, offspring, elite_size)"]
  I --> J["ConvergenceTracker.record(best_fitness)"]
  J -->|"generation &lt; max_generations"| A
  J --> K["返回最优个体 + 收敛曲线"]
```

### 算子工厂：一个字符串切换策略

三种算子基类都提供 `create(method)` 工厂方法，把配置里的字符串映射为具体实现类。
`GATSP.__init__` 在启动时一次性装配好三个算子实例。

```mermaid
flowchart TB
  SEL["SelectionOperator.create(method)"] --> R["'roulette' → RouletteSelection<br/>scaling_factor=1.5"]
  SEL --> T["'tournament' → TournamentSelection<br/>tournament_size=3"]
  SEL --> RK["'rank' → RankSelection<br/>selection_pressure=1.5"]

  CRO["CrossoverOperator.create(method)"] --> OX["'order' → OrderCrossover<br/>两点 OX"]

  MUT["MutationOperator.create(method)"] --> SW["'swap' → SwapMutation"]
  MUT --> INV["'inversion' → InversionMutation"]
  MUT --> SCR["'scramble' → ScrambleMutation"]
```

### 运行时序

从 `main.py` 到结果落盘，参与者与调用顺序如下。

```mermaid
sequenceDiagram
  autonumber
  participant M as main.py
  participant P as GAParameters
  participant D as data_creator
  participant G as GATSP
  participant C as ConvergenceTracker
  participant V as plot_results

  M->>P: GAParameters(population_size=100, max_generations=300, ...)
  P-->>M: 校验通过的参数对象
  M->>D: create_random_cities(20, seed=42)
  D-->>M: cities（20 个 (x, y)）
  M->>G: GATSP(params)
  G->>G: SelectionOperator/CrossoverOperator/MutationOperator.create()
  M->>G: run(cities)
  loop 每代
    G->>G: 选择 → 交叉 → 变异 → 计算适应度 → 精英保留
    G->>C: record(best_fitness)
  end
  G-->>M: (best_individual, convergence_curve)
  M->>V: plot_results(cities, chromosome, curve)
  M->>V: save_plot("tsp_result.png", ...)
  V-->>M: 写入 tsp_result.png（dpi=300）
```

### 数据模型

```mermaid
erDiagram
  GATSP ||--|| GAParameters : "由参数装配"
  GATSP ||--o{ Individual : "进化一个种群"
  GATSP ||--|| ConvergenceTracker : "记录收敛"
  Individual {
    list chromosome "城市访问顺序"
    float fitness "1 /（总距离 + 1e-10）"
  }
  GAParameters {
    int population_size
    int max_generations
    float crossover_rate
    float mutation_rate
    int elite_size
    string selection_method
    string crossover_method
    string mutation_method
  }
```

---

## 📂 目录结构

```text
RouteA/
├── main.py                       # 端到端演示入口
├── ga_tsp.py                     # GATSP 核心类（run 编排一代代进化）
├── requirements.txt              # numpy / matplotlib
├── data/
│   ├── data_creator.py           # create_random_cities / load_cities_from_file
│   └── distance_matrix.py        # DistanceMatrix 距离矩阵类
├── parameters/
│   └── ga_parameters.py          # GAParameters（默认值 + validate 校验）
├── core/
│   ├── individual.py             # Individual（chromosome + fitness）
│   ├── initialization.py         # initialize_population / create_greedy_individual
│   ├── fitness.py                # calculate_fitness / normalize_fitness
│   └── distance.py               # calculate_total_distance / calculate_distance_matrix
├── operators/
│   ├── selection/                # base + roulette / tournament / rank
│   ├── crossover/                # base + order（OX）
│   └── mutation/                 # base + swap / inversion / scramble
├── utils/
│   ├── elite_preservation.py     # elite_preservation / adaptive_elite_preservation
│   └── convergence.py            # ConvergenceTracker
├── visualization/
│   └── plot_results.py           # plot_results / plot_comparison / save_plot
├── assets/
│   └── logo.svg                  # 项目图标
└── tsp_result.png                # 运行 main.py 生成的示例结果图
```

---

## 🔧 技术细节

**适应度定义。** 适应度是路径总距离的**倒数**，并加一个极小量避免除零：`fitness = 1.0 / (total_distance + 1e-10)`（`core/fitness.py`）。因此**适应度越大越好，路径越短越好**；`main.py` 里用 `1.0 / best_individual.fitness` 反推距离。注意进化循环中打印的进度用的是 `1.0 / best_fitness`。

**路径是闭合回路。** `calculate_total_distance()` 在累加相邻城市距离后，会额外加上「最后一个城市 → 第一个城市」的回程距离（`core/distance.py`），因此它求解的是回到起点的闭合 TSP 回路。

**交叉用两点 OX。** `OrderCrossover.crossover()` 从 `range(1, n)` 中随机取两个不同的交叉点并排序，把父代 1 的片段整段复制给子代，再从父代 2 按顺序补齐缺失基因，保证子代是合法排列（无重复城市）。

**变异逐个体触发。** 交叉后的每个子代都会以 `mutation_rate` 的概率被变异；变异直接原地修改 `individual.chromosome`：
- `swap`：随机交换两个位置；
- `inversion`：反转 `chromosome[pos1:pos2+1]` 子序列；
- `scramble`：对同一子序列调用 `np.random.shuffle`。

**精英保留有兜底。** `elite_preservation()` 先取父代最优 `elite_size` 个，与排序后的子代合并再取前 `len(parent)` 个；若发现新种群最优值低于父代最优值，会**强制把父代最优个体替换掉新种群中最差的个体**，确保最优解绝不退化。

**收敛跟踪。** `GATSP.run()` 每代只记录一次「当前种群最优适应度」（传单个 float），因此 `ConvergenceTracker.get_curve()` 返回的是逐代最优适应度历史；`_find_convergence_generation()` 用阈值 `1e-6` 找最后一次显著改善的位置。

**交叉概率语义。** `GATSP.run()` 里对每对父代独立判定：命中 `crossover_rate` 才交叉（产生两个子代），否则**原样保留这对父代**进入候选池。

**工厂装配点。** 三个基类各自暴露 `create(method, **kwargs)`：`SelectionOperator` 支持 `roulette/tournament/rank`，`CrossoverOperator` 目前仅 `order`，`MutationOperator` 支持 `swap/inversion/scramble`；未知方法名会抛 `ValueError`。

**图输出。** `save_plot()` 用 `matplotlib` 画 1×2 子图（左：城市散点 + 蓝色闭合路径；右：收敛曲线并标注最小值），以 `dpi=300, bbox_inches='tight'` 保存为 PNG。

---

## ❓ 常见问题

**Q：为什么 `best_individual.fitness` 是小数，而打印的路径长度很小？**
A：适应度是距离的**倒数**，不是距离本身。想拿距离请用 `1.0 / best_individual.fitness`。

**Q：适应度算的是不是回到起点的闭合路径？**
A：是。`calculate_total_distance()` 显式加上「末城市 → 首城市」的回程，求解的是闭合 TSP 回路。

**Q：`elite_size` 能等于或超过 `population_size` 吗？**
A：不能。`validate()` 会断言 `elite_size < population_size`，否则构造参数时即报错。

**Q：交叉方法有哪些可选？**
A：目前只有 `order`（顺序交叉 OX）。`validate()` 会把其它取值直接拒绝。

**Q：支持 TSPLIB 标准实例（如 eil51、berlin52）吗？**
A：`data/data_creator.py` 里的 `create_tsp_lib_instance()` 目前是占位实现，仍返回随机城市（待确认后续是否补齐 TSPLIB 数据）。现阶段可用 `load_cities_from_file()` 读入自定义坐标。

**Q：无图形界面（服务器）运行会报错吗？**
A：`plot_results()` 会调用 `plt.show()`，在无显示环境可能无窗口；`save_plot()` 仍会正常落盘 `tsp_result.png`。

---

## ⚠️ 注意事项

- 本项目定位为**教学 / 实验**实现，未针对大规模城市做性能优化；城市数与迭代数很大时应自行评估耗时。
- `plot_results()` 会弹出交互窗口（`plt.show()`），在无头环境中请以 `save_plot()` 的落盘结果为准。
- 代码中 `operators/*` 通过 `from ga_tsp import Individual` 复用个体类（`ga_tsp` 已导入该符号），修改导入结构时需保留这一可见性。
- `normalize_fitness()`、`create_greedy_individual()`、`adaptive_elite_preservation()` 等能力已实现但未接入主进化循环，属于可扩展点。

---

## 📄 License

本仓库 README 声明为 **MIT License**，但仓库当前**未附带 `LICENSE` 文件**（待确认）。若需正式开源分发，建议补上 `LICENSE` 文件使声明生效。

---

<div align="center">
<sub>RouteA · 让路线在进化中一步步逼近最优</sub>
</div>
