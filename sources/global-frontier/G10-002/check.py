"""依圖 3 計數重算倍數。區間另假設兩期等暴露及獨立 Poisson 計數，供敏感度教學。

來源 10.1038/s41467-026-74980-3，圖 2–5 與持續降水事件選取方法。算例範圍見同目錄 manifest.json。
"""

from math import exp, log, sqrt

early, late = 20, 54
assert early + late == 74
ratio = late / early
# Conditional sensitivity calculation assuming equal exposure and independent Poisson counts.
log_se = sqrt(1 / early + 1 / late)
lower, upper = (exp(log(ratio) + sign * 1.96 * log_se) for sign in (-1, 1))
print(f"事件數比 {ratio:.2f}，增加 {100 * (ratio - 1):.0f}%，獨立 Poisson 示意區間 {lower:.2f}–{upper:.2f}")
