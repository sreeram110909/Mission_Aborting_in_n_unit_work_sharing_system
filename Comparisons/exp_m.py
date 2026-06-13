"""
This experiment analyzes how increasing m 
affects:MSP,RSP
Higher m → more stable results
Results:
 MSP > RSP always
 Both converge (flatten) as m increases
"""
from core.numerical_algorithm import compute_metrics
from system.parameters import L
from visualization.plot import plot_m_analysis
import csv
import os
def run_m_analysis():
    m_values = [10, 50, 100, 500, 1000, 5000,16000]
    MSP_list = []
    RSP_list = []
    for m in m_values:
        print(f"\nRunning for m = {m}")
        MSP, RSP = compute_metrics(L,m)
        MSP_list.append(MSP)
        RSP_list.append(RSP)
        print(f"m={m}, MSP={MSP:.4f}, RSP={RSP:.4f}")
    os.makedirs("results/m_analysis", exist_ok=True)
    with open("results/m_analysis/data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["m", "MSP", "RSP"])
        for i in range(len(m_values)):
            writer.writerow([m_values[i], MSP_list[i], RSP_list[i]])
    plot_m_analysis(m_values, MSP_list, RSP_list)