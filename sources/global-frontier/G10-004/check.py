"""依圖 2 的模組規模與文中導引頻率上下限，核對單元數和兩種頻寬定義。

來源 10.1038/s41467-026-69888-x，圖 1–4 與補充資料第 5 節。算例範圍見同目錄 manifest.json。
"""

from math import log2

low, high, design = 250, 800, 750
assert low < design < high
assert 192 // 3 == 256 // 4 == 64
width = high - low
center = (low + high) / 2
print(f"兩設計分別有 {192**2}、{256**2} 個單元，頻寬 {width} kHz，跨 {log2(high / low):.3f} 倍頻程，以頻帶中點計相對寬度 {width/center:.2%}")
