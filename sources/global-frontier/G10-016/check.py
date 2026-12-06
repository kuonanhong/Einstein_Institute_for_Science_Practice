"""已核算聲子奇偶等待時間、兩種壽命的循環數及指數近似。
Source links and scope: G10-016 in exports/global-G10.md. Python 3, standard library.
"""

from math import expm1
t_us = 1e6 / (2 * 328e3)
idle, monitored = 2100 / 12, 649 / 12
p = -expm1(-12 / 649)
assert round(t_us, 3) == 1.524 and idle == 175
assert round(monitored, 1) == 54.1 and round(100*p, 2) == 1.83
print(t_us, idle, monitored, p)
