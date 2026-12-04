"""把論文的模型井深區間除以 85 mK 的熱能。

來源 10.1038/s41467-026-75676-4，圖 2–4。算例範圍見同目錄 manifest.json。
"""

temperature = 0.085
thermal_ev = 8.617333262e-5 * temperature
for energy in [0.09, 0.44]:
    print(f"{energy} eV = {energy / thermal_ev:.2f} kBT", end="  ")
