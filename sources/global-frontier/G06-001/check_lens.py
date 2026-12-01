"""NGC 6505: circular aperture mass and a redshift sensitivity check.

Inputs are the rounded values in O'Riordan et al., A&A 694, A145 (2025),
sections 3.3--3.5 and 4.2, and the five model radii of Table 2.
"""
from math import isclose, radians, sqrt

C = 299792.458                 # km/s
H0 = 67.8                     # km/s/Mpc, Planck 2015 values used by the paper
OMEGA_M = 0.308
G = 4.30091727e-9             # Mpc (km/s)^2 / solar mass
SOURCE_Z = 0.4058
MODEL_ARCSEC = (2.500, 2.500, 2.503, 2.500, 2.496)


def comoving(z, intervals=2000):
    """Composite Simpson rule for flat matter + cosmological constant."""
    step = z / intervals
    def integrand(x):
        return 1 / sqrt(OMEGA_M * (1 + x)**3 + (1 - OMEGA_M))
    total = integrand(0) + integrand(z)
    for i in range(1, intervals):
        total += (4 if i % 2 else 2) * integrand(i * step)
    return (C / H0) * (step / 3) * total


def aperture(z_lens, arcsec):
    chi_lens = comoving(z_lens)
    chi_source = comoving(SOURCE_Z)
    d_lens = chi_lens / (1 + z_lens)
    d_source = chi_source / (1 + SOURCE_Z)
    d_lens_source = (chi_source - chi_lens) / (1 + SOURCE_Z)
    theta = radians(arcsec / 3600)
    mass = C**2 / (4 * G) * theta**2 * d_lens * d_source / d_lens_source
    return d_lens * theta * 1000, mass


if __name__ == '__main__':
    r_kpc, mass = aperture(0.042, MODEL_ARCSEC[0])
    _, flow_mass = aperture(0.041, MODEL_ARCSEC[0])
    fdm = 1 - 1.36e11 / mass
    span = (max(MODEL_ARCSEC) - min(MODEL_ARCSEC)) / MODEL_ARCSEC[0]
    print(f'Physical radius {r_kpc:.5f} kpc, aperture mass {mass/1e11:.6f} x 10^11 solar masses')
    print(f'Using published model stellar mass: dark fraction {100*fdm:.3f}%')
    print(f'Radius span among five fits: {100*span:.3f}%; circular aperture mass at z_l=0.041: {flow_mass/1e11:.6f} x 10^11 solar masses')
    assert round(r_kpc, 1) == 2.1 and round(mass / 1e11, 2) == 1.53
    assert isclose(fdm, .111, abs_tol=.002) and isclose(span, .0028)
