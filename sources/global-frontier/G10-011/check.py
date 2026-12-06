"""由波長換算光子能量，用示例逸出功估門檻，並依公開擬合指數計算兩端截止能比。未重擬原始能譜。

來源 10.1038/s41567-025-03087-1，圖 1–3 的逐發統計、條件能譜與截止能擬合。算例範圍見同目錄 manifest.json。
"""

from math import ceil

photon_ev = 1239.841984 / 1600
# Illustrative threshold ignoring field-induced barrier lowering.
minimum_photons = ceil(5 / photon_ev)
energy_ratio = 17.0 / 3.2
ratios = [energy_ratio**s for s in (0.45, 0.65, 0.85)]
print(f"單光子 {photon_ev:.4f} eV，簡化門檻 {minimum_photons} 個光子，5% 截止能比 {ratios[1]:.3f}，指數端點對應 {ratios[0]:.3f}–{ratios[2]:.3f}")
