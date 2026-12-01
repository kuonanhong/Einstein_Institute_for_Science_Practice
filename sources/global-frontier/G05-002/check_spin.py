"""Recompute the printed STAR short-range spin correlation's error and slope.
STAR, arXiv:2506.05499 and doi:10.1038/s41586-025-09920-0.
"""
from math import hypot
polarization = 0.181
stat, syst = 0.035, 0.022
alpha_lambda, alpha_anti = 0.747, -0.757
sigma = hypot(stat, syst)
slope = alpha_lambda * alpha_anti * polarization
print(f"Quadrature uncertainty {sigma:.6f}; Gaussian separation {polarization/sigma:.5f}")
print(f"Coefficient of cos(theta*) inside brackets = {slope:.6f}")
print(f"Corrected density ratio f(+1)/f(-1) = {(1+slope)/(1-slope):.6f}")
assert round(polarization/sigma, 1) == 4.4 and slope < 0
