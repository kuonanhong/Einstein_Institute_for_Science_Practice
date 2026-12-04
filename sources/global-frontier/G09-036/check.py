"""核對熱時間與作者稿指數給出的固定尺度振幅比

Anisotropic non-Fermi liquid and dynamical Planckian scaling of a quasi-kagome Kondo lattice system
https://doi.org/10.1038/s41535-025-00797-w
"""
from math import tau

times = [1e15 * 6.62607015e-34 / (tau * 1.380649e-23 * t) for t in (40, 80)]
ratio = 2 ** -1.02
assert 190 < times[0] < 192 and 0.492 < ratio < 0.494
print("Thermal times (fs)", [round(t, 3) for t in times], f"predicted ratio {ratio:.5f}")
