"""HH 111: check rounded published model values. Python 3 standard library."""
from math import isclose, log

radius_au, outer_radius, disk_radius = 600, 2000, 160
outer_j, disk_j = 1333, 530  # au km/s, Lin et al., section III.3
minimum_speed = 0.1  # km/s, section IV, Fig. 4
conserved_speed = outer_j / radius_au
retained = minimum_speed / conserved_speed
exponent = log(disk_j / outer_j) / log(disk_radius / outer_radius)
depth = 0.9  # rounded fit parameter, not a direct velocity measurement
print(f"Conserved speed: {conserved_speed:.4f} km/s")
print(f"At 600 au: retained {100*retained:.3f}%, decrease {100*(1-retained):.3f}%")
print(f"Eq. 6 exponent from rounded endpoints {exponent:.5f}; reported about 0.38")
print(f"Eq. 10 at dip centre, rounded A=0.9: {conserved_speed*(1-depth):.4f} km/s")
assert isclose(retained, 0.05, abs_tol=0.006)
assert isclose(exponent, 0.38, abs_tol=0.02)
