"""仙女座星系的 118 個超級氣泡，能維持中性氫湍流嗎？
示例年齡約 11.73 Myr，供能率約 7.11×10⁻²⁸ erg cm⁻³ s⁻¹。初稿樣本中有投影重疊的比例約 35.6%。
依據 https://doi.org/10.1038/s41550-026-02981-9 與作者稿 2609.21854v1。"""

from math import isclose

radius = 300 * 3.08567758149e18
speed = 15e5
density = 2.34e-24 * 0.1
age = 0.6 * radius / speed
power = density * speed**2 / (2 * age)
assert isclose(power, density * speed**3 / (1.2 * radius))
print(age / (365.25 * 86400 * 1e6), power, 42 / 118)
