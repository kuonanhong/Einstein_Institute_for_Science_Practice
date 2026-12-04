"""以合成角掃描驗證奇偶分解與一、三次係數

Spontaneous In‐Plane Anomalous Hall Response Observed in a Ferromagnetic Oxide
https://doi.org/10.1002/adma.202502624
"""
from math import cos, tau

angles = [tau * i / 72 for i in range(72)]
raw = [cos(3*x) + 0.2*cos(x) + 0.4*cos(2*x) for x in angles]
odd = [(raw[i] - raw[(i + 36) % 72]) / 2 for i in range(72)]
coefficients = [2 * sum(y*cos(n*x) for x, y in zip(angles, odd)) / 72 for n in (1, 2, 3)]
assert all(abs(a-b) < 1e-12 for a, b in zip(coefficients, [0.2, 0, 1]))
print("Synthetic harmonic amplitudes:", [round(a, 5) for a in coefficients])
