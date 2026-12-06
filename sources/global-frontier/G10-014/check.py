"""依公開參數在直徑 μm 與速度 m/s 的三個示例點 (1,100)、(10,5)、(100,0.2) 計算附著分率。未反演真實排放分布。

來源 10.1038/s41467-026-76464-w，圖 3–5 的粒徑比較及碰撞附著模型。算例範圍見同目錄 manifest.json。
"""

from math import exp, pi

density = 2300 * (1 - 0.67)
viscosity = 7.1e8
xi, power = 5e-12, -1.78
# The paper's stated radius-velocity expression, with no extra factor of 1/2.
def sticking(diameter_um, velocity):
    radius = diameter_um * 1e-6 / 2
    scale = 4 * pi * density * radius**3 * velocity**2 / 3
    critical = xi * scale**power
    return exp(-viscosity / critical)

values = [sticking(d, v) for d, v in [(1, 100), (10, 5), (100, 0.2)]]
print(f"粒子密度 {density:.0f} kg/m³，三組直徑與速度的附著分率 " + "、".join(f"{x:.4g}" for x in values))
