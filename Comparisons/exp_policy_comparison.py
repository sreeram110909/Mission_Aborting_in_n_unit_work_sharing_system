"""
This experiment compares different decision policies used in the system:
Policies compared:
 No Abort Policy       
 Always Abort Policy  
 Optimal Policy (GA) 
Goal:
To show that the GA-based optimal policy performs better
than simple fixed policies.
Outputs:
-Policy vs MSP, RSP, DAP (graph)
 Policy vs Cost (graph)
"""
from core.numerical_algorithm import compute_metrics, expected_cost   
from core.genetic_algorithm import run_ga         
from visualization.plot import save_plot                  
import system.parameters as parameters                    
import os
import csv
def run_policy_comparison():
    print("\nRunning Policy Comparison...")
    n = parameters.n  
    W = parameters.W  
    L_no_abort = [0] * n       #  No Abort Policy
    L_always_abort = [W] * n   #  Always Abort Policy
    best_L, best_cost, _ = run_ga(save_path="results/policy/ga_convergence.csv")   # Optimal Policy using GA
    policies = {
        "No Abort": L_no_abort,
        "Always Abort": L_always_abort,
        "Optimal (GA)": best_L
    }
    MSP_list = []    
    RSP_list = []  
    DAP_list = []   
    COST_list = []  
    labels = list(policies.keys())  
    for name, L in policies.items():
        MSP, RSP = compute_metrics(L,1000)  
        DAP = MSP + RSP
        cost = expected_cost(MSP, RSP)
        MSP_list.append(MSP)
        RSP_list.append(RSP)
        DAP_list.append(DAP)
        COST_list.append(cost)
        print(f"{name}: MSP={MSP:.4f}, RSP={RSP:.4f}, Cost={cost:.2f}")
    os.makedirs("results/policy_comparison", exist_ok=True)
    with open("results/policy_comparison/data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Policy", "MSP", "RSP", "DAP", "Cost"])
        for i in range(len(labels)):
            writer.writerow([
                labels[i],
                MSP_list[i],
                RSP_list[i],
                DAP_list[i],
                COST_list[i]
            ])
    save_plot(
        labels,                         
        [MSP_list, RSP_list, DAP_list], 
        ["MSP", "RSP", "DAP"],          
        "Policy Comparison",
        "Policy",
        "Probability",
        "results/policy_comparison/policy_metrics.png"
    )
    save_plot(
        labels,
        [COST_list],
        ["Cost"],
        "Cost vs Policy",
        "Policy",
        "Cost",
        "results/policy_comparison/policy_cost.png"
    )
    print("\nPolicy comparison completed.")