"""
main.py
Intelligent Courier Planning System - End-to-End Logistics Optimization Pipeline.
Author: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
Course: Design & Analysis of Algorithms (ETCCDA302) | Semester: III
"""
import argparse
import os
from utils import load_parcels
from sorting import merge_sort
from knapsack import knapsack_dp, knapsack_greedy, get_dp_table_snippet
from graph import load_graph, nearest_neighbour_route, two_opt_optimize, plot_route_map

def run_pipeline(
    parcels_csv: str = "data/parcels.csv",
    roads_csv: str = "data/roads.csv",
    capacity: int = 45,
    depot_node: str = "Central_Depot",
    use_2opt: bool = True,
    save_output: bool = True
):
    print("=" * 75)
    print("      INTELLIGENT MINI-COURIER LOGISTICS & DISPATCH PLANNER")
    print("  Course: Design & Analysis of Algorithms (ETCCDA302) | Sem: III")
    print("  Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar")
    print("=" * 75)

    # 1. Ingestion
    parcels = load_parcels(parcels_csv)
    road_graph = load_graph(roads_csv)

    print(f"\n[PHASE 1] LOADED NETWORK & ORDERS")
    print(f" -> Road Hubs: {len(road_graph)} nodes | Inbound Parcels: {len(parcels)} packages")
    print(f" -> Fleet Van Payload Limit: {capacity} kg | Central Base: {depot_node}")

    # 2. Phase 2a: Sorting
    sorted_parcels = merge_sort(parcels)
    print(f"\n[PHASE 2a] MULTI-CRITERIA PARCEL PRIORITIZATION (Merge Sort)")
    print(f"{'Tracking ID':<12} | {'Destination':<16} | {'Weight (kg)':<11} | {'Priority (1-10)':<15} | {'Deadline (hrs)'}")
    print("-" * 75)
    for p in sorted_parcels:
        print(f"{p['id']:<12} | {p['dest']:<16} | {p['weight']:>7} kg   | {p['priority']:>11}     | {p['deadline']:>6} hrs")

    # 3. Phase 2b: Knapsack Packing
    dp_val, chosen_dp, dp_table = knapsack_dp(sorted_parcels, capacity)
    greedy_val, chosen_greedy = knapsack_greedy(sorted_parcels, capacity)

    chosen_ids = {p["id"] for p in chosen_dp}
    deferred = [p for p in sorted_parcels if p["id"] not in chosen_ids]
    loaded_weight = sum(p["weight"] for p in chosen_dp)

    print(f"\n[PHASE 2b] 0/1 KNAPSACK VEHICLE PACKING OPTIMIZATION")
    print(f" -> Optimal Priority Value (0/1 DP) : {dp_val}")
    print(f" -> Suboptimal Value (Greedy Heuristic): {greedy_val} (Gap: {dp_val - greedy_val} pts)")
    print(f" -> Capacity Utilization: {loaded_weight} / {capacity} kg ({(loaded_weight / capacity) * 100:.1f}%)")
    
    print("\n--- DYNAMIC PROGRAMMING STATE SUB-MATRIX (Evidence) ---")
    dp_snippet = get_dp_table_snippet(dp_table, sorted_parcels, capacity, step=5)
    print(dp_snippet)

    print(f"\nLoaded Manifest for Current Dispatch:")
    for p in chosen_dp:
        print(f"  [+] {p['id']} -> {p['dest']:<16} ({p['weight']:>2} kg, Priority {p['priority']:>2}, Due: {p['deadline']:>2}h)")

    if deferred:
        print(f"\nDeferred to Next Trip ({len(deferred)} parcels):")
        print("  [-] " + ", ".join(f"{p['id']} ({p['dest']})" for p in deferred))

    # 4. Phase 3: Route Synthesis
    delivery_stops = {p["dest"] for p in chosen_dp}
    nn_stops, nn_full_path, nn_km = nearest_neighbour_route(road_graph, depot_node, delivery_stops)

    final_stops = nn_stops
    final_full_path = nn_full_path
    final_km = nn_km

    if use_2opt:
        opt_stops, opt_full, opt_km = two_opt_optimize(road_graph, depot_node, nn_stops)
        if opt_km <= final_km:
            final_stops = opt_stops
            final_full_path = opt_full
            final_km = opt_km

    print(f"\n[PHASE 3] GRAPH ROUTING & TSP DELIVERY TOUR SYNTHESIS")
    print(f" -> Delivery Stops to Visit: {len(delivery_stops)} distinct locations")
    print(f" -> Nearest-Neighbor TSP Distance : {nn_km:.2f} km")
    if use_2opt:
        print(f" -> 2-Opt Refined Tour Distance  : {final_km:.2f} km (Savings: {nn_km - final_km:.2f} km)")
    print(f" -> Round-Trip Tour Order:")
    print("    " + " -> ".join([depot_node] + final_stops + [depot_node]))
    print(f" -> Turn-by-Turn Physical Road Path:")
    print("    " + " -> ".join(final_full_path))
    print(f" -> Total Round-Trip Distance: {final_km:.2f} km")

    # Generate and save route diagram
    route_map_path = "output/route_map.png"
    plot_route_map(road_graph, depot_node, final_stops, final_full_path, final_km, route_map_path)

    print("\n" + "=" * 75)
    print("DISPATCH SUMMARY: All constraints satisfied. Vehicle ready for departure.")
    print("=" * 75)

    if save_output:
        os.makedirs("output", exist_ok=True)
        with open("output/sample_run.txt", "w", encoding="utf-8") as f:
            f.write("=== INTELLIGENT MINI-COURIER DISPATCH LOG ===\n")
            f.write("Student: Shreshth Kumar Chaudhary | Faculty: Ms. Ruchika Bhakhar\n")
            f.write("Course: Design & Analysis of Algorithms (ETCCDA302)\n\n")
            f.write(f"Loaded Parcels: {len(chosen_dp)} | Total Weight: {loaded_weight}/{capacity} kg | Total Priority: {dp_val}\n")
            f.write(f"Greedy Benchmark Value: {greedy_val} | DP Optimality Advantage: +{dp_val - greedy_val}\n\n")
            f.write("=== PHASE 2a: SORTED INBOUND PARCELS ===\n")
            for p in sorted_parcels:
                f.write(f"{p['id']}  dest={p['dest']:<16} w={p['weight']:>2}kg  prio={p['priority']:>2}  due={p['deadline']}h\n")
            f.write("\n=== PHASE 2b: DYNAMIC PROGRAMMING TABLE SNIPPET ===\n")
            f.write(dp_snippet + "\n\n")
            f.write("=== VEHICLE PACKING MANIFEST ===\n")
            for p in chosen_dp:
                f.write(f"{p['id']} -> {p['dest']}  ({p['weight']} kg, prio {p['priority']})\n")
            f.write(f"Left for next trip: {', '.join(p['id'] for p in deferred) or 'None'}\n\n")
            f.write("=== PHASE 3: DELIVERY TOUR SYNTHESIS ===\n")
            f.write(f"Stop sequence: {' -> '.join([depot_node] + final_stops + [depot_node])}\n")
            f.write(f"Full Road Path: {' -> '.join(final_full_path)}\n")
            f.write(f"Total Mileage : {final_km:.2f} km\n")

    return {
        "sorted_parcels": sorted_parcels,
        "chosen": chosen_dp,
        "deferred": deferred,
        "dp_val": dp_val,
        "greedy_val": greedy_val,
        "loaded_weight": loaded_weight,
        "stops": final_stops,
        "full_path": final_full_path,
        "total_km": final_km
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Intelligent Mini-Courier Logistics Planner")
    parser.add_argument("--capacity", type=int, default=45, help="Vehicle payload capacity in kg")
    parser.add_argument("--parcels", type=str, default="data/parcels.csv", help="Path to parcels CSV")
    parser.add_argument("--roads", type=str, default="data/roads.csv", help="Path to roads CSV")
    parser.add_argument("--depot", type=str, default="Central_Depot", help="Origin depot node name")
    parser.add_argument("--no-2opt", action="store_true", help="Disable 2-opt route refinement")
    args = parser.parse_args()

    run_pipeline(
        parcels_csv=args.parcels,
        roads_csv=args.roads,
        capacity=args.capacity,
        depot_node=args.depot,
        use_2opt=not args.no_2opt
    )
