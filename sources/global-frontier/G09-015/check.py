"""以兩個自訂模板相關係數核對條件數對光譜重疊的敏感度。

來源 10.1038/s41467-025-66847-w，圖 1–4。算例範圍見同目錄 manifest.json。
"""

from math import sqrt

for correlation in [0.5, 0.98]:
    condition = sqrt((1 + correlation) / (1 - correlation))
    print(f"correlation {correlation}, condition {condition:.4f}", end="  ")
