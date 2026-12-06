"""讀取原文表 1 的 11 列，實際重擬兩組等權對數斜率並核算時間比。未重擬原始回波。

來源 10.1038/s41467-025-67538-2，圖 3、表 1 與自旋鎖定結果。算例範圍見同目錄 manifest.json。
"""

import csv
from math import log
from pathlib import Path
from statistics import mean

with Path(__file__).with_name("table1.csv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 11
def exponent(records):
    pulses = [log(float(row["pulses"])) for row in records]
    times = [log(float(row["time_ns"])) for row in records]
    x, y = mean(pulses), mean(times)
    return sum((a-x)*(b-y) for a,b in zip(pulses,times)) / sum((a-x)**2 for a in pulses)

free = [row for row in rows if row["fixed_stretch"] == "0"]
gain = float(rows[-1]["time_ns"]) / float(rows[0]["time_ns"])
print(f"全表對數斜率 {exponent(rows):.4f}，僅伸展指數自由擬合 {len(free)} 列為 {exponent(free):.4f}，首末時間比 {gain:.2f}")
