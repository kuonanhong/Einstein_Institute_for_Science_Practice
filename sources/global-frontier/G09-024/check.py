"""對兩組自訂滑速時間序列做梯形積分，檢驗相同總滑移對應不同時序。

來源 10.1038/s41467-026-71722-3，圖 2–7 與模擬參數。算例範圍見同目錄 manifest.json。
"""

def slip(samples):
    return sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(samples, samples[1:]))

single = [(0, 0), (2, 2), (4, 0), (6, 0)]
double = [(0, 0), (1, 2), (2, 0), (4, 0), (5, 2), (6, 0)]
assert slip(single) == slip(double) == 4
print(f"one pulse {slip(single)} m, two pulses {slip(double)} m")
