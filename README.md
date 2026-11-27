# Intelligent Mini-Courier Logistics & Dispatch Planner (Capstone Project)

**Institution:** K.R. Mangalam University, Gurugram  
**Department:** Computer Science & Engineering | School of Engineering & Technology  
**Course:** Design & Analysis of Algorithms (ETCCDA302) | Semester: III  
**Faculty In-Charge:** Ms. Ruchika Bhakhar  
**Student:** Shreshth Kumar Chaudhary | **Roll No:** 2301010098  
**Assessment:** Formative Capstone Project (100 Marks -> Scaled to 10 Marks)  

---

## 📌 Project Overview
The **Intelligent Mini-Courier Logistics Planner** is an integrated Python optimization pipeline that solves the multi-constraint last-mile logistics challenge. It takes inbound parcel delivery orders and an urban road network, producing:
1. **Multi-Criteria Prioritization:** Stable ordering based on deadline urgency, priority score, and weight.
2. **0/1 Knapsack Vehicle Packing:** Globally optimal selection of parcels that fit inside a capacity-constrained van (45 kg limit) with explicit Dynamic Programming table evidence.
3. **Graph Routing & TSP Delivery Tour:** Shortest path point-to-point routing using Dijkstra's Algorithm, a Nearest-Neighbor Traveling Salesperson (TSP) round-trip tour, and 2-Opt local search refinement.
4. **Empirical Benchmarking & Complexity Analysis:** Comprehensive runtime comparison across $N = 50$ to $N = 1600$.

---

## 🏗️ System Architecture & Algorithmic Mapping

| Capstone Phase | Sub-Problem | Algorithmic Paradigm | Selected Algorithm | Time Complexity | Space Complexity |
|---|---|---|---|---|---|
| **Phase 1** | Problem Formulation & Design | Graph Theory & Modeling | Undirected Weighted Graph $G=(V, E, W)$ | $O(V + E)$ | $O(V + E)$ |
| **Phase 2a** | Parcel Prioritization | Divide & Conquer | Multi-Criteria Merge Sort | $O(N \log N)$ | $O(N)$ |
| **Phase 2b** | Van Payload Optimization | Dynamic Programming | 0/1 Knapsack DP (with Backtracking) | $O(N \cdot W)$ | $O(N \cdot W)$ |
| **Phase 3a** | Point-to-Point Routing | Greedy / Priority Queue | Dijkstra's Algorithm (Min-Heap) | $O((V + E) \log V)$ | $O(V)$ |
| **Phase 3b** | Round-Trip Tour Synthesis | Approximation & Local Search | Nearest-Neighbor TSP + 2-Opt | $O(K \cdot (V+E) \log V)$ | $O(V)$ |
| **Phase 4** | Performance Testing | Empirical Benchmarking | Synthetic Scaling ($N=50 \to 1600$) | Log-Scale Analysis | Tabular Logs |
| **Phase 5** | Demonstration & Tracing | Quality Assurance | `unittest` Suite & Dispatch Logs | 5 Invariant Tests | Automated |

---

## 🚀 Execution Instructions

### 1. Requirements
Only Python 3.8+ and standard academic libraries:
```bash
pip install matplotlib reportlab python-docx
```

### 2. Run the Main Dispatch Pipeline
```bash
python main.py --capacity 45
```
Options:
- `--capacity <kg>` : Change fleet van capacity (default: `45`)
- `--parcels <path>` : Custom parcel CSV dataset (default: `data/parcels.csv`)
- `--roads <path>`   : Custom road network CSV dataset (default: `data/roads.csv`)
- `--no-2opt`        : Disable 2-Opt optimization to view raw Nearest-Neighbor tour

### 3. Run Automated Unit Tests
```bash
python tests.py
```
Verifies sorting concordance, 0/1 knapsack optimality over greedy, Dijkstra path reconstruction, tour closure, and 2-opt distance non-increasing invariants.

### 4. Run Benchmarks & Generate Plots
```bash
python benchmark.py
```
Outputs runtime table to `output/benchmark_results.txt` and dual-subplot comparison plot to `output/runtime_chart.png`.

### 5. Regenerate Submission Documents
```bash
python generate_reports.py
```
Builds `Mini_Courier_Planner_Capstone_Report.docx` and `Mini_Courier_Planner_Capstone_Report.pdf`.

---

## 📊 Sample Execution Output (`output/sample_run.txt`)
- **Loaded Manifest:** 8 parcels loaded (45.0 / 45.0 kg = 100% capacity utilization)
- **Total Priority Score:** 60 points fulfilled
- **Route Optimization:**
  - Nearest-Neighbor Initial Tour: **43.70 km**
  - 2-Opt Refined Tour: **39.30 km** (**4.40 km / 10.1% mileage saved**)
- **Round-Trip Stop Order:**  
  `Central_Depot -> Badshahpur -> Golf_Course_Rd -> Udyog_Vihar -> Cyber_City -> Sector_56 -> Central_Depot`
- **Deferred to Trip 2:** 4 remaining parcels (`PKG-104`, `PKG-106`, `PKG-107`, `PKG-109`)
- **Visual Artifacts:**
  - `output/route_map.png` : Visual road graph with synthesized 2-Opt delivery tour
  - `output/runtime_chart.png` : Asymptotic runtime scaling curves

---

## 📂 Project Structure
```
courier_planner/
├── data/
│   ├── parcels.csv               # 12 inbound parcel orders with weights, priorities, deadlines
│   └── roads.csv                 # Undirected road network connecting 10 NCR logistics hubs
├── output/
│   ├── benchmark_results.txt     # Empirical timing table across N = 50 to 1600
│   ├── route_map.png             # Visual map of Gurugram hubs and optimal delivery route
│   ├── runtime_chart.png         # High-resolution dual-subplot complexity curves
│   └── sample_run.txt            # Complete execution trace with DP sub-matrix
├── benchmark.py                  # Phase 4 empirical scaling benchmark engine
├── generate_reports.py           # Script to generate Word & PDF submission reports
├── graph.py                      # Dijkstra shortest path, Nearest-Neighbor TSP, 2-Opt, and route plotter
├── knapsack.py                   # 0/1 Knapsack DP recurrence, table formatter, and Greedy heuristic
├── main.py                       # Master end-to-end command-line dispatch pipeline
├── models.py                     # Dataclass models for Parcel and RouteSummary
├── sorting.py                    # Multi-criteria Merge Sort, Quick Sort, and Insertion Sort
├── tests.py                      # Comprehensive automated test suite
├── utils.py                      # CSV loader and synthetic dataset generator
├── VIVA_PREP_GUIDE.md            # Comprehensive viva Q&A and code explanation guide
├── Mini_Courier_Planner_Capstone_Report.docx  # Formatted Word submission report
└── Mini_Courier_Planner_Capstone_Report.pdf   # Formatted PDF submission report
```
