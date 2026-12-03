"""TRAPPIST-1 b: check Greene 2023 and fit the archived Ducrot Fig. 1 photometry."""
import csv
from math import fsum, hypot, log1p, pi, sqrt
from pathlib import Path

BASE = Path(__file__).resolve().parent
PERIOD_DAYS = 1.510876  # Agol et al.; timing rounded far below this sampling cadence
DURATION_MIN = 36.06
INGRESS_MIN = 2.889


def occultation_weight(phase):
    """Linear ingress/egress, circular orbit, uniformly bright planet, fixed midtime."""
    minutes = abs(phase - 0.5) * PERIOD_DAYS * 1440
    return max(0.0, min(1.0, (DURATION_MIN / 2 - minutes) / INGRESS_MIN))


def estimate(path, count):
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == count
    samples = []
    for row in rows:
        phase, flux, error = (float(row[name]) for name in
                              ("phase", "relative_flux", "err_relative_flux"))
        assert 0.40 < phase < 0.55 and error > 0
        samples.append((occultation_weight(phase), flux, error**-2))
    # y = b - d*q. Fit both the out-of-eclipse baseline and the drop.
    weight = fsum(w for q, y, w in samples)
    qbar = fsum(w*q for q, y, w in samples) / weight
    ybar = fsum(w*y for q, y, w in samples) / weight
    sqq = fsum(w*(q-qbar)**2 for q, y, w in samples)
    drop = -fsum(w*(q-qbar)*(y-ybar) for q, y, w in samples) / sqq
    baseline = ybar + drop*qbar
    # The star alone remains during total occultation; flux ratio = drop/(b-drop).
    stellar = baseline - drop
    contrast = drop / stellar
    # ybar and drop are uncorrelated in the centered, fixed-weight linear model.
    se = hypot(ybar / sqrt(sqq), drop / sqrt(weight)) / stellar**2
    return 1e6*contrast, 1e6*se


def brightness(flux_microjy):
    # F_nu = pi*(R/d)^2 * B_nu(T). Agol radius in cm converted to m.
    h, c, k = 6.62607015e-34, 299792458.0, 1.380649e-23
    distance = 12.43 * 3.085677581491367e16
    radius = 7.119e6
    frequency = c / 14.79e-6
    intensity = flux_microjy * 1e-32 / (pi * (radius / distance)**2)
    return (h*frequency/k) / log1p(2*h*frequency**3 / (c*c*intensity))


if __name__ == "__main__":
    depth = (899 + 823) / 2
    uncertainty = hypot(91, (899-823)/2)
    flux = 2.589 * depth / 1000
    flux_error = hypot(2.589*uncertainty, 0.078*depth) / 1000
    temp = brightness(flux)
    assert depth == 861 and round(uncertainty) == 99
    assert abs(flux - 2.229) < 0.001 and abs(temp-501.31) < 0.02
    print(f"Greene: {depth:.0f} +/- {uncertainty:.2f} ppm; F={flux:.4f} +/- {flux_error:.4f} microJy")
    print(f"Brightness temperature: {temp:.2f} K (flux-only interval "
          f"{brightness(flux-flux_error):.2f} to {brightness(flux+flux_error):.2f} K)")
    for band, file, size, published, paper_error in [
        (12.8, 'Fig1a_raw_data.csv', 1425, 452, 86),
        (15.0, 'Fig1b_raw_data.csv', 1813, 775, 90),
    ]:
        observed, se = estimate(BASE/file, size)
        delta = observed - published
        print(f"{band:.1f} microns, {size} samples: {observed:.2f} +/- {se:.2f} ppm "
              f"(conditional); published {published} +/- {paper_error} ppm, delta {delta:+.2f}")
        assert abs(delta) < paper_error
