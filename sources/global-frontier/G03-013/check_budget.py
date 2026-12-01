"""Check the GCP 2026 v0.1 global annual carbon budget. Python 3 + openpyxl."""
from hashlib import sha256
from math import fsum
from pathlib import Path
from statistics import mean

from openpyxl import load_workbook

path = Path(__file__).with_name("Global_Carbon_Budget_2026_v0.1.xlsx")
digest = "b46051d3f255eb39f74c60f3c1a20450d36795a34865bb2dfb90949c0bf3e4a2"
if sha256(path.read_bytes()).hexdigest() != digest:
    raise ValueError("Expected the original ICOS v0.1 workbook")

workbook = load_workbook(path, read_only=True, data_only=True)
try:
    sheet = workbook["Global Carbon Budget"]
    records = sheet.iter_rows(min_row=22, max_col=8, values_only=True)
    header = ("Year", "fossil emissions excluding carbonation", "land-use change emissions",
              "atmospheric growth", "ocean sink", "land sink", "cement carbonation sink",
              "budget imbalance")
    if next(records) != header:
        raise ValueError("Unexpected units/column layout. Inspect the workbook.")
    years, calculated, differences = [], [], []
    for year, fossil, land_use, atmosphere, ocean, land, cement, reported in records:
        if not isinstance(year, int) or year > 2025:  # Exclude the 2026 projection.
            continue
        balance = fsum([fossil, land_use, -atmosphere, -ocean, -land, -cement])
        years.append(year)
        calculated.append(balance)
        differences.append(abs(balance - reported))
        if year == 2025:
            net_fossil = fossil - cement
finally:
    workbook.close()

if years != list(range(1959, 2026)) or max(differences) >= 1e-10:
    raise ValueError("Unexpected years or disagreement with the published budget")
print(f"{years[0]}–{years[-1]} ({len(years)} years), units GtC/yr")
print(f"2025 fossil net of cement carbonation = {net_fossil:.9f}")
print(f"2025 imbalance = {calculated[-1]:.9f}; series mean = {mean(calculated):.9f}")
print(f"Max absolute difference from the reported column = {max(differences):.3g}")
