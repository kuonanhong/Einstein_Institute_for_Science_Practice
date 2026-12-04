"""核對兩個分母下的季節比例，並把公開平均範圍換成單諧波示意振幅。

來源 10.1038/s41467-025-55948-1，圖 1–6 和季節分解方法。算例範圍見同目錄 manifest.json。
"""

seasonal, nonsurging, total = 86, 138, 149
assert seasonal <= nonsurging <= total
print(f"group {seasonal / nonsurging:.2%}, all {seasonal / total:.2%}, harmonic amplitude {102 / 2:g} m")
