"""
This comparison analyzes how δ (system behavior parameter)
affects system performance under different CD values.
Graphs:
     delta vs MSP
     delta vs Cost
     Policy structure L(k)
"""
from core.genetic_algorithm import run_ga
from core.numerical_algorithm import compute_metrics
import system.parameters as parameters
from visualization.plot import save_plot, save_bar_plot
import os
import csv
def run_delta_CD_analysis():
    delta_values = [0.2, 0.5, 0.8, 1, 1.5, 2, 2.5]
    CD_values = [500, 2000, 5000]
    os.makedirs("results/delta_CD", exist_ok=True)
    for CD in CD_values:
        MSP_list = []
        RSP_list = []
        COST_list = []
        policies = []
        print(f"\nRunning for CD = {CD}")
        parameters.CD = CD  
        for delta in delta_values:
            print(f"  Running for delta = {delta}")

            parameters.delta = delta   
            best_L, best_cost, _ = run_ga(save_path=None)  
            MSP, RSP = compute_metrics(best_L,1000)

            MSP_list.append(MSP)
            RSP_list.append(RSP)
            COST_list.append(best_cost)
            policies.append(best_L)
        with open(f"results/delta_CD/data_CD_{CD}.csv", "w", newline="") as f:
            writer = csv.writer(f)

            writer.writerow(["delta", "MSP", "RSP", "Cost"])

            for i in range(len(delta_values)):
                writer.writerow([
                    delta_values[i],
                    MSP_list[i],
                    RSP_list[i],
                    COST_list[i]
                ])
        save_plot(
            delta_values,
            [MSP_list],
            ["MSP"],
            f"MSP vs delta (CD={CD})",
            "delta",
            "Probability",
            f"results/delta_CD/msp_CD_{CD}.png"
        )
        save_plot(
            delta_values,
            [RSP_list],
            ["RSP"],
            f"RSP vs delta (CD={CD})",
            "delta",
            "Probability",
            f"results/delta_CD/rsp_CD_{CD}.png"
        )
        save_plot(
            delta_values,
            [COST_list],
            ["Cost"],
            f"Cost vs delta (CD={CD})",
            "delta",
            "Cost",
            f"results/delta_CD/cost_CD_{CD}.png"
        )
        save_bar_plot(
            x=list(range(1, len(policies[0]) + 1)),
            data_list=policies,
            labels=[f"δ={d}" for d in delta_values],
            title=f"Policy Structure (CD={CD})",
            xlabel="k",
            ylabel="L(k)",
            filename=f"results/delta_CD/policy_CD_{CD}.png"
        )

    print("\nδ-CD analysis completed.")