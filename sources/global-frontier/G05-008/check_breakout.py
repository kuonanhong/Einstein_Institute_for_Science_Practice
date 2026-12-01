"""SN 2023ixf shock breakout: published-input dimensional check, cgs."""
from math import pi, isclose
radius, shock_speed, luminosity = 1.9e14, 8.0e8, 3.9e43
wind_speed, solar_mass, year = 30e5, 1.98847e33, 365.25*86400
crossing_time = radius / shock_speed
mass = luminosity * crossing_time / shock_speed**2
mean_density = 3 * mass / (4*pi*radius**3)
loss_rate = 4*pi*radius**2*mean_density*wind_speed * year/solar_mass
print(f"Crossing time {crossing_time/86400:.5f} d, radius-only error {0.2e14/shock_speed/86400:.4f} d")
print(f"Shocked mass {mass/solar_mass:.8f} solar masses, mean density {mean_density:.6e} g/cm^3")
print(f"Mass flux at the characteristic density {loss_rate:.7f} solar masses/year")
assert isclose(crossing_time/86400, 2.75, abs_tol=0.01)
assert isclose(mass/solar_mass, 0.0074, abs_tol=0.0002)
assert isclose(loss_rate, 0.011, abs_tol=0.0002)
