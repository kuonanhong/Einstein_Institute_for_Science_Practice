"""Check Eq. (5)'s cap asymptotic and the published improvement factor.
Independent numerical integration, Python standard library only; angles in radians.
Gil Fernández et al., doi:10.1353/ajm.2025.a966288.
"""
from math import cos, exp, fsum, log, pi, sin, sqrt


def cap_area(dimension, theta, panels):
    # Symmetry halves the denominator. Simpson rule uses even panel counts.
    def integral(limit):
        h = limit/panels
        terms = ((4 if i % 2 else 2)*sin(i*h)**(dimension-2) for i in range(1, panels))
        return h/3*(fsum(terms) + sin(limit)**(dimension-2))
    return integral(theta)/(2*integral(pi/2))


theta = pi/3
if abs(cap_area(3, theta, 1024)-(1-cos(theta))/2) > 1e-12:
    raise ValueError("Failed exact 3-dimensional spherical cap check")
for d in (16, 64, 256):
    cap = cap_area(d, theta, 8192)
    refined = cap_area(d, theta, 16384)
    if abs(cap/refined-1) > 1e-7:
        raise ValueError("Quadrature not converged")
    approx = exp((d-1)*log(sin(theta)))/(cos(theta)*sqrt(2*pi*d))
    print(f"d={d}: normalized cap area {refined:.10g}, exact integral / asymptotic {refined/approx:.7f}")
factor = log(3/2)/log(9/8)
print(f"Ratio of new and predecessor asymptotic coefficients: {factor:.8f}")
if not 3.442 < factor < 3.443:
    raise ValueError("Unexpected coefficient ratio")
