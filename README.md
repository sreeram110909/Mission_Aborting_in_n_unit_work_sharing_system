Mission Aborting in an n-Unit Work-Sharing System

## What This Project Is About


Consider a system composed of multiple units that jointly execute a mission of practical importance, such as industrial robots coordinating on an assembly line or a set of spacecraft sensors operating as a team. If one unit fails during execution, the system must decide whether to proceed with reduced capacity or to terminate the mission and transition to a rescue or recovery procedure.


This project examines that decision problem, with the specific objective of identifying conditions under which aborting is preferable to continuing. The appropriate choice depends on several factors, including unit reliability, the consequences of catastrophic failure, the likely effectiveness of a rescue operation, and the amount of work completed at the time of a failure. To determine a near-optimal decision rule, we employ a Genetic Algorithm (GA) to search over abort-threshold policies.


---


## The Main Idea


The system consists of **n = 6 units** that share workload. When units fail, the remaining units assume additional work. However, beyond some point, continuing becomes sufficiently risky that aborting may yield lower expected loss. The aim is to determine a set of thresholds, denoted **L(k)**, that specify an abort decision: if a unit fails when the accumulated work is below `L[k]`, the system aborts.


Policy performance is assessed using three quantities:


- **MSP (Mission Success Probability)**, defined as the probability that the mission completes without initiating an abort
- **RSP (Rescue Success Probability)**, defined as the probability that the rescue stage succeeds following an abort
- **Expected Cost**, a composite measure incorporating both rescue-related costs and the cost of catastrophic loss


The GA seeks to minimize expected cost by evolving a population of candidate threshold policies over 40 generations.


---


## How the System Works


### Unit Reliability


Unit failures are modeled with a **Weibull distribution**. The survival probability up to time *t* is given by:


```
R(t) = exp(-(t / η)^β)
```


- **η (eta)** is a scale parameter governing typical lifetime
- **β (beta)** is a shape parameter controlling whether failures tend to occur early, late, or at an approximately constant hazard rate


### Two-Phase Operation


**Mission Phase:** Active units jointly process work at rate `g_M(k)` toward a total requirement of *W = 1000*. If a unit fails while accumulated work remains below the current threshold `L[k]`, the system transitions to rescue mode. If the accumulated work already exceeds that threshold, the mission proceeds with one fewer unit and the abort option is not taken.


**Rescue Phase:** In rescue mode, the remaining units operate at rate `g_R(k)` under elevated stress, represented by factor **δ**. The objective is to complete the remaining work before an additional failure produces total loss.


### Cost Model


```
Expected Cost = CU × (1 - MSP) + CD × (1 - DAP)
```


Where:
- `CU = 100` denotes the cost incurred whenever an abort occurs (including cases where rescue succeeds)
- `CD = 1000` denotes the cost associated with total system failure
- `DAP = MSP + RSP` denotes the damage-avoidance probability


---


## Project Structure


```text
project/
├── .gitignore                       # Git ignore file
├── main.py                          # Run everything from here
├── README.md                        # You're reading it
├── workflow.txt                     # Step-by-step explanation of the process
├── system/
│   ├── __init__.py
│   └── parameters.py                # All system parameters in one place
├── core/
│   ├── __init__.py
│   ├── genetic_algorithm.py         # The GA that finds the best policy
│   └── numerical_algorithm.py       # The simulation metrics and algorithmic core
├── Comparisons/
│   ├── __init__.py
│   ├── exp_m.py                     # How fine should the simulation be?
│   ├── exp_A_CD.py                  # How does disaster cost affect policy?
│   ├── exp_eta_cd.py                # Reliability vs. cost interaction
│   ├── exp_delta_cd.py              # Rescue stress vs. cost
│   ├── exp_policy_comparison.py     # GA vs. naive policies
│   ├── exp_policy_visualization.py  # Visualizing the optimal policy
│   └── exp_tradeoff.py              # MSP vs. RSP tradeoff curves
└── visualization/
    ├── __init__.py
    └── plot.py                      # General plots and visualizations
```


---


## Getting Started


The implementation requires Python 3.7 or later, along with NumPy and Matplotlib.


```bash
pip install numpy matplotlib
```


Execution can be initiated via:


```bash
python main.py
```


This runs the experiments sequentially:
1. Discretization analysis
2. GA optimization
3. Parameter sensitivity studies
4. Policy comparisons
5. Visualizations


### Execution Time
- **GA optimization**: approximately 1-2 minutes (40 generations × 50 evaluations)
- **Sensitivity analyses**: approximately 3-5 minutes in total
- **Total runtime**: approximately 6-7 minutes, depending on hardware


---


## The Experiments


A set of experiments was conducted to characterize how key parameters influence the resulting policy:


**Discretization Study (`exp_m.py`):** To assess numerical stability, the simulation resolution was varied by testing `m` values from 10 to 16,000, and identifying the range in which MSP and RSP become stable. This was used to select a practical tradeoff between computational cost and accuracy.


**Disaster Cost Analysis (`exp_A_CD.py`):** The parameter `CD` was varied across [500, 1000, 2000, 5000] to examine how the optimal thresholds shift. As `CD` increases, the resulting policies become more conservative, with earlier abort decisions intended to reduce the probability of catastrophic loss.


**Reliability-Cost Study (`exp_eta_cd.py`):** This study focused on the interaction between unit reliability (η) and disaster cost (CD) in shaping the optimal thresholds. Higher reliability typically supports later abort thresholds, since continuation becomes less risky in expectation.


**Rescue Stress Study (`exp_delta_cd.py`):** The parameter δ increases the stress experienced by units during rescue, reducing rescue effectiveness. Larger δ tends to shift policies toward earlier aborts.


**Policy Comparison (`exp_policy_comparison.py`):** The GA-derived policy was compared to two baselines: a policy that never aborts (always continues) and a policy that aborts immediately at the first failure. The GA policy yields lower expected cost than these baselines across tested conditions.


**Tradeoff Analysis (`exp_tradeoff.py`):** Because MSP and RSP can trade off against one another, tradeoff curves were computed to show how different policy choices map into the MSP–RSP plane.


---


## What We Found


Across experiments, the GA identifies policies that improve upon the naive baselines, with reductions in expected cost often in the range of 20–40%. Several qualitative patterns were observed:


- The optimal threshold **L(k)** tends to increase with the number of remaining units, reflecting a greater willingness to continue when redundancy is still substantial. When only one or two units remain, earlier aborts become more favorable.
- Larger disaster costs (CD) generally produce more conservative policies, with earlier abort decisions and greater reliance on rescue.
- When units are more reliable (larger η), the policy can typically tolerate greater progress before aborting becomes preferable.
- High rescue stress (δ) reduces the value of rescue, shifting policies toward either continuing through the mission phase or accepting loss rather than entering a marginal rescue regime.


---


## Dependencies
## Dependencies

| Package         | Purpose                                     |
|-----------------|---------------------------------------------|
| `numpy`         | Numerical computations and array operations |
| `matplotlib`    | Plotting and visualization                  |





---


## Notes


This project was developed in the context of studying optimal abort policies for redundant work-sharing systems using evolutionary optimization. The model builds on standard reliability theory through the Weibull formulation and uses a Genetic Algorithm to address the discrete, combinatorial nature of threshold-policy selection. For a more procedural description of how the components interact, see `workflow.txt`.
