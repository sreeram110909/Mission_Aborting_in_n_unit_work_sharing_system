from core.numerical_algorithm import compute_metrics
import system.parameters as parameters
from visualization.plot import save_tradeoff_plot  
import os
import csv
def run_tradeoff_analysis():
    print("\nRunning MSP vs RSP Tradeoff Analysis...")
    n = parameters.n     
    W = parameters.W      
    MSP_list = []         
    RSP_list = []         
    labels = []         
    for factor in range(0, 11):  
        scale = factor / 10       
        L = [int(scale * W) for _ in range(n)]
        MSP, RSP = compute_metrics(L,1000)
        MSP_list.append(MSP)
        RSP_list.append(RSP)
        labels.append(f"{scale:.1f}")
    os.makedirs("results/tradeoff", exist_ok=True)
    with open("results/tradeoff/data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Factor", "MSP", "RSP"])
        for i in range(len(MSP_list)):
            writer.writerow([
                labels[i],
                MSP_list[i],
                RSP_list[i]
            ])
    save_tradeoff_plot(
        MSP_list,
        RSP_list,
        labels,
        "MSP vs RSP Tradeoff Curve",
        "MSP",
        "RSP",
        "results/tradeoff/tradeoff_curve.png"
    )

    print("Tradeoff analysis completed.")