"""銀河中心亮環的直徑，怎麼換成黑洞質量？
非旋轉臨界角直徑約 49.88 微角秒。換用示例距離與作者角重力半徑得約 399 萬太陽質量。
依據 https://doi.org/10.3847/2041-8213/ac6674 與作者稿 2311.08680v2。"""

from math import pi, sqrt

angle = 4.8e-6 * pi / (180 * 3600)
distance = 8200 * 3.08567758149e16
solar_mass = 299792458**2 * distance * angle / 1.32712440018e20
assert 3.9e6 < solar_mass < 4.1e6
print(6 * sqrt(3) * 4.8, 51.8 / 4.8, solar_mass)
