"""以原文表 1 兩版已取整中心值重算淨陸匯、收支殘差並與印刷值比較。未重跑全球碳循環模型。

來源 10.1038/s41586-025-09802-5，表 1 的 2014–2023 年均收支及圖 2 的氣候效應比較。算例範圍見同目錄 manifest.json。
"""

import csv
from pathlib import Path
from decimal import Decimal

with Path(__file__).with_name("table1.csv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
results = []
for row in rows:
    values = {key: Decimal(value) for key, value in row.items() if key != "version"}
    net = values["land_sink"] - values["land_use"]
    residual = values["fossil"] - net - values["ocean_sink"] - values["atmosphere"]
    results.append(f"{row['version']} 淨陸匯 {net}、殘差 {residual}（原表 {values['imbalance']}）")
print("，".join(results) + "，單位 GtC/年")
