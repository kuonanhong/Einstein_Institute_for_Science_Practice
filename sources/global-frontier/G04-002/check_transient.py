"""Yao et al. (2025), Table 1, §3.2.1. Python 3, standard library."""
from math import cos, hypot, radians, sqrt
from pathlib import Path
import re
from zipfile import ZipFile

z = 0.04494
peak_mjd = 60569
expected = [-13.2, -5.5, -0.8, 9.8, 20.2, 21.1, 21.2, 21.2]
with ZipFile(Path(__file__).with_name("spectra-public.zip")) as archive:
    dates = sorted(float(re.fullmatch(r"spectra/MJD([0-9.]+)_\w+\.dat", name)[1])
                   for name in archive.namelist())
phases = [round((date - peak_mjd) / (1 + z), 1) for date in dates]
assert phases == expected, phases
print("Rest-frame phases (days):", phases)

# RA in seconds of time, declination in arcseconds relative to 28°50′.
declination = radians(28 + 50/60 + (14.311397 + 15.0635)/7200)
east = (42.5722 - 42.53271) * 15 * cos(declination)
north = 15.0635 - 14.311397
separation = hypot(east, north)
position_error = sqrt(2) * 0.10 * 0.068
assert round(separation, 3) == 0.914
assert round(position_error, 3) == 0.010

# Recompute the angular diameter distance from the paper's flat cosmology.
def projected_kpc(redshift):
    n = 10000
    dz = redshift / n
    integral = dz * sum(1 / sqrt(0.3*(1+(i+0.5)*dz)**3 + 0.7) for i in range(n))
    distance_mpc = 299792.458 / 70 * integral / (1 + redshift)
    return distance_mpc * 1000 * radians(separation / 3600)

print(f"Angular separation = {separation:.6f} arcsec, adopted error = {position_error:.6f} arcsec")
print(f"Projected offset at z=0.04494: {projected_kpc(z):.6f} kpc; at z=0.045: {projected_kpc(0.045):.6f} kpc")
assert abs(projected_kpc(z) - 0.808) < 0.009
