"""
models.py
Core data abstractions for the Intelligent Courier Planning System.
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
Course: Design & Analysis of Algorithms (ETCCDA302)
"""
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class Parcel:
    id: str
    dest: str
    weight: int       # in kilograms
    priority: int     # 1 (low) to 10 (urgent)
    deadline: int     # delivery deadline in hours

    @property
    def density(self) -> float:
        """Priority value per kg (used in greedy contrast analysis)."""
        return self.priority / self.weight if self.weight > 0 else 0.0

@dataclass
class RouteSummary:
    start_depot: str
    stop_sequence: List[str]
    full_path: List[str]
    total_km: float
    segment_details: List[Dict[str, float]]
