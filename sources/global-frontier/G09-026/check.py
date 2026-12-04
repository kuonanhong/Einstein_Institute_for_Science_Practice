"""核對摘要中共同基準的溫差，另用自訂短波通量檢查一階近似漏掉的交叉項。

來源 10.1038/s41467-025-64580-y，圖 2–6 的情境差與能量通量。算例範圍見同目錄 manifest.json。
"""

from math import isclose

contrast = -0.7 - 0.3
sun, albedo = 200, 0.2
delta_sun, delta_albedo = -5, 0.03
exact = (sun + delta_sun) * (1 - albedo - delta_albedo) - sun * (1 - albedo)
linear = (1 - albedo) * delta_sun - sun * delta_albedo
assert isclose(exact - linear, -delta_sun * delta_albedo)
print(f"published scenario contrast {contrast:.1f} C, illustrative correction {exact - linear:.2f} W/m2")
