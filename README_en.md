<div align="center">

> **English** | [简体中文](./README.md)

<img src="assets/logo.svg" alt="RouteA" width="128">

# RouteA · Solving the Traveling Salesman Problem with a Genetic Algorithm

**Let evolution find the shortest tour — visit every city once and return home, the modular GA way**

Pure Python + NumPy, a pluggable set of selection / crossover / mutation operators, and a convergence curve that shows it closing in on the optimal route.

![Language](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Deps](https://img.shields.io/badge/deps-NumPy%20%2B%20Matplotlib-013243?logo=numpy&logoColor=white)
![Algorithm](https://img.shields.io/badge/algorithm-genetic%20algorithm-6366F1)
![Operators](https://img.shields.io/badge/operators-3%20selection%20%C2%B7%201%20crossover%20%C2%B7%203%20mutation-8B5CF6)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

## Why it exists

The Traveling Salesman Problem (TSP) is a classic NP-hard problem: given N cities and the pairwise distances, find the shortest cycle that visits each city exactly once and returns to the start. Once N grows, brute force stops being an option — a **genetic algorithm** uses a population plus selection, crossover, mutation and elitism to deliver a near-optimal tour in acceptable time.

RouteA decomposes that evolutionary framework into **clean, pluggable modules**: every genetic operator is a standalone class created by name through a factory method, while the core class `GATSP` orchestrates generation after generation. Swap a selection strategy or add a mutation style without touching the algorithm backbone.

> This is an **educational / experimental** implementation: clear structure, a complete operator set, and visualization out of the box. It is a great starting point for learning genetic algorithms and TSP-solving, not a performance-tuned production solver.

---

## ✨ Features

- 🧬 **Full evolutionary loop**: population init → fitness → selection → crossover → mutation → elitism, iterated generation by generation
- 🎯 **Three selection operators**: roulette (`roulette`, with fitness scaling), tournament (`tournament`), rank (`rank`, with selection pressure)
- ✂️ **Order Crossover (OX)**: the `order` operator performs two-point crossover while keeping offspring a valid permutation (no duplicate cities)
- 🔀 **Three mutation operators**: swap (`swap`), inversion (`inversion`), scramble (`scramble`)
- 🛡️ **Elitism**: the best parent individuals are force-kept each generation so the optimum never regresses
- 📉 **Convergence tracking**: `ConvergenceTracker` records the best fitness per generation and reports the convergence generation
- 📊 **Visualization out of the box**: best-tour plot + convergence curve, with one-call plotting and 300 DPI export
- 🧩 **Factory-assembled operators**: pass an operator name (e.g. `"tournament"`) into `GAParameters` to switch — no code changes

---

## 🚀 Quick Start

### Option 1 — For AI agents (one-shot install, recommended)

Paste the prompt below to your local AI agent (Claude Code / Codex / OpenCode …) and it will install and verify everything:

````markdown
Please install and run RouteA (GitHub: https://github.com/RayMorTwinkle/RouteA).
Context: RouteA is a pure-Python genetic-algorithm TSP solver requiring Python 3.8+.

Steps:
1. Clone: git clone https://github.com/RayMorTwinkle/RouteA.git && cd RouteA
2. (Optional) create a venv: python3 -m venv .venv && source .venv/bin/activate
3. Install deps: pip install -r requirements.txt
4. Run the demo: python main.py
5. Confirm that tsp_result.png was generated (tour + convergence curve), and briefly explain the GA loop and tunable parameters.
````

### Option 2 — For humans

```bash
git clone https://github.com/RayMorTwinkle/RouteA.git
cd RouteA
python3 -m venv .venv && source .venv/bin/activate   # optional
pip install -r requirements.txt
python main.py
```

> **Requirements**: Python 3.8+. Only `numpy>=1.21.0` and `matplotlib>=3.5.0` are needed.
> Running it writes `tsp_result.png` (left: best tour; right: convergence curve) into the current
> directory and also opens an interactive window (in a headless environment only the file is saved).

---

## 🖥️ Usage

### Command line

```bash
python main.py
```

`main.py` runs an end-to-end demo with a fixed setup: **20 random cities (`seed=42`), population 100,
300 generations, crossover rate 0.8, mutation rate 0.2, elitism 5**.

### Use as a library

```python
from ga_tsp import GATSP
from parameters.ga_parameters import GAParameters
from data.data_creator import create_random_cities

# 1) Configure the genetic algorithm
params = GAParameters(
    population_size=200,       # population size
    max_generations=1000,      # max generations
    crossover_rate=0.9,        # crossover probability
    mutation_rate=0.1,         # mutation probability
    elite_size=10,             # number of elites preserved
    selection_method="tournament",   # roulette / tournament / rank
    crossover_method="order",        # only order for now
    mutation_method="swap",          # swap / inversion / scramble
)

# 2) Prepare city coordinates (randomly generated in a 100x100 grid)
cities = create_random_cities(30, seed=42)

# 3) Run and get the best individual plus the convergence curve
ga = GATSP(params)
best_individual, convergence_curve = ga.run(cities)

print(f"Best tour length: {1.0 / best_individual.fitness:.2f}")  # fitness is the inverse of distance
print(f"Best tour: {best_individual.chromosome}")                # city visiting order
```

### Tunable parameters (`GAParameters`)

| Parameter | Default | Description |
|---|---|---|
| `population_size` | `100` | Population size |
| `max_generations` | `500` | Max generations |
| `crossover_rate` | `0.8` | Crossover probability (0–1) |
| `mutation_rate` | `0.2` | Mutation probability (0–1, per individual) |
| `elite_size` | `10` | Elites preserved per generation |
| `selection_method` | `"tournament"` | `roulette` / `tournament` / `rank` |
| `crossover_method` | `"order"` | `order` |
| `mutation_method` | `"swap"` | `swap` / `inversion` / `scramble` |
| `tournament_size` | `3` | Tournament size |
| `scaling_factor` | `1.5` | Fitness scaling factor for roulette |
| `selection_pressure` | `1.5` | Selection pressure for rank selection |

> Values are validated automatically by `GAParameters.validate()` (triggered in the dataclass
> `__post_init__`); an invalid value raises `AssertionError` immediately.

### Load custom city data

```python
from data.data_creator import load_cities_from_file

# Plain text, one "x y" pair per line; lines starting with # are ignored
cities = load_cities_from_file("my_cities.txt")
```

---

## 🏗️ Architecture

### System overview

`main.py` is the only entry point; `GATSP` is the orchestrator. It calls into `core` (individual /
initialization / fitness / distance), `operators` (selection / crossover / mutation, factory-assembled)
and `utils` (elitism / convergence tracking), then hands off to `visualization`.

```mermaid
flowchart TB
  subgraph ENTRY["Entry"]
    MAIN["main.py<br/>end-to-end demo"]
  end

  subgraph CONFIG["Config & data"]
    PARAMS["parameters/ga_parameters.py<br/>GAParameters (with validate)"]
    DATA["data/data_creator.py<br/>create_random_cities / load_cities_from_file"]
    DM["data/distance_matrix.py<br/>DistanceMatrix"]
  end

  subgraph ENGINE["Engine"]
    GA["ga_tsp.py · GATSP<br/>run(cities)"]
  end

  subgraph CORE["core/"]
    IND["individual.py · Individual"]
    INIT["initialization.py<br/>initialize_population"]
    FIT["fitness.py<br/>calculate_fitness"]
    DIST["distance.py<br/>calculate_total_distance"]
  end

  subgraph OPS["operators/ (factory-assembled)"]
    SEL["selection/<br/>roulette · tournament · rank"]
    CRO["crossover/<br/>OrderCrossover (OX)"]
    MUT["mutation/<br/>swap · inversion · scramble"]
  end

  subgraph UTILS["utils/"]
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

### The per-generation pipeline

Every generation follows the same pipeline: select → crossover → mutate → evaluate → preserve elites → record. All driven by `GATSP.run()`.

```mermaid
flowchart LR
  A["parent population"] --> B["selection_operator.select()<br/>pick population_size"]
  B --> C{"per pair:<br/>crossover?"}
  C -->|hit crossover_rate| D["crossover_operator.crossover()<br/>two children"]
  C -->|miss| E["keep parents as-is"]
  D --> F["per individual:<br/>np.random.random() &lt; mutation_rate"]
  E --> F
  F --> G["mutation_operator.mutate()"]
  G --> H["calculate_fitness(offspring, cities)"]
  H --> I["elite_preservation(parent, offspring, elite_size)"]
  I --> J["ConvergenceTracker.record(best_fitness)"]
  J -->|"generation &lt; max_generations"| A
  J --> K["return best individual + convergence curve"]
```

### Operator factory: switch strategy with a string

All three operator base classes expose a `create(method)` factory mapping a config string to a concrete class. `GATSP.__init__` assembles the three operator instances once at start-up.

```mermaid
flowchart TB
  SEL["SelectionOperator.create(method)"] --> R["'roulette' → RouletteSelection<br/>scaling_factor=1.5"]
  SEL --> T["'tournament' → TournamentSelection<br/>tournament_size=3"]
  SEL --> RK["'rank' → RankSelection<br/>selection_pressure=1.5"]

  CRO["CrossoverOperator.create(method)"] --> OX["'order' → OrderCrossover<br/>two-point OX"]

  MUT["MutationOperator.create(method)"] --> SW["'swap' → SwapMutation"]
  MUT --> INV["'inversion' → InversionMutation"]
  MUT --> SCR["'scramble' → ScrambleMutation"]
```

### Runtime sequence

From `main.py` to a saved result file, the participants and call order are:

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
  P-->>M: validated params
  M->>D: create_random_cities(20, seed=42)
  D-->>M: cities (20 (x, y) pairs)
  M->>G: GATSP(params)
  G->>G: SelectionOperator/CrossoverOperator/MutationOperator.create()
  M->>G: run(cities)
  loop each generation
    G->>G: select → crossover → mutate → fitness → elitism
    G->>C: record(best_fitness)
  end
  G-->>M: (best_individual, convergence_curve)
  M->>V: plot_results(cities, chromosome, curve)
  M->>V: save_plot("tsp_result.png", ...)
  V-->>M: write tsp_result.png (dpi=300)
```

### Data model

```mermaid
erDiagram
  GATSP ||--|| GAParameters : "assembled from"
  GATSP ||--o{ Individual : "evolves a population of"
  GATSP ||--|| ConvergenceTracker : "records"
  Individual {
    list chromosome "city visiting order"
    float fitness "1 / (total_distance + 1e-10)"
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

## 📂 Project layout

```text
RouteA/
├── main.py                       # end-to-end demo entry
├── ga_tsp.py                     # GATSP core class (run orchestrates generations)
├── requirements.txt              # numpy / matplotlib
├── data/
│   ├── data_creator.py           # create_random_cities / load_cities_from_file
│   └── distance_matrix.py        # DistanceMatrix class
├── parameters/
│   └── ga_parameters.py          # GAParameters (defaults + validate)
├── core/
│   ├── individual.py             # Individual (chromosome + fitness)
│   ├── initialization.py         # initialize_population / create_greedy_individual
│   ├── fitness.py                # calculate_fitness / normalize_fitness
│   └── distance.py               # calculate_total_distance / calculate_distance_matrix
├── operators/
│   ├── selection/                # base + roulette / tournament / rank
│   ├── crossover/                # base + order (OX)
│   └── mutation/                 # base + swap / inversion / scramble
├── utils/
│   ├── elite_preservation.py     # elite_preservation / adaptive_elite_preservation
│   └── convergence.py            # ConvergenceTracker
├── visualization/
│   └── plot_results.py           # plot_results / plot_comparison / save_plot
├── assets/
│   └── logo.svg                  # project icon
└── tsp_result.png                # sample output produced by main.py
```

---

## 🔧 Technical notes

**Fitness definition.** Fitness is the **inverse** of the total tour distance, with a tiny epsilon to avoid division by zero: `fitness = 1.0 / (total_distance + 1e-10)` (`core/fitness.py`). So **higher fitness = shorter tour**; `main.py` recovers the distance via `1.0 / best_individual.fitness`. Note the progress line inside the loop prints `1.0 / best_fitness`.

**The tour is a closed loop.** `calculate_total_distance()` sums adjacent-city distances and then adds the return leg from the last city back to the first (`core/distance.py`), so it solves the closed TSP tour.

**Crossover is two-point OX.** `OrderCrossover.crossover()` picks two distinct crossover points from `range(1, n)` and sorts them, copies parent 1's segment into the child, then fills the remaining slots in order from parent 2 — keeping the child a valid permutation (no duplicate cities).

**Mutation is per-individual.** After crossover, each offspring mutates with probability `mutation_rate`, editing `individual.chromosome` in place:
- `swap`: swap two random positions;
- `inversion`: reverse the `chromosome[pos1:pos2+1]` subsequence;
- `scramble`: call `np.random.shuffle` on that same subsequence.

**Elitism has a fallback.** `elite_preservation()` takes the best `elite_size` parents, merges them with the sorted offspring and keeps the top `len(parent)`; if the new population's best is worse than the parent's best, it **force-replaces the worst individual with the best parent**, guaranteeing no regression.

**Convergence tracking.** `GATSP.run()` records only the current population's best fitness once per generation (a single float), so `ConvergenceTracker.get_curve()` returns the per-generation best fitness history; `_find_convergence_generation()` uses a `1e-6` threshold to find the last significant improvement.

**Crossover probability semantics.** In `GATSP.run()` each parent pair is decided independently: only on a `crossover_rate` hit does it produce two children, otherwise **the pair is kept as-is** into the candidate pool.

**Factory assembly points.** Each of the three base classes exposes `create(method, **kwargs)`: `SelectionOperator` supports `roulette/tournament/rank`, `CrossoverOperator` currently only `order`, and `MutationOperator` supports `swap/inversion/scramble`; an unknown name raises `ValueError`.

**Plot output.** `save_plot()` draws a 1×2 figure with `matplotlib` (left: city scatter + blue closed tour; right: convergence curve with the minimum annotated) and saves it as PNG at `dpi=300, bbox_inches='tight'`.

---

## ❓ FAQ

**Q: Why is `best_individual.fitness` a decimal while the printed length is small?**
A: Fitness is the **inverse** of distance, not distance itself. Use `1.0 / best_individual.fitness` for the distance.

**Q: Does fitness count the return-to-start leg?**
A: Yes. `calculate_total_distance()` explicitly adds the "last city → first city" return, so it solves a closed TSP tour.

**Q: Can `elite_size` equal or exceed `population_size`?**
A: No. `validate()` asserts `elite_size < population_size`; otherwise constructing the params raises immediately.

**Q: Which crossover methods are available?**
A: Only `order` (Order Crossover, OX). `validate()` rejects any other value.

**Q: Does it support TSPLIB instances (e.g. eil51, berlin52)?**
A: `create_tsp_lib_instance()` in `data/data_creator.py` is currently a placeholder that still returns random cities (to be confirmed whether TSPLIB data will be added later). For now use `load_cities_from_file()` to load custom coordinates.

**Q: Will it break in a headless (server) environment?**
A: `plot_results()` calls `plt.show()`, which may not open a window without a display; `save_plot()` still writes `tsp_result.png` normally.

---

## ⚠️ Notes

- This project is an **educational / experimental** implementation and is not performance-tuned for large instances; estimate runtime yourself when the city count and generation count grow.
- `plot_results()` opens an interactive window (`plt.show()`); in headless environments rely on the file written by `save_plot()`.
- The `operators/*` modules reuse the individual class via `from ga_tsp import Individual` (`ga_tsp` imports that symbol). Preserve this visibility when refactoring imports.
- `normalize_fitness()`, `create_greedy_individual()` and `adaptive_elite_preservation()` are implemented but not wired into the main loop — good extension points.

---

## 📄 License

The README declares **MIT License**, but the repository currently ships **no `LICENSE` file** (to be confirmed). For a proper open-source distribution, add a `LICENSE` file so the declaration takes effect.

---

<div align="center">
<sub>RouteA · evolving a route, one generation closer to optimal</sub>
</div>
