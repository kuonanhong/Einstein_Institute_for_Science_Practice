"""核算原文合成驅動的歷史覆蓋比例，另作三種未來斜率的教學外推。未估算真實環流崩潰日期。

來源 10.1126/sciadv.adl4841，圖 1–5 與合成 AMOC 試驗。算例範圍見同目錄 manifest.json。
"""

# The paper's synthetic AMOC experiment, not a forecast date.
start, end, critical = 1924, 2021, 2125
duration = critical - start
fraction = (end - start) / duration
remaining = critical - end
# Counterfactual extrapolations fixing the state at the last observation.
dates = [end + remaining / factor for factor in (0.8, 1.0, 1.2)]
assert duration == 201
print(f"已涵蓋驅動時段 {fraction:.2%}，剩餘 {remaining} 年，後續斜率乘 0.8、1、1.2 的示例零點為 {dates[0]:.1f}、{dates[1]:.1f}、{dates[2]:.1f}")
