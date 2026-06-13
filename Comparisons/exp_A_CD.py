"""
This comparison analyzes how changing CD (Cost of Damage)
affects:MSP,RSP, Expected Cost losses,Optimal Policy L(k)
Generate plots:
    CD vs MSP & RSP (MSP tends to decrease, RSP tends to increase)
    CD vs Cost
    Policy structure L(k) vs k (bar graph)
"""
from core.genetic_algorithm import run_ga
from core.numerical_algorithm import compute_metrics
from system import parameters
from visualization.plot import save_plot, save_bar_plot
import os
import csv
def run_A_CD_analysis():
    CD_values = [500, 1000, 2000, 5000]
    MSP_list = []
    RSP_list = []
    COST_list = []
    policies = []   
    for CD in CD_values:
        print(f"\nRunning for CD = {CD}")
        parameters.CD = CD
        file_name = f"results/A_CD/CD_{CD}.csv"
        best_L, best_cost, _ = run_ga(save_path=file_name)
        MSP, RSP = compute_metrics(best_L,1000)
        MSP_list.append(MSP)
        RSP_list.append(RSP)
        COST_list.append(best_cost)
        policies.append(best_L)
    os.makedirs("results/A_CD", exist_ok=True)
    with open("results/A_CD/data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["CD", "MSP", "RSP", "Cost"])
        for i in range(len(CD_values)):
            writer.writerow([
                CD_values[i],
                MSP_list[i],
                RSP_list[i],
                COST_list[i]
            ])
    save_plot(
        CD_values,
        [MSP_list],
        ["MSP"],
        "MSP vs CD",
        "CD",
        "Probability",
        "results/A_CD/msp_vs_cd.png"
    )
    save_plot(
        CD_values,
        [RSP_list],
        ["RSP"],
        "RSP vs CD",
        "CD",
        "Probability",
        "results/A_CD/rsp_vs_cd.png"
    )
    save_plot(
        CD_values,
        [COST_list],
        ["Cost"],
        "Cost vs CD",
        "CD",
        "Cost",
        "results/A_CD/cost_vs_cd.png"
    )
    save_bar_plot(
        x=list(range(1, len(policies[0]) + 1)),   # k values
        data_list=policies,
        labels=[f"CD={cd}" for cd in CD_values],
        title="Policy Structure L(k) vs k",
        xlabel="k",
        ylabel="L(k)",
        filename="results/A_CD/policy_structure.png"
    )
    print("\nA-CD analysis completed.")