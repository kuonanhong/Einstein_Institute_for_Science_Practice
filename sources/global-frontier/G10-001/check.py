"""依補圖 4 所用 S 及正文解析度換算方向矩和焦體積尺度比。等效單角採圓錐假設。

來源 10.1038/s41467-026-78323-0，圖 1–6、補圖 4 與光學解析度討論。算例範圍見同目錄 manifest.json。
"""

from math import acos, degrees, isclose, sqrt

order = 0.85
parallel = (1 + 2 * order) / 3
transverse = (1 - parallel) / 2
assert isclose(parallel + 2 * transverse, 1)
equivalent_angle = degrees(acos(sqrt(parallel)))
volume_ratio = (0.5 / 0.14)**2 * (1 / 0.3)
print(f"軸向二階矩 {parallel:.3f}，橫向各 {transverse:.3f}，等效單角 {equivalent_angle:.2f}°，解析尺度乘積比 {volume_ratio:.2f}")
