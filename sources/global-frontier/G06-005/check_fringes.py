"""Refit the three scans at G2 = 15.252 mW in Zenodo 17502163, v1.

The powerscan workbook identifies runs 54, 55, and 56 at this setting.
Run beside its .dat files with Python 3 and NumPy.
"""
from pathlib import Path

import numpy as np


def fit_visibility(position, counts, period=133.0):
    phase = 2 * np.pi * position / period
    design = np.column_stack((np.ones_like(phase), np.cos(phase), np.sin(phase)))
    coef, _, rank, _ = np.linalg.lstsq(design, counts, rcond=None)
    assert rank == 3
    mean, cosine, sine = coef
    amplitude = np.hypot(cosine, sine)
    visibility = amplitude / mean
    # Independent equal-variance count residuals, as in the authors' fit.
    residuals = counts - design @ coef
    variance = residuals @ residuals / (len(counts) - rank)
    covariance = variance * np.linalg.inv(design.T @ design)
    gradient = np.array([-visibility, cosine / amplitude, sine / amplitude]) / mean
    return visibility, np.sqrt(gradient @ covariance @ gradient)


folder = Path(__file__).resolve().parent
results = {}
for run in (54, 55, 56):
    filename = f'Sodium_int_powerscan_{run}_s1.dat'
    position, counts = np.loadtxt(folder / filename).T
    assert len(counts) == 41
    visibility, error = fit_visibility(position, counts)
    print(f'Scan {run}: V = {visibility:.6f} +/- {error:.6f}')
    results[run] = round(visibility, 2), round(error, 2)
assert results[55] == (0.10, 0.01) and results[56] == (0.08, 0.01)

name = 'Sodium_He_60sccm_Ar_161sccm_356C_425nm_L12p5cm_HP_massscan_16.dat'
mass_to_charge, counts = np.loadtxt(folder / name).T
mass = 2 * mass_to_charge  # doubly charged after detection, in Da
window = (mass > 0.85 * 170000) & (mass < 1.15 * 170000)
mean_mass = np.average(mass[window], weights=counts[window]) / 1000
print(f'Windowed mean of native mass bins: {mean_mass:.5f} kDa')
# This simple window and the paper's transmission-weighted effective centre can differ.
assert 165 < mean_mass < 180
