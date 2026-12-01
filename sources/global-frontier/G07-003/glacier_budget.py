"""Check Table 1 and the 12-year comparison in the 2025 GlaMBIE paper."""
import csv
from math import fsum, sqrt
from pathlib import Path
from statistics import mean


def main():
    with Path(__file__).with_name("0_global.csv").open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    years = range(2000, 2024)
    if [float(row["start_dates"]) for row in rows] != list(years):
        raise ValueError("Expected each calendar year 2000 through 2023 in order")
    if any(row["region"] != "global" or float(row["end_dates"]) != year + 1
           for row, year in zip(rows, years)):
        raise ValueError("Expected global, non-overlapping one-year intervals")

    balances = [float(row["combined_gt"]) for row in rows]
    early, late = mean(balances[:12]), mean(balances[12:])
    increase = 100 * (late / early - 1)
    total = fsum(balances)
    sea_level = -total / 362.5  # Gt needed to cover global ocean with 1 mm water
    errors = [float(row["combined_gt_errors"]) for row in rows]
    total_spread = sqrt(fsum(value ** 2 for value in errors))
    print(f"Quadrature spread (Gt): {total_spread:.4f}; on mean: {total_spread / len(rows):.4f}")
    print(f"Global balance (Gt): {total:.4f}; annual mean (Gt/yr): {mean(balances):.4f}")
    print(f"2000–2011: {early:.4f}; 2012–2023: {late:.4f} Gt/yr; increase: {increase:.4f}%")
    print(f"Sea-level equivalent (mm): {sea_level:.4f}")
    reported = (round(total), round(mean(balances)), round(increase), round(sea_level, 2),
                round(total_spread), round(total_spread / len(rows)))
    if reported != (-6542, -273, 36, 18.05, 387, 16):
        raise ValueError(f"Published rounded estimates did not match: {reported}")


if __name__ == "__main__":
    main()
