"""Reconstruct the transit-limited weak-drive FWHM and the Table 1 shift sum.
Nishida et al. (2026), doi:10.1038/s41467-026-76017-1. Standard library only.
"""
from math import pi, sin, sqrt
transit = 12/16  # millimetres / (millimetres per second)
lo, hi = 0, pi
for _ in range(60):
    x = (lo+hi)/2
    if (sin(x)/x)**2 > 0.5:
        lo = x
    else:
        hi = x
width = 2*x/(pi*transit)
terms = [-4.57, -3.1, 0, -2.33, 0.40]
errors = [0.03, 0.4, 0.1, 0.06, 0.1]
sigma = sqrt(sum(s*s for s in errors))
print(f"Transit {transit:.3f} s; weak-drive rectangular-window FWHM = {width:.6f} Hz")
print(f"Non-Doppler shift = {sum(terms):.2f} Hz; quadrature of printed errors = {sigma:.3f} Hz")
print(f"Experimental minus theoretical FWHM using the rounded experimental width = {1.2-width:+.4f} Hz")
assert round(width,2)==1.18 and round(sum(terms),1)==-9.6
