"""由圖 3 的同偏壓時間及雙光子頻差核算。誤差採獨立擬合與一階近似。

來源 10.1038/s41467-025-62283-y，圖 2–4，特別是圖 3b、3d。算例範圍見同目錄 manifest.json。
"""

from math import hypot

# Fig. 3b,d, device B at the same gate bias. Units ns.
relaxation, ramsey = 191, 228
rate = 1 / ramsey - 1 / (2 * relaxation)
assert rate > 0
sigma_rate = hypot(12 / ramsey**2, 2 / (2 * relaxation**2))
anharmonicity_mhz = 2 * (-71)
print(f"有效純退相干時間 {1/rate:.1f} ± {sigma_rate/rate**2:.1f} ns，非簡諧性 {anharmonicity_mhz} MHz")
