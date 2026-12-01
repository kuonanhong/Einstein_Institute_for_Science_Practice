"""Read author-supplied Grand Combin profiles and compare equal-age intervals."""
import csv
from collections import Counter
from math import isclose
from pathlib import Path

folder = Path(__file__).resolve().parent
ions = ("SO42-", "NO3-", "NH4+")


def interval_inventory(core):
    path = folder / ("huber2023-" + core.lower() + ".txt")
    with path.open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader((s for s in stream if s.strip() and not s.startswith("#")), delimiter="\t"))
    ages = [float(r["year_" + core]) for r in rows]
    counts = Counter(int(age) for age in ages)
    assert ages == sorted(ages, reverse=True)
    # These two calendar boundaries each have exactly one measured sample.
    assert ages.count(2011.0) == ages.count(2018.0) == 1
    older, younger = rows[ages.index(2011.0)], rows[ages.index(2018.0)]
    result = {}
    for ion in ions:
        column = core + "_" + ion + "_cum_dep"
        result[ion] = float(older[column]) - float(younger[column])
    print(core, len(rows), "rows; samples in 2014 and 2015:", counts[2014], counts[2015])
    return result, [counts[2014], counts[2015]]


early, early_n = interval_inventory("GC18")
late, late_n = interval_inventory("GC20")
assert (early_n, late_n) == ([20, 18], [27, 15])  # Extended Data Fig. 3
for ion, expected in zip(ions, (0.39945155, 0.56636439, 0.83018868)):
    fraction = late[ion] / early[ion]
    print(f"{ion}: {early[ion]:.4f} vs {late[ion]:.4f} mg/cm2; retained ratio {fraction:.5f}")
    assert isclose(fraction, expected, abs_tol=1e-7)
