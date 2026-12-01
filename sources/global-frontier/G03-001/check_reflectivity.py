"""Compare the two printed mixing laws using the reported pure-water endpoint.

Cheng et al. (2026), doi:10.1029/2025GL120182, Eq. 4 and Figure 2.
Author source identifiers CP1 and Ba1: doi:10.5281/zenodo.18452673.
This real-permittivity check does not recreate the complex material model.
"""
from math import log10, sqrt

# A lossless air-free pair of media: normalize dry ice to h=1.
# Invert the published f=1 power reflectivity to obtain water/ice permittivity.
endpoint_db = -3.35
amplitude = 10 ** (endpoint_db / 20)
water = ((1 + amplitude) / (1 - amplitude)) ** 2
contrast = water - 1
fraction = 0.1


def permittivity(factor, model):
    """Positive physical root of the selected mixing law, with h=1."""
    if model == "CP1":
        # Eq. 4 as printed; algebraically the CP1 expression in mixing_models.wl.
        a = 1
        b = factor * contrast - 1 - fraction * contrast * (1 + factor)
        c = -factor * contrast * (1 - fraction)
    elif model == "Ba1":
        # The archive's Bruggeman expression: e=1+f*d*e/((1-N)*e+N*w).
        a = 1 - factor
        b = factor * water - (1 - factor) - fraction * contrast
        c = -factor * water
    else:
        raise ValueError(model)
    return (-b + sqrt(b**2 - 4*a*c)) / (2*a)


def reflectivity_db(factor, model):
    index = sqrt(permittivity(factor, model))
    return 20 * log10(abs((1 - index) / (1 + index)))


shapes = {"ideal": (0, 0.5), "intermediate": (0.15, 0.425), "sphere": (1/3, 1/3)}
print(f"Lossless water/ice permittivity ratio inferred from endpoint: {water:.5f}")
for model in ("CP1", "Ba1"):
    spans = {name: reflectivity_db(a, model) - reflectivity_db(c, model)
             for name, (a, c) in shapes.items()}
    print(model, " ".join(f"{name}={span:.3f} dB" for name, span in spans.items()))
    assert spans["sphere"] == 0
    assert round(spans["intermediate"]) == 8
    assert round(spans["ideal"]) == (15 if model == "CP1" else 16)
