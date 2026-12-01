"""Check selected entries of NASA NTRS 20250010685, Ryan et al., Extended Data Table 1.
Columns: sample, heating location, Hz, diffusivity (10^-7 m²/s), published depth (µm).
Only the stated precision in the table is available.
"""
from math import pi, sqrt

ROWS = [
    ("OREX-800118-0", 1, 2, 1.8, 340),
    ("OREX-800118-0", 1, 4, 1.9, 250),
    ("OREX-800118-0", 2, 0.5, 1.8, 680),
    ("OREX-800118-0", 4, 20, 2.9, 140),
    ("OREX-800118-0", 12, 40, 3.1, 100),
    ("OREX-803009-102", 1, 20, 3.6, 151),
    ("OREX-803009-102", 3, 40, 3.9, 111),
    ("OREX-803009-102", 4, 20, 3.8, 156),
]


def main():
    residuals = []
    for name, location, f, d, reported in ROWS:
        depth_um = 2 * sqrt(d * 1e-7 / (pi * f)) * 1e6
        residuals.append(abs(depth_um - reported))
        print(f"{name}, position {location}, {f:g} Hz: {depth_um:.2f} vs {reported} µm")
    largest = max(residuals)
    assert largest < 6  # depth and diffusivity in the reference are rounded
    print(f"Maximum absolute difference: {largest:.2f} µm")
    print(f"40% conductivity reduction at fixed density and cp: inertia falls {100*(1-sqrt(0.60)):.2f}%")


if __name__ == "__main__":
    main()
