"""Independent check of the published live time and one-sided Gaussian equivalent.
K. Abe et al. arXiv:2610.35619v1, Detector and Results paragraphs.
"""
from math import erfc, fsum, sqrt

live_days = {"IV": 2970.1, "V": 379.2, "VI": 552.2, "VII": 404.0,
             "VII.5": 191.8, "VIII": 505.7}
pure = fsum(live_days[phase] for phase in ("IV", "V"))
gadolinium = fsum(live_days.values()) - pure
p_one_sided = erfc(2.6 / sqrt(2)) / 2
print(f"pure={pure:.1f}, Gd={gadolinium:.1f}, total={pure+gadolinium:.1f} live days")
print(f"Gaussian p(>=2.6)={p_one_sided:.8f}, confidence={100*(1-p_one_sided):.4f}%")
assert abs(pure + gadolinium - 5003.0) < 1e-9
assert round(100 * (1 - p_one_sided), 1) == 99.5
