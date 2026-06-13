"""
This algorithm computes:
 MSP (Mission Success Probability)
 RSP (Rescue Success Probability)
Core idea:
1. Divide total work (W) into small steps (m)
2. Track probability of system states:
   - Q[k, i] → Mission phase (k units, work step i)
   - U[k, i] → Rescue phase (k units, work step i)
3. Propagate probabilities forward (mission) and backward (rescue)
"""
import numpy as np
import system.parameters as params
def numerical_algorithm(L, m):
    dx = params.W / m # discretization of total work
    n = params.n 
    Q = np.zeros((n + 1, m + 1))
    U = np.zeros((n + 1, m + 1))
    Q[n, 0] = 1.0    #  Start with all n units active and 0 work done
    MSP = 0.0
    RSP = 0.0
    def R_weibull(t):     # Gives probability that a unit survives up to time t
        return np.exp(-(t / params.eta) ** params.beta)
    for i in range(m):
        x = i * dx
        for k in range(1, n + 1):
            if Q[k, i] <= 0:
                continue
            gm = params.g_m(k)
            dt = dx / gm
            t_start = x / gm
            t_end = t_start + dt
            p_s = R_weibull(t_end) / R_weibull(t_start)  # Probability a unit survives this time interval
            prob_no_fail = Q[k, i] * (p_s ** k)          #  No unit fails in this step
            prob_one_fail = Q[k, i] * k * (p_s ** (k - 1)) * (1 - p_s)#  Exactly one unit fails
            if i + 1 == m:
                MSP += prob_no_fail
            else:
                Q[k, i + 1] += prob_no_fail
            if k > 1:
                if x < L[k - 2]:
                    U[k - 1, i] += prob_one_fail
                else:
                    Q[k - 1, i + 1] += prob_one_fail
            #  If k = 1 and it fails → system fails completely
    for i in range(m, 0, -1):
        x = i * dx
        for k in range(1, n + 1):
            if U[k, i] <= 0:
                continue
            gr = params.g_r(k)
            dt_res = dx / gr
            t_mission = x / params.g_m(k + 1)
            t_res_cumulative = (params.W - x) / gr
            t_star_start = t_mission + params.delta * t_res_cumulative
            t_star_end = t_star_start + params.delta * dt_res
            p_s_res = R_weibull(t_star_end) / R_weibull(t_star_start)
            prob_res_survive = U[k, i] * (p_s_res ** k)
            if i - 1 == 0:
                RSP += prob_res_survive
            else:
                U[k, i - 1] += prob_res_survive
    return MSP, RSP
   
def compute_metrics(L, m):
    return numerical_algorithm(L, m)

def expected_cost(MSP, RSP):
    # DAMAGE AVOIDANCE PROBABILITY(DAP)
    DAP = MSP + RSP
    return params.CU * (1-MSP) + params.CD * (1 - DAP)