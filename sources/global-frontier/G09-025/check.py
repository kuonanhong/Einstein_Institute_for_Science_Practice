"""取原文其中一個分支的取整參數，用克卜勒近似重算近心距、峰速及單位自旋下的主階節點進動。

來源 10.1038/s41586-026-10894-w，圖 1–3 與延伸資料表 2。算例範圍見同目錄 manifest.json。
"""

from math import pi, sqrt, degrees

solar_mu = 1.32712440018e20
mu = 4.3e6 * solar_mu
period = 8.7 * 365.25 * 86400
eccentricity = 0.9832
axis = (mu * (period / (2 * pi))**2)**(1 / 3)
closest = axis * (1 - eccentricity)
gravity_radius = mu / 299792458**2
speed = sqrt(mu * (1 + eccentricity) / closest)
node = 4 * pi * (gravity_radius / (closest * (1 + eccentricity)))**1.5
print(f"rp {closest / (2 * gravity_radius):.2f} Rs, speed {speed / 1000:.0f} km/s, node {degrees(node):.4f} deg/orbit for unit spin")
