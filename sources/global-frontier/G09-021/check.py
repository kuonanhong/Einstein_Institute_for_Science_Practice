"""按表 1 已取整的兩組 RMSE 重算相對改善。

來源 10.1126/sciadv.adp0558，表 1 和圖 2–5。算例範圍見同目錄 manifest.json。
"""

for method, baseline in [(0.64, 0.81), (0.99, 1.19)]:
    reduction = 100 * (1 - method / baseline)
    print(f"{reduction:.3f}%", end="  ")
