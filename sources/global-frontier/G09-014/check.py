"""以自訂梯度比檢驗半差及固定接點偏移抵消。

來源 10.1126/sciadv.adu2973，圖 2–5。算例範圍見同目錄 manifest.json。
"""

from math import isclose

for offset in [0, 0.02]:
    positive, negative = 0.013 + offset, 0.007 + offset
    odd = (positive - negative) / 2
    assert isclose(4 * odd, 0.012)
print(f"odd ratio {odd:.3f}, conductivity {4 * odd:.3f} W/(m K)")
