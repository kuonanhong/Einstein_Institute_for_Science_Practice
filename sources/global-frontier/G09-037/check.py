"""依作者稿表 I 逐路回算十個耦合率，另估背景及假設獨立時的並行點擊機率

Waveguide-array-based multiplexed photonic interface for an atom array
https://doi.org/10.1364/OPTICA.588749
"""
from math import expm1, prod

other = prod([0.90, 0.67, 0.80, 0.80])
# Maeda et al., arXiv:2512.21533, Table I, channels 1 through 10.
per_thousand = [3.4, 3.0, 3.5, 3.9, 2.6, 1.3, 3.8, 4.7, 1.1, 1.9]
reported_percent = [0.9, 0.8, 0.9, 1.0, 0.7, 0.3, 1.0, 1.2, 0.3, 0.5]
observed = [v / 1000 for v in per_thousand]
coupling = [p / other for p in observed]
assert [round(100*p, 1) for p in coupling] == reported_percent
background = [-expm1(-rate * 100e-9) for rate in (16, 48)]
any_click = 1 - prod(1-p for p in observed)
assert [round(100*p, 2) for p in [min(coupling), max(coupling)]] == [0.29, 1.22]
print("Coupling (%)", [round(100*p, 4) for p in coupling], "background ppm", [round(p*1e6, 2) for p in background], f"assuming independent channels, any click probability {any_click:.5f}")
