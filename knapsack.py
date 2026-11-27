"""
knapsack.py
Phase 2b: 0/1 Knapsack Vehicle Payload Optimization using Dynamic Programming.
Includes DP table formatting and Greedy Heuristic comparison.
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
"""
from typing import List, Tuple, Dict, Any

def knapsack_dp(parcels: List[Dict[str, Any]], capacity: int) -> Tuple[int, List[Dict[str, Any]], List[List[int]]]:
    """
    0/1 Knapsack via 2D Dynamic Programming.
    Recurrence:
      dp[i][w] = max(dp[i-1][w], dp[i-1][w - weight_i] + priority_i)
    
    Time Complexity: O(N * W)
    Space Complexity: O(N * W) with full backtrack reconstruction.
    
    Returns:
      (optimal_total_priority, chosen_parcels, dp_table)
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w = parcels[i - 1]["weight"]
        v = parcels[i - 1]["priority"]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                val_with = dp[i - 1][c - w] + v
                if val_with > dp[i][c]:
                    dp[i][c] = val_with

    # Backtracking to identify loaded parcels
    chosen = []
    rem_capacity = capacity
    for i in range(n, 0, -1):
        if dp[i][rem_capacity] != dp[i - 1][rem_capacity]:
            chosen.append(parcels[i - 1])
            rem_capacity -= parcels[i - 1]["weight"]

    chosen.reverse()
    optimal_value = dp[n][capacity]
    return optimal_value, chosen, dp

def knapsack(parcels: List[Dict[str, Any]], capacity: int) -> Tuple[int, List[Dict[str, Any]], List[List[int]]]:
    """Alias for backwards compatibility with legacy calls."""
    return knapsack_dp(parcels, capacity)

def get_dp_table_snippet(dp: List[List[int]], parcels: List[Dict[str, Any]], capacity: int, step: int = 5) -> str:
    """
    Formats a clean tabular sub-matrix of the DP state table for documentation and output evidence.
    Rows: Parcel items (with weight, priority)
    Cols: Capacities in increments of step (e.g. 0, 5, 10, ..., 45)
    """
    cap_cols = list(range(0, capacity + 1, step))
    if cap_cols[-1] != capacity:
        cap_cols.append(capacity)

    header = f"{'Item (w, v)':<18} | " + " | ".join(f"{c:>3}kg" for c in cap_cols)
    sep = "-" * len(header)
    lines = [header, sep]

    # Row 0: initial 0-state
    r0 = f"{'Base (i=0)':<18} | " + " | ".join(f"{dp[0][c]:>5}" for c in cap_cols)
    lines.append(r0)

    for i, p in enumerate(parcels, 1):
        label = f"{p['id']} ({p['weight']}k, {p['priority']}p)"
        vals = " | ".join(f"{dp[i][c]:>5}" for c in cap_cols)
        lines.append(f"{label:<18} | {vals}")

    return "\n".join(lines)

def knapsack_greedy(parcels: List[Dict[str, Any]], capacity: int) -> Tuple[int, List[Dict[str, Any]]]:
    """
    Greedy Heuristic based on value density (priority / weight).
    Time Complexity: O(N log N) for sorting.
    Suboptimal for discrete 0/1 Knapsack (serves as benchmark comparison).
    """
    sorted_parcels = sorted(
        parcels,
        key=lambda p: (p["priority"] / p["weight"] if p["weight"] > 0 else 0, p["priority"]),
        reverse=True
    )
    
    chosen = []
    curr_weight = 0
    total_val = 0
    for p in sorted_parcels:
        if curr_weight + p["weight"] <= capacity:
            chosen.append(p)
            curr_weight += p["weight"]
            total_val += p["priority"]

    return total_val, chosen
