"""Planck 精密量到聲學角尺度後，還需要哪些假設才能推回哈伯常數？
重算 ℓA 約 301.76。角尺度與 H₀ 的相對誤差分別約 0.0288% 和 0.742%。
依據 https://doi.org/10.1051/0004-6361/201833910 與作者稿 1807.06209v4。"""

from math import pi

theta = 1.0411 / 100
spacing = pi / theta
assert 301 < spacing < 302
print(spacing, 100 * 0.0003 / 1.0411, 100 * 0.5 / 67.4)
