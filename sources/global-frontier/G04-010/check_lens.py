"""Compare published 3L1S fits for KMT-2022-BLG-1818, arXiv:2505.05093v2.
Tables 4 and 5, parallax fits only, identical number of fitted parameters.
"""
from math import isclose

# (chi-square, q3 in units of 1e-3), ordered by sign of u0 (+, -).
fits = {
    "close-close": [(10557.7, 1.14), (10562.0, 1.53)],
    "close-wide": [(10557.9, 0.51), (10562.5, 0.57)],
    "wide-close": [(10584.1, 10.09), (10583.7, 10.43)],
    "wide-wide": [(10584.8, 7.91), (10584.5, 8.31)],
}
best = {key: min(pair[0] for pair in values) for key, values in fits.items()}
delta = min(best["wide-close"], best["wide-wide"]) - min(best["close-close"], best["close-wide"])
print(f"Minimum chi-square for each topology: {best}")
print(f"Best wide-primary-planet vs close-primary-planet delta chi-square={delta:.1f}")
assert isclose(delta, 26.0, abs_tol=1e-8)
for companion in ("close", "wide"):
    ratio = fits["wide-" + companion][0][1] / fits["close-" + companion][0][1]
    print(f"u0>0, third body {companion}, q3(wide second body)/q3(close second body)={ratio:.2f}")
