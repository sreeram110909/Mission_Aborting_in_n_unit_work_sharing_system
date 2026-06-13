import random  # Used for random number generation (selection, mutation, etc.)
from core.numerical_algorithm import compute_metrics, expected_cost
import system.parameters as parameters
import csv
import os
POP_SIZE = 50          # Number of individuals in population
GENERATIONS = 40       # Number of iterations for GA
MUTATION_RATE = 0.1    # Probability of mutation
A = 10                 # Upper bound for gene values
def generate_L(a):
    L = []                 
    current_L = 0        
    W, n = parameters.W, parameters.n
    for val in a:
        # Update cumulative value using scaling
        current_L += (val / A) * (W / n)
        # Ensure value does not exceed W
        L.append(min(current_L, W))
    # Reverse the list before returning
    return L[::-1]
def fitness(individual):
    # Convert chromosome into policy
    L = generate_L(individual)
    # Compute performance metrics (smaller m for speed)
    MSP, RSP = compute_metrics(L, m=100)
    # Return cost as fitness value
    return expected_cost(MSP, RSP)
def run_ga(save_path=None):
    n_genes = parameters.n - 1
    population = [
        [random.randint(1, A) for _ in range(n_genes)]
        for _ in range(POP_SIZE)
    ]
    history = [] 
    for gen in range(GENERATIONS):
        population = sorted(population, key=fitness)
        history.append(fitness(population[0]))
        new_pop = population[:2]
        while len(new_pop) < POP_SIZE:
            p1, p2 = random.sample(population[:15], 2)
            split = random.randint(1, n_genes - 1) 
            child = p1[:split] + p2[split:]        
            if random.random() < MUTATION_RATE:
                child[random.randint(0, n_genes - 1)] = random.randint(1, A)
            new_pop.append(child)
        population = new_pop
    best_ind = min(population, key=fitness)
    return generate_L(best_ind), history[-1], history

#saving results

def save_ga_results(L, cost):
    os.makedirs("results/GA", exist_ok=True)
    with open("results/GA/best_policy.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["k", "L(k)"])
        for i, val in enumerate(L):
            writer.writerow([i+1, val])  
        writer.writerow([])
        writer.writerow(["Best Cost", cost])
    print("GA results saved.")