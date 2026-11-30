<p align="center">
  <img src="assets/university_logo.png" alt="K.R. Mangalam University Logo" width="130"/>
</p>

<h1 align="center">Intelligent Mini-Courier Logistics & Dispatch Planner</h1>
<p align="center"><b>Capstone Project Report | Course: Design & Analysis of Algorithms (ETCCDA302)</b></p>

<p align="center">
  <b>Department of Computer Science & Engineering</b><br/>
  School of Engineering & Technology | <b>K.R. Mangalam University, Gurugram</b><br/>
  <b>Supervisor / Internal Mentor:</b> Ms. Ruchika Bhakhar (Assistant Professor)<br/>
  <b>Student:</b> Shreshth Kumar Chaudhary | <b>Roll No:</b> 2301010098 | <b>Semester:</b> III (B.Tech CSE Core)
</p>

---

## 📌 Project Overview
The **Intelligent Mini-Courier Logistics Planner** is an integrated Python optimization system developed to solve the multi-constraint last-mile logistics dispatch problem. Given inbound parcel orders with competing deadlines, priority urgencies, and variable package weights operating over an urban road topology, the system produces:
1. **Multi-Criteria Prioritization:** Stable $O(N \log N)$ ordering based on earliest deadline, highest priority score, and lighter weight.
2. **0/1 Knapsack Vehicle Payload Optimization:** Globally optimal dynamic programming selection of packages fitting a 45 kg fleet vehicle limit, complete with state sub-matrix evidence.
3. **Graph Routing & TSP Delivery Tour:** Exact shortest road paths via Dijkstra's Algorithm (min-heap), Nearest-Neighbor Traveling Salesperson (TSP) round-trip tour, and 2-Opt local search refinement (saving 4.40 km / 10.1% mileage).
4. **Empirical Benchmarking & Complexity Analysis:** Comprehensive runtime comparison across $N = 50$ to $N = 1600$ validating theoretical Big-O models.

---

## 🏗️ Algorithmic Mapping & Phase Alignment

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

## 📸 System Demonstration & Screenshots

### 1. Phase 1 & Phase 2a: Network Ingestion & Multi-Criteria Parcel Prioritization
Execution of `python main.py --capacity 45` showing the 10-node road network initialization and the multi-criteria parcel sorting table:
<p align="center">
  <img src="screenshots/Screenshot%20(660).png" alt="Phase 1 & 2a Prioritization" width="95%"/>
</p>

---

### 2. Phase 2b & Phase 3: 0/1 Knapsack DP Table, Vehicle Manifest, and TSP Route Synthesis
Dynamic programming state sub-matrix (capacities 0 to 45 kg), optimal package selection (100% capacity utilization, 60 priority points), and 2-Opt route distance reduction (43.70 km $\to$ 39.30 km):
<p align="center">
  <img src="screenshots/Screenshot%20(661).png" alt="Phase 2b DP State Table & Phase 3 Route" width="95%"/>
</p>

---

### 3. Phase 3: Gurugram Road Logistics Mesh & Optimal Delivery Tour
Publication-grade road topology and synthesized 2-Opt round-trip delivery tour starting and ending at `Central_Depot`:
<p align="center">
  <img src="output/route_map.png" alt="Gurugram Road Mesh & 2-Opt Delivery Route" width="80%"/>
</p>

---

### 4. Phase 4: Performance Benchmarking Engine ($N = 50 \to 1600$)
Terminal output of `python benchmark.py` testing Merge Sort, Quick Sort, Insertion Sort, Knapsack DP, Dijkstra, and NN-TSP across synthetic scaling sizes:
<p align="center">
  <img src="screenshots/Screenshot%20(663).png" alt="Phase 4 Benchmark Run" width="95%"/>
</p>

---

### 5. Phase 4: Asymptotic Runtime Complexity Curves
Dual-subplot empirical scaling chart comparing Divide-and-Conquer vs Quadratic sorting, and pipeline logistics module scaling:
<p align="center">
  <img src="output/runtime_chart.png" alt="Runtime Complexity Curves" width="90%"/>
</p>

---

### 6. Phase 5: Automated Unit Test Suite (`tests.py`)
Verification of sorting concordance, Knapsack DP optimality over greedy, Dijkstra path reconstruction, tour closure, and 2-Opt invariants:
<p align="center">
  <img src="screenshots/Screenshot%20(662).png" alt="Unit Tests Passing" width="95%"/>
</p>

---

### 7. Phase 5: Automated College Report Compilation
Automated synchronization and generation of official Word and PDF report documents:
<p align="center">
  <img src="screenshots/Screenshot%20(664).png" alt="Report Compilation" width="95%"/>
</p>

---

## 🚀 Execution Instructions

### 1. Environment Setup
```bash
pip install matplotlib reportlab python-docx
```

### 2. Run the Main Dispatch Pipeline
```bash
python main.py --capacity 45
```
Options:
- `--capacity <kg>` : Fleet van payload limit (default: `45`)
- `--parcels <path>` : Parcel CSV dataset (default: `data/parcels.csv`)
- `--roads <path>`   : Road network CSV dataset (default: `data/roads.csv`)
- `--no-2opt`        : Disable 2-Opt local search refinement

### 3. Run Automated Unit Tests
```bash
python tests.py
```

### 4. Run Empirical Benchmarks
```bash
python benchmark.py
```

### 5. Compile Official University Reports
```bash
python generate_reports.py
```
Builds `Mini_Courier_Planner_Capstone_Report.docx` and `Mini_Courier_Planner_Capstone_Report.pdf`.

---

## 📂 Project Directory Structure
```
courier_planner/
├── assets/
│   └── university_logo.png       # Official K.R. Mangalam University emblem
├── data/
│   ├── parcels.csv               # 12 inbound parcel orders with weights, priorities, deadlines
│   └── roads.csv                 # Undirected road network connecting 10 NCR logistics hubs
├── output/
│   ├── benchmark_results.txt     # Empirical timing table across N = 50 to 1600
│   ├── route_map.png             # Visual map of Gurugram hubs and optimal delivery route
│   ├── runtime_chart.png         # High-resolution dual-subplot complexity curves
│   └── sample_run.txt            # Complete execution trace with DP sub-matrix
├── screenshots/                  # High-resolution terminal execution captures
│   ├── Screenshot (660).png      # Phase 1 & 2a Prioritization
│   ├── Screenshot (661).png      # Phase 2b DP State Table & Manifest
│   ├── Screenshot (662).png      # Phase 5 Unit Tests (5/5 Passed)
│   ├── Screenshot (663).png      # Phase 4 Empirical Benchmark Run
│   └── Screenshot (664).png      # Phase 5 Automated Report Generation
├── benchmark.py                  # Phase 4 empirical scaling benchmark engine
├── generate_reports.py           # College template report compiler (Word & PDF)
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
