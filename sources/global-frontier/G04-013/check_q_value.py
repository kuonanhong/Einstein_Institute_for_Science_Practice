"""Recalculate published table combinations; Python standard library.

Schweiger et al., Nature Physics (2024), doi:10.1038/s41567-024-02461-9.
Inputs from the authors' Tables 1 and 2 (arXiv:2402.06464).
"""
from math import sqrt


def inverse_variance(values, uncertainties):
    weights = [1/s**2 for s in uncertainties]
    return sum(v*w for v, w in zip(values, weights))/sum(weights), 1/sqrt(sum(weights))


# The third atomic-structure calculation is a separate comparison in Table 1.
for charge, ci, mcdhf, target in [(38, 38.8, 36.5, 37.4), (39, 1148.2, 1146.7, 1147.3),
                                  (40, 1116.6, 1115.1, 1115.7)]:
    average, _ = inverse_variance([ci, mcdhf], [1.0, 0.8])
    print(f"{charge}+: electronic correction {average:.5f} eV; published {target:.1f}")
    if abs(average-target) > 0.05:
        raise ValueError("Binding-energy correction mismatch")
energies = [2863.4, 2863.2, 2863.2]
uncertainties = [1.5, 0.9, 0.9]
mean, sigma = inverse_variance(energies, uncertainties)
chi2 = sum(((value-mean)/s)**2 for value, s in zip(energies, uncertainties))
print(f"Combined Q = {mean:.5f} +/- {sigma:.5f} eV; chi2 = {chi2:.5f} (2 dof)")
if (round(mean, 1), round(sigma, 1)) != (2863.2, 0.6):
    raise ValueError("Published combined Q mismatch")
