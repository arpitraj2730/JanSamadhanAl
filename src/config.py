"""Shared configuration: paths, taxonomy, geography, constants."""
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROC_DIR = ROOT / "data" / "processed"
DB_PATH = ROOT / "data" / "grievance.db"

SEED = 42
DAYS = 90                      # length of the synthetic history
END_DATE = date(2026, 11, 30)  # last day of synthetic data

# Category -> owning department (taxonomy mapping, feature 2)
TAXONOMY = {
    "Water Supply": "Public Health Engineering (PHED)",
    "Electricity": "Energy Department (MP Discoms)",
    "Food & PDS": "Food, Civil Supplies & Consumer Protection",
    "Roads": "Public Works Department (PWD)",
    "Health": "Public Health & Family Welfare",
    "Sanitation": "Urban Development & Housing",
    "Land Revenue": "Revenue Department",
    "Pensions & Welfare": "Social Justice & Disabled Welfare",
}

# Aggregate geography only (district + block). Centroids are approximate,
# used only to place district bubbles on the map.
DISTRICTS = {
    "Bhopal":   {"lat": 23.26, "lon": 77.41, "blocks": ["Huzur", "Berasia", "Phanda"]},
    "Indore":   {"lat": 22.72, "lon": 75.86, "blocks": ["Mhow", "Depalpur", "Sanwer"]},
    "Gwalior":  {"lat": 26.22, "lon": 78.18, "blocks": ["Dabra", "Bhitarwar", "Morar"]},
    "Jabalpur": {"lat": 23.18, "lon": 79.95, "blocks": ["Sihora", "Patan", "Panagar"]},
    "Rewa":     {"lat": 24.53, "lon": 81.30, "blocks": ["Teonthar", "Hanumana", "Raipur"]},
    "Sagar":    {"lat": 23.84, "lon": 78.74, "blocks": ["Banda", "Rahatgarh", "Khurai"]},
    "Ujjain":   {"lat": 23.18, "lon": 75.78, "blocks": ["Mahidpur", "Nagda", "Badnagar"]},
    "Satna":    {"lat": 24.58, "lon": 80.83, "blocks": ["Raghurajnagar", "Amarpatan", "Nagod"]},
}