"""
    This function performs a sensitivity analysis on two parameters:
    eta,CD (cost due to failure)
    Graphs:
       MSP vs eta
       cD vs eta
       Policy structure plots
    """
import os
import csv
from core.genetic_algorithm import run_ga
from core.numerical_algorithm import compute_metrics
import system.parameters as parameters
from visualization.plot import save_plot, save_bar_plot
def run_eta_CD_analysis():
    eta_values = [200, 300, 450, 600, 800]
    CD_values = [500, 2000, 5000]
    os.makedirs("results/eta_CD", exist_ok=True)
    master_csv_path = "results/eta_CD/master_analysis_results.csv"
    with open(master_csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["CD", "eta", "MSP", "RSP", "Cost", "Optimal_Policy_L"])
        for CD in CD_values:
            MSP_list, RSP_list, COST_list, policies = [], [], [], []
            print(f"\nProcessing CD = {CD}...")
            parameters.CD = CD
            for eta in eta_values:
                print(f"  > Running eta = {eta}")
                parameters.eta = eta
                best_L, best_cost, _ = run_ga(save_path=None)
                MSP, RSP = compute_metrics(best_L, 1000)
                writer.writerow([
                    CD,
                    eta,
                    f"{MSP:.4f}",        
                    f"{RSP:.4f}",        
                    f"{best_cost:.2f}",  
                    str(best_L)          
                ])
                MSP_list.append(MSP)
                RSP_list.append(RSP)
                COST_list.append(best_cost)
                policies.append(best_L)
            save_plot(
                eta_values,
                [MSP_list],
                ["MSP"],
                f"MSP vs eta (CD={CD})",
                "eta",
                "Probability",
                f"results/eta_CD/msp_CD_{CD}.png"
            )
            save_plot(
                eta_values,
                [RSP_list],
                ["RSP"],
                f"RSP vs eta (CD={CD})",
                "eta",
                "Probability",
                f"results/eta_CD/rsp_CD_{CD}.png"
            )
            save_plot(
            eta_values,
            [COST_list],
            ["Cost"],
            f"Cost vs eta (CD={CD})",
            "eta",
            "Cost",
            f"results/eta_CD/cost_CD_{CD}.png"
        )
            save_bar_plot(
                list(range(1, len(policies[0]) + 1)),  
                policies,
                [f"η={e}" for e in eta_values],        
                f"Policy Structure (CD={CD})",
                "k",
                "L(k)",
                f"results/eta_CD/policy_CD_{CD}.png"
            )
    print(f"\nAnalysis complete. All data consolidated in: {master_csv_path}")