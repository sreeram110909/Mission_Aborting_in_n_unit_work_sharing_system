"""
This experiment visualizes the optimal abort policy L(k)
obtained using the Genetic Algorithm (GA).
Interpretation:
L(k) = abort threshold when k units are active
As k decreases (system weakens), L(k) decreases
This means: system aborts earlier when fewer units remain
Expected graph:
L(k) should be a non-increasing curve
"""
from core.genetic_algorithm import run_ga
from visualization.plot import save_plot  
import os
import csv
def run_policy_visualization():
    print("\nRunning Policy Visualization...")
    best_L, best_cost, _ = run_ga(
        save_path="results/policy_visualization/ga_convergence.csv"
    )
    k_values = list(range(1, len(best_L) + 1))
    os.makedirs("results/policy_visualization", exist_ok=True)
    with open("results/policy_visualization/policy_L.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["k (units)", "L(k)"])
        for k, val in zip(k_values, best_L):
            writer.writerow([k, val])
    save_plot(
        k_values,            
        [best_L],            
        ["L(k)"],            
        "Optimal Abort Policy L(k)",
        "Number of Units (k)",
        "Abort Threshold L(k)",
        "results/policy_visualization/policy_plot.png"
    )
    print("Policy visualization completed.")