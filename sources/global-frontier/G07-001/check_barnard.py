"""Barnard b: profile of paired radial-velocity differences and a Kepler mass check.

Default: read our derived profile offline. Pass a VizieR TSV with -out.all to
recompute the entire profile from the 149 template-matching velocities.
"""
import argparse
import csv
import hashlib
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROFILE = BASE / "period_profile.csv"
G = 6.67430e-11
SOLAR_MASS = 1.98847e30
EARTH_MASS = 5.9722e24
AU = 149597870700
PAPER_PERIOD = 3.1533
PAPER_AMPLITUDE = 0.55


def read_observations(path):
    lines = path.read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("recno\tBJD\t"))
    headers = lines[start].split("\t")
    rows = []
    for line in lines[start + 3:]:
        if not line.strip() or line.startswith("#"):
            continue
        record = dict(zip(headers, line.split("\t")))
        rows.append((float(record["BJD"]), float(record["RV"]), float(record["e_RV"]),
                     record["Subset"].strip()))
    rows.sort()
    if len(rows) != 149 or sum(r[3] == "E18" for r in rows) != 9:
        raise ValueError("Expected the 149 velocities from catalogue J/A+A/690/A79/table5")
    # Hash scientific values after parsing so VizieR request dates and padding can change.
    canonical = "".join(f"{t:.6f},{v:.9f},{err:.6f},{group}\n" for t, v, err, group in rows)
    digest = hashlib.sha256(canonical.encode("ascii")).hexdigest()
    if digest != "ecec441210628df2ae3e9373b0ab9b13d043f527340389709bd5cc77e394aa78":
        raise ValueError("Catalogue values differ from the archived 2026-12-01 input")
    return rows


def make_pairs(rows):
    pairs = []
    index = 0
    while index + 1 < len(rows):
        first, second = rows[index:index + 2]
        if 0.1 < second[0] - first[0] < 2.1 and first[3] == second[3]:
            pairs.append((first, second))
            index += 2
        else:
            index += 1
    return pairs


def fit(period, pairs, epoch):
    # Two columns are differences of the orbital cosine and sine components.
    xx = xz = zz = xy = zy = yy = 0.0
    for first, second in pairs:
        t1, t2 = (math.tau * (r[0] - epoch) / period for r in (first, second))
        x = math.cos(t2) - math.cos(t1)
        z = math.sin(t2) - math.sin(t1)
        y = second[1] - first[1]
        weight = 1 / (first[2]**2 + second[2]**2 + 2 * 0.7**2)
        xx += weight*x*x
        xz += weight*x*z
        zz += weight*z*z
        xy += weight*x*y
        zy += weight*z*y
        yy += weight*y*y
    determinant = xx*zz - xz*xz
    cosine = (zz*xy - xz*zy) / determinant
    sine = (xx*zy - xz*xy) / determinant
    return yy - cosine*xy - sine*zy, math.hypot(cosine, sine)


def compute_profile(path):
    rows = read_observations(path)
    pairs = make_pairs(rows)
    print(f"{len(rows)} observations; baseline {rows[-1][0] - rows[0][0]:.6f} d; {len(pairs)} disjoint pairs")
    return [(tick / 100000, *fit(tick / 100000, pairs, rows[0][0]))
            for tick in range(310000, 320001, 2)]


def evaluate(profile):
    period, chi2, amplitude = min(profile, key=lambda row: row[1])
    stellar_mass = 0.162 * SOLAR_MASS
    period_s = PAPER_PERIOD * 86400
    minimum_mass = PAPER_AMPLITUDE * (period_s / (math.tau*G))**(1/3) * stellar_mass**(2/3)
    axis = (G * stellar_mass * (period_s / math.tau)**2)**(1/3)
    print(f"Window minimum: P={period:.5f} d; K={amplitude:.5f} m/s; weighted residual sum={chi2:.6f}")
    print(f"Observed minus published: P={period-PAPER_PERIOD:+.5f} d; K={amplitude-PAPER_AMPLITUDE:+.5f} m/s")
    print(f"From the published amplitude: minimum mass={minimum_mass/EARTH_MASS:.5f} Earth masses; a={axis/AU:.5f} AU")
    assert abs(period-PAPER_PERIOD) < 0.0006
    assert abs(minimum_mass/EARTH_MASS-0.37) < 0.01 and abs(axis/AU-0.02294) < 0.00033


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rv-table", type=Path, help="VizieR TSV exported with all columns")
    args = parser.parse_args()
    with PROFILE.open() as f:
        published = [tuple(map(float, r)) for r in list(csv.reader(f))[1:]]
    if args.rv_table:
        calculated = compute_profile(args.rv_table)
        for row in published:
            tick = round((row[0] - 3.10) / 0.00002)
            assert all(abs(a-b) < 1e-6 for a,b in zip(calculated[tick], row))
        evaluate(calculated)
    else:
        evaluate(published)


if __name__ == "__main__":
    main()
