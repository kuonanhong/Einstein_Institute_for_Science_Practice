"""從 4.79 mas 與 0.10 重得最大光心偏移 1.69 mas，代入質量約 5.88 個太陽質量。
Source links and scope: G09-010 in exports/global-G09.md. Python 3, standard library.
"""

from math import sqrt

theta_mas, parallax = 4.79, 0.10
centroid = theta_mas / (2*sqrt(2))
mass = theta_mas / (8.144*parallax)
assert (round(centroid, 2), round(mass, 2)) == (1.69, 5.88)
print('Peak mas:', centroid, 'plug-in solar masses:', mass)
