"""以理想二維交換矩陣比較保相干與完全去相干的雙脈衝教學例。

來源 10.1038/s41586-026-10356-3，圖 2–5 和保真度擬合方法。算例範圍見同目錄 manifest.json。
"""

from math import sqrt, isclose

def half_swap(a, b):
    return (a - 1j * b) / sqrt(2), (b - 1j * a) / sqrt(2)

a, b = half_swap(1, 0)
coherent = abs(half_swap(a, b)[1])**2
mixed = abs(half_swap(a, 0)[1])**2 + abs(half_swap(0, b)[1])**2
assert isclose(coherent, 1) and isclose(mixed, 0.5)
print(f"coherent {coherent:.2f}, dephased {mixed:.2f}")
