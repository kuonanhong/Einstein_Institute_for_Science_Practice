"""Inspect one ODC-PDDL EHT table and compare with a circular thin-ring model.
EHT Collaboration (2024), doi:10.1051/0004-6361/202347932. Standard library only.
"""
from collections import defaultdict
import csv
from math import hypot, pi
from pathlib import Path
from statistics import median

filename = "L2V1_M87_2018_111_b1_hops_netcal_10s_StokesI.csv"
bins = defaultdict(list)
with Path(__file__).with_name(filename).open() as file:
    metadata = next(file)
    assert "MJD):58228" in metadata and "213.071GHz" in metadata
    reader = csv.DictReader(file)
    for row in reader:
        radius = hypot(float(row["U(lambda)"]), float(row["V(lambda)"])) / 1e9
        bins[int(radius / 0.25)].append(float(row["Iamp(Jy)"]))
# Diagnostic defined before comparing the binned minimum with a thin-ring zero.
search = [i for i in bins if 3 <= i*0.25 < 4.25 and len(bins[i]) >= 30]
best = min(search, key=lambda i: median(bins[i]))
for i in sorted(search):
    print(f"[{i/4:.2f}, {(i+1)/4:.2f}) Glambda: n={len(bins[i])}, median={median(bins[i]):.6f} Jy")
diameter_rad = 43.3e-6 * pi / (180 * 3600)
zero_glambda = 2.4048255577 / (pi * diameter_rad) / 1e9
print(f"Rows={sum(map(len,bins.values()))}; thin-ring first zero from 43.3 microarcsec = {zero_glambda:.6f} Glambda")
assert best/4 <= zero_glambda < (best+1)/4
