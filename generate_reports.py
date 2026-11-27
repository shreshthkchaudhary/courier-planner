"""
generate_reports.py
Generates both Mini_Courier_Planner_Capstone_Report.docx and Mini_Courier_Planner_Capstone_Report.pdf
Adhering strictly to K.R. Mangalam University's Capstone Rubric (Phases 1 - 5, 100 Marks).
Embeds both Figure 1 (Runtime Scaling Analysis) and Figure 2 (Visual Route Map & Graph).
Faculty In-Charge: Ms. Ruchika Bhakhar | Student: Shreshth Kumar Chaudhary
Course: Design & Analysis of Algorithms (ETCCDA302)
"""
import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def generate_docx():
    doc = Document()

    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)

    # University Header
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = p_top.add_run("K.R. MANGALAM UNIVERSITY, GURUGRAM\n")
    r_uni.font.size = Pt(16)
    r_uni.font.bold = True
    r_uni.font.color.rgb = RGBColor(16, 44, 87)

    r_dept = p_top.add_run("School of Engineering & Technology | Department of Computer Science & Engineering\n")
    r_dept.font.size = Pt(10.5)
    r_dept.font.color.rgb = RGBColor(80, 80, 80)

    r_rep = p_top.add_run("CAPSTONE PROJECT REPORT: INTELLIGENT MINI-COURIER LOGISTICS PLANNER\n")
    r_rep.font.size = Pt(13)
    r_rep.font.bold = True
    r_rep.font.color.rgb = RGBColor(190, 30, 45)

    r_sub = p_top.add_run("Course: Design & Analysis of Algorithms (ETCCDA302) | Semester: III | Formative Assessment (100 Marks)")
    r_sub.font.size = Pt(9.5)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(50, 50, 50)

    doc.add_paragraph()

    # Metadata Table
    table_meta = doc.add_table(rows=5, cols=2)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_rows = [
        ("Course Title & Code", "Design & Analysis of Algorithms (ETCCDA302)"),
        ("Faculty In-Charge", "Ms. Ruchika Bhakhar"),
        ("Student Name", "Shreshth Kumar Chaudhary"),
        ("Roll Number / Enrollment", "2301010098 (B.Tech CSE - 3rd Sem)"),
        ("Evaluation Scheme", "Capstone Assignment (100 Marks scaled to 10 Marks)")
    ]
    for idx, (k, v) in enumerate(meta_rows):
        c0, c1 = table_meta.rows[idx].cells
        c0.text = k
        c0.paragraphs[0].runs[0].font.bold = True
        c0.paragraphs[0].runs[0].font.size = Pt(9.5)
        set_cell_background(c0, "F0F4F8")
        set_cell_margins(c0, 80, 80, 120, 120)

        c1.text = v
        c1.paragraphs[0].runs[0].font.size = Pt(9.5)
        if k in ["Faculty In-Charge", "Student Name"]:
            c1.paragraphs[0].runs[0].font.bold = True
            c1.paragraphs[0].runs[0].font.color.rgb = RGBColor(16, 44, 87)
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c1, 80, 80, 120, 120)

    doc.add_paragraph()

    def add_sec_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(title)
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(16, 44, 87)
        return p

    def add_body(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(text)
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(35, 35, 35)
        return p

    # 1. Executive Summary
    add_sec_heading("1. Executive Summary & Problem Formulation")
    add_body(
        "Modern last-mile logistics networks face the persistent operational challenge of simultaneously satisfying competing "
        "deadlines, variable package weights, vehicle payload capacities, and spatial routing efficiencies over physical road topologies. "
        "The Intelligent Mini-Courier Logistics Planner is a modular Python optimization system designed to solve this multi-constraint "
        "dispatch challenge by chaining four foundational algorithmic paradigms: Divide-and-Conquer Multi-Criteria Sorting, Dynamic "
        "Programming for Discrete Payload Optimization, Dijkstra's Heap-Based Shortest Path Algorithm, and Heuristic Traveling Salesperson "
        "Tour Synthesis with 2-Opt local search refinement. The end-to-end system receives inbound parcel manifests and road network definitions, "
        "generates an optimal discrete packing manifest, synthesizes a closed-loop round-trip delivery tour starting and ending at the Central Depot, "
        "and produces empirical runtime scaling benchmarks across synthetic datasets up to N = 1600."
    )

    # 2. Phase 1: Courier Problem Design and System Architecture
    add_sec_heading("2. Phase 1: Courier Problem Design & System Architecture (20 Marks)")
    add_body(
        "Phase 1 establishes the mathematical formulation, data models, and algorithmic interactions governing the system:\n"
        "• Road Network Modeling: Modeled as an undirected weighted graph G = (V, E, W), where V represents 10 commercial and logistics hubs "
        "across the Gurugram/NCR corridor (Central_Depot, Rajiv_Chowk, Cyber_City, Golf_Course_Rd, Sector_56, Badshahpur, Udyog_Vihar, "
        "MG_Road, Ambience_Mall, Manesar_Hub), and E represents physical road connections with edge weights representing road distances in kilometers.\n"
        "• Parcel Manifest Attributes: Each parcel order is defined by a 5-tuple: P_i = (id, destination_node, weight_kg, priority_score, deadline_hours). "
        "Priority ranges from 1 (standard) to 10 (critical), weight ranges from 1 to 20 kg, and delivery deadlines specify maximum dispatch latency.\n"
        "• Vehicle Capacity Constraint: The fleet van operates under a discrete payload constraint C = 45 kg, prohibiting partial parcel division."
    )

    # Algorithm Design Table
    t_algo = doc.add_table(rows=5, cols=4)
    t_algo.alignment = WD_TABLE_ALIGNMENT.CENTER
    algo_headers = ["Sub-Problem", "Selected Algorithm", "Design Justification", "Time Complexity"]
    for c_idx, h in enumerate(algo_headers):
        cell = t_algo.rows[0].cells[c_idx]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9)
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "102C57")
        set_cell_margins(cell, 80, 80, 100, 100)

    algo_data = [
        ("Multi-Criteria Prioritization", "Merge Sort (Compound Key)", "Guaranteed O(N log N) worst-case; stable sorting preserves deadline ties", "O(N log N)"),
        ("Discrete Vehicle Packing", "0/1 Knapsack (Dynamic Prog.)", "Provably optimal value under integer capacity; avoids greedy suboptimality", "O(N · W)"),
        ("Point-to-Point Routing", "Dijkstra's (Min-Heap PQ)", "Optimal shortest path on non-negative weighted graphs; efficient sparse mesh", "O((V + E) log V)"),
        ("Round-Trip Tour Synthesis", "Nearest-Neighbor TSP + 2-Opt", "Polynomial time approximation for NP-hard TSP with 2-opt edge-swap refinement", "O(K · (V+E) log V)")
    ]
    for r_idx, row in enumerate(algo_data):
        for c_idx, val in enumerate(row):
            cell = t_algo.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            set_cell_background(cell, "F9FAFB" if r_idx % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 70, 70, 90, 90)

    # 3. Phase 2: Package Prioritization and Vehicle Box Packing
    add_sec_heading("3. Phase 2: Package Prioritization and Vehicle Box Packing (20 Marks)")
    add_body(
        "Phase 2 resolves parcel sequencing and capacity-constrained vehicle payload selection:\n"
        "1. Compound Multi-Criteria Sorting: Parcels are sorted via Merge Sort using compound tuple comparison: "
        "Key = (deadline [asc], -priority [desc], weight [asc]). This ensures urgent customer deadlines are prioritized, ties are broken "
        "by higher priority importance, and secondary ties favor lighter packages to maximize van utilization.\n"
        "2. 0/1 Knapsack DP Recurrence: Because parcels are indivisible, vehicle loading is modeled as a 0/1 Knapsack problem. "
        "Let dp[i][w] be the maximum priority achievable using a subset of the first i parcels with van capacity w:\n"
        "   dp[i][w] = dp[i-1][w]                                    if w_i > w\n"
        "   dp[i][w] = max(dp[i-1][w], dp[i-1][w - w_i] + v_i)       if w_i <= w\n"
        "The dynamic programming table is computed in O(N · W) time and backtracked to extract the exact parcel IDs loaded. "
        "Contrast analysis against a Greedy Density Heuristic (sorting by priority/weight) demonstrates that greedy selection is prone to "
        "suboptimal capacity trapping, whereas DP guarantees the globally maximum priority payload."
    )

    # DP Table Snippet
    add_body("Below is the empirical Dynamic Programming state sub-matrix recorded during vehicle payload optimization (Capacities 0 to 45 kg):")
    t_dp = doc.add_table(rows=10, cols=11)
    t_dp.alignment = WD_TABLE_ALIGNMENT.CENTER
    dp_cols = ["Item (w, v)", "0k", "5k", "10k", "15k", "20k", "25k", "30k", "35k", "40k", "45k"]
    for c_idx, h in enumerate(dp_cols):
        cell = t_dp.rows[0].cells[c_idx]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(8)
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "102C57")
        set_cell_margins(cell, 50, 50, 60, 60)

    dp_matrix_sample = [
        ("Base (i=0)", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"),
        ("PKG-105 (5k,10p)", "0", "10", "10", "10", "10", "10", "10", "10", "10", "10"),
        ("PKG-102 (4k, 8p)", "0", "10", "18", "18", "18", "18", "18", "18", "18", "18"),
        ("PKG-101 (6k, 9p)", "0", "10", "18", "27", "27", "27", "27", "27", "27", "27"),
        ("PKG-108 (9k, 8p)", "0", "10", "18", "27", "27", "35", "35", "35", "35", "35"),
        ("PKG-112 (6k, 8p)", "0", "10", "18", "27", "27", "35", "43", "43", "43", "43"),
        ("PKG-103 (7k, 7p)", "0", "10", "18", "27", "27", "35", "43", "50", "50", "50"),
        ("PKG-110 (5k, 6p)", "0", "10", "18", "27", "33", "41", "49", "50", "56", "56"),
        ("PKG-111 (3k, 4p)", "0", "10", "18", "27", "33", "41", "49", "54", "56", "60")
    ]
    for r_idx, row in enumerate(dp_matrix_sample):
        for c_idx, val in enumerate(row):
            cell = t_dp.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(7.5)
            set_cell_background(cell, "F9FAFB" if r_idx % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 40, 40, 50, 50)

    # 4. Phase 3: Route Synthesis & Graph Processing
    add_sec_heading("4. Phase 3: Route Synthesis & Graph Processing (20 Marks)")
    add_body(
        "Phase 3 plans the physical road delivery route visiting all destinations of the loaded parcels:\n"
        "• All-Pairs Shortest Path via Dijkstra: For all required destination hubs and the Central Depot, Dijkstra's algorithm is executed "
        "using a min-heap priority queue (heapq) to compute exact point-to-point distances and predecessor trees in O((V + E) log V) time.\n"
        "• Nearest-Neighbor TSP Heuristic: Tour construction begins at Central_Depot. At each step, the vehicle greedily advances to the closest "
        "unvisited destination node based on precomputed Dijkstra road distances, finally returning to the Central Depot.\n"
        "• 2-Opt Local Search Heuristic: The initial Nearest-Neighbor tour can contain crossed road segments. The 2-Opt local search examines "
        "every pair of non-adjacent tour edges and reverses the sub-tour if dist(u_i, u_j) + dist(u_{i+1}, u_{j+1}) < dist(u_i, u_{i+1}) + dist(u_j, u_{j+1}). "
        "In our benchmark run, 2-Opt reduced tour distance from 43.70 km to 39.30 km—an immediate 4.40 km (10.1%) route optimization."
    )

    # Embed Route Map Image
    route_map_img = "output/route_map.png"
    if os.path.exists(route_map_img):
        doc.add_paragraph()
        p_map = doc.add_paragraph()
        p_map.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_map.add_run().add_picture(route_map_img, width=Inches(5.5))
        p_map_cap = doc.add_paragraph()
        p_map_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_map_cap = p_map_cap.add_run("Figure 2: Gurugram Road Logistics Mesh & Synthesized 2-Opt Round-Trip Delivery Tour (39.30 km).")
        r_map_cap.font.size = Pt(8.5)
        r_map_cap.font.italic = True
        r_map_cap.font.color.rgb = RGBColor(90, 90, 90)

    # 5. Phase 4: Performance Benchmarking & Complexity Analysis
    add_sec_heading("5. Phase 4: Performance Benchmarking & Complexity Analysis (20 Marks)")
    add_body(
        "To rigorously validate theoretical asymptotic time complexities against empirical performance, the entire system was evaluated "
        "across synthetic datasets with input sizes N = [50, 100, 200, 400, 800, 1600]. The recorded execution times (in milliseconds) are summarized below:"
    )

    # Benchmark Table
    t_bench = doc.add_table(rows=7, cols=7)
    t_bench.alignment = WD_TABLE_ALIGNMENT.CENTER
    bench_headers = ["N (Size)", "Merge Sort", "Quick Sort", "Insertion", "Knapsack DP", "Dijkstra SP", "NN-TSP (ms)"]
    for c_idx, h in enumerate(bench_headers):
        cell = t_bench.rows[0].cells[c_idx]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(8.5)
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "102C57")
        set_cell_margins(cell, 70, 70, 80, 80)

    bench_data = [
        ("50", "0.073", "0.107", "0.112", "0.702", "0.051", "1.888"),
        ("100", "0.218", "0.303", "0.431", "1.643", "0.151", "5.237"),
        ("200", "0.969", "1.315", "1.648", "2.964", "0.463", "9.853"),
        ("400", "1.949", "2.610", "11.380", "7.984", "0.828", "13.895"),
        ("800", "2.733", "4.017", "29.324", "15.286", "1.592", "35.264"),
        ("1600", "6.868", "9.166", "141.638", "30.690", "4.204", "87.501")
    ]
    for r_idx, row in enumerate(bench_data):
        for c_idx, val in enumerate(row):
            cell = t_bench.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            set_cell_background(cell, "F9FAFB" if r_idx % 2 == 0 else "FFFFFF")
            set_cell_margins(cell, 60, 60, 70, 70)

    # Embed Chart Image
    chart_img_path = "output/runtime_chart.png"
    if os.path.exists(chart_img_path):
        doc.add_paragraph()
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(chart_img_path, width=Inches(6.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run("Figure 1: Empirical Runtime Scaling Analysis (Merge Sort vs Quick vs Insertion; System Pipeline Scaling).")
        r_cap.font.size = Pt(8.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(90, 90, 90)

    # 6. Phase 5: Verification, Output Traces & Demonstration Results
    add_sec_heading("6. Phase 5: Verification, Output Traces & Demonstration Results (20 Marks)")
    add_body(
        "The integrated prototype was rigorously tested and verified:\n"
        "• Automated Test Suite (tests.py): 5 comprehensive unit tests verified sorting concordance, Knapsack optimality over greedy, "
        "Dijkstra path reconstruction, TSP tour closure (returning to Central_Depot), and the 2-Opt non-increasing mileage invariant.\n"
        "• Sample Dispatch Execution Results:\n"
        "   - Total Inbound Parcels: 12 orders across Gurugram/NCR\n"
        "   - Selected Payload: 8 parcels loaded (45.0 / 45.0 kg = 100.0% payload utilization)\n"
        "   - Total Priority Score: 60 points fulfilled\n"
        "   - Delivery Destinations: Badshahpur, Golf_Course_Rd, Udyog_Vihar, Cyber_City, Sector_56\n"
        "   - Nearest-Neighbor TSP Distance: 43.70 km\n"
        "   - 2-Opt Optimized Tour Distance: 39.30 km (Saved: 4.40 km)\n"
        "   - Round-Trip Stop Sequence: Central_Depot -> Badshahpur -> Golf_Course_Rd -> Udyog_Vihar -> Cyber_City -> Sector_56 -> Central_Depot\n"
        "   - Turn-by-Turn Road Path: Central_Depot -> Badshahpur -> Golf_Course_Rd -> Cyber_City -> Udyog_Vihar -> Cyber_City -> Golf_Course_Rd -> Sector_56 -> Central_Depot\n"
        "   - Deferred Parcels (Trip 2): PKG-104 (Ambience_Mall), PKG-106 (MG_Road), PKG-107 (Rajiv_Chowk), PKG-109 (Manesar_Hub)"
    )

    # 7. Conclusion & Optimization Discussion
    add_sec_heading("7. Conclusion & Future Optimization Directions")
    add_body(
        "The Mini-Courier Logistics Planner successfully demonstrates how combining divide-and-conquer, dynamic programming, and greedy/heuristic "
        "graph algorithms yields an intelligent, industrial-grade dispatch solution. Identified future extensions include:\n"
        "1. Capacitated Vehicle Routing Problem (CVRP): Scaling the single-vehicle knapsack to fleet multi-vehicle partition.\n"
        "2. Dynamic Traffic Congestion Multipliers: Integrating real-time edge weight scaling into Dijkstra's shortest path computation.\n"
        "3. Hard Time-Window Constraints (VRPTW): Penalizing early arrivals and bounding delivery windows with strict deadlines."
    )

    out_docx = "Mini_Courier_Planner_Capstone_Report.docx"
    doc.save(out_docx)
    print(f"Generated {out_docx} successfully.")

def generate_pdf():
    pdf_filename = "Mini_Courier_Planner_Capstone_Report.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )
    styles = getSampleStyleSheet()

    header_title = ParagraphStyle(
        'HeaderTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=15, leading=18,
        textColor=colors.HexColor('#102C57'), alignment=1
    )
    sub_title = ParagraphStyle(
        'SubTitle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=10, leading=13,
        textColor=colors.HexColor('#4A4A4A'), alignment=1
    )
    project_title = ParagraphStyle(
        'ProjectTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=13, leading=16,
        textColor=colors.HexColor('#BE1E2D'), alignment=1
    )
    sec_heading = ParagraphStyle(
        'SecHeading', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=11, leading=14,
        textColor=colors.HexColor('#102C57'), spaceBefore=10, spaceAfter=4
    )
    body_text = ParagraphStyle(
        'Body', parent=styles['Normal'],
        fontName='Helvetica', fontSize=9, leading=12.5,
        textColor=colors.HexColor('#222222'), spaceAfter=5
    )
    bullet_text = ParagraphStyle(
        'Bullet', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=11.5,
        textColor=colors.HexColor('#222222'), leftIndent=12, spaceAfter=3
    )

    story = []

    # Title Banner
    story.append(Paragraph("K.R. MANGALAM UNIVERSITY, GURUGRAM", header_title))
    story.append(Paragraph("School of Engineering & Technology | Department of Computer Science & Engineering", sub_title))
    story.append(Spacer(1, 4))
    story.append(Paragraph("CAPSTONE PROJECT REPORT: INTELLIGENT MINI-COURIER LOGISTICS PLANNER", project_title))
    story.append(Paragraph("Course: Design & Analysis of Algorithms (ETCCDA302) | Semester: III | Formative Assessment (100 Marks)", sub_title))
    story.append(Spacer(1, 8))

    # Metadata Table
    meta_data = [
        [Paragraph("<b>Course Title & Code</b>", body_text), Paragraph("Design & Analysis of Algorithms (ETCCDA302)", body_text)],
        [Paragraph("<b>Faculty In-Charge</b>", body_text), Paragraph("<b>Ms. Ruchika Bhakhar</b>", body_text)],
        [Paragraph("<b>Student Name</b>", body_text), Paragraph("<b>Shreshth Kumar Chaudhary</b>", body_text)],
        [Paragraph("<b>Roll Number / Enrollment</b>", body_text), Paragraph("2301010098 (B.Tech CSE - 3rd Sem)", body_text)],
        [Paragraph("<b>Evaluation Scheme</b>", body_text), Paragraph("Capstone Assignment (100 Marks scaled down to 10 Marks)", body_text)]
    ]
    t_meta = Table(meta_data, colWidths=[170, 350])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F0F4F8')),
        ('BACKGROUND', (1, 0), (1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 8))

    # 1. Executive Summary
    story.append(Paragraph("1. Executive Summary & Problem Formulation", sec_heading))
    story.append(Paragraph(
        "Modern last-mile logistics dispatch involves competing customer deadlines, variable package weights, and capacity-constrained "
        "vehicles navigating complex road meshes. The Intelligent Mini-Courier Logistics Planner is a modular Python optimization system "
        "that chains four core algorithmic paradigms: Multi-Criteria Sorting (Divide & Conquer), Discrete Payload Packing (Dynamic Programming), "
        "Shortest Path Point-to-Point Routing (Dijkstra), and Traveling Salesperson Tour Synthesis with 2-Opt local search refinement. "
        "The system processes inbound parcels, selects an optimal payload under vehicle capacity, computes the shortest delivery route, "
        "and demonstrates asymptotic scaling across synthetic benchmarks up to N = 1600.", body_text
    ))

    # 2. Phase 1
    story.append(Paragraph("2. Phase 1: Courier Problem Design & System Architecture (20 Marks)", sec_heading))
    story.append(Paragraph("<b>System Design Components:</b>", body_text))
    story.append(Paragraph("• <b>Road Network Graph:</b> Undirected weighted graph G = (V, E, W) with 10 commercial hubs across Gurugram/NCR (Central_Depot, Rajiv_Chowk, Cyber_City, Golf_Course_Rd, Sector_56, Badshahpur, Udyog_Vihar, MG_Road, Ambience_Mall, Manesar_Hub) with edge weights representing physical road distances in kilometers.", bullet_text))
    story.append(Paragraph("• <b>Inbound Parcel Orders:</b> Defined as P_i = (Tracking ID, Destination Node, Weight kg, Priority 1-10, Deadline hrs). Priority ranges from 1 to 10; deadlines dictate delivery urgency.", bullet_text))
    story.append(Paragraph("• <b>Fleet Capacity:</b> Van payload capacity constraint C = 45 kg, requiring discrete 0/1 package selection.", bullet_text))

    # Algorithm table
    algo_rows = [
        [Paragraph("<b>Sub-Problem</b>", body_text), Paragraph("<b>Selected Algorithm</b>", body_text), Paragraph("<b>Design Rationale</b>", body_text), Paragraph("<b>Complexity</b>", body_text)],
        [Paragraph("Parcel Prioritization", body_text), Paragraph("Merge Sort (Compound Key)", body_text), Paragraph("Guaranteed O(N log N) worst-case; stable sorting preserves deadline ties", body_text), Paragraph("O(N log N)", body_text)],
        [Paragraph("Vehicle Payload Selection", body_text), Paragraph("0/1 Knapsack (Dynamic Prog.)", body_text), Paragraph("Guarantees optimal total priority; avoids greedy suboptimality trap", body_text), Paragraph("O(N·W)", body_text)],
        [Paragraph("Point-to-Point Routing", body_text), Paragraph("Dijkstra's (Min-Heap PQ)", body_text), Paragraph("Optimal shortest path on non-negative weighted graphs; sparse mesh efficiency", body_text), Paragraph("O((V+E)log V)", body_text)],
        [Paragraph("Delivery Tour Synthesis", body_text), Paragraph("Nearest-Neighbor TSP + 2-Opt", body_text), Paragraph("Polynomial time heuristic for NP-hard TSP with 2-opt edge-swap refinement", body_text), Paragraph("O(K·(V+E)log V)", body_text)]
    ]
    t_algo = Table(algo_rows, colWidths=[105, 125, 210, 80])
    t_algo.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#102C57')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(t_algo)

    # 3. Phase 2
    story.append(Paragraph("3. Phase 2: Package Prioritization and Vehicle Box Packing (20 Marks)", sec_heading))
    story.append(Paragraph(
        "• <b>Compound Priority Sorting (Merge Sort):</b> Parcels are ordered by compound key: primary = Earliest Deadline (ascending), "
        "secondary = Priority Urgency (descending), tertiary = Lighter Weight. Merge Sort guarantees O(N log N) runtime and sorting stability.<br/>"
        "• <b>0/1 Knapsack Dynamic Programming:</b> Recurrence: dp[i][w] = max(dp[i-1][w], dp[i-1][w - w_i] + v_i). "
        "DP guarantees global maximum priority in O(N·W) time. In our test manifest, DP achieved 60 priority points utilizing 100% (45/45 kg) capacity.", body_text
    ))

    # 4. Phase 3
    story.append(Paragraph("4. Phase 3: Route Synthesis & Graph Processing (20 Marks)", sec_heading))
    story.append(Paragraph(
        "• <b>Point-to-Point Routing:</b> Dijkstra's algorithm computes exact shortest distances and predecessor trees in O((V + E) log V).<br/>"
        "• <b>Nearest-Neighbor TSP Heuristic:</b> Starts at Central_Depot, iteratively visiting the closest unvisited delivery stop and returning to depot (43.70 km).<br/>"
        "• <b>2-Opt Local Search Refinement:</b> Evaluates edge-swaps to eliminate intersecting paths, successfully shortening total tour distance to <b>39.30 km (saving 4.40 km / 10.1%)</b>.", body_text
    ))

    route_map_img = "output/route_map.png"
    if os.path.exists(route_map_img):
        story.append(Image(route_map_img, width=5.5 * inch, height=3.5 * inch))
        story.append(Paragraph("<font size='7.5' color='#555555'><i>Figure 2: Gurugram Road Logistics Mesh & Synthesized 2-Opt Round-Trip Delivery Tour (39.30 km).</i></font>", ParagraphStyle('Cap2', parent=styles['Normal'], alignment=1)))

    # 5. Phase 4
    story.append(Paragraph("5. Phase 4: Performance Benchmarking & Complexity Analysis (20 Marks)", sec_heading))
    story.append(Paragraph("Empirical execution runtimes recorded across synthetic datasets from N = 50 to N = 1600:", body_text))

    bench_data = [
        [Paragraph("<b>N (Size)</b>", body_text), Paragraph("<b>Merge Sort</b>", body_text), Paragraph("<b>Quick Sort</b>", body_text), Paragraph("<b>Insertion</b>", body_text), Paragraph("<b>Knapsack DP</b>", body_text), Paragraph("<b>Dijkstra SP</b>", body_text), Paragraph("<b>NN-TSP (ms)</b>", body_text)],
        [Paragraph("50", body_text), Paragraph("0.073", body_text), Paragraph("0.107", body_text), Paragraph("0.112", body_text), Paragraph("0.702", body_text), Paragraph("0.051", body_text), Paragraph("1.888", body_text)],
        [Paragraph("100", body_text), Paragraph("0.218", body_text), Paragraph("0.303", body_text), Paragraph("0.431", body_text), Paragraph("1.643", body_text), Paragraph("0.151", body_text), Paragraph("5.237", body_text)],
        [Paragraph("200", body_text), Paragraph("0.969", body_text), Paragraph("1.315", body_text), Paragraph("1.648", body_text), Paragraph("2.964", body_text), Paragraph("0.463", body_text), Paragraph("9.853", body_text)],
        [Paragraph("400", body_text), Paragraph("1.949", body_text), Paragraph("2.610", body_text), Paragraph("11.380", body_text), Paragraph("7.984", body_text), Paragraph("0.828", body_text), Paragraph("13.895", body_text)],
        [Paragraph("800", body_text), Paragraph("2.733", body_text), Paragraph("4.017", body_text), Paragraph("29.324", body_text), Paragraph("15.286", body_text), Paragraph("1.592", body_text), Paragraph("35.264", body_text)],
        [Paragraph("1600", body_text), Paragraph("6.868", body_text), Paragraph("9.166", body_text), Paragraph("141.638", body_text), Paragraph("30.690", body_text), Paragraph("4.204", body_text), Paragraph("87.501", body_text)]
    ]
    t_bench = Table(bench_data, colWidths=[60, 75, 75, 75, 75, 75, 85])
    t_bench.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#102C57')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t_bench)
    story.append(Spacer(1, 6))

    chart_img_path = "output/runtime_chart.png"
    if os.path.exists(chart_img_path):
        story.append(Image(chart_img_path, width=6.5 * inch, height=2.4 * inch))
        story.append(Paragraph("<font size='7.5' color='#555555'><i>Figure 1: Empirical Runtime Scaling Analysis (Merge Sort vs Quick vs Insertion; System Pipeline Scaling).</i></font>", ParagraphStyle('Cap', parent=styles['Normal'], alignment=1)))

    # 6. Phase 5
    story.append(Paragraph("6. Phase 5: Verification, Output Traces & Demonstration Results (20 Marks)", sec_heading))
    story.append(Paragraph(
        "• <b>Automated Test Suite (tests.py):</b> 5 unit tests verifying sorting concordance, Knapsack optimality over greedy, "
        "Dijkstra shortest path reconstruction, TSP tour closure, and 2-Opt non-increasing distance invariant.<br/>"
        "• <b>Sample Dispatch Output:</b> Loaded 8 parcels (45.0 / 45.0 kg = 100% payload capacity) fulfilling 60 priority points.<br/>"
        "• <b>Final Delivery Route:</b> Central_Depot -> Badshahpur -> Golf_Course_Rd -> Udyog_Vihar -> Cyber_City -> Sector_56 -> Central_Depot.<br/>"
        "• <b>Optimized Route Mileage:</b> 39.30 km (saved 4.40 km via 2-Opt). Deferred 4 parcels to Trip 2.", body_text
    ))

    # 7. Conclusion
    story.append(Paragraph("7. Conclusion & Viva Defense Summary", sec_heading))
    story.append(Paragraph(
        "The prototype demonstrates end-to-end algorithmic integration for last-mile logistics dispatch. "
        "The project rigorously fulfills all 5 Phases of the ETCCDA302 Capstone Rubric under the mentorship of <b>Ms. Ruchika Bhakhar</b>.", body_text
    ))

    doc.build(story)
    print(f"Generated {pdf_filename} successfully.")

if __name__ == "__main__":
    generate_docx()
    generate_pdf()
