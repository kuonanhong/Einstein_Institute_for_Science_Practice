"""Recalculate Table 2 of Tanaka et al. (2025), doi:10.1186/s40623-025-02153-5."""
import math

# Station, observed change (microgal), uplift (cm), published residual (microgal).
sites = [("SZHK", -47, 18, -10), ("SZMS", -16, 2, -12), ("SZOT", -7, 3, -1)]
density = 2400  # kg/m^3, assumed in the paper
gravity_constant = 6.67430e-11  # SI
slab_gradient = 2 * math.pi * gravity_constant * density * 1e6  # microgal/cm
gradient = -3.086 + slab_gradient

for station, observed, uplift, reported in sites:
    residual = observed - gradient * uplift
    print(f"{station}: {residual:.3f} microgal, published {reported}")
    if round(residual) != reported:
        raise ValueError(f"{station}: mismatch at table precision")
