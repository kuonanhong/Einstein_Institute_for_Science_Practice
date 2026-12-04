"""從原文兩組伊辛理論譜計算共同尺度下的比值，並比較自由三臨界邊界。

來源 10.1038/s41586-026-10904-x，圖 1–5 與表 1。算例範圍見同目錄 manifest.json。
"""

from fractions import Fraction

even = [2, 4, 6, 8]
odd = [3, 5, 7]
assert Fraction(odd[0], even[0]) == Fraction(3, 2)
print("even", [n / even[0] for n in even], "odd", [n / even[0] for n in odd], "free TCI", Fraction(4, 3))
