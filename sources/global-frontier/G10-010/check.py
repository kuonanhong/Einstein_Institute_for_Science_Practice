"""以原文表 1 四列重算樣本總數及兩種傳播型平均。未重建網絡或圖 5 的條件機率。

來源 10.1038/s41467-025-60104-w，圖 1–5、表 1 與事件網絡建構。算例範圍見同目錄 manifest.json。
"""

import csv
from pathlib import Path
from statistics import mean

with Path(__file__).with_name("table1.csv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
sizes = [int(row["cases"]) for row in rows]
rates = [float(row["propagating_pct"]) for row in rows]
assert all(abs(rate + float(row["standing_pct"]) - 100) < 1e-8 for row, rate in zip(rows, rates))
pooled = sum(n * rate for n, rate in zip(sizes, rates)) / sum(sizes)
print(f"路徑樣本數合計 {sum(sizes)}，等權 {mean(rates):.3f}%，依樣本數加權約 {pooled:.3f}%")
