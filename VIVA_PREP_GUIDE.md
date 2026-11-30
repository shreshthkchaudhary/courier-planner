# VIVA & DEMONSTRATION PREPARATION GUIDE
**Course:** Design & Analysis of Algorithms (ETCCDA302) | Semester: III  
**Faculty In-Charge:** Ms. Ruchika Bhakhar  
**Student:** Shreshth Kumar Chaudhary | **Roll No:** 2501010080  
**Project:** Intelligent Mini-Courier Logistics & Dispatch Planner  

---

## 🎯 Viva Demonstration Checklist
In accordance with K.R. Mangalam University's assessment instructions, you may be asked to:
1. Explain the working and intuition of any implemented algorithm.
2. Trace an algorithm on paper or terminal using a given input.
3. Modify code on the spot to handle a new constraint.
4. State and prove the time and space complexity.
5. Explain why one algorithm performs differently from another.
6. Run the code on an unseen dataset.
7. Identify and correct edge cases or errors.

Below are the exact, comprehensive answers and code explanations tailored for your defense.

---

## ❓ Question 1: What is the core problem and how do the algorithms connect?
**Answer:**
The problem is **multi-constraint last-mile logistics dispatch**. A courier hub receives parcels with different deadlines, priority scores, and weights. We have a vehicle with a strict weight capacity (45 kg) and a physical road network.
We solve it using an end-to-end 4-stage algorithmic pipeline:
1. **Stage 1 (Prioritization - Divide & Conquer):** Merge Sort orders parcels by `(deadline ASC, priority DESC, weight ASC)` in $O(N \log N)$ time.
2. **Stage 2 (Box Packing - Dynamic Programming):** 0/1 Knapsack DP selects the subset of parcels that maximizes total priority within the 45 kg limit in $O(N \cdot W)$ time.
3. **Stage 3 (Routing - Greedy Graph):** Dijkstra's algorithm finds point-to-point shortest road paths in $O((V+E) \log V)$ using a min-heap.
4. **Stage 4 (Tour Synthesis - Approximation & Local Search):** Nearest-Neighbor TSP builds a initial round-trip tour, and **2-Opt local search** eliminates crossing road paths to minimize total travel kilometers.

---

## ❓ Question 2: Why did you choose Merge Sort over Quick Sort or Insertion Sort?
**Answer:**
1. **Worst-Case Guarantee:** Merge Sort provides a guaranteed $O(N \log N)$ upper bound in all cases (worst, average, and best). Quick Sort degrades to $O(N^2)$ if poor pivots are chosen (e.g., already sorted data with naive partitioning).
2. **Stability:** Merge Sort is **stable**—it preserves the relative ordering of parcels having identical keys. This is critical in logistics: if two packages have the same deadline, their original relative arrival order is preserved.
3. **Quadratic Inefficiency:** Insertion Sort is $O(N^2)$. In our empirical benchmark (`benchmark.py`), at $N = 1600$, Insertion Sort took **141.64 ms**, whereas Merge Sort took only **6.87 ms** (more than 20x faster).

---

## ❓ Question 3: Why use Dynamic Programming for Knapsack? Why not a Greedy heuristic?
**Answer:**
In the **0/1 Knapsack problem**, parcels are discrete and indivisible (you cannot load half a parcel).
- **Why Greedy Fails:** A greedy approach that picks items with the highest value density ($\frac{\text{priority}}{\text{weight}}$) can get trapped by "capacity fragmentation". For example:
  - Item 1: Weight = 10, Value = 60 (Density = 6.0)
  - Item 2: Weight = 20, Value = 100 (Density = 5.0)
  - Item 3: Weight = 30, Value = 120 (Density = 4.0)
  - Capacity = 50 kg.
  - Greedy picks Item 1 (10 kg) + Item 2 (20 kg) = 30 kg, Total Value = **160**. It cannot fit Item 3 (needs 30 kg, only 20 kg left).
  - DP explores the optimal substructure and picks Item 2 (20 kg) + Item 3 (30 kg) = 50 kg, Total Value = **220**!
- **DP Recurrence:**
  $$\text{dp}[i][w] = \max(\text{dp}[i-1][w], \text{dp}[i-1][w - w_i] + v_i)$$
  It evaluates all sub-problems with memoization, guaranteeing the global optimum in $O(N \cdot W)$ time.

---

## ❓ Question 4: How does Dijkstra's Algorithm work in `graph.py`?
**Answer:**
Dijkstra solves the **Single-Source Shortest Path (SSSP)** problem on graphs with non-negative edge weights.
- **Data Structure:** We use a min-heap priority queue (`heapq` in Python).
- **Time Complexity:** $O((V + E) \log V)$ where $V$ is vertices (hubs) and $E$ is edges (roads).
- **Working:**
  1. Initialize `dist[source] = 0` and all other `dist[v] = infinity`.
  2. Push `(0, source)` into the min-heap.
  3. Extract the node $u$ with minimum distance $d$. If $d > \text{dist}[u]$, skip (stale heap entry).
  4. For each neighbor $v$ connected with road weight $w$, check edge relaxation:
     $$\text{if } \text{dist}[u] + w < \text{dist}[v]: \quad \text{dist}[v] = \text{dist}[u] + w, \quad \text{prev}[v] = u$$
  5. Repeat until heap is empty.
  6. Reconstruct the physical turn-by-turn road path by backtracking from target to source via `prev[node]`.

---

## ❓ Question 5: Why is TSP solved with Nearest-Neighbor and 2-Opt instead of an exact algorithm?
**Answer:**
- **NP-Hardness:** The Traveling Salesperson Problem (TSP) is NP-hard. Finding the exact shortest route by brute force requires checking $(K-1)!$ permutations, which becomes computationally impossible for even modest $K$ (e.g., $15! \approx 1.3 \times 10^{12}$ tours).
- **Nearest-Neighbor (NN):** A constructive greedy heuristic that starts at `Central_Depot`, iteratively hops to the closest unvisited stop, and finally returns to the depot in $O(K^2)$ or $O(K \cdot (V+E)\log V)$ time.
- **2-Opt Local Search:** NN can produce paths that intersect or cross over. 2-Opt iteratively tests swapping edge pairs $(u_i, u_{i+1})$ and $(u_j, u_{j+1})$ with $(u_i, u_j)$ and $(u_{i+1}, u_{j+1})$. If the swapped mileage is shorter, it reverses the intermediate sub-tour. In our project run, 2-Opt reduced the route from **43.70 km to 39.30 km (10.1% savings)**.

---

## ❓ Question 6: Trace the algorithm with the sample input!
**Trace Summary:**
1. **Inbound Orders (12 parcels):**
   - Sorted by deadline asc, priority desc:
     1. `PKG-105`: Golf_Course_Rd (w=5, prio=10, due=1h)
     2. `PKG-102`: Badshahpur (w=4, prio=8, due=2h)
     3. `PKG-101`: Cyber_City (w=6, prio=9, due=3h)
     4. `PKG-108`: Udyog_Vihar (w=9, prio=8, due=4h)
     5. `PKG-112`: Golf_Course_Rd (w=6, prio=8, due=5h)
     6. `PKG-103`: Sector_56 (w=7, prio=7, due=5h)
     7. `PKG-110`: Cyber_City (w=5, prio=6, due=6h)
     8. `PKG-111`: Badshahpur (w=3, prio=4, due=18h)
2. **Knapsack Loading (Capacity = 45 kg):**
   - Total weight of top parcels = $5 + 4 + 6 + 9 + 6 + 7 + 5 + 3 = 45\text{ kg}$ (100% capacity utilization!).
   - Total priority achieved = **60 points**.
   - Deferred for Trip 2: `PKG-104`, `PKG-106`, `PKG-107`, `PKG-109`.
3. **Delivery Tour:**
   - Stops needed: Badshahpur, Golf_Course_Rd, Udyog_Vihar, Cyber_City, Sector_56.
   - Start: `Central_Depot`
   - Route: `Central_Depot -> Badshahpur (4.2km) -> Golf_Course_Rd (5.4km) -> Cyber_City -> Udyog_Vihar -> Cyber_City -> Golf_Course_Rd -> Sector_56 -> Central_Depot (7.8km)`.
   - Total Round-Trip: **39.30 km**.

---

## ❓ Question 7: If Ms. Ruchika Bhakhar asks you to modify code on the spot...

### Case A: "Change vehicle capacity from 45 kg to 30 kg"
**How to do it:**
In terminal:
```bash
python main.py --capacity 30
```
Or in `main.py`, modify line 18:
```python
capacity: int = 30
```
The DP table automatically resizes to $30 + 1$ columns and backtracks the optimal subset of packages fitting 30 kg.

### Case B: "Add a new parcel or road"
- Open `data/parcels.csv`, add: `PKG-113,Sohna_Road,8,9,3`
- Open `data/roads.csv`, add: `Central_Depot,Sohna_Road,5.0`
- Re-run `python main.py`.

### Case C: "What if edge weights are negative?"
**Answer:**
Dijkstra's algorithm **fails** on graphs with negative edge weights because it greedily assumes once a node is visited, its shortest distance is finalized. For negative edge weights, we must use the **Bellman-Ford Algorithm** ($O(V \cdot E)$), which can also detect negative weight cycles. However, in physical road logistics, road distances in kilometers are always strictly positive ($w > 0$).
