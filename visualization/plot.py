import matplotlib.pyplot as plt
import os
def show_plot():
    plt.show(block=False)
    plt.pause(1.0)
    plt.close()

def plot_m_analysis(m_values, MSP, RSP):
    plt.figure()
    plt.plot(m_values, MSP, marker='o', label="MSP")
    plt.plot(m_values, RSP, marker='s', label="RSP")
    plt.xlabel("m")
    plt.ylabel("Probability")
    plt.title("MSP and RSP vs m")
    plt.legend()
    plt.grid()
    os.makedirs("results/m_analysis", exist_ok=True)
    plt.savefig("results/m_analysis/m_vs_msp_rsp.png")
    show_plot()
# General
def save_plot(x, ys, labels, title, xlabel, ylabel, filename):
    plt.figure()
    for y, label in zip(ys, labels):
        plt.plot(x, y, marker='o', label=label)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid()
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    plt.savefig(filename)
    show_plot()


def save_bar_plot(x, data_list, labels, title, xlabel, ylabel, filename):
    import numpy as np
    x = np.array(x)
    bar_width = 0.15
    plt.figure()
    for i, (data, label) in enumerate(zip(data_list, labels)):
        offset = (i - len(data_list)/2) * bar_width
        plt.bar(x + offset, data, width=bar_width, label=label)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.grid(axis='y')
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    plt.savefig(filename)
    show_plot()

def save_tradeoff_plot(x, y, labels, title, xlabel, ylabel, filename):
    plt.figure()
    plt.plot(x, y, marker='o')
    for i, txt in enumerate(labels):
        plt.annotate(txt, (x[i], y[i]))
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid()
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    plt.savefig(filename)
    show_plot()

def plot_ga(history):
    plt.figure()
    plt.plot(range(len(history)), history, marker='o')
    plt.xlabel("Generation")
    plt.ylabel("Best Cost")
    plt.title("GA Convergence")
    os.makedirs("results/GA", exist_ok=True)
    plt.savefig("results/GA/convergence.png")
    show_plot()
    