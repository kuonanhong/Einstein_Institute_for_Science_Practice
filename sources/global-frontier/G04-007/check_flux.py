"""Recalculate rounded central rates in Zenhäusern et al. (2024), Table 1."""
from math import pi

# JPL planetary physical parameters, Mars mean radius (km).
surface = 4 * pi * 3389.5**2
# k in km^-2 yr^-1; the diameter in the model is a ratio to 1 m.
parameters = [("Seismology", 3.7e-4, 2.40, (362, 0.84)),
              ("Cratering", 3.9e-4, 2.55, (280, 0.45))]
for method, coefficient, slope, reported in parameters:
    for diameter, reference in zip((8, 100), reported):
        rate = surface * coefficient * diameter**(-slope)
        relative = (rate - reference) / reference
        print(f"{method}, >= {diameter} m: {rate:.5f}/yr; published {reference}; "
              f"relative difference {relative:+.2%}")
        # Published k and b are rounded. A 2% test accommodates their rounding.
        if abs(relative) > 0.02:
            raise ValueError("Mismatch with published precision")
