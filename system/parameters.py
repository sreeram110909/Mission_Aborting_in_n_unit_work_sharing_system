n = 6            # Total number of units in the system
W = 1000         # Total work required to complete the mission
eta = 450        # Scale parameter (characteristic life)
beta = 1.3       # Shape parameter
delta = 0.8      # Stress/acceleration factor used in rescue mode
CU = 100         # Cost incurred when rescue operation is successful
CD = 1000        # Cost incurred when system completely fails (disaster)
g_M_list = [0, 1.3, 2.5, 3.6, 4.6, 5.5, 6.3]
g_R_list = [0, 1.8, 3.4, 4.8, 6.0, 7.8]
def g_m(k):
    return g_M_list[k]
def g_r(k):
    if k < len(g_R_list):
        return g_R_list[k]
    return g_R_list[-1]
N_UNITS = n
TOTAL_WORK = W
L = [800, 600, 400, 200, 100]
"""Abort thresholds for mission phase
Interpretation:
- If accumulated work x < L[k], mission is aborted
- System transitions to rescue phase
"""