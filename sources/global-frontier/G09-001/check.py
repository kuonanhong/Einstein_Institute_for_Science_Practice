"""由作者稿表一重算兩種樣本的質量差 8.61%，並算出傾角在 60.2° 附近每度約影響質量 3.0%。
Source links and scope: G09-001 in exports/global-G09.md. Python 3, standard library.
"""

import math

inclination = math.radians(60.2)
sensitivity = 3 * math.radians(1) / math.tan(inclination)
mass_shift = 2.549 / 2.347 - 1
assert abs(mass_shift - 0.0861) < 0.0001
assert 0.029 < sensitivity < 0.031
print(f'Mass shift {mass_shift:.2%}, local sensitivity {sensitivity:.2%} per degree')
