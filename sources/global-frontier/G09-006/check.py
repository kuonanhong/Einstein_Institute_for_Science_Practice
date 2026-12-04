"""核算作者稿圖四的能量壽命 2.89 ms、品質因子約 1.71×10⁹ 與約 953 萬次往返。
Source links and scope: G09-006 in exports/global-G09.md. Python 3, standard library.
"""

from math import expm1, pi

width_hz = 55.1
finesse = 5.99e7
lifetime = 1 / (2 * pi * width_hz)
quality = 94.073e9 / width_hz
round_trips = finesse / (2 * pi)
loss = -expm1(-1 / round_trips)
assert round(1000 * lifetime, 2) == 2.89 and round(round_trips / 1e4) == 953
print('seconds, Q, trips, loss:', lifetime, quality, round_trips, loss)
