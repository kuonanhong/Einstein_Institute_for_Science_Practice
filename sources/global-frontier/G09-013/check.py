"""將圖 2 的 74 ± 2 meV 代入熱活化式，換算 100 K 與 130 K 的時間比及端點。

來源 10.1038/s41467-024-46621-0，圖 1–4。算例範圍見同目錄 manifest.json。
"""

from math import exp

boltzmann_mev = 0.08617333262
for barrier in [72, 74, 76]:
    ratio = exp(barrier / boltzmann_mev * (1 / 100 - 1 / 130))
    print(f"{barrier} meV gives ratio {ratio:.3f}", end="  ")
