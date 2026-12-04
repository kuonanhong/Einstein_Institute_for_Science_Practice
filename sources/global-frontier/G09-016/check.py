"""對自訂正弦訊號做一週期離散平均並與解析混頻式比對。

來源 10.1126/sciadv.adk7935，圖 2–4。算例範圍見同目錄 manifest.json。
"""

from math import cos, pi, isclose

samples = 360
angles = [2 * pi * i / samples for i in range(samples)]
volts = sum(0.002 * cos(a) * 0.1 * cos(a + pi / 3) for a in angles) / samples
assert isclose(volts, 0.002 * 0.1 * cos(pi / 3) / 2)
print(f"{volts * 1e6:.2f} microvolt")
