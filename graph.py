"""
graph.py
Phase 3: Road Network Graph, Dijkstra Shortest Path, and TSP Tour Synthesis.
Includes Nearest-Neighbor approximation, 2-Opt local search refinement, and visual route mapping.
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
"""
import csv
import heapq
import os
from typing import Dict, List, Set, Tuple, Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def load_graph(csv_path: str) -> Dict[str, Dict[str, float]]:
    """Loads undirected weighted road network from CSV."""
    graph: Dict[str, Dict[str, float]] = {}
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            u = row["from"].strip()
            v = row["to"].strip()
            dist = float(row["km"])
            graph.setdefault(u, {})[v] = dist
            graph.setdefault(v, {})[u] = dist
    return graph

def dijkstra(graph: Dict[str, Dict[str, float]], source: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """
    Dijkstra's Shortest Path Algorithm using a min-heap priority queue.
    Time Complexity: O((V + E) log V)
    Space Complexity: O(V)
    """
    dist: Dict[str, float] = {node: float("inf") for node in graph}
    prev: Dict[str, Optional[str]] = {node: None for node in graph}
    dist[source] = 0.0

    pq = [(0.0, source)]
    visited = set()

    while pq:
        d, u = heapq.heappop(pq)
        if u in visited or d > dist[u]:
            continue
        visited.add(u)

        for v, weight in graph[u].items():
            alt = d + weight
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = u
                heapq.heappush(pq, (alt, v))

    return dist, prev

def reconstruct_path(prev: Dict[str, Optional[str]], source: str, target: str) -> List[str]:
    """Reconstructs the node sequence from source to target using predecessor pointers."""
    if source == target:
        return [source]
    path = []
    curr: Optional[str] = target
    while curr is not None:
        path.append(curr)
        if curr == source:
            break
        curr = prev[curr]
    if not path or path[-1] != source:
        return []
    path.reverse()
    return path

def path_to(prev: Dict[str, Optional[str]], source: str, target: str) -> List[str]:
    """Legacy alias for reconstruct_path."""
    return reconstruct_path(prev, source, target)

def build_all_pairs_shortest_paths(graph: Dict[str, Dict[str, float]], nodes: Set[str]) -> Tuple[Dict[Tuple[str, str], float], Dict[Tuple[str, str], List[str]]]:
    """Precomputes exact shortest path distances and paths between all required nodes."""
    dist_matrix: Dict[Tuple[str, str], float] = {}
    path_matrix: Dict[Tuple[str, str], List[str]] = {}

    for u in nodes:
        dists, prevs = dijkstra(graph, u)
        for v in nodes:
            dist_matrix[(u, v)] = dists[v]
            path_matrix[(u, v)] = reconstruct_path(prevs, u, v)

    return dist_matrix, path_matrix

def nearest_neighbour_route(graph: Dict[str, Dict[str, float]], depot: str, stops: Set[str]) -> Tuple[List[str], List[str], float]:
    """
    Constructive Nearest-Neighbor TSP Approximation.
    Returns:
      (ordered_stop_sequence, full_node_path, total_km)
    """
    required_stops = set(stops) - {depot}
    if not required_stops:
        return [], [depot], 0.0

    all_nodes = required_stops | {depot}
    dist_matrix, path_matrix = build_all_pairs_shortest_paths(graph, all_nodes)

    curr = depot
    ordered_stops = [depot]
    unvisited = set(required_stops)

    while unvisited:
        nxt = min(unvisited, key=lambda s: dist_matrix[(curr, s)])
        ordered_stops.append(nxt)
        unvisited.remove(nxt)
        curr = nxt

    # Return to depot
    ordered_stops.append(depot)

    # Assemble full turn-by-turn road route
    full_path: List[str] = [depot]
    total_km = 0.0
    for i in range(len(ordered_stops) - 1):
        u = ordered_stops[i]
        v = ordered_stops[i + 1]
        seg_dist = dist_matrix[(u, v)]
        seg_path = path_matrix[(u, v)]
        total_km += seg_dist
        full_path.extend(seg_path[1:])

    stops_visited = ordered_stops[1:-1]
    return stops_visited, full_path, round(total_km, 2)

def two_opt_optimize(graph: Dict[str, Dict[str, float]], depot: str, stops: List[str]) -> Tuple[List[str], List[str], float]:
    """
    2-Opt Local Search Heuristic for TSP.
    Iteratively swaps edge pairs to eliminate route intersections and reduce mileage.
    """
    if len(stops) <= 2:
        return nearest_neighbour_route(graph, depot, set(stops))

    all_nodes = set(stops) | {depot}
    dist_matrix, path_matrix = build_all_pairs_shortest_paths(graph, all_nodes)

    tour = [depot] + list(stops) + [depot]
    improved = True

    while improved:
        improved = False
        n = len(tour)
        for i in range(1, n - 2):
            for j in range(i + 1, n - 1):
                curr_cost = dist_matrix[(tour[i - 1], tour[i])] + dist_matrix[(tour[j], tour[j + 1])]
                new_cost = dist_matrix[(tour[i - 1], tour[j])] + dist_matrix[(tour[i], tour[j + 1])]

                if new_cost < curr_cost - 1e-6:
                    tour[i:j + 1] = reversed(tour[i:j + 1])
                    improved = True
                    break
            if improved:
                break

    optimized_stops = tour[1:-1]
    full_path: List[str] = [depot]
    total_km = 0.0
    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]
        total_km += dist_matrix[(u, v)]
        full_path.extend(path_matrix[(u, v)][1:])

    return optimized_stops, full_path, round(total_km, 2)

def plot_route_map(graph: Dict[str, Dict[str, float]], depot: str, delivery_stops: List[str], full_path: List[str], total_km: float, save_path: str = "output/route_map.png"):
    """
    Generates a publication-grade visual road network diagram with the synthesized delivery tour.
    """
    os.makedirs(os.path.dirname(save_path) or ".", exist_ok=True)
    coords = {
        "Central_Depot": (5.0, 2.0),
        "Badshahpur": (4.2, 3.8),
        "Rajiv_Chowk": (3.0, 5.5),
        "Manesar_Hub": (1.0, 3.0),
        "Golf_Course_Rd": (6.0, 5.5),
        "Sector_56": (7.8, 4.8),
        "MG_Road": (5.2, 7.2),
        "Cyber_City": (6.2, 8.8),
        "Ambience_Mall": (5.2, 10.0),
        "Udyog_Vihar": (7.2, 9.8)
    }

    plt.figure(figsize=(10, 8), dpi=300)
    ax = plt.gca()

    # Draw all road edges in background (light gray)
    drawn_edges = set()
    for u in graph:
        for v, d in graph[u].items():
            edge_key = tuple(sorted([u, v]))
            if edge_key not in drawn_edges and u in coords and v in coords:
                drawn_edges.add(edge_key)
                x1, y1 = coords[u]
                x2, y2 = coords[v]
                ax.plot([x1, x2], [y1, y2], color="#CBD5E1", linewidth=1.5, zorder=1)
                # Distance label
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                ax.text(mx, my, f"{d:.1f}k", fontsize=7, color="#64748B", ha="center", va="center",
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=2)

    # Highlight delivery tour road path (vibrant red with arrows)
    for i in range(len(full_path) - 1):
        u = full_path[i]
        v = full_path[i + 1]
        if u in coords and v in coords:
            x1, y1 = coords[u]
            x2, y2 = coords[v]
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                        arrowprops=dict(arrowstyle="->", color="#DC2626", lw=2.5, mutation_scale=14),
                        zorder=3)

    # Draw nodes
    stops_set = set(delivery_stops)
    for node, (x, y) in coords.items():
        if node == depot:
            ax.scatter(x, y, s=320, color="#1E3A8A", edgecolors="#0F172A", linewidth=2.5, zorder=4, label="Depot Base")
            ax.text(x, y - 0.45, node, fontsize=9.5, fontweight="bold", color="#1E3A8A", ha="center", zorder=5)
        elif node in stops_set:
            ax.scatter(x, y, s=240, color="#DC2626", edgecolors="#7F1D1D", linewidth=2, zorder=4, label="Delivery Stop" if node == list(stops_set)[0] else "")
            ax.text(x, y + 0.35, node, fontsize=9, fontweight="bold", color="#991B1B", ha="center", zorder=5)
        else:
            ax.scatter(x, y, s=140, color="#94A3B8", edgecolors="#475569", linewidth=1.5, zorder=4)
            ax.text(x, y + 0.35, node, fontsize=8, color="#475569", ha="center", zorder=5)

    ax.set_title(f"Gurugram Logistics Road Network - Optimal Round-Trip Delivery Tour ({total_km:.2f} km)\nStudent: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar", fontsize=11, fontweight="bold", pad=12)
    ax.axis("off")
    ax.legend(loc="lower right", frameon=True, fontsize=9)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()
    print(f"Saved visual route map to {save_path}")
