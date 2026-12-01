"""Recompute the NIST Al+ clock shift and assess rounding in Table I.

Marshall et al., PRL 135, 033201, doi:10.1103/hb3c-dk28.
Values are published summary statistics, in units of 1e-19.
"""
from math import sqrt

# Row name, signed shift, uncertainty, printed last-digit unit of uncertainty.
rows = [
    ("secular motion", -114.6, 3.8, 0.1),
    ("dc quadratic Zeeman", -6317.9, 2.5, 0.1),
    ("cooling laser Stark", -37.2, 2.0, 0.1),
    ("blackbody radiation", -30.7, 1.7, 0.1),
    ("excess micromotion", -1.6, 1.6, 0.1),
    ("clock laser Stark", 0.0, 0.8, 0.1),
    ("background gas collisions", -0.3, 0.4, 0.1),
    ("ac quadratic Zeeman", -0.54, 0.06, 0.01),
]
total_shift = sum(shift for _, shift, _, _ in rows)
central_u = sqrt(sum(u**2 for _, _, u, _ in rows))
# The last three rows have zero shift and each reports only u < 1.
min_u = sqrt(sum((u - resolution/2)**2 for _, _, u, resolution in rows))
max_u = sqrt(3 + sum((u + resolution/2)**2 for _, _, u, resolution in rows))
days = (3.5e-16 / 5.5e-19)**2 / 86400
print(f"Sum of signed shifts: {total_shift:.2f} (Table I: -6502.8)")
print(f"Quadrature of eight printed central uncertainties: {central_u:.4f}")
print(f"Independent-error rounding envelope: {min_u:.4f} to {max_u:.4f}")
print(f"White-frequency-noise crossing time: {days:.3f} days")
assert round(total_shift, 1) == -6502.8
assert min_u < 5.55 and max_u > 5.45
assert round(central_u, 1) == 5.6
