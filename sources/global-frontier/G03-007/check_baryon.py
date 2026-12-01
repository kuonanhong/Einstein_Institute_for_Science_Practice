"""Check rounded global and local CP-asymmetry results in LHCb's 2025 Nature paper."""
from math import hypot, isclose


def main():
    # Global fitted yields, control asymmetry and residual nuisance difference
    # in Observation of charge–parity symmetry breaking in baryon decays.
    baryons, antibaryons = 41840, 38850
    raw = 100 * (baryons - antibaryons) / (baryons + antibaryons)
    corrected = raw - 1.25 - 0.01  # units are percentage points
    if not isclose(raw, 3.71, abs_tol=0.01) or not isclose(corrected, 2.45, abs_tol=0.01):
        raise ValueError('Yield reconstruction differs from printed precision')
    print(f'raw_percent={raw:.5f}, corrected_percent={corrected:.5f}')
    for region, estimate, stat, syst, reported_z in [
        ('global', 2.45, 0.46, 0.10, 5.2),
        ('pion-pair and proton resonance region', 5.4, 0.9, 0.1, 6.0),
    ]:
        width = hypot(stat, syst)
        z = estimate / width
        if not isclose(z, reported_z, abs_tol=0.05):
            raise ValueError(f'{region}: incompatible with reported precision')
        print(f'{region}: combined_uncertainty_pct_points={width:.5f}, gaussian_Z={z:.4f}')


if __name__ == '__main__':
    main()
