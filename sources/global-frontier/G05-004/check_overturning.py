"""Recalculate the two OSNAP East diagnostics of Koman et al., Fig. 4.
Default: Python standard library + east-monthly.csv. Optional --from-netcdf:
compare those four columns to the original OSNAP file using NetCDF ncdump.
Source: https://doi.org/10.35090/gatech/70342 (Fu et al., CC BY 4.0).
"""
import argparse
import csv
import re
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).parent


def read_netcdf(path):
    variables = ("TIME", "LEVEL", "T_EAST")
    raw = subprocess.check_output(["ncdump", "-p", "17,17", "-v", ",".join(variables), path], text=True)
    data = raw.split("data:\n", 1)[1]
    def values(name):
        field = re.search(rf"\b{name}\s*=\s*(.*?);", data, re.S)
        return [float(x) for x in field[1].split(",")]
    times, levels, flat = map(values, variables)
    n = len(times)
    fixed = min(range(len(levels)), key=lambda k: abs(levels[k]-27.56))
    assert abs(levels[fixed]-27.56) < 1e-8 and len(flat) == len(levels)*n
    records = []
    for i, day in enumerate(times):
        col = flat[i::n]
        peak = max(range(len(col)), key=col.__getitem__)
        records.append((day, levels[peak], col[peak], col[fixed]))
    return records


def slope(x, y):
    dx = [t-mean(x) for t in x]
    return sum(d*(v-mean(y)) for d, v in zip(dx, y)) / sum(d*d for d in dx)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-netcdf", type=Path, help="Original OSNAP streamfunction file")
    args = parser.parse_args()
    with (ROOT/"east-monthly.csv").open() as f:
        reader = csv.reader(f)
        next(reader)
        records = [tuple(map(float, row)) for row in reader]
    if args.from_netcdf:
        original = read_netcdf(args.from_netcdf)
        assert len(original) == len(records) and all(
            abs(x-y) < 1e-9 for row, ref in zip(records, original) for x, y in zip(row, ref))
    t, density, peak, fixed = zip(*records)
    years = [(v-t[0])/365.25 for v in t]
    groups = [(datetime(1950,1,1)+timedelta(days=v)).month for v in t]
    climatology = {m:mean(v for g,v in zip(groups, fixed) if g==m) for m in set(groups)}
    deseasonalized = [v-climatology[m] for m,v in zip(groups,fixed)]
    trends = slope(years, peak), slope(years, deseasonalized)
    assert len(t) == 71 and round(trends[0], 2) == -0.09
    assert round(min(density), 2) == 27.36 and round(max(density), 2) == 27.80
    assert round(trends[1], 5) == -0.30428
    print(f"OSNAP East: {len(t)} months; mean peak {mean(peak):.5f}, sample SD {stdev(peak):.5f} Sv")
    print(f"Peak density range {min(density):.3f} to {max(density):.3f} kg/m3")
    print(f"Variable maximum trend {trends[0]:.5f}, fixed 27.56 deseasonalized trend {trends[1]:.5f} Sv/yr")
    print("Published Fig. 4 trend centres: -0.09, -0.35 Sv/yr")


if __name__ == "__main__":
    main()
