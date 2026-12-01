"""Recalculate two event slopes using published, rounded Figure 3 values."""
import csv
from pathlib import Path


def main():
    with Path(__file__).with_name("figure3_observations.csv").open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    expected_dates = ["2023-09-17", "2023-09-18", "2023-09-21", "2023-10-12"]
    if [row["date"] for row in rows] != expected_dates:
        raise ValueError("Incomplete or reordered Figure 3 records")

    # Only these passes were used by the authors for the event magnitude.
    published = {"2023-09-17": (1.83, 0.59), "2023-10-12": (1.37, 0.13)}
    for row in rows:
        date = row["date"]
        if date not in published:
            print(f"{date}: omitted by authors; Bayesian R² = {row['bayes_r2']}")
            continue
        motion = float(row["normalized_vertical_motion"])
        slope = float(row["slope_m_per_km"]) / motion
        spread = float(row["slope_uncertainty_m_per_km"]) / abs(motion)
        print(f"{date}: {slope:.4f} ± {spread:.4f} m/km; motion held fixed")
        if (round(slope, 2), round(spread, 2)) != published[date]:
            raise ValueError(f"{date}: cross-channel slope differs from publication")

    # Use the article's reported alternative September slope and mean width.
    # Figure 3 alone does not determine the transfer factor between events.
    width_km = 2.88
    indirect_september_slope = 2.74
    height = width_km * indirect_september_slope
    print(f"September, indirect estimate: {height:.4f} m across the fjord")
    if round(height, 1) != 7.9:
        raise ValueError("Width × reported slope differs from published height")


if __name__ == "__main__":
    main()
