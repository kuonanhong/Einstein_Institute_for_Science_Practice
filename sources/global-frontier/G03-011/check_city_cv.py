"""Audit inter- and within-city statistics in Figs. 1–2 of Ren et al., doi:10.1038/s42949-026-00438-6."""
import csv
import hashlib
import statistics
from pathlib import Path


def read_cities(name, sha256, city_key):
    source = Path(__file__).with_name(name)
    if hashlib.sha256(source.read_bytes()).hexdigest() != sha256:
        raise ValueError(f"{name} differs from the pinned author CSV")
    with source.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if len(rows) != 29 or len({row[city_key] for row in rows}) != 29:
        raise ValueError(f"{name}: expected 29 distinct cities")
    return rows


fig1 = read_cities("city_means.csv",
                   "898e3c96ae36e939f5e1574d61626e47ffe123768bbc1f9b78effedf4749ae02",
                   "City")
for name, reported in {"Coverage": 0.24, "Coefficient": 0.56, "Capacity": 0.72}.items():
    values = [float(row[name]) for row in fig1]
    mean = statistics.mean(values)
    sample = statistics.stdev(values) / mean
    population = statistics.pstdev(values) / mean
    print(f"Fig 1b {name}: mean={mean:.6f}, sample CV={sample:.6f}, "
          f"population CV={population:.6f}, reported={reported:.2f}, "
          f"sample matches at two decimals={round(sample, 2) == reported}")

fig2 = read_cities("city_cv_results_worldpop.csv",
                   "8e33b613ab062dd2576deb5105831f934f5286d636a3a06761821c0208b837fb",
                   "city")
reported_cv = {
    "gs_cover_r_spatial_cv": 0.53,
    "gs_capacit_spatial_cv": 0.60,
    "gs_cover_r_weighted_cv": 0.59,
    "gs_capacit_weighted_cv": 0.66,
}
for name, reported in reported_cv.items():
    mean = statistics.mean(float(row[name]) for row in fig2)
    print(f"Fig 2a {name}: mean of within-city CVs={mean:.6f}, reported={reported:.2f}")
    if round(mean, 2) != reported:
        raise ValueError(f"Fig 2a {name}: mismatch at two decimals")
