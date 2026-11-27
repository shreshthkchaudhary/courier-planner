"""
utils.py
Dataset ingestion and synthetic generation utilities.
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
"""
import csv
import random
from typing import List, Dict, Any

def load_parcels(csv_path: str) -> List[Dict[str, Any]]:
    """Loads parcel orders from CSV."""
    parcels = []
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            parcels.append({
                "id": row["id"].strip(),
                "dest": row["dest"].strip(),
                "weight": int(row["weight"]),
                "priority": int(row["priority"]),
                "deadline": int(row["deadline"])
            })
    return parcels

def generate_parcels(n: int, destination_nodes: List[str], seed: int = 42) -> List[Dict[str, Any]]:
    """Generates synthetic parcel orders for empirical scaling benchmarks."""
    rnd = random.Random(seed)
    parcels = []
    for i in range(1, n + 1):
        parcels.append({
            "id": f"PKG-{i:04d}",
            "dest": rnd.choice(destination_nodes),
            "weight": rnd.randint(1, 15),
            "priority": rnd.randint(1, 10),
            "deadline": rnd.randint(1, 48)
        })
    return parcels

def generate_graph(node_count: int, seed: int = 42) -> Dict[str, Dict[str, float]]:
    """Generates a connected random road network for benchmark scaling."""
    rnd = random.Random(seed)
    node_names = ["Central_Depot"] + [f"Hub_{i:02d}" for i in range(1, node_count)]
    graph: Dict[str, Dict[str, float]] = {node: {} for node in node_names}

    def add_edge(u: str, v: str, km: float):
        graph[u][v] = km
        graph[v][u] = km

    for i in range(1, node_count):
        d = round(rnd.uniform(2.0, 15.0), 1)
        add_edge(node_names[i - 1], node_names[i], d)

    extra_edges = node_count * 2
    for _ in range(extra_edges):
        u, v = rnd.sample(node_names, 2)
        if v not in graph[u] and u != v:
            d = round(rnd.uniform(2.5, 20.0), 1)
            add_edge(u, v, d)

    return graph
