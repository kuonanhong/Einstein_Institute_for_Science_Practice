"""Check published Fomalhaut geometry and the conditional dust expansion estimate."""
from math import cos, pi, radians, sqrt

# Kalas et al., Science, doi:10.1126/science.adu6266, main text and supplement.
# Polar coordinates relative to the same star: (separation arcsec, PA degrees).
cs1 = (12.58, 316.93)
cs2 = (12.76, 311.27)
delta = radians(cs2[1] - cs1[1])
separation = sqrt(cs1[0] ** 2 + cs2[0] ** 2 - 2 * cs1[0] * cs2[0] * cos(delta))
angular_fraction = 2 * 8.1 / 162  # Uniform over observable deprojected longitude.
area_cm2 = 5e22  # Estimated scattering area for cs1, not a measurement of cs2.
transition_radius_km = sqrt(area_cm2 / pi) / 1e5
seconds_in_eight_years = 8 * 365.25 * 86400
speed_m_per_s = transition_radius_km * 1000 / seconds_in_eight_years
print(f"Projected discovery-position separation: {separation:.4f} arcsec")
print(f"Angular window fraction: {angular_fraction:.3f}")
print(f"Optical-depth unity radius: {transition_radius_km:.0f} km")
print(f"Mean expansion speed for an eight-year interval: {speed_m_per_s:.3f} m/s")
assert round(separation, 2) == 1.26
assert abs(angular_fraction - 0.10) < 1e-12
assert round(speed_m_per_s) == 5
