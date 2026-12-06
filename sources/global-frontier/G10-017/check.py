"""已核算圖四經驗衰減項的半衰時間與五飛秒殘餘幅度。
Source links and scope: G10-017 in exports/global-G10.md. Python 3, standard library.
"""

from math import exp, log
tau_fs = 6.8
half, fraction = tau_fs*log(2), exp(-5/tau_fs)
assert round(half, 2) == 4.71 and round(fraction, 2) == 0.48
print(half, fraction)
