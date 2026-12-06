"""由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。

來源 10.1038/s41467-025-62284-x，圖 2–4 的空間圖、光譜與量子效率。算例範圍見同目錄 manifest.json。
"""

# Percentages at the corner, not spatial means.
eqe_a, eqe_c = 0.13, 0.21
iqe_a, iqe_c = 1.04, 0.57
absorbed_a, absorbed_c = eqe_a / iqe_a, eqe_c / iqe_c
assert 0 < absorbed_a < absorbed_c < 1
print(f"推回 A、C 吸收率 {absorbed_a:.2%}、{absorbed_c:.2%}，外效率 C/A={eqe_c/eqe_a:.3f}，內效率 A/C={iqe_a/iqe_c:.3f}")
