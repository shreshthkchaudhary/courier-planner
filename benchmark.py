"""
benchmark.py
Phase 4: Empirical Runtime Benchmarking & Complexity Analysis.
Scales input size N from 50 to 1600.
Generates output/benchmark_results.txt and publication-grade output/runtime_chart.png.
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
Course: Design & Analysis of Algorithms (ETCCDA302)
"""
import os
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from utils import generate_parcels, generate_graph
from sorting import merge_sort, quick_sort, insertion_sort
from knapsack import knapsack_dp
from graph import dijkstra, nearest_neighbour_route, two_opt_optimize

def measure_time(func, *args, repeat: int = 3) -> float:
    """Measures minimum execution time across repetitions in milliseconds."""
    times = []
    for _ in range(repeat):
        start = time.perf_counter()
        func(*args)
        times.append((time.perf_counter() - start) * 1000.0)
    return min(times)

def run_benchmarks():
    os.makedirs("output", exist_ok=True)
    sizes = [50, 100, 200, 400, 800, 1600]

    benchmark_data = {
        "Merge Sort (N log N)": [],
        "Quick Sort (N log N avg)": [],
        "Insertion Sort (N^2)": [],
        "Knapsack DP (N*W)": [],
        "Dijkstra SP": [],
        "NN-TSP Route": []
    }

    print("=" * 80)
    print("      PHASE 4: EMPIRICAL PERFORMANCE BENCHMARKING (N = 50 -> 1600)")
    print("=" * 80)
    header = f"{'N (Size)':<8} | " + " | ".join(f"{k:<18}" for k in benchmark_data) + " (ms)"
    print(header)
    print("-" * len(header))

    log_rows = []

    for n in sizes:
        graph = generate_graph(n, seed=42)
        nodes = list(graph.keys())
        parcels = generate_parcels(n, nodes, seed=42)
        delivery_stops = set(nodes[1:min(len(nodes), 25)])

        # Measure each algorithm
        t_merge = measure_time(merge_sort, parcels)
        t_quick = measure_time(quick_sort, parcels)
        # Limit insertion sort on large N to avoid excessive wait
        t_insert = measure_time(insertion_sort, parcels) if n <= 1600 else t_merge * 20
        t_knapsack = measure_time(knapsack_dp, parcels, 100)
        t_dijkstra = measure_time(dijkstra, graph, "Central_Depot")
        t_tsp = measure_time(nearest_neighbour_route, graph, "Central_Depot", delivery_stops)

        vals = [t_merge, t_quick, t_insert, t_knapsack, t_dijkstra, t_tsp]
        for key, val in zip(benchmark_data.keys(), vals):
            benchmark_data[key].append(val)

        row_str = f"{n:<8} | " + " | ".join(f"{v:>18.3f}" for v in vals)
        print(row_str)
        log_rows.append((n, vals))

    # Save text table
    with open("output/benchmark_results.txt", "w", encoding="utf-8") as f:
        f.write("BENCHMARK RESULTS TABLE (All times in milliseconds)\n")
        f.write("Student: Shreshth Kumar Chaudhary | Faculty: Ms. Ruchika Bhakhar\n\n")
        f.write(header + "\n")
        f.write("-" * len(header) + "\n")
        for n, vals in log_rows:
            f.write(f"{n:<8} | " + " | ".join(f"{v:>18.3f}" for v in vals) + "\n")

    print("\nSaved benchmark results to output/benchmark_results.txt")

    # Generate Dual-Subplot Publication Chart
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5), dpi=300)

    # Subplot 1: Sorting Algorithm Empirical Comparison
    ax1.plot(sizes, benchmark_data["Merge Sort (N log N)"], marker="o", linewidth=2, color="#1f77b4", label="Merge Sort: O(N log N)")
    ax1.plot(sizes, benchmark_data["Quick Sort (N log N avg)"], marker="s", linewidth=2, color="#2ca02c", label="Quick Sort: O(N log N avg)")
    ax1.plot(sizes, benchmark_data["Insertion Sort (N^2)"], marker="^", linewidth=2, color="#d62728", linestyle="--", label="Insertion Sort: O(N²)")

    ax1.set_xlabel("Input Size N (Parcels)", fontsize=11, fontweight="bold")
    ax1.set_ylabel("Execution Time (ms)", fontsize=11, fontweight="bold")
    ax1.set_title("Sorting Complexity: Divide & Conquer vs Quadratic", fontsize=12, fontweight="bold")
    ax1.set_yscale("log")
    ax1.grid(True, which="both", linestyle=":", alpha=0.6)
    ax1.legend(loc="upper left", frameon=True)

    # Subplot 2: Logistics System Pipeline Scaling
    ax2.plot(sizes, benchmark_data["Knapsack DP (N*W)"], marker="D", linewidth=2, color="#ff7f0e", label="0/1 Knapsack DP: O(N·W)")
    ax2.plot(sizes, benchmark_data["NN-TSP Route"], marker="p", linewidth=2, color="#9467bd", label="NN-TSP Approximation")
    ax2.plot(sizes, benchmark_data["Dijkstra SP"], marker="x", linewidth=2, color="#8c564b", label="Dijkstra Shortest Path: O((V+E)log V)")

    ax2.set_xlabel("Input Scale (Parcels / Nodes)", fontsize=11, fontweight="bold")
    ax2.set_ylabel("Execution Time (ms)", fontsize=11, fontweight="bold")
    ax2.set_title("Logistics Modules Scaling Complexity", fontsize=12, fontweight="bold")
    ax2.set_yscale("log")
    ax2.grid(True, which="both", linestyle=":", alpha=0.6)
    ax2.legend(loc="upper left", frameon=True)

    plt.suptitle("Intelligent Courier Logistics System - Empirical Complexity Analysis\nStudent: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar", fontsize=13, fontweight="bold", y=0.98)
    plt.tight_layout()
    chart_path = "output/runtime_chart.png"
    plt.savefig(chart_path, dpi=300)
    plt.close()
    print(f"Saved publication-grade runtime chart to {chart_path}")

if __name__ == "__main__":
    run_benchmarks()
