"""
tests.py
Automated Unit Test Suite for Intelligent Courier Planner.
Verifies Sorting stability, Knapsack DP optimality vs Greedy,
Dijkstra shortest paths, and TSP tour correctness.
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
"""
import unittest
from sorting import merge_sort, quick_sort, insertion_sort, parcel_sort_key
from knapsack import knapsack_dp, knapsack_greedy
from graph import dijkstra, reconstruct_path, nearest_neighbour_route, two_opt_optimize

SAMPLE_GRAPH = {
    "Central_Depot": {"Badshahpur": 4.2, "Rajiv_Chowk": 6.5, "Sector_56": 7.8},
    "Badshahpur": {"Central_Depot": 4.2, "Golf_Course_Rd": 5.4, "Rajiv_Chowk": 4.0},
    "Rajiv_Chowk": {"Central_Depot": 6.5, "Badshahpur": 4.0, "Cyber_City": 8.2, "MG_Road": 5.8},
    "Golf_Course_Rd": {"Badshahpur": 5.4, "Sector_56": 3.5, "Cyber_City": 6.0},
    "Sector_56": {"Central_Depot": 7.8, "Golf_Course_Rd": 3.5, "MG_Road": 6.2},
    "Cyber_City": {"Rajiv_Chowk": 8.2, "Golf_Course_Rd": 6.0, "MG_Road": 3.8, "Ambience_Mall": 2.5},
    "MG_Road": {"Rajiv_Chowk": 5.8, "Sector_56": 6.2, "Cyber_City": 3.8},
    "Ambience_Mall": {"Cyber_City": 2.5}
}

class TestCourierPlanner(unittest.TestCase):

    def test_sorting_concordance(self):
        """Verify Merge Sort, Quick Sort, and Insertion Sort produce identical sorted ordering."""
        test_parcels = [
            {"id": "P1", "dest": "A", "weight": 5, "priority": 6, "deadline": 4},
            {"id": "P2", "dest": "B", "weight": 8, "priority": 9, "deadline": 2},
            {"id": "P3", "dest": "C", "weight": 2, "priority": 10, "deadline": 2},
            {"id": "P4", "dest": "D", "weight": 12, "priority": 4, "deadline": 8},
            {"id": "P5", "dest": "E", "weight": 6, "priority": 7, "deadline": 4}
        ]
        res_merge = merge_sort(test_parcels)
        res_quick = quick_sort(test_parcels)
        res_insert = insertion_sort(test_parcels)

        self.assertEqual(res_merge, res_quick)
        self.assertEqual(res_merge, res_insert)

        # Confirm earlier deadline comes first
        self.assertEqual(res_merge[0]["deadline"], 2)
        # Tie-break on deadline=2: higher priority (10 vs 9) comes first
        self.assertEqual(res_merge[0]["id"], "P3")
        self.assertEqual(res_merge[1]["id"], "P2")

    def test_knapsack_optimality_over_greedy(self):
        """Empirically prove DP finds optimal value where Greedy density choice fails."""
        # Classic counter-example for greedy knapsack:
        # Item 1: w=10, v=60 (density 6)
        # Item 2: w=20, v=100 (density 5)
        # Item 3: w=30, v=120 (density 4)
        # Capacity = 50. Greedy picks Item 1 (10,60) + Item 2 (20,100) -> 30kg, val 160.
        # DP picks Item 2 (20,100) + Item 3 (30,120) -> 50kg, val 220.
        parcels = [
            {"id": "K1", "weight": 10, "priority": 60, "deadline": 1, "dest": "X"},
            {"id": "K2", "weight": 20, "priority": 100, "deadline": 1, "dest": "Y"},
            {"id": "K3", "weight": 30, "priority": 120, "deadline": 1, "dest": "Z"}
        ]
        dp_val, chosen_dp, _ = knapsack_dp(parcels, 50)
        greedy_val, chosen_greedy = knapsack_greedy(parcels, 50)

        self.assertEqual(dp_val, 220)
        self.assertEqual(greedy_val, 160)
        self.assertGreater(dp_val, greedy_val)

    def test_dijkstra_shortest_paths(self):
        """Verify Dijkstra correctly computes minimum distances and paths."""
        dists, prevs = dijkstra(SAMPLE_GRAPH, "Central_Depot")
        
        # Central_Depot -> Badshahpur (4.2)
        self.assertAlmostEqual(dists["Badshahpur"], 4.2)
        
        # Central_Depot -> Golf_Course_Rd via Badshahpur: 4.2 + 5.4 = 9.6
        # via Sector_56: 7.8 + 3.5 = 11.3 -> 9.6 is shorter
        self.assertAlmostEqual(dists["Golf_Course_Rd"], 9.6)
        
        # Check path reconstruction
        path = reconstruct_path(prevs, "Central_Depot", "Golf_Course_Rd")
        self.assertEqual(path, ["Central_Depot", "Badshahpur", "Golf_Course_Rd"])

    def test_tsp_tour_closure(self):
        """Verify Nearest-Neighbor route starts and ends at Central_Depot and visits all stops."""
        stops = {"Badshahpur", "Cyber_City", "Sector_56"}
        order, full_path, km = nearest_neighbour_route(SAMPLE_GRAPH, "Central_Depot", stops)

        self.assertEqual(set(order), stops)
        self.assertEqual(full_path[0], "Central_Depot")
        self.assertEqual(full_path[-1], "Central_Depot")
        self.assertGreater(km, 0.0)

    def test_two_opt_non_increasing(self):
        """Verify 2-Opt local search produces a tour length <= Nearest Neighbor tour length."""
        stops = ["Sector_56", "Ambience_Mall", "Badshahpur", "MG_Road"]
        _, _, nn_km = nearest_neighbour_route(SAMPLE_GRAPH, "Central_Depot", set(stops))
        _, _, opt_km = two_opt_optimize(SAMPLE_GRAPH, "Central_Depot", stops)

        self.assertLessEqual(opt_km, nn_km + 1e-6)

if __name__ == "__main__":
    unittest.main()
