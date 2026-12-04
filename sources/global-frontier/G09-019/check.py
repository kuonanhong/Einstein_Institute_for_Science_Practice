"""枚舉三位重複碼全部錯誤，檢驗同症候的兩個邏輯解。這是二元通道教學例。

來源 10.1038/s41467-025-63214-7，圖 1–6。算例範圍見同目錄 manifest.json。
"""

from itertools import product

def syndrome(bits):
    a, b, c = bits
    return a ^ b, b ^ c

matches = [e for e in product([0, 1], repeat=3) if syndrome(e) == (1, 0)]
assert matches == [(0, 1, 1), (1, 0, 0)]
print("syndrome 10", matches)
