from Comparisons.exp_m import run_m_analysis   
from core.genetic_algorithm import run_ga
from core.genetic_algorithm import save_ga_results
from visualization.plot import plot_ga
from Comparisons.exp_A_CD import run_A_CD_analysis
from Comparisons.exp_eta_cd import run_eta_CD_analysis
from Comparisons.exp_delta_cd import run_delta_CD_analysis
from Comparisons.exp_policy_comparison import run_policy_comparison
from Comparisons.exp_policy_visualization import run_policy_visualization
from Comparisons.exp_tradeoff import run_tradeoff_analysis
if __name__ == "__main__":
    print("\n STEP 1: Effect of m Analysis ")
    run_m_analysis()
    print("\n STEP 2: Genetic Algorithm Optimization ")
    best_L, best_cost, history = run_ga()
    print("\nBest Policy (L):", best_L)
    print("Best Cost:", best_cost)
    save_ga_results(best_L, best_cost)
    plot_ga(history)
    print("\n STEP 3: A-CD Analysis ")
    run_A_CD_analysis()
    print("\n STEP 4: eta-CD Analysis ")
    run_eta_CD_analysis()
    print("\n STEP 5: delta-CD Analysis ")
    run_delta_CD_analysis()
    print("\n STEP 6: Policy Comparison ")
    run_policy_comparison()
    print("\n STEP 7: Policy Visualization ")
    run_policy_visualization()
    print("\n STEP 8: Tradeoff Analysis ")
    run_tradeoff_analysis()
    print("\n All computations completed successfully!")