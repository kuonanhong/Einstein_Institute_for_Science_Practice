"""從模式公開的分層界線及三個月份的雲頂高度，重算層厚與分段下降率。

來源 10.1038/s41467-025-66955-7，圖 1–2 及其分層、季節演化說明。算例範圍見同目錄 manifest.json。
"""

# Figure 1 and associated text. Dates are Earth calendar months.
tops = [(2013, 7, 275), (2015, 2, 225), (2017, 4, 160)]
layers = [336 - 315, 315 - 150, 150 - 130]
assert sum(layers) == 206
rates = []
for (year_a, month_a, height_a), (year_b, month_b, height_b) in zip(tops, tops[1:]):
    months = 12 * (year_b - year_a) + month_b - month_a
    rates.append(12 * (height_a - height_b) / months)
print(f"初期層厚 {layers} km，兩段雲頂下降率 {rates[0]:.2f}、{rates[1]:.2f} km/地球年")
